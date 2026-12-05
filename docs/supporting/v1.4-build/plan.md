---
type: plan
summary: v1.4 from demo run 3 - the host layer (Codex plugin step A), a one-click plan stop through plan mode, plan-stage lookups, review and gate fixes, the writer stray check, known issues, correct stage attribution, and risk-check data kept for a later decision.
---

# AMC v1.4 plan: run 3 fixes and the host layer

## Context

Demo run 3 (AMC v1.3, project-t, 2026-11-03) finished intake, spec and phases 1-2; the
maintainer judged it "a lot better". 153.7M context tokens (`demo/audit.py`). The maintainer
gave four points of feedback, and the session left 11 lines in project-t
`docs/supporting/amc-notes.md`. Earlier the maintainer asked how a Codex plugin could live in
this repo with Codex building and Claude reviewing; the agreed first step is to pull every
Claude-only action into one host file, so Codex's later work only adds files. This plan does
that extraction first, then writes every run-3 fix into the new layout. There is no demo run
4: v1.4 is checked by tests and probes, then the Codex plugin work follows (maintainer's
decision). Planned in plan mode, Codex reviews this plan (RULE-12, RULE-25), the maintainer
approves it, which includes Charter Draft 7 below.

Correction to the session's run-3 report: the empty `apply risk mitigations` commits are by
design (`stage-common.md` → "Commits": a milestone commit whose content a gate round already
committed is made with `--allow-empty`). Not changed.

## Facts (checked 2026-11-03, Claude Code 2.1.317, Codex CLI 0.166.0)

- **pbbm twice.** `defaults.json` `"stops": ["plan", "merge"]`; RULE-27 ends the run at each
  stop (`session.md` → "Finishing a stage"). Run 3: 16:12 `/amc:pbbm` ran plan 1 and stopped
  16:40; 17:39 `/amc:pbbm` ran briefs, build, merge 1. Session context at the plan stop
  131,921 (phase 1) and 147,820 (phase 2); phase 2's briefs-to-merge session made 196
  requests, largest 501,565.
