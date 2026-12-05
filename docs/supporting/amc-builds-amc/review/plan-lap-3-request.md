---
type: supporting
summary: The request to Codex for review lap 3 of the plan for B8, the switch that lets AMC build AMC - lap 2's four findings and what the plan changed for each (Codex's brief is now a section of the phase plan, built by hand between the build and merge stages), what to read and judge, and the shape of the reply. Written and run 2026-11-22.
---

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
