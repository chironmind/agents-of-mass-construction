---
type: supporting
summary: The request to Codex for review lap 1 of the plan for group 15 of the map of open work (small Claude-edition items C5, C6, C7) - what to read, what to judge, how findings are classed and the shape of the reply. Written and run 2026-11-19; the maintainer approved the lap with the plan ("Yes the plan lap is fine").
---

# Review request: plan lap 1

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/small-claude-items/plan.md` in this repository, as it is in the working
tree, committed or not. It is a plan: none of its changes has been made. You run
read-only. Write no file, and launch no other agent or session.

## What the plan must do

Three small items from the maintainer's feedback on a live project's run on the Claude
edition (project-a, `~/Projects/project-a`):

- **C5.** The progress page shows each phase's name only. The plan shows each phase's
  plan summary on its line (page code only).
- **C6.** Agents wrote under `/tmp`, largely in the scratchpad directory Claude Code itself
  names. The plan tells the session and every AMC agent to write nothing under `/tmp`,
  with scratch in the project's `docs/supporting/temp/`; it does not move the scratchpad.
- **C7.** Sessions pad their messages. The plan adds one bullet to the project
  `AGENTS.md` template.

Decided by the maintainer and not under review: answer A1 (phase summaries only; no brief
summaries, no `common/` change), and that this group stays in `claude/` and `docs/` with
nothing Codex must adapt. Under review: whether the plan's account is true, whether each
change does what it says without breaking what works, the wording of every proposed
text, and whether the scope claim holds.

## Read

- The plan, in full.
- `claude/templates/progress.html`: lines 91 to 108 (the line's CSS), 344 to 410
  (`station`, `line`, `renderLines`, `focusPhase`, `renderBoard`).
- `common/scripts/amc_check.py`: lines 536 to 556 (`cmd_temp`), 1225 to 1265 (`_phase`).
- `claude/reference/host-claude.md`: "Plugin root" (lines 8 to 18) and "Progress page"
  (lines 76 to 105).
- The five agents, whole: `claude/agents/amc-writer.md`, `amc-builder.md`,
  `amc-checker.md`, `amc-scout.md`, `amc-designer.md`.
- `claude/AGENTS.md`: "Verified tool facts" (from line 100).
- `claude/templates/project-agents.md`, whole; `common/reference/session.md` step 5
  (lines 80 to 100).
- `claude/tests/test_host_layer.py`: lines 50 to 140 and 195 to 270.
- `docs/supporting/claude-usage-feedback/changes.md`: C5 to C7 (lines 183 to 190); the
  maintainer's words in `interview.md` lines 26, 34, 36 and 39.
- To check the figures, as far as you choose: project-a's briefs
  (`~/Projects/project-a/docs/phase-*/`), its session transcripts
  under `~/.claude/projects/-home-user-Projects-project-a/`,
  and Claude Code's environment-variable docs if you can reach them
  (`https://code.claude.com/docs/en/env-vars.md`, the `CLAUDE_CODE_TMPDIR` row). Say which
  you could not read.

## Judge

1. **The account.** Is every statement the plan makes about the current code, texts and
   records true? Name any the files do not bear out.
2. **C5 (design 1).** Does the change show each planned phase's summary on its line and
   leave everything else on the page working, at phone width too? Does removing the
   summary from the board's header lose anything?
3. **C6, the agents (design 3).** Does each new line fit its agent's existing rules: the
   writer's changed-file check, the builder's worktree and "commit everything", the
   checker's and scout's read-only rules, the designer's `save` step? Could any line make
   an agent stall on a permission prompt, commit scratch, or fail a check it passes now?
4. **C6, the session (design 2) and the facts (design 4).** Is the new host-file section
   true and consistent with the procedures' `<check> temp` use? Are the facts stated as
   verified actually supported by what the plan cites?
5. **C7 (design 5).** Does the bullet say what the maintainer asked, and does its place
   keep RULE-35 (the file gives reviewers no instructions)?
6. **Scope.** Is it true that nothing in `common/` changes and that your edition has
   nothing to adapt? If it has, report it as a finding.
7. **Tests and verification.** Do the planned tests and checks show the changes work and
   that nothing regressed?
8. **Choices and open items.** Are the six "Choices of this session" sound? Is the list
   under "Not verified, and open" complete, and is any item on it something the change
   should not go ahead without?

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when evidenced impact prevents this change from working as
planned or the next authorized step from proceeding, violates an essential release
constraint, or is an unintended regression of previously working required behaviour.
Other defects and defensive improvements are MINOR: they are recorded for later and
require no fix or extra lap. A defensive safeguard against credible serious harm can still
block.

Report at most 10 findings, most important first, each with its file, its line (null if
none) and one concrete remedy in `fix`. In `problem`, state the workflow or requirement,
the trigger, the impact, the evidence and the reason for the severity. Label anything you
could not check. If your edition has something to adapt, report it as a finding. The
orchestrator records the final disposition.

## Reply

This is lap 1: `resolved` is an empty list. Verdict: "ready", "ready with edits" or "not
ready". Use "ready" when no blocking edit is required, even with MINOR findings. The reply
must match the JSON schema you were given.
