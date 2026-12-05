---
type: plan
summary: v1.3 addendum before demo run 3 - demo/audit.py splits every context token exactly into fixed start, own output and new input by stage and role, with an estimated split of new input by category; restart.py archives that audit and keeps each run's transcripts outside the repo; the transcript facts join the release checks.
status: approved
---

# AMC v1.3 addendum: audit tooling before demo run 3

## Context

Asked whether the orchestrator's checking drives token use, the maintainer had run 2 measured.
A character-based estimate left 31% of the stage agents' 63.6M context tokens unexplained. The
maintainer: "before we run it, can you check that you have everything in place to audit what is
going on, you said that 31% of the share is unknown, that's huge … I want to make sure that
we've tried everything we can before saying that [AMC devours tokens]." Asked what to build,
they chose "Build all three first (Recommended)": an audit tool whose output is saved with
each run, its transcript facts in the release checks, and each run's transcripts kept outside
the repo. This goes on PR #229 (v1.3), before run 3.

## Facts (checked 2026-11-03, Claude Code 2.1.317; scratch prototype on run 2)

- **Exact per step.** Each assistant message's `usage` gives its request's context
  (input + cache_read + cache_write) and its output. The growth from one request to the next,
  minus the previous output, is that step's new input, exactly. Run 2's stage agents: 740 steps,
  no message ever dropped from context.
- **Thinking stays in context:** every request sends
  `context_management: clear_thinking_20251015, keep: all`. The transcript keeps thinking only
  as signatures (401 blocks, 3k characters of text), so it is counted, not readable.
- **What arrives in a step** is in the transcript between the two responses: `user` lines
  (tool results, subagent reports) and `attachment` lines. Two attachment kinds,
  `deferred_tools_record` and `prompt_snapshot`, look like Claude Code's records, not model
  input: without them run 2's new input is 2.30 characters per token (code-heavy content);
  with them 4.48. This is an inference; the tool prints the ratio so a change shows.
- **Not used:** the `api-request`/`-blob` request records are incomplete (7,430 of 12,051
  referenced message hashes have no blob anywhere in the session).
- **Docs** (code.claude.com: sessions, claude-directory): the transcript format "is internal to
  Claude Code and changes between versions"; `cleanupPeriodDays` defaults to 30 days and
  deletes session transcripts, their `subagents/` and `tool-results/`; 0 is invalid. It is not
  set on this machine, so run 1's transcripts (from 2026-11-01 10:14) go around 2026-12-01.
- **Prototype result, run 2 stage agents (63.6M, decomposed exactly):** fixed starting context
  39%, own output incl. thinking 16.5%, AMC procedures read 11.7%, subagent reports 10.4%,
  glossary 4.5%, the work (spec 2.4, diffs 2.1, plan 1.2, briefs 0.2) 6%, bookkeeping,
  attachments and commands ~9%, unrecorded 2.4%. Session (39.6M): own output 38.5%, fixed
  start 24.7%, reads 18%, unrecorded 6%.
- **Turn types, run 2 stage agents:** work 48%, idle "waiting" 16% (121 turns), bookkeeping
  only 17%, spawns 15%, final reports 3%.
- project-t's Claude folder holds 5 session transcripts (runs 1 and 2), 130 MB.

## Step A: `demo/audit.py` (maintainer tooling, stdlib only, RULE-21, RULE-32)

