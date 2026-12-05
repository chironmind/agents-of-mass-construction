---
type: plan
summary: Remove synthetic adoption records after wave 3 and verify the Codex fixtures at the wave 4 handback.
---

# Phase 3 Codex handoff 2

At `9914b170`, all nine Claude briefs in waves 1–3 are merged, including row 8. The phase branch is clean, with one worktree and no brief building. The handoff's exact searches over `codex/` reproduce its baseline and line locations. S2 and S3 each give zero matches. S4 gives 16 lines in eight files. [Handoff 2](../../../deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-2.md)

Delete the whole `Repo.adopt` helper, its nine calls (including the existence check in `spec_for`), and the four-line write in `amc_review_session._qualify`. All nine callers already have the fixture commits they need.

| Caller | Commit that supplies the fixture |
|---|---|
| `Repo.spec` | Repository setup commits the README. The helper then commits the intake and spec together. |
| `DeliverableRuntime.spec_for` | The lifecycle records the deliverable start. The helper commits the intake and spec when dirty. |
| `ReviewFixes.test_metadata_is_required_and_recorded_automatically`, `ReviewBudget.setUp`, `RoutedReview.setUp`, `SharedHost.lap` | Each calls `manage.initialize` immediately before adoption. Initialization commits settings and the evidence layout. The README is already at HEAD. |
| `FinalReviewFixes.test_raw_bundle_is_private` | Initialization commits the layout. Its intervening private execution writes only ignored scratch. |
| `ReviewIntegration.test_both_hosts_read_historical_lap_and_admit_next_lap` | The test commits the spec, historical lap and metadata before querying both hosts. |
| `ProductionSession.setUp` | The test commits `value.txt` and `boundary.txt` immediately before adoption. |

In the continuity probe, keep the commit after writing A to `value.txt`. It captures the initialized layout, fixture marker and baseline value. Keep the lap 2 commit for B. Preserve all review scope, lap and limit assertions, the project record `docs/supporting/review-policy.md` used by release 2, and the routing and lifecycle APIs listed in handoff §5.

Check the plan against the handoff and fixture code, then obtain independent Claude plan review before implementation. Before the first Claude implementation review and after every implementation fix, require a passing Codex suite with the TMPDIR below, zero matches for S2, S3 and S4, and a checker pass on the diff against all eight files and the protected record. Record checker notes and review laps here and resolve findings under the charter.

Codex writes only the eight named files under `codex/` and records under `docs/supporting/codex-d0001-phase-3/handoff-2/`. Before implementation review and at final handback, check `git diff --name-only 9914b170 HEAD` against that scope and run `git diff --quiet 9914b170 HEAD -- docs/supporting/review-policy.md`. Compare the eight files byte for byte with the base after deleting exactly these original lines.

| File | Lines removed at `9914b170` |
| --- | --- |
| `codex/tests/test_runtime.py` | 45–50 (including the helper’s commit), 52, 380, 463 |
| `codex/scripts/amc_review_session.py` | 574–577 |
| `codex/tests/test_deliverables.py` | 20 |
| `codex/tests/test_iteration.py` | 608 |
| `codex/tests/test_review_budget.py` | 31 |
| `codex/tests/test_review_policy.py` | 157 |
| `codex/tests/test_review_sessions.py` | 122 |
| `codex/tests/test_shared_runtime.py` | 76 |

Run `python3 -m unittest discover -s codex/tests` from the repository root with a fresh `TMPDIR` under `~/Projects/amc-probes/`, removed afterward. Save the tested implementation SHA, suite and search results in a signed records-only handback commit. On that final HEAD verify the signature, clean status, zero S2/S3/S4 matches and `git diff --quiet <tested-implementation> HEAD -- codex`. Rerun the suite there. Report both signed SHAs and the final results in the handback message so the verified HEAD stays clean. Name any differing count, line or unfinished item in `unsettled`. Claude resumes wave 4 once the checks pass.
