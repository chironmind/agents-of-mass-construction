---
type: closeout
summary: Phase 5 (deliverables) delivered a one-commit deliverable start and removed the journal, recover, abandon, legacy hand-over, AGENTS.md block, host takeover, index guards, index hash and legacy layout from common, Claude and their texts; 8 briefs, every finding fixed, no known issue added.
phase: 5
---

# Phase 5 closeout

Records: D = `docs/deliverables/d0001-release-3-cleanup`; reviews `D/supporting/reviews/phase-5/`, gates `D/supporting/gates/phase-5/`, decisions `D/supporting/decisions/`. Review policy `release-readiness-v1` (`docs/supporting/review-policy.md`). Standing word, every finding fixed now: `D/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md` (earlier than this phase). Under it no finding of this phase was deferred or accepted, so every "Policy-deferred" and "Risks explicitly accepted" line below is none. Codex suite: 305 tests passed at the wave 1 and wave 2 stops (decision records). No result is claimed here for the phase-branch merge checks.

## docs/deliverables/d0001-release-3-cleanup/phase-5/wave-1/make-the-deliverable-start-one-commit.md

- **Built:** `check.start_deliverable`: a start is one commit. Start journal, `recover`, `abandon`, legacy hand-over, AGENTS.md block, `pending_starts`, `start_blockers` and `claude/tests/test_takeover.py` removed; new tests for the one-commit start.
- **Why:** plan row 1 (spec phase `deliverables`); the takeover test goes first because it calls Codex's `transition` script from Claude (spec change 1, below).
- **Findings that changed something:** gate G1-1 (minor): the builder kept `test_inspection_never_initializes`, which the brief says to delete. Rounds 1 and 2 were incomplete (round 1's checker did not open the project glossary; round 2's read the changed files only through the diff); the user chose a full round (below). Fresh builder deleted it in `c15bfe5d`; round 3 resolved it. Review lap 1 (1 of 5): ready, no findings. Brief-stage gate: pass at round 1.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-5/wave-1/move-the-test-fixtures-to-the-folder-per-deliverable-layout.md

- **Built:** the fixtures of `common/tests/test_amc_check.py` and `claude/tests/test_usage.py` build one indexed deliverable under `docs/deliverables/d0001-<slug>/`, so they stay valid when the legacy layout goes.
- **Why:** plan row 2; later waves remove the legacy layout.
- **Findings that changed something:** brief gate G1-1 (blocking): the `test` exempted `Boundary` lines by fixed line numbers; fixed by a content filter (send-back 1; round 2 pass). Build gate G1-1 (minor): the brief's replay step cannot run as written (copying the two test files breaks their `REPO`/`CLAUDE` path); no code change: the in-place run at `c15ba4a0` replaced it, recorded in the gate, and the lesson is an AMC note in `docs/supporting/amc-notes.md`; the gate record calls it settled, neither deferred nor accepted. Review lap 1: ready with one minor finding L1-1 (the directory-entry test lost the prefix-sibling case), fixed in `5edb95f7`; lap 2 (2 of 5): ready, resolved.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-5/wave-2/write-codex-handoff-1.md

- **Built:** `docs/deliverables/d0001-release-3-cleanup/phase-5/codex-handoff-1.md`: the shared deliverables calls, pins and legacy fixtures Codex stops in `codex/` before waves 3 to 6, counts re-measured over `codex/` (C1 43 lines in 12 files, C2 43 in 7, C3 18 in 17, C4 106 in 13; all match the plan). It flags four places where the code goes past the patterns, among them Codex lines that read `layout` and `index_hash` by key.
- **Why:** Codex is in step: `codex/` calls shared code that waves 3 to 6 remove (spec `## Constraints`, Codex in step).
- **Findings that changed something:** none from gate (pass, round 1) or review (lap 1: ready, no findings). Candidate issue C28 (below) changed the wave-6 brief and the plan.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-5/wave-3/remove-the-host-takeover-and-the-lifecycle-class.md

- **Built:** the host takeover (boundary hooks, `context --boundary`, `deliverable-resolve`) and class `Lifecycle` removed from common and the Claude host script and fixtures; `start_deliverable` takes the run lock itself and calls no hook.
- **Why:** plan row 4; starts only after Codex's change (see Codex's matching change).
- **Findings that changed something:** brief gate G1-1 (minor): `test_host_layer.py:243` stays only until wave 6 drops "the deliverable boundary hook"; the brief was reworded and wave 6's brief already named the edit (round 2 resolved). Build gate round 1 incomplete (checker read files in part; AMC note), round 2 full: pass. Review lap 1: ready, no findings.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-5/wave-3/remove-the-removed-deliverables-code-from-the-common-texts-and-guides.md