- **Plan-mode clear.** The 2.1.317 binary has setting `showClearContextOnPlanAccept` ("When
  true, the plan-approval dialog offers a "clear context" option. Defaults to false.") and
  labels `Yes, clear context (<n>% used) and use auto mode` / `… and auto-accept edits` /
  `… and bypass permissions`. Docs (settings-reference, permission-modes): the option
  "approves the plan, clears the conversation context, and starts implementing from the plan
  alone"; `plansDirectory` sets the plan file folder (default `~/.claude/plans`). Not
  documented: whether plugins stay loaded, whether the fresh context continues unprompted,
  whether a session can enter plan mode from a skill (EnterPlanMode exists as a deferred tool
  and asks the user's consent), the transcript file after the clear. Step 0 probes these.
- **Risk questions.** Reports: run 2 spec, plan 1; run 3 spec, plans 1-2 (run 1 had none).
  Medium: Q4 4/5, Q2 3/5, Q3 1/5, Q6 1/5. Never above low: Q1, Q5, Q7, Q8, Q9. No high. Scout
  0.5M tokens of 153.7M. Run 3 phase 2's pre-briefs fetch (a Q2 mitigation) found the Reddit
  listing 403 and the refused Bluesky search before any builder ran.
- **Known issues.** Run 3 closeouts: 0 findings left unfixed in 19 briefs. Limitations sit in
  `sources.toml` comments (8 entries off), closeouts, and `docs/PROPOSALS.md`.
- **Writers.** Run 3: 57 writers, 128 Bash calls: 32 searches (`grep` 21, `git grep` 6,
  `git ls-files` 5), `wc` 21, reads, 2 edits (notes 3, 8; both to files their task named).
  `stages/plan.md:18` and `briefs.md:24` tell writers to search tests; RULE-8: "The brief's
  writer checks the plan's test list against the code."
- **Builders.** Bare `placeholder` hand-backs (the hand-back tool called with the literal text
  right after `git commit`): 9 of about 60 Sonnet builder hand-backs in runs 1-3; 0 of 18
  Opus builders; 0 of about 550 writer, checker and scout hand-backs. The SendMessage
  recovery (`build.md` step 3) worked 5/5 in run 3.
- **Stage attribution.** `STAGE_CALL` (`scripts/amc_check.py:825`) matches only
  `amc_check.py stage …`. Run 3's session ran `C="python3 …/amc_check.py"; $C stage build
  --phase 1` for 4 of 6 markers (17:40, 18:15, 21:36, 22:07), so 35.4M landed in `session`
  and 62.2M in `briefs phase 2` (build and merge phase 2 included). `LOCK_TAKE` (`:826`) and
  audit's `BOOKKEEPING` (`demo/audit.py:52`) have the same blind spot.
- **Host-specific text.** All 8 `SKILL.md` use `${CLAUDE_PLUGIN_ROOT}`; `intake` (105 lines)
  and `settings` (57) carry procedure, the other 6 are 11-18 lines. Claude-only steps in
  shared files: AskUserQuestion (`stage-common.md:285`, `session.md:87`), Agent calls and
  `amc:amc-*` names (`stage-common.md:36-48`, `stages/*.md` spawn lines), `codex exec`
  (`stage-common.md:211`), SendMessage and ToolSearch (`build.md:57-58`,
  `stage-common.md:360-369`), Artifact (`session.md:57-79`), the status line
  (`session.md:32-38`), `claude --version` (`stage-common.md:176`), `/clear`
  (`session.md:143-148`, `stage-common.md:380`). Review templates name no host.

## Charter Draft 7 (maintainer's approval of this plan approves this text)

- **RULE-36 Known issues are listed, not fixed by default.** A project's accepted
  limitations are in `docs/KNOWN-ISSUES.md`, one line each: its date, the issue and where it
  is, why it is not fixed now, and what would make it worth fixing. A line is added when the
  user leaves a finding unfixed (RULE-12) or approves a change that drops behaviour (RULE-16),
  and for any limitation an agent finds outside its task. Agents never take work from it:
  only the user moves an issue into work, through the spec, a plan or a RULE-16 change, and
  the work that fixes it removes its line.
- **RULE-22** layout: add `KNOWN-ISSUES.md       the project's accepted limitations (RULE-36)`
  under `docs/`.
- **RULE-28**: "…the project's proposals and known issues, and what is happening now."
- **RULE-27**, only if probe P1 passes: "…so after intake, after the spec and at each stop,
  the session commits everything and has the user clear it: by typing `/clear` before the
  next command or, at a plan stop, by approving the plan with plan mode's clear-context
  option, after which the run goes on in the fresh context."
- Header: "Draft 7, <date of approval>".

## Step 0: records and probes (RULE-18, RULE-30)

- `docs/supporting/v1.4-build/`: this plan with the interview; `run3-report.md` (the Facts
  above with evidence paths); `run3-audit.txt` (audit output before step 7); Codex laps as
  `review/plan-lap-<k>.md` (prompt plus reply, scratch paths as `<review-dir>`).
- **P1 plan-mode stop** (with the maintainer; interactive, cannot run headless). A scratch
  plugin in the scratchpad with one skill `probe` that loads EnterPlanMode with ToolSearch,
  calls it, writes a plan file ("report the `amc:amc-*` agent types and `/amc:*` commands you
  have; run `git log -1`"), and calls ExitPlanMode. The maintainer runs, in a scratch git repo,
  `claude --plugin-dir <probe> --plugin-dir ~/Projects/amc --settings '{"showClearContextOnPlanAccept":true}'`
  (no settings file changes), types `/probe:probe`, consents, and picks
  `Yes, clear context …`. Record: (a) the option shows; (b) the fresh context acts without
  being prompted; (c) it has the `amc:amc-*` agents and `/amc:*` commands; (d) from what it
  receives, the fresh context states the question, the options and the answer chosen, word
  for word; (e) a new transcript file or the same; (f) a full request-changes cycle: `No,
  keep planning` with a typed change, the change made by a fresh subagent, committed, the
  stop shown again, then approved. Pass = (a), (b), (c), (d) and (f); otherwise the fallback.
- **P2 hand-back.** None needed: the builder fix keeps the working recovery.
- Facts go into `AGENTS.md` "Verified tool facts". Commit: `v1.4 step 0: records and probes`.

## Step 1: the host layer (Codex plugin step A; behaviour unchanged)

- New `reference/host-claude.md`, one section per host action, each with the exact Claude
  Code steps moved out of the shared files, and its RULE ids:
  - **Plugin root** (`${CLAUDE_PLUGIN_ROOT}`, substituted in `SKILL.md` and agent text only);
  - **Ask** (AskUserQuestion: one question, 2-4 options, recommended first);
  - **Subagent** (Agent call, `description: "amc <stage>[ phase <N>]"`, `model`/`effort`,
    role → `amc:amc-<role>`, never worktree isolation);
  - **Continue a subagent** (SendMessage via ToolSearch);
  - **Review lap** (the `codex exec --json -s read-only …` line, the thread id; preflight
    `codex --version`, `codex login status`);
  - **Versions** (`claude --version`, `codex --version` for the risk check);
  - **Progress page** (Artifact open and create; ArtifactData load, get, set);
  - **Usage** (status line install, `~/.claude/amc-usage.json`; `<check> budget` reads
    Claude transcripts and Codex session files);
  - **Clear** (end the run with "type `/clear`, then `<next command>`"; the plan-mode stop
    is added in step 2);
  - **Design** (the Claude Design artifact, intake);
  - **Project files** (`CLAUDE.md` from `templates/project-claude.md`, `session.md:44-55`;
    the project's `.claude/settings.json` key from step 2);
  - **Models** (the values a brief's `model` takes, `sonnet` or `opus`, `briefs.md:21`; the
    role models are the aliases in `defaults.json`);
  - **Host-specific files**, listed for a second host: `skills/`, `agents/`,
    `templates/project-claude.md`, `scripts/amc_statusline.py`, the usage readers in
    `scripts/amc_check.py`, the role models in `defaults.json`. They stay as they are: how
    Codex defines subagents and per-role models is unverified (RULE-20).
- `session.md` defines `<host>`: the host file the command's entry point names. Shared
  files (`session.md`, `stage-common.md`, `stages/*.md`) replace each moved step with the
  action, e.g. "ask the user (`<host>` → Ask)", "spawn the writer (`<host>` → Subagent)".
  Wording otherwise unchanged; Codex stays the reviewer's name (RULE-3).
- Intake and settings procedures move to `reference/stages/intake.md` and
  `reference/settings.md`. Every `SKILL.md` becomes a thin entry point: plugin root, host
  file `${CLAUDE_PLUGIN_ROOT}/reference/host-claude.md`, the procedure to follow, and, where
  the command takes one, its `$ARGUMENTS` line with the rule that reads it, kept in the
  `SKILL.md` because only there is it substituted: intake's argument (`intake/SKILL.md:28`)
  and spec's revision request with its "past `spec`" override (`spec/SKILL.md:14-18`). The
  procedures refer to "the command's argument, as its entry point gives it".
- References to moved sections are retargeted, e.g. `stage-common.md:48` →
  `stages/intake.md` → "Design".
- Tests: `test_host_layer.py`: (1) the shared files contain none of `AskUserQuestion`,
  `ArtifactData`, `Artifact tool`, `SendMessage`, `ToolSearch`, `Agent call`, `Agent tool`,
  `codex exec`, `CLAUDE_PLUGIN_ROOT`, `amc:amc-`, `/clear`, `claude --version`,
  `CLAUDE.md`, `.claude/`, `sonnet`, `opus`; (2) every "`<file>` → "<Section>"" reference in
  `reference/`, `skills/`, `agents/` and `templates/` (`<host>` included) names an existing
  heading of that file; (3) every `SKILL.md` names `host-claude.md`, and the intake and spec
  ones carry `$ARGUMENTS`. The RULE-citation test already covers `reference/`.
- `GLOSSARY.md`: **host** (the CLI that runs the session; Claude Code in v1) and **host
  action**. `AGENTS.md` layout rows.
- Check: tests pass; `claude plugin validate .`; `plugin details amc` lists the same 8
  commands and 5 agents. Commit: `v1.4 step 1: host layer`.

## Step 2: the plan stop (RULE-13, RULE-27, RULE-33)

If P1 passes:
- `host-claude.md` → **Clear** gains the plan stop: after the plan's laps, with the approval
  question composed (`stage-common.md` → "Approval"): commit, update the page, release the
  lock, load and call EnterPlanMode, and write the plan file: the question with everything
  "Approval" lists, its options, the plan's path and that it is on the progress page (never
  its text: RULE-1), and a handoff: the originating command
  (`/amc:pbbm` or `/amc:plan`), the absolute plugin root and host file, and "follow
  `session.md` → "The loop" for that command from step 1, using the answer below at the plan
  stop instead of asking". Then ExitPlanMode.
- `session.md` → "The loop" accepts that handoff: steps 1-6 run as usual (setup, preflight,
  page, the lock taken once, status, resume); at step 7 the plan stage's approval uses the
  handed-over answer (spec-change proposal applied, `<check> approve` with question, options
  and answer word for word, as P1(d) recovers them), then the loop goes on as the command
  allows: `/amc:pbbm` to briefs, `/amc:plan` to "Finishing a stage".
- The other answers, in the same context: first take the lock again (`session.md` → "Run
  lock"). Approved without the clear: record the approval, then "Finishing a stage" as today.
  `No, keep planning`: the request-changes cycle P1(f) showed (a fresh writer with the user's
  words, the gate, the commit), then the stop again.
- `stages/plan.md` step 4 and `stage-common.md` → "Approval" name this for stop `plan`.
  `skills/pbbm` description: one command per phase unless a stop other than plan is set.
- Project setup (`session.md` step 5): if the project's `.claude/settings.json` lacks
  `showClearContextOnPlanAccept`, add `true` (`<host>` → Project files), tell the user once,
  and commit it in that step's commit, before any designer or clean-tree check. A project set
  up before v1.4 gets it in "The loop" after step 6 (preflight passed, lock held, resume
  decisions acted on) and before step 7's first stage, committed at once as
  `settings: plan stop clear option`.
- Charter RULE-27 text above.

If P1 fails: no charter change; at the plan stop the session says "the next `/amc:pbbm` runs
briefs, build and merge", and the page's activity says the same.
Commit: `v1.4 step 2: plan stop`.

## Step 3: lookups in the plan stage (notes 4, 6, 7; RULE-7, RULE-13, RULE-16)

- `stages/plan.md` → Draft, told to every plan writer: a fact the plan needs that an agent can
  look up and verify with read-only commands (an identifier, a URL, the shape of a live
  response) is looked up now and written with how it was checked; network is available to
  subagents. Only what needs the user's account, a secret or a decision goes to the user. A
  plan never assigns work to the session: work is a lookup now or part of a brief.
- `stage-common.md` → "Risk check" step 7: the same for applied mitigations.
- Plan gate extra check: the plan assigns no work to the session, and leaves nothing to the
  user that an agent could look up.
- `stage-common.md` → "Changes to approved documents": a RULE-16 change made in any stage
  runs the gate as a recheck on what it changes: subject `spec` for `docs/spec.md` and
  `docs/GLOSSARY.md`, `phase-<N>/plan` for the plan.
- Commit: `v1.4 step 3: lookups in the plan stage`.

## Step 4: review fixes (notes 1, 2, 9; RULE-11, RULE-12)

- `stage-common.md` → "Codex lap" step 7: the minor fix runs when `open_minor` > 0 or the
  gate records under review have open minor notes: the subject's own, or for the brief set
  (`phase-<N>/briefs`) every brief's `phase-<N>/brief/<slug>` record (`briefs.md:45,58`).
- `stages/spec.md` step 3 inputs add `docs/risks.md` and `docs/supporting/gates/spec.md`
  when they exist; `stages/plan.md` step 3 adds `docs/phase-<N>/risks.md`.
- `templates/review-{document,briefs,change}.md` lap-3 paragraph: "read only the files these
  findings name; the documents they may name by role are: <the lap-1 document and input
  paths>".
- Commit: `v1.4 step 4: review fixes`.

## Step 5: writers and builders (notes 3, 5, 8, 10, 11; RULE-2, RULE-24)

- `scripts/amc_check.py` (RULE-21): `snapshot --out <file>` records the path and content
  hash of every changed or untracked file in the main checkout; `stray --since <file>
  --allow <path>…` prints each path whose content changed or that appeared since, minus the
  allowed ones (exit 1 when any). Tests in `tests/test_amc_check.py`, including a file
  already dirty before the snapshot and changed after.
- `stage-common.md` → "Subagents": before spawning a writer, or a parallel batch of writers,
  run `snapshot`; after they return, `stray`, allowing the files their tasks name, plus
  `docs/GLOSSARY.md` when a task allows terms, `docs/PROPOSALS.md`, `docs/KNOWN-ISSUES.md`
  and `docs/supporting/amc-notes.md`. Sibling drafts already dirty are in the snapshot, so a
  send-back is checked only for its own changes. Anything listed: ask the user (a blocker).
- `agents/amc-writer.md`: replace "Bash is for read-only commands only" with: change only the
  files your task names and the lists above, with any tool; never another file.
- `agents/amc-builder.md`: "Your final message is the report itself, these lines with their
  values; never a placeholder." Recovery unchanged.
- Commit: `v1.4 step 5: writers and builders`.

## Step 6: known issues (RULE-36, RULE-22, RULE-28)

- `templates/known-issues.md`: frontmatter `type: known-issues`, one-line summary, format
  `- YYYY-MM-DD — <issue> — <where> — <why not now> — <worth fixing when>`.
- `stages/spec.md` copies it to `docs/KNOWN-ISSUES.md` beside `PROPOSALS.md`, and `approve`
  commits it unchanged with them. In a project started before v1.4, the file is created from
  the template only when its first line is added, in that line's own commit, so no stage
  meets it uncommitted.
- Lines: the session adds one when the user leaves a finding unfixed (`stage-common.md` →
  "Codex lap" step 7) or approves a RULE-16 change that drops behaviour; a writer may add one
  for a limitation outside its task (`agents/amc-writer.md`). A builder never edits it (its
  diff check allows only its brief's files): its report gains optional `known issue: <line>`
  lines (`agents/amc-builder.md`), and the session appends them in the main checkout and
  commits `build phase <N>: known issues from <slug>` (`build.md` step 3). The closeout
  writer lists the phase's new lines. A brief that fixes one removes its line, the file being
  in its `files`.
- `scripts/amc_check.py`: type `known-issues` (no status), `_known_issues(root)` in `status`;
  `templates/progress.html`: a Known issues panel like Proposals. `templates/project-agents.md`
  names the file. `GLOSSARY.md`: **known issue**, **known issues list**.
- Tests: the template test and a status test, mirroring proposals.
- Commit: `v1.4 step 6: known issues`.

## Step 7: stage attribution (RULE-32)

- `scripts/amc_check.py`: a command that contains `amc_check.py` matches a call written
  `amc_check.py["']? <sub>` or `$VAR <sub>` / `${VAR} <sub>`, for `STAGE_CALL` and
  `LOCK_TAKE`; `demo/audit.py` `BOOKKEEPING` the same. Old transcripts parse as before.
- `session.md` "The loop" step 7: run the marker with `<check>` written out, not through a
  shell variable.
- Tests: the run-3 forms (`C=…; $C stage build --phase 1`, `C=… && $C stage merge --phase 2`,
  quoted path) and the existing ones.
- Check: re-run `demo/audit.py --root ~/Projects/project-t --from 2026-11-03T09:56:00+00:00`:
  rows for briefs and build phase 1 and build and merge phase 2 sessions appear, totals stay
  153,667,659; save to `docs/supporting/v1.4-build/run3-audit-fixed.txt`.
- Commit: `v1.4 step 7: stage attribution`.

## Step 8: risk-check data (RULE-24, RULE-29)

- `docs/supporting/risk-check-data.md`: one row per risk report (project, run, subject, the
  nine levels, mitigations applied, what they changed): the five reports above.
- `PROPOSALS.md`: `- 2026-11-03 — trim the risk questions (keep Q1, merge Q2 and Q4, keep Q3
  and Q6, drop Q5, Q7 and Q8, Q9 as a version check in amc_check.py) — data from one project
  only; decide with other projects' reports (docs/supporting/risk-check-data.md).`
- `AGENTS.md`: after a run on any project, add its risk reports to that file.
- Commit: `v1.4 step 8: risk-check data`.

## Step 9: housekeeping

- `CHARTER.md` Draft 7; `GLOSSARY.md`; `AGENTS.md` (layout, facts, the checklist item);
  `PROPOSALS.md` Codex line: step A done in v1.4; `docs/supporting/v1.4-build/handoff.md`.
- Commit: `v1.4 step 9: charter draft 7, housekeeping`. Push and PR only when the
  maintainer asks.

## Verification

- `python3 -m unittest discover -s tests`; `claude plugin validate .`;
  `claude --plugin-dir . plugin details amc` (8 commands, 5 agents).
- The re-run audit (step 7) with unchanged totals and the missing session rows present.
- P1's record in `AGENTS.md`; with P1 passed, the probe plugin's plan stop runs the loop.
- No demo run 4 (maintainer's decision): v1.4's procedures are first exercised by the next
  real run.

## Known risks

- Step 1 rewrites the procedures every stage reads, with no run to check them: the host-layer
  tests catch broken references, not changed meaning. Mitigation: wording outside the moved
  steps is kept; Codex reviews the diff.
- P1 may pass in a probe but differ inside a long run (context near its limit): the fallback
  message stays in place for the "approved without clear" answer.

## Interview record (2026-11-03, word for word)

**Origin:** "How would you advise that codex adds it's plugin here for when it does the work
and you review?"

**Feedback after run 3:** "The third run was a lot better here is some feedback to add to the above
- had to do AMC:pbbm twice for the same phase, once before the plan once after. why is that?
- not sure if the hard coded questions are very useful, can you check if it was useful
- we need a known issues md to keep track of known issues in repos, most repos will be MVPs or PoCs so we're not going to address everything so we need a file to keep track of these issue but only fix them when needed
- the AMC also added "Maintainer notes: I added six entries to docs/supporting/amc-notes.md:
the briefs stage has no step for pre-briefs work that changes the plan;
no procedure says which gate covers a spec change made during the briefs stage;
open gate minor notes have no fix step when Codex has none left;
builders returned a bare "placeholder" twice more;
a writer again used Bash to edit files.""

**Q1**
- Asked: "Each phase takes two /amc:pbbm runs because the default stops are plan and merge, and context is cleared at every stop. Clearing at the plan stop saves about 20M tokens per phase (run 3: 132-148K context at the plan stop, then 196 requests up to 502K). What should change?"
- Options: "Keep, clearer message (Recommended)" — "No rule change. At the plan stop the session says the next /amc:pbbm runs briefs, build and merge, and the progress page shows 'next: briefs → merge'." | "Drop the plan stop" — "Default stops become merge only: one /amc:pbbm per phase. The plan is approved once Codex passes; you see it only on the page. Run 3's plan stop is where the YouTube IDs were settled." | "Continue after approval" — "Keep the plan stop but carry on in the same context after you approve. Charter change (RULE-27); roughly 20M more tokens per phase."
- Answer: "When in plan mode I'm asked whether or not I want to accept the plan. So I'm not sure why we need to rerun pbbm if thst is technically a stop. Unless I'm missing something"

**Q2**
- Asked: "The risk check (9 fixed questions) cost 0.3% of run 3. Across 5 reports only Q2 live content, Q4 sandbox, Q3 secrets and Q6 size were ever medium; Q1 safeguards, Q5 tools, Q7 shared resources, Q8 terms and Q9 tool facts were always low or none. Its best catch: the Reddit 403 and Bluesky refusal before the build. What should happen to the questions?"
- Options: "Trim to five (Recommended)" — "Keep Q1 safeguards (your reason for the check; one benign demo can't show its value), merge Q2+Q4 into 'network and live content', keep Q3 and Q6. Drop Q5, Q7, Q8. Q9 becomes a version comparison in amc_check.py." | "Keep all nine" — "No change to the questions; only the lookup fix (plans look facts up before drafting) changes." | "Drop the risk check" — "Remove the scout step and RULE-29. Facts like real feed responses would come from the plan-stage lookup alone."
- Answer: "Let's keep it for now but keep track of this somewhere in AMC and when we have more data from other projects we can make a proper decision"

**Q3**
- Asked: "A per-project docs/KNOWN-ISSUES.md: one line per issue with date, what and where, why it isn't fixed now, and what would make it worth fixing; only you move one into work. Run 3 left 0 findings unfixed (RULE-12 fixes every minor finding) but has limitations scattered in sources.toml comments, closeouts and PROPOSALS.md. What goes in it?"
- Options: "Accepted limitations (Recommended)" — "What the run decides not to fix now: findings you choose to leave, unreachable sources, dropped features, and gaps a builder or the smoke test finds. Review rules stay as they are. Start small and widen after a run." | "Also minor findings" — "MVP mode: open minor findings and checker notes go to the file instead of being fixed before merge; only blocking ones are fixed. Changes RULE-11 and RULE-12." | "A setting decides" — "amc.json gets minor_findings: fix | record (default fix). Limitations always go in the file; minor findings only with 'record'."
- Answer: "Accepted limitations (Recommended)"

**Q4**
- Asked: "The writer subagent edited files through Bash twice in run 3 (a Python script, a heredoc append) although its rules say read-only Bash. Its tools are Read, Write, Edit, Bash (Glob and Grep aren't tools in this Claude Code release, so Bash is its only search). How should this be fixed?"
- Options: "Remove Bash (Recommended)" — "RULE-2: the writer's task already carries the facts by path and line range, so it needs no search. It keeps Read, Write and Edit. Planning checks no writer task relies on git or grep." | "Keep Bash, block edits" — "Keep search, and add a hook that refuses Bash commands that write files from a writer. Needs a probe that a plugin hook can tell which agent made the call." | "Leave it" — "The gate checked both edits and they were correct; record it as a known issue of the plugin."
- Answer: "Remove Bash (Recommended)"

**Q5**
- Asked: "You chose to remove Bash from the writer, but the plan and brief writers use it to find the tests that pin each change (stages/plan.md:18, briefs.md:24), and RULE-8 says the brief's writer checks the plan's test list against the code. In run 3, 57 writers made 128 Bash calls: 32 searches, 21 line counts, 2 edits (both to files their task named). This Claude Code release has no Grep tool. What now?"
- Options: "Keep Bash, stray check (Recommended)" — "After every writer, git status must show only the files its task names, the check the scout and spec-change writer already get; anything else goes to you as a blocker. The writer may edit its own files with any tool. Search stays, RULE-8 holds." | "Remove Bash, scout searches" — "A scout finds the pinning tests and hands them to the plan and brief writers: one more subagent per plan and per brief set. RULE-8's wording ('the brief's writer checks') needs your charter change." | "Keep Bash, probe a hook" — "A hook refuses Bash commands that write files when a writer runs them, if a step-0 probe shows a plugin agent can carry or be identified by a hook. Search stays."
- Answer: "Keep Bash, stray check (Recommended)"

**Q6**
- Asked: "Before Codex builds its plugin, I suggested pulling the Claude-only actions (ask the user, subagents, review laps, the page, usage, /clear) into reference/host-claude.md, so Codex's work only adds files. Should v1.4 include that extraction?"
- Options: "After v1.4 (Recommended)" — "v1.4 holds only the run-3 fixes and decisions. The extraction is its own plan once v1.4 is merged, so a regression traces to one change." | "Include in v1.4" — "One plan, one Codex review. v1.4 gets larger, and the run-3 fixes are written straight into the new layout."
- Answer: "Include in v1.4"

**Q7**
- Asked: "After v1.4 is merged, should demo run 4 on project-t check it before the Codex plugin work starts? v1.4 changes the plan stop (plan-mode approval, if the probe passes), plan-stage lookups, the gate's minor fix and the writer rule. Run 3 used 153.7M tokens for two phases."
- Options: "Run 4 first (Recommended)" — "Restart project-t with restart.py and run it with v1.4, so Codex later ports procedures that a real run has checked." | "Codex plugin next" — "v1.4 is checked by the unit tests and the step-0 probe only; the next real run happens later."
- Answer: "Codex plugin next"

## Later decisions (2026-11-04, word for word)

- On probe P1's location: "Why are we putting things into tmp? Why would I run anything in
  tmp?" Then: "So on previous projects you crashed my laptop because you put too much into
  tmp, so let's stay away from that going forward, and the ask is just for me to run
  something to see if I get asked the question once?" The probe moved out of `/tmp`; nothing
  of this work is kept there.
- On P1: "I don't need to test that right now, I trust you've gotten it right, so please
  remove this probe stuff you've created without asking". The probe was deleted, not run.
- On step 2, after Codex laps 3-4 on the plan-mode design (`review/impl-lap-3.md`,
  `impl-lap-4.md`):
  - Asked: "The one-click plan stop: Codex (4 laps) still blocks on the design where plan mode's dialog IS the plan approval — the exact answer chosen isn't seen by the session that records it, a change request needs a second plan-mode approval before it's applied, and recovery steps live only in the uncommitted plan file. How should the plan stop work?"
  - Options: "Approve, then clear (Recommended)" — "You approve the plan with the normal question (recorded word for word, changes handled as today). Then plan mode is used only as a 'clear and continue' button: allow plan mode, click 'Yes, clear context', and briefs start fresh. If plan mode misbehaves, /clear then /amc:pbbm works as today. One more click than the folded design; resolves all three findings." | "Keep the folded design" — "Plan mode's dialog is the approval (fewest clicks). Accept Codex's open findings: the record says 'Yes, clear context' without its exact label, change requests need a second approval, and recovery text is only in the plan file." | "Fallback for now" — "Keep today's two runs per phase; the plan stop says the next /amc:pbbm runs briefs, build and merge. Revisit the plan-mode stop after a probe."
  - Answer: "I'm really confused here, I think you misunderstood and over engineered. I'm not sure what problem you're trying to solve. I don't know why the aporivenolan button needs to do anything else than what it does. All I was saying is that we don't need to run a second pbbm if we already have to accept a plan in plan mode, not sure wheee you went with that"
  - Done: step 2 became "the plan stop goes on after approval" in the same context; Charter
    Draft 7's RULE-27 says context is cleared at every stop but the plan's. The plan-mode
    design and its probe were dropped.

- On the cost of going on in the same context: "This "costing roughly 20M more tokens per
  phase, with one" is insane, can we not automate the clear so that the orchestrator or
  something runs it at the end of each phase without needing human intervention, no sure why
  it's one of the other here"
  - Asked: "Claude Code lets only the user clear context, so AMC can't run /clear itself. To avoid both a second /amc:pbbm and carrying the plan's context into briefs-to-merge (roughly 20M more tokens re-read per phase, mostly from cache), which way should AMC get a fresh context at each stop?"
  - Options: "Approve = clear (Recommended)" — "At each stop (plan, merge) you approve in Claude Code's own plan-approval dialog and pick 'Yes, clear context': that click approves, clears and carries on, so one /amc:pbbm runs phase after phase. Built in (a setting, off by default; AMC turns it on per project). Claude Code may ask you to allow plan mode first. Untried: if it doesn't carry on by itself, type /amc:pbbm." | "Auto-compact" — "No clicks at all: Claude Code compacts the conversation automatically once it passes a lower threshold (CLAUDE_AUTOCOMPACT_PCT_OVERRIDE, present in 2.1.317). It keeps a summary rather than a clean slate, and can fire mid-wave; AMC resumes from committed records." | "Fresh agent per stage" — "Each stage runs in its own subagent, so every stage starts clean automatically. This is v1.2's design, which hid the work from you; you'd follow it through /tasks."
  - Answer: "Shouldnt we approve=clear at the end of each stage?"
  - Done: every stage ends the run; its last step opens plan mode's approval with
    "Next: <command>", and `Yes, clear context …` starts the next stage in a fresh context
    (`reference/host-claude.md` → "Clear"); stop questions are asked as before. Charter
    Draft 7: RULE-27 "Every stage starts in a fresh context", RULE-13 and RULE-33 name the
    clear. This replaces the same-context plan stop above.

## Codex review of this plan

(laps recorded in `docs/supporting/v1.4-build/review/`)

- Lap 1 (Codex session `01a1a3b5-0185-7090-9d1c-3804048fbb8f`): not ready, 8 blocking, 2
  minor; all checked against the files and fixed: `$ARGUMENTS` kept in the intake and spec
  entry points (1); P1 must show answer recovery and a full request-changes cycle (2); the
  lock taken once after the plan-mode stop (3); brief-set minor notes from every brief's gate
  (4); builders report known issues, the session writes them (5); a stray check against a
  snapshot (6); the settings key committed in project setup (7); the handoff carries the
  originating command (8); project files and models as host actions (9); moved sections
  retargeted and all cross-references tested (10).
- Lap 2 (Codex session `01a1a3bb-a85a-7ed2-b757-5025caf27c93`): not ready; lap 1's 10
  resolved; 2 blocking, 1 minor, all fixed: the settings migration runs after preflight, the
  lock and resume (1); `KNOWN-ISSUES.md` is created only with its first line, in that commit
  (2); the plan-mode handoff names the plan by path, never its text (3).
- Lap 3 (Codex session `01a1a3c1-448d-74c2-aaae-1ff15ef3c8d8`, findings and diff only):
  ready; lap 2's 3 resolved, no new findings. Step 0 copies the three laps' prompts and
  replies from the scratchpad into `review/plan-lap-{1,2,3}.md`.