- `python3 demo/audit.py --root R [--from T] [--to T] [--claude-projects DIR] [--json]
  [--keep DIR]`; window defaults as `amc_check.py usage` (main's root commit to now).
- CLI also takes `--codex-sessions DIR`, as `usage` does, for `--keep` (restart forwards it).
- Reuse `scripts/amc_check.py` (imported by path): `claude_slug`, `_json_lines`, `_line_time`,
  `_parse_time`, `_main_root_time`, `_session_stage`, `STAGE_DESCRIPTION`. Refactor, keeping
  `usage`'s output as its tests pin it: (a) extract from `read_claude_messages` a helper that
  lists the project's transcripts in its file order with each one's role and its subagent
  stage (description and parent chain); (b) split `read_codex_sessions` so an internal selector
  returns each selected session's file path, which `read_codex_sessions` and `--keep` both use.
- **Requests and ownership.** A request is one assistant message id. Its owner is the first
  transcript, in that file order, where the id occurs, as `usage` deduplicates; a later
  transcript skips it. `<synthetic>` messages are skipped, and the window applies to the
  message's first-occurrence time, as in `usage`. So audit totals per role equal `usage`'s
  (test: the existing cross-transcript duplicate fixture, `test_amc_check.py:767-775`).
- **Grouping.** All lines with one message id are one response, whatever lies between them;
  every `tool_use` block of every line maps its id to a category. A request's new items are
  the `user` and `attachment` lines from the first line of the previous response to the first
  line of this one, interleaved tool results included (test: blocks at lines 1 and 3 with a
  tool result at line 2), attachments other than the two record kinds.
- **Stage per request.** Each request takes the stage in force at its first line: a main
  session's from the `stage` markers (`_session_stage`, `lock take` resets, `lock release`
  does not), a subagent's from its description chain. Each request's whole component vector
  (below) is added under its own stage and role, so a session that crosses stages without a
  context drop splits correctly (test: two stages in one transcript, no drop).
- **Exact accounting** (sums to the total context tokens, exactly): for each request, its
  context = the transcript's first context (fixed start) + every earlier output (own output,
  thinking included) + every earlier step's new input; a step's new input = growth − previous
  output. A context drop (new input below 0) starts a new base, counted as "after a drop" for
  the requests that follow.
- **Estimated split of new input**, reported apart from the exact lines and labelled an
  estimate: a step's new input goes to its items' categories by characters, but only up to
  the items' characters ÷ 1.5 (denser than any recorded content tokenizes); the excess, and
  all new input of a step with no recorded items, is "unresolved", never spread over others.
  **Limit, stated in the report's header:** the transcript gives a step's new input only as
  one number, so input it does not record, arriving in a step that also has recorded items
  and below that cap, cannot be told apart and lands in that step's categories. The exact
  lines are complete; the category split is not proven complete. The report gives the
  unresolved total and the implied characters per token per category as the only checks. Categories: reads by target (AMC procedures, glossary, spec, plan, briefs,
  closeout, diffs, code, other), subagent reports and notifications, subagent launch notices,
  bookkeeping (`amc_check.py budget|status|stage|lock`, ArtifactData, ToolSearch), Codex, other
  commands, attachments, other text.