- **Built:** `common/reference/session.md`, `common/reference/stages/intake.md`, `common/reference/settings.md`, `common/GLOSSARY.md` and `AGENTS.md` no longer name the start journal, recovery, host takeover, index hash, legacy layout or AGENTS.md block; intake text uses decision-record wording.
- **Why:** plan row 5; C27 (the `state: recorded` line in `stages/intake.md`) was fixed here by the owner's standing word.
- **Findings that changed something:** brief gate: pass, no note. Build gate round 1 incomplete (same cause as above), round 2 full: pass. Review lap 1: ready, no findings. C27 resolved by this brief's text change.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-5/wave-4/remove-the-index-guards.md

- **Built:** removed from common: history check, current-context guard, inactive-review guard, symlink check, the states refusal, the extra `parse_index` checks, and the tests that exist only for them.
- **Why:** plan row 6.
- **Findings that changed something:** review lap 1: not ready, one blocking finding L1-1 (a confirmed regression): with the inactive-review guard gone, a review written into a finished deliverable's folder was checked against the active deliverable's laps, so a committed lap there could be overwritten. Fresh builder fixed it in `cda6137a` (`cmd_review` admits against the deliverable `--out` resolves to; new test fails without the fix). Lap 2 (2 of 5): ready, nothing open.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-5/wave-5/remove-the-index-hash-and-the-legacy-layout.md

- **Built:** `index_hash`, `pin`, `layout` and `indexed` and the legacy single-folder layout removed from the common context, check and Claude host scripts. With no deliverables index there is no deliverable yet: status gives stage `intake`, `context` prints `null`, approve, mark and review-admit refuse (plan decision approved at plan approval).
- **Why:** plan row 7.
- **Findings that changed something:** review lap 1: ready with one minor finding L1-1 (the mark and lock tests never asserted the `deliverable` field), fixed in `1516bf71` and shown failing with wrong writers; lap 2 (2 of 5): ready. Candidate C29 (below): the builder's report that the Claude host text and page still named `index_hash`, handled by wave 6.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-5/wave-6/remove-the-deliverables-leftovers-from-the-claude-texts-and-sweep-the-phase.md

- **Built:** the removed deliverables code taken out of `claude/reference/host-claude.md`, `claude/templates/progress.html`, `claude/templates/project-agents.md`, `claude/agents/amc-builder.md`, `claude/AGENTS.md` and `claude/tests/test_host_layer.py`; the phase's leftover sweep (S1 to S5 over the tree, C1 to C4 and the key reads of `layout` and `index_hash` over `codex/`) passed. The sweep printed one Codex line, the `"layout"` key in `codex/origin.json`; builder and checker agree it describes the edition, so it stays (decision record `20261128T223221Z-build-phase-5-wave-6.md`).
- **Why:** plan row 8; closes C28 and C29.
- **Findings that changed something:** brief gate G1-1 (blocking): the `test` took its exit status from the last `git grep`; G1-2 (minor): citations by line number; both fixed in send-back 1 (round 2 pass). Review of the briefs, lap 1, blocking L1-1: the final sweep let new test lines through by content only, so ordinary row 1 tests failed it; fixed by a file-scoped exemption (round 3 gate pass; lap 2 ready). C28: RULE-16 correction `7f78a9c2` (below). Build gate: pass, round 1. Review lap 1 (1 of 5): ready, no findings.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## Before this phase

Not phase 1: none.

## Changes under RULE-16

- Spec change 1, user-approved (`D/supporting/phase-5-spec-change.md`; plan approval `4df0399b`, record `D/supporting/decisions/20261125T083300Z-plan-phase-5-approval.md`): `spec.md` → `## Constraints`, Codex-in-step bullet, third sub-bullet, now says `claude/tests/test_takeover.py` "runs Codex's transition script, a call from Claude into Codex's area: the Claude brief that deletes that test comes before the Codex handoff that lets Codex remove the script"; the `REVIEW_ROOT` clause is dropped (0 `git grep` lines). Gates: 2 rounds, pass.
- Spec cap, user answer (`aa3c8a41`, record `D/supporting/decisions/20261125T083655Z-plan-phase-5-spec-cap.md`): the change made the spec 401 lines over a 400 cap. The user chose "Raise the spec cap" over the recommended rewrap, then 401; `amc.json` gains `caps.spec` 401. The gap that the proposal's gate does not check the spec's length is an AMC note.
- Small correction by the orchestrator, not a user question (`7f78a9c2`): the wave-6 brief's `test` and body, and the plan's "Leftover check" and row 8, also list Codex's key reads of `layout` and `index_hash` (C28); meaning unchanged. Rechecks: plan gate round 6, brief gate round 4, both pass.

User decisions and approvals (word for word in the records):

