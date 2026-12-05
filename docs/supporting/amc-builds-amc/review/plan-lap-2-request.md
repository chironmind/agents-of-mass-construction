---
type: supporting
summary: The request to Codex for review lap 2 of the plan for B8, the switch that lets AMC build AMC - lap 1's eight findings, what the plan changed for each, the two the owner answered (the size check reads the deliverable's folder; one plan covers both vendors, with Codex's brief by hand at a stop), what to read and judge, and the shape of the reply. Written and run 2026-11-22.
---

# Review request: plan lap 2

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/amc-builds-amc/plan.md` in this repository, as it is in the working tree.
It is a plan: none of its changes has been made. You run read-only. Write no file, and
launch no other agent or session.

This is lap 2; the plan has changed since lap 1. A fresh session reviewed lap 1
(`docs/supporting/amc-builds-amc/review/plan-lap-1.md`, the plan at `cef6e67a`); its
triage is `review/plan-lap-1-triage.md` beside it.

## What the plan must do

Let AMC be built with its own process, starting with the Claude edition: RULE-25's new
wording, the branch names swapped in this repository (`main` the work line, `release` the
release), new guide texts, `tools/backlog.py show B<n>`, B7's known-issues line removed,
one line of the shared procedure (the size check), a handover note for you, a small
release 2, and the hand-off of backlog entry B58 to `/amc:intake` as the first deliverable.

Decided by the maintainer and not under review (the plan's "The interview, word for
word", batches 1 to 4):

- Release 1 is the line for RULE-25, which changes now, on its own.
- The names are swapped in this repository; a base-branch setting is not built here (B60).
- The switch is built by hand; B58 is built with AMC. The Claude edition leads first
  (B59).
- An improvement to how this repository works gets a backlog entry for the process.
- One plan covers both vendors: a brief for the shared change first where needed, one for
  the Claude edition, one for the Codex edition. Until the process can give a brief to the
  other vendor (B61), a Codex brief is handled by hand at a stop.

Under review: whether each change resolves its finding without breaking something that
stays, whether the new texts are true and workable against the process as it stands, and
anything in the plan that lap 1 missed.

## Findings open after lap 1, and what the plan changed

1. **L1-1, BLOCKING: the size check.** Not your remedy. Design 13: the gate's line in
   `common/reference/stage-common.md` (line 130) becomes `<check> caps <deliverable-root>`,
   so a gate checks the deliverable in hand. The maintainer's reply to the choice was "Why
   are we checking old plans?". Judge: is the new line right in both layouts (a
   deliverable root of `docs`, and `docs/deliverables/<id>-<slug>`)? Is it true that
   nothing else in either edition calls the check, yours included? Does any capped
   document of a deliverable live outside its root?
2. **L1-2, BLOCKING: B7.** Designs 1 and 9: the commit that removes B7's known-issues line
   also sets B7's priority to Next and adds its "What is known" line.
3. **L1-3, BLOCKING: deleting `dev`.** Design 3, command 5: the upstream is unset and
   `dev` checked as an ancestor of `origin/main` before the two deletions.
4. **L1-4, BLOCKING: a shared change that breaks your suite.** Not your remedy; the
   maintainer's design. Design 4, "Both vendors in one plan" and "What every deliverable's
   spec holds": your edition's change is its own brief, in the phase's last wave, built by
   you in a session the maintainer starts in that brief's worktree; the spec's `checks`
   are the common, Claude and tools suites; your brief's `test` is the Codex suite; a
   phase merges only when all four pass. Judge whether this can run on the process as it
   stands: the build stage's steps for a brief no builder is spawned for
   (`common/reference/stages/build.md`, "Waves"), the brief's gate in your worktree, the
   diff check, and the phase that changes `common/` with no Codex brief.
5. **L1-5, BLOCKING: `Plan` as a folder.** Design 5: `Plan:` is the deliverable's intake
   record, a file; an overlap with another planned entry is a "Shared with" line in the
   entry.
6. **L1-6, BLOCKING: commits on `main` during a phase.** Design 4, "By hand, outside a
   run": only while no phase branch is open; feedback during a phase goes to the run's
   `docs/supporting/amc-notes.md`.
7. **L1-7, MINOR: where records go.** The guide's sentence is changed (the note at the
   end of design 4); RULE-37's sentence joins the charter sitting (B17).
8. **L1-8, MINOR: the PR-check wait.** Design 11, step 3.

Also changed: designs 6, 10 and 12 follow design 4; the backlog has new entries B60 and
B61, and B8's touches gain `common/reference/stage-common.md` → Pre-review gate and
`AGENTS.md` → Areas and who edits them.

## Read

- The plan, in full (684 lines): "The interview" batches 3 and 4 (lines 85 to 124), and
  designs 1 to 13 (from line 160).
- The lap 1 record and its triage.
- `common/reference/stage-common.md`: "Pre-review gate" (the round's commands, lines 128
  to 136). `common/scripts/amc_check.py`: `cmd_caps` (lines 333 to 343).
- `common/reference/stages/build.md`: "Waves" (from line 37) and "Phase branch first"
  (from line 89). `common/reference/stages/merge.md`: "Merge" (from line 94).
- `common/templates/brief.md`, whole, for a brief's `test` and files.
- `tools/backlog.py`: `check` (lines 340 to 382), `_names` (from line 464) and
  `cmd_overlaps`.
- `docs/BACKLOG.md`: B7 (from line 282), B8 (from line 306), B17 (from line 674), B58
  (from line 1806), B59 (from line 1857), B60 (from line 1887), B61 (from line 1926).
- `AGENTS.md`, whole. `common/CHARTER.md`: RULE-3, RULE-16, RULE-22, RULE-25 and RULE-37.
- Your own edition, for the size check and for building a brief from a hand-over:
  whatever in `codex/` runs or names the document checks of a gate round.

## Judge

1. **Each finding.** Is it resolved? Answer every one in `resolved`, by its number above (1
   to 8), with what you checked.
2. **Design 13.** As asked under L1-1 above.
3. **Both vendors in one plan (design 4).** As asked under L1-4 above. Would the first
   deliverable reach a state it cannot leave: a stop no step resumes from, a check that
   cannot pass, a brief no one may build?
4. **The guide texts as a whole (designs 4 to 7).** Are they consistent with each other
   after these changes, and with the charter?
5. **Scope.** The plan now changes one line of a shared procedure. Does your edition have
   anything to adapt for it, or for anything else here? If it has, report it as a finding.
6. **Anything lap 1 missed** that would stop the switch, release 2 or the first run.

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

This is lap 2: `resolved` has one entry for each of lap 1's findings, numbered 1 to 8 as
above, with its status and what you checked. `findings` holds only what is open now.
Verdict: "ready", "ready with edits" or "not ready". Use
"ready" when no blocking edit is required, even with MINOR findings. The reply must match
the JSON schema you were given.
