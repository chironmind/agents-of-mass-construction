---
type: supporting
summary: The orchestrator's triage of Codex's plan lap 1 for B8 (AMC builds AMC, the switch) - six blocking and two minor findings, all checked true against the code and all fixed in the plan; L1-1 and L1-4 by remedies other than Codex's, at the owner's answers of 2026-11-22 (the size check reads the deliverable's folder; one plan covers both vendors, with Codex's brief by hand at a stop).
---

# Plan lap 1: triage

One triage pass by the orchestrator (RULE-11, RULE-12, RULE-36), 2026-11-22, of
[plan-lap-1.md](plan-lap-1.md) (verdict **not ready**; Codex `gpt-6-astra`, `xhigh`,
session `01a200b2-0e84-76a3-a7a4-53ecc08df818`, CLI 0.167.2; 2,346,678 tokens, 2,332,674
input of which 2,180,352 cached, 14,004 output; about 6.5 minutes; Codex's week read 6%
after it). Raw severities stand as Codex gave them. The plan reviewed was `cef6e67a`.

## L1-1, BLOCKING: fixed, by a different remedy

- **Checked.** True. `cmd_caps` (`common/scripts/amc_check.py:333`) checks every `.md`
  under the folder it is given, and the gate gives it `docs`
  (`common/reference/stage-common.md:130`). The release's `caps docs`, run here, exits 1
  with 36 lines, all "over the plan cap of 300": 18 files in `codex-usage-feedback/`, 5 in
  `claude-reviewer-continuity/`, and one plan in each of 13 other folders.
- **Codex's remedy** (a repository-only rule) is not taken. The owner, asked to choose
  between retyping the 36 files and changing the check: "Why are we checking old plans?"
  Nothing says old documents should be checked, and the fix is one line.
- **Fix.** Design 13: the gate's line becomes `<check> caps <deliverable-root>`. Nothing
  changes in a project whose deliverable root is `docs`. B8 gains the touch
  `common/reference/stage-common.md` → Pre-review gate.

## L1-2, BLOCKING: fixed

- **Checked.** True. `tools/backlog.py:380` wants a known-issues line naming every entry
  whose priority is Known gap; B7 is Known gap and closed.
- **Fix.** Designs 1 and 9: the commit that removes B7's line also sets its priority to
  Next and adds its "What is known" line.

## L1-3, BLOCKING: fixed

- **Checked.** True. `dev` tracks `origin/dev` and is ahead of it; `git branch -d`
  compares with the upstream when one is set.
- **Fix.** Design 3, command 5: unset the upstream and check `dev` is in `origin/main`
  before the two deletions.

## L1-4, BLOCKING: fixed, by the owner's design

- **Checked.** True. A brief's change stays in its worktree until its gate and review pass
  (`common/reference/stages/build.md`, steps 4 to 6), and every brief runs the spec's
  `checks` (`stage-common.md:133`), so a Codex session on the phase branch would not see
  the failing change, and a spec that forbids `codex/` could not hold the adaptation.
- **Codex's remedy** (adapt inside the failing brief, with its file list widened) is not
  taken. The owner: "Changes should be made hand in hand we don't want a drift in the
  tools. If a change to Claude and common is happening the plan needs to cover both
  vendors. There will be a brief for the Claude change and a brief for the codex change ,
  and possibly one for the common first". Then, asked how the first deliverable handles
  its Codex brief: "By hand at a stop (Recommended)".
- **Fix.** Design 4: "Both vendors in one plan" and "What every deliverable's spec holds".
  Codex's change is its own brief in the last wave, built by Codex in a session the
  maintainer starts. The spec's `checks` are the common, Claude and tools suites; the
  Codex brief's `test` is the Codex suite; a phase merges only when all four pass. Process
  support is the new entry B61.

## L1-5, BLOCKING: fixed

- **Checked.** True. `_names` (`tools/backlog.py:464`) reads the `Plan` path as text when
  two overlapping entries both have plans.
- **Fix.** Design 5: `Plan:` is the deliverable's intake record, a file. An overlap with
  another planned entry is declared in the entry, as a "Shared with" line, which `_names`
  reads first.

## L1-6, BLOCKING: fixed

- **Checked.** True. After a PR merge the stage runs `git merge --ff-only origin/main`
  (`common/reference/stages/merge.md:108`); a commit made on local `main` after the phase
  branched is in neither the phase nor `origin/main`, so the fast-forward fails.
- **Fix.** Design 4, "By hand, outside a run": commits on `main` only while no phase
  branch is open. Feedback that arrives during a phase goes to the run's
  `docs/supporting/amc-notes.md`.

## L1-7, MINOR: fixed in the guide; the charter's sentence goes to B17

- **Checked.** True. `AGENTS.md:36` and RULE-37 (`common/CHARTER.md:311`) both say each
  vendor's records go in `docs/supporting/<work>/`.
- **Fix.** Design 4's note changes the guide's sentence. Only the maintainer changes the
  charter, so RULE-37's sentence joins B17's list. RULE-25's proposed wording is left as
  the owner has seen it.

## L1-8, MINOR: fixed

- **Checked.** True. Release 1's step 3 waits for the PR's checks; design 11 had dropped
  the line.
- **Fix.** Design 11, step 3.

## What else changed because of these

- Design 6 (`claude/AGENTS.md`) and design 4's opening no longer describe Codex adapting
  on the phase branch from a handoff note.
- Design 10 (Codex's handover note) names Codex's brief and the size check.
- Design 12 lists what is said at B58's intake, and one more risk: the process's own
  review lap of a Codex-built brief is a fresh Codex session.
- The summary's decisions: number 3 narrowed, number 9 added.