- Plan approval, `4df0399b`: answer "User has approved your plan" to "approve phase 5's plan (the deliverables code down to a one-commit start) and its one spec change, or request changes?" It approved the plan (8 briefs, 6 waves), spec change 1, and the plan's four choices beyond the spec's words: Codex drops its hooks in one handoff; the start's overwrite guard and unmerged-brief check go, with no incident named; read-only commands work on a project with no deliverable yet; the takeover test is deleted in row 1. It also accepted no issue and approved no build. The risk report's two medium mitigations were applied (shared working tree across the handoff; Codex's change before rows 6 and 7). Plan review: 3 of 5 laps (lap 1 not ready, 3 blocking; lap 2 not ready, 2 blocking; lap 3 ready), all fixed and re-reviewed, none deferred.
- Briefs stage, `e30e2e5e`: after a stop at claude_weekly 92%, the user typed "you can resume until you hit 95%": the usage gate's 3% save reserve is waived for that run only; `amc.json` unchanged. Briefs approved after review `4ad9c3b3` (lap 1 ready with edits, lap 2 ready; 2 of 5), with no user question.
- Wave 1 gate, `c0b55714` (record `20261128T141158Z-build-phase-5-gate-make-the-deliverable-start-one-commit.md`): answer "Fix, then a full round (Recommended)": a fresh builder deletes the test, then a fresh checker reads each changed file whole. Rejected: "Take round 2 as complete" and "Stop".
- Wave 1 approved, `b982c8d9` (record `20261128T162147Z-build-phase-5-wave-1-approved.md`): "Continue (Recommended)": wave 1 merged, 305 Codex tests pass, go on to wave 2.
- Wave 2 approved, `b77cfc03` (record `20261128T171911Z-build-phase-5-wave-2-approved.md`): "Continue (Recommended)": wave 2 merged; Codex makes its change from the handoff; wave 3 follows.
- B62, `d06cca37`: asked what priority for B62 (Codex's `codex/CHARTER.md` RULE-31 still describes the removed host takeover): answer "Now (Recommended)": needed for release 3, reworded by the owner or Codex before the release. Entry committed alone.
- Wave 3 approved, `4f26b824` (record `20261128T202939Z-build-phase-5-wave-3-approved.md`), wave 4 `958fef4a` (`20261128T210833Z-build-phase-5-wave-4.md`), wave 5 `1dee47ef` (`20261128T215738Z-build-phase-5-wave-5-approved.md`), wave 6 `08cb9652` (`20261128T223221Z-build-phase-5-wave-6.md`): each "Continue (Recommended)" to the next wave, or for wave 6 to this closeout and the merge question. The wave 3 question said: both briefs passed, lap 1 ready with no findings. The wave 1, 2, 4, 5 and 6 questions each stated nothing deferred or accepted.

## Known issues

- Lines added to `docs/KNOWN-ISSUES.md` by this phase: none (`git log -p main..amc/d0001/phase-5 -- docs/KNOWN-ISSUES.md` is empty). No adopted-policy deferral and no individual acceptance in this phase; no other open item known from the inputs. B62 (below) is open: an owner-held pre-release item (the owner or Codex rewords `codex/CHARTER.md` RULE-31 before release 3); no brief of this phase lists a file under `codex/`, and the user's answer sets no condition on this phase's merge.
- Candidates triaged (`D/supporting/issue-candidates.md`), none became a known issue; all fixed under the standing word:
  - C27 (`common/reference/stages/intake.md` → "Before the first question", step 3, names `state: recorded`, no script behind it in common or Claude): fixed in the plan's row 5, the common texts brief. Codex's own `state: recorded` at `codex/scripts/amc_run.py:676` stays.
  - C28 (wave 6's sweep missed Codex's key reads of `layout` and `index_hash`): fixed by the RULE-16 correction `7f78a9c2`; gate rechecks passed.
  - C29 (`claude/reference/host-claude.md` → "Clear" still told the host to print `index_hash`): fixed by the wave-6 brief, already its work; no document change.
- Backlog, not a known issue: B62 (Codex charter RULE-31), priority Now by the user, above.

## Codex's matching change

Four Codex commits touch `codex/` on this branch: `84a72f24` "codex: use indexed deliverable IDs and remove host takeover"; `61af3bb5` "codex: preserve recovery state across deliverable changes"; `16669026` "codex: retire overtaken intake questions before stage dispatch"; `69ff8b3e` "codex: verify the original binding of overtaken intake questions". Codex's own plan's work, at the maintainer's word; not built or reviewed in this run, and `codex/` is not assessed here. Docs commits recording its plan and handback: `00607ae1`, `084e656b`, `f7a3f41f`, `e0218551`, `6c298752`.

## Extra review laps

None. Plan 3 of 5, briefs 2 of 5, builds 1 or 2 of 5. (The user's choice of a third gate round for the wave 1 start brief is reported under the wave 1 gate decision above; it is not a lap.) Each fix of a finding got a further lap while laps remained, under the owner's standing word.