- **Turn type** of each response: spawn (an Agent call), bookkeeping only, work (any other
  tool use), idle (no tool use, and the next request's new items are only subagent
  notifications or queued commands: it waited), text (no tool use otherwise, such as a report
  before a handback; test: the run 2 sequence of a findings message followed by a
  `SubagentHandback` call), final (the transcript's last response).
- Report per stage and role (as `usage` names them): context tokens re-read; the exact lines;
  the attributed split and the unresolved total; turns by type; starting and largest context; and
  the implied characters per token of recorded new input as a sanity line. `--json` gives
  the same.
- `--keep DIR`: copy each top-level session transcript of the project whose line times
  overlap the window, with its `<session>/` folder, and the Codex session files the selector
  gives for the project and window, into `DIR/claude/` and `DIR/codex/`; compare each copy
  byte for byte; never delete; refuse a DIR inside the repo or one that is not empty. The kept
  files are never committed: they hold everything the sessions saw, the user's email
  included, and project-t is public.

## Step B: `demo/restart.py` keeps the audit and the transcripts (RULE-18, RULE-26)

- `check_apply` runs `audit.py` for the run's window, as it runs `usage`, forwarding
  `--claude-projects` and `--codex-sessions`: text and JSON.
- `--apply` writes `archive/amc-<label>/audit.json`, adds the audit table to `RUN.md`
  (`audit.json` joins `RESERVED`), and keeps the window's transcripts with `audit.py --keep`
  in `--transcripts DIR`, default `~/.local/share/amc/runs/<repo folder name>/run-<N>/`,
  before any ref changes, so a failure leaves the repo untouched. The dry run prints both as
  `would:` lines with file counts and size. `--clean` never touches the kept transcripts.

## Step C: audit runs 1 and 2 now, while their transcripts exist

- `demo/audit.py --root ~/Projects/project-t` with run 1's window (2026-11-01T10:14:00Z to
  2026-11-02T10:49:00Z, from its `RUN.md`) and run 2's (2026-11-02T19:24:46Z to
  2026-11-03T03:43:12Z), each with `--keep ~/.local/share/amc/runs/project-t/run-<N>/`.
  Save both reports as `docs/supporting/v1.3-build/run1-audit.txt` and `run2-audit.txt`
  in AMC (project-t's archive commits stay as they are).

## Step D: AGENTS.md (RULE-30)

- "Verified tool facts": the transcript facts above that the audit relies on, thinking kept
  in context, the two record kinds excluded (inferred), the request records incomplete, the
  format internal, the 30-day cleanup. Runs 1 and 2 were written by Claude Code 2.1.316 (each
  line's `version`); before recording them for 2.1.317, check them on a 2.1.317 transcript
  (this build session's own): the line types, `requestRef`, `clear_thinking … keep: all`, and
  the audit's unresolved share and characters-per-token line. The audit report prints the
  producer versions it read.
- "At each new Claude Code or Codex release": run `audit.py` on the latest run (or a short
  probe session) and check that unrecorded stays under 5% and the characters-per-token line
  stays between 1.5 and 4.5; otherwise the format changed.
- Layout row for `demo/` and the commands block name `audit.py`.

## Verification

- New `tests/test_audit.py` with temp-dir transcript fixtures: the exact lines sum to the
  total; audit per-role totals equal `usage`'s, the cross-transcript duplicate included;
  interleaved blocks; two stages in one transcript; categories, the 1.5 characters-per-token
  cap leaving the excess unresolved, and a step with no items; turn types, idle versus a text report before a handback; a context drop;
  the window; `--keep` copies Claude and Codex files, verifies, and refuses a DIR inside the
  repo or not empty.
- `tests/test_restart.py`: the dry run lists the audit and keep actions; `--apply` writes
  `audit.json` and keeps the transcripts in a temp DIR.
- `python3 -m unittest discover -s tests`, `claude plugin validate .`.
- On run 2: the stage agents' total and shares match the prototype above (63.6M, unrecorded
  2.4%), and per-role totals match `amc_check.py usage` for the same window.

## Codex review of this plan (RULE-12, RULE-25)

- Lap 1 (`01a1a12e-51cd-7972-a375-0a4e7fb4a892`): not ready, 6 blocking, all accepted and
  fixed (ownership as `usage` deduplicates, exact versus estimated, a path-bearing Codex
  selector and `--codex-sessions`, interleaved blocks, stage per request, idle defined).
- Lap 2 (`01a1a136-3e70-7c30-8633-5e19a052fbe8`): not ready; 5 resolved, L1-2 not; 1 new
  minor (the transcript facts come from 2.1.316), fixed.
- Lap 3 (`01a1a13b-ee0a-7bf2-8d72-7fcf39bb0c14`, scoped): not ready; L2-1 resolved, L1-2 not
  (input the transcript does not record can still land in categories). Fixed by stating the
  limit: the category split is an estimate, not proven complete.
- Lap 4 (`01a1a13e-6983-7220-8161-3d49be742f76`, scoped): ready, L1-2 resolved, nothing new.
  An earlier lap 4 run (`01a1a13d-403e-7992-895e-9c6f187827e3`) got a malformed prompt (a
  shell error of mine prepended a parsing script) and was discarded unread.

## After approval

- On `v1.3-build` (PR #229), signed commits `v1.3 audit step <A-D>: …`; this plan and its
  Codex laps saved to `docs/supporting/v1.3-build/audit-plan.md` and `review/audit-lap-<k>.md`,
  with the interview word for word. Scripts by a Sonnet subagent; the diff checked before
  each commit; push to the PR when done.

## Interview record (2026-11-03, word for word)

**The maintainer's question:** "Whilst going through everything I think I know where some of our context is going. So a sub agent writes or implements a document, and following our loop programming rules checks its work, however due to our other check rule, the orchestrator then also does a check where it may/or may not consume look at everything the sub agent has already done before it sends it to codex for a review. Now I'm not sure that that is token efficient. We essentially have 3 checks, and I think the orchestrator check is what is causing us the most token consumption. I don't think it's a bad thing that it's checking, but I'd like my orchestrator to default to fable, so if it is going to check the work of an opus sub agent before it gets sent to codex, it needs to be a high level glance, if at all. I've not come up with a solution for this yet, so I'd like you to have a think about it and my fact check what I'm saying"

Reply (summary): the orchestrator does not check the work (RULE-1, RULE-2; in run 2 its reads of the spec, plan, briefs and diffs were about 30k tokens); the two checks are the checker and Codex; the orchestrator's cost is turns times context, with 19% idle "waiting" turns and 17% bookkeeping-only turns; a character estimate left 31% of its tokens unexplained.

**Q1**
- Asked: "The orchestrator doesn't check the work; its cost in run 2 was turns: 19% idle 'waiting' turns and 17% bookkeeping-only turns. Should I add the two turn-cutting fixes (foreground subagents, after a probe; bookkeeping folded into work turns) to v1.3 (PR #229) before run 3, through plan mode and a Codex review?"
- Options: "Add both to v1.3 (Recommended)" — "Probe foreground subagents first, then plan, Codex review, your approval, and commits on PR #229. Run 3 then measures them." | "Run 3 first" — "Run v1.3 as it is, measure the session's turns, then decide." | "Only the bookkeeping fix" — "Skip foreground subagents; just fold the usage, status and page steps into work turns."
- Answer: "Let's run 3 first, however before we run it, can you check that you have everything in place to audit what is going on, you n said that 31% of the share is unknown, that's huge. This is a project that is token hungry and that's ok,. I'm happy to say that this devours tokens and it should only be used if you're willing to burn tokens on exchange for a very well structured and documented project, and that I wouldnt recommend it for every single project, however I want to make sure that we've tried everything we can before sayingghat"

Reply (summary): exact step accounting from each message's recorded usage accounts for every token (unrecorded 2.4% in the stage agents, 6% in the session); the 31% was mostly carried own output, thinking included; three gaps: the breakdown exists only as scratch scripts, it relies on an internal transcript format, and transcripts are deleted after Claude Code's cleanup period.

**Q2**
- Asked: "To audit run 3 fully, AMC needs: (1) demo/audit.py, the exact per-stage and per-role breakdown plus turn types, saved into each run's archive by restart.py; (2) its transcript-format facts in the per-release checks; (3) restart.py copying each run's transcripts to a local archive outside the repo, so they outlive Claude Code's cleanup. Build these before run 3 (plan mode, Codex review, your approval), on PR #229?"
- Options: "Build all three first (Recommended)" — "Plan, Codex review, approval, then commits on PR #229. It is also run against runs 1 and 2 now, while their transcripts still exist." | "Only keep the transcripts" — "Just make sure run 3's transcripts are kept (copy, or raise cleanupPeriodDays); build the audit tool after run 3." | "Run 3 now" — "Run as is; I audit afterwards with the scratch scripts."
- Answer: "Build all three first (Recommended)"

**Plan approval:** the maintainer approved this plan in plan mode on 2026-11-03, after Codex lap 4 said ready.
