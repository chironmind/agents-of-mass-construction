---
type: review
summary: Plan lap 3 of B8, the switch that lets AMC build AMC - not ready. Lap 2's L2-1, L2-2 and L2-3 resolved; L2-4 stands as deferred. New - L3-1 blocking, the check before the merge does not establish that the by-hand review covers Codex's final change after a correction; L3-2 minor, the by-hand review is outside the closeout writer's inputs; L3-3 minor, L2-4 again with its standing disposition.
lap: 3
verdict: not ready
reviewer: codex
codex_session: 01a200d1-366d-7b13-8cfe-1f988f15f831
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: f6636da3335a0875c335cce9731bb91d6722abc2
---

# Codex lap 3

## Prompt

# Review request: plan lap 3

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/amc-builds-amc/plan.md` in this repository, as it is in the working tree.
It is a plan: none of its changes has been made. You run read-only. Write no file, and
launch no other agent or session.

This is lap 3; the plan has changed since lap 2. Fresh sessions reviewed laps 1 and 2
(`docs/supporting/amc-builds-amc/review/plan-lap-1.md` and `plan-lap-2.md`); their triages
are beside them (`plan-lap-1-triage.md`, `plan-lap-2-triage.md`). Lap 2 found lap 1's
findings 1, 2, 3, 5, 6 and 8 resolved; they are not asked again.

## What the plan must do

Let AMC be built with its own process, starting with the Claude edition: RULE-25's new
wording, the branch names swapped in this repository, new guide texts,
`tools/backlog.py show B<n>`, B7's known-issues line removed, one line of the shared
procedure (the size check), a handover note for you, a small release 2, and the hand-off
of backlog entry B58 to `/amc:intake` as the first deliverable.

Decided by the maintainer and not under review (the plan's "The interview, word for
word", batches 1 to 4): release 1 is the line for RULE-25; the names are swapped here; the
switch is built by hand and B58 with AMC; one plan covers both vendors, with a brief for
the Codex edition's change; and until the process can give a brief to the other vendor
(B61), that brief is handled "By hand at a stop": the maintainer starts a Codex session
with it, Claude reviews the change, and all four suites pass before the phase merges.

Under review: whether the changed design resolves lap 2's findings and can run on the
process as it stands, and anything in the plan that laps 1 and 2 missed.

## Findings open after lap 2, and what the plan changed

1. **L2-1, BLOCKING: a brief naming a Codex model.** Not your remedy. Design 4 (the plan's
   lines 303 to 340): Codex's brief is no longer a brief of the process. It is a section
   of the phase plan, "Codex's brief", outside the plan's briefs table, so the briefs and
   build stages never see it and no brief document names a Codex model.
2. **L2-2, BLOCKING: resume and correction paths.** Not your remedy. Same change: Codex's
   brief is built between the build stage and the merge stage, on the phase branch, in
   this checkout, when no step of the process is in flight. A fresh Claude reviewer reads
   the change; a blocking finding goes back to a Codex session the maintainer starts;
   Claude commits the review as `<deliverable-root>/supporting/phase-<N>-codex-review.md`.
   Before the merge question the session checks that review is committed and runs the
   Codex suite.
3. **L2-3, MINOR: a failing Codex suite may be a shared regression.** Design 4, "What
   every deliverable's spec holds", last point: the cause is found first; a regression in
   `common/` goes to a fix brief Claude builds, as the merge stage's failing check does.
4. **L2-4, MINOR: where records go.** Design 10 names `codex/AGENTS.md` line 18 as yours
   to change. RULE-37's sentence stays in the charter sitting (B17): only the maintainer
   changes the charter. This one is recorded as deferred; say so if that disposition is
   wrong, and otherwise answer it NOT RESOLVED with its standing disposition.

Also changed: design 10 (your handover note) and design 12's risks follow design 4; B61's
"What is known" holds L2-1 and L2-2.

## Read

- The plan: design 4 (lines 284 to 385), design 10 (from line 475), design 12 (from line
  524), "Progress" (the last section).
- The lap 2 record and its triage.
- `common/reference/stages/plan.md`: "Draft" and "Review and approval" (from line 13),
  and `common/templates/plan.md`, whole: can a phase plan hold a section the template
  does not have, outside its briefs table?
- `common/reference/stages/build.md`: the end of "Waves" (lines 82 to 88), and
  `common/reference/session.md`: "The loop" (from line 195) and "Finishing a stage" (from
  line 228): what happens between the build stage and the merge stage, and under
  `amc:pbbm`.
- `common/reference/stages/merge.md`: "Closeout" (from line 18), "Checks on the phase
  branch" (from line 58), "Approval" (from line 76).
- `common/scripts/amc_check.py`: what `status`, `readiness` and `stray` do with a commit
  made by hand on a phase branch between two stages, and with a file
  `<deliverable-root>/supporting/phase-<N>-codex-review.md` they did not write.
- `docs/BACKLOG.md`: B61 (from line 1926).

## Judge

1. **Each finding.** Answer every one in `resolved`, by its number above (1 to 4), with
   what you checked.
2. **Can it run.** With Codex's brief as a plan section built by hand between the build
   and merge stages: does any check, gate, resume step or status reading of the process
   refuse or misread the phase (commits by another author on the phase branch, the
   by-hand review file, a plan section outside the template)? Under `amc:pbbm`, is there a
   point where the maintainer can do this before the merge stage begins?
3. **Is it guarded.** If Codex's brief is skipped, does anything stop the merge? Is the
   check before the merge question (the review file, the Codex suite) enough, and is it
   placed where the merge stage's session would act on it?
4. **Anything laps 1 and 2 missed** that would stop the switch, release 2 or the first
   run.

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

This is lap 3: `resolved` has one entry for each of lap 2's findings, numbered 1 to 4 as
above, with its status and what you checked. `findings` holds only what is open now.
Verdict: "ready", "ready with edits" or "not ready". Use "ready" when no blocking edit is
required, even with MINOR findings. The reply must match the JSON schema you were given.

## Reply

```json
{
 "verdict": "not ready",
 "resolved": [
  {
   "finding": 1,
   "status": "RESOLVED",
   "evidence": "docs/supporting/amc-builds-amc/plan.md:312 places Codex’s task outside the briefs table; common/reference/stages/briefs.md:16 processes table rows only, and an in-memory check confirmed common/scripts/amc_check.py:291 accepts the additional plan section without applying brief-model validation."
  },
  {
   "finding": 2,
   "status": "RESOLVED",
   "evidence": "docs/supporting/amc-builds-amc/plan.md:317 assigns manual builds and corrections to maintainer-started Codex sessions, while claude/reference/host-claude.md:157 provides a lock-free pause before continuation even under /amc:pbbm; static inspection and in-memory probes of common/scripts/amc_check.py:400 and :1231 found no rejection of clean committed manual work, although the workflow was not exercised end to end."
  },
  {
   "finding": 3,
   "status": "RESOLVED",
   "evidence": "docs/supporting/amc-builds-amc/plan.md:335 requires diagnosis and routes shared regressions to Claude-built fix briefs, consistent with common/reference/stages/merge.md:63."
  },
  {
   "finding": 4,
   "status": "NOT RESOLVED",
   "evidence": "docs/supporting/amc-builds-amc/plan.md:489 now names the codex/AGENTS.md:18 adaptation, while plan.md:384 retains the RULE-37 correction for B17; that standing MINOR disposition remains appropriate."
  }
 ],
 "findings": [
  {
   "severity": "BLOCKING",
   "file": "docs/supporting/amc-builds-amc/plan.md",
   "line": 332,
   "problem": "The proposed guide check catches a wholly skipped handoff, but after a blocking manual review is committed and Codex supplies a correction, the committed file and passing suite can satisfy it without establishing that the corrected change has cleared review. This leaves the required RULE-12 review gate unenforced on the documented correction/resume path: common/scripts/amc_check.py:1180 does not discover this filename, and readiness without --review checks only project policy at :531.",
   "fix": "Require the pre-merge check to verify that the committed review covers the final Codex change, all blocking findings and required follow-up reviews are settled, and the Codex suite passes."
  },
  {
   "severity": "MINOR",
   "file": "docs/supporting/amc-builds-amc/plan.md",
   "line": 324,
   "problem": "The manual review sits outside the closeout writer’s review inputs in common/reference/stages/merge.md:24, and common/reference/stage-common.md:96 excludes documents outside assigned inputs, so its findings and deferred limitations may be omitted from the phase closeout. This is MINOR because the committed review remains available and the omission does not itself prevent the handoff or merge.",
   "fix": "Add the manual Codex review to the closeout writer’s and checker’s inputs and require a closeout entry covering that work and its review disposition."
  },
  {
   "severity": "MINOR",
   "file": "codex/AGENTS.md",
   "line": 18,
   "problem": "L2-4 remains open with its recorded disposition: the Codex guide and common/CHARTER.md:312 still direct all records to docs/supporting/<work>/, conflicting with deliverable-scoped records. Design 10 identifies the Codex adaptation and defers the charter correction to B17; this remains a documentation inconsistency without a demonstrated runtime blocker.",
   "fix": "Have Codex apply the records distinction identified in design 10, retaining the maintainer-owned RULE-37 correction for B17."
  }
 ]
}
```
