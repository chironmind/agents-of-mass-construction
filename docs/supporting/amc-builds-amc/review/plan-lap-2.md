---
type: review
summary: Plan lap 2 of B8, the switch that lets AMC build AMC - not ready. Six of lap 1's eight findings resolved; L1-4 and L1-7 not. New - L2-1 blocking, a brief naming a Codex model fails the frontmatter check under the Claude edition's settings; L2-2 blocking, the build stage's resume and correction paths spawn Claude's builder on a Codex brief; L2-3 minor, a failing Codex suite may be a shared regression; L2-4 minor, Codex's guide still sends all records to docs/supporting.
lap: 2
verdict: not ready
reviewer: codex
codex_session: 01a200c9-73d7-7be0-abc7-9ebdf4566dad
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 6e2b4be35f2b204658bc7a68888f93fed14f9f0d
---

# Codex lap 2

## Prompt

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

## Reply

```json
{
 "verdict": "not ready",
 "resolved": [
  {
   "finding": 1,
   "status": "RESOLVED",
   "evidence": "Plan.md:556 uses the root resolved by common/reference/session.md:20, preserving legacy docs and covering all five capped types beneath numbered roots; searches found no separate Codex invocation or pinned gate line, so no Codex runtime adaptation is needed."
  },
  {
   "finding": 2,
   "status": "RESOLVED",
   "evidence": "docs/supporting/amc-builds-amc/plan.md:455 changes B7's priority in the same commit that removes its known-issues line, satisfying tools/backlog.py:380."
  },
  {
   "finding": 3,
   "status": "RESOLVED",
   "evidence": "docs/supporting/amc-builds-amc/plan.md:273 unsets dev's upstream and checks ancestry against origin/main before deletion; local branch and release-checkout reads succeeded, but remote state was not refreshed."
  },
  {
   "finding": 4,
   "status": "NOT RESOLVED",
   "evidence": "docs/supporting/amc-builds-amc/plan.md:309 fixes the worktree location and separates checks, but common/scripts/amc_check.py:314 rejects Codex models under Claude defaults and common/reference/stages/build.md:67 still routes corrections to the host's builder."
  },
  {
   "finding": 5,
   "status": "RESOLVED",
   "evidence": "docs/supporting/amc-builds-amc/plan.md:381 makes Plan an intake file and supplies the entry-level Shared with declaration that tools/backlog.py:467 recognizes before reading that file."
  },
  {
   "finding": 6,
   "status": "RESOLVED",
   "evidence": "docs/supporting/amc-builds-amc/plan.md:327 restricts manual main commits to boundaries without an open phase and routes intervening feedback to the run's notes, removing the divergence described in common/reference/stages/merge.md:108."
  },
  {
   "finding": 7,
   "status": "NOT RESOLVED",
   "evidence": "docs/supporting/amc-builds-amc/plan.md:366 repairs the root guide but explicitly defers the contradictory RULE-37 sentence to B17, while codex/AGENTS.md:18 retains the same blanket records instruction."
  },
  {
   "finding": 8,
   "status": "RESOLVED",
   "evidence": "docs/supporting/amc-builds-amc/plan.md:493 restores the conditional PR-check wait and requires passing checks before merging; actual PR checks and release execution were not exercised."
  }
 ],
 "findings": [
  {
   "severity": "BLOCKING",
   "file": "docs/supporting/amc-builds-amc/plan.md",
   "line": 526,
   "problem": "B58's planned default Claude settings cannot validate a brief naming its actual Codex builder: common/scripts/amc_check.py:314 checks the model against the host's allowlist, and an in-memory check with gpt-6.1-sol returned \"model must be one of ['sonnet', 'opus', 'haiku', 'fable']\". This blocks the mandatory brief document gate before the manual build stop; assigning a Claude model instead would misstate the builder required by RULE-8.",
   "fix": "Specify an approved Codex model and effort for manual briefs and include that model in the project's models setting before drafting and gating those briefs, preserving the Claude role settings."
  },
  {
   "severity": "BLOCKING",
   "file": "docs/supporting/amc-builds-amc/plan.md",
   "line": 314,
   "problem": "The manual exception replaces the initial builder launch but sends subsequent work back to a procedure whose resume and correction paths launch Claude builders: common/reference/stages/build.md:23, :34 and :67–71, plus stage-common.md:203. After an interruption, failed gate or blocking review, that builder cannot legally change the Codex-only files, and the plan supplies no complete manual handback covering the required report, marker transition and correction route; this leaves an authorized build path unable to proceed as written.",
   "fix": "Define the manual substitute for initial, resumed and corrective builds, including phase synchronization, the required builder report, the gate marker and resume step, and gate-before-review ordering, with every Codex correction returned to a maintainer-started Codex session."
  },
  {
   "severity": "MINOR",
   "file": "docs/supporting/amc-builds-amc/plan.md",
   "line": 321,
   "problem": "A failing Codex suite does not necessarily mean a Codex adaptation brief is missing: that suite also checks shared behavior, as codex/tests/test_shared_runtime.py:110 demonstrates, so a regression in common/ may require a Claude-built shared fix that the prescribed Codex-only brief cannot make. This is MINOR because the all-four-suite merge requirement still prevents release of the failure, and no B58 implementation exists yet to demonstrate this particular recovery failure.",
   "fix": "Require diagnosis before adding the RULE-16 fix brief, assigning shared regressions to a shared brief and genuine Codex adaptations to the manual Codex route."
  },
  {
   "severity": "MINOR",
   "file": "codex/AGENTS.md",
   "line": 18,
   "problem": "The Codex guide still directs all work records to docs/supporting/<work>/, while the new handoff makes Codex work part of a deliverable whose records follow RULE-22; common/CHARTER.md:311 retains the same contradiction deferred under B17. This is an outstanding documentation adaptation, not a demonstrated runtime failure, so L1-7 remains MINOR.",
   "fix": "At B17 align RULE-37 with RULE-22 and have Codex update its guide to distinguish standalone by-hand records from records belonging to a deliverable brief."
  }
 ]
}
```
