---
type: log
summary: Phase 6 Codex handoff 1 implementation, independent review and verification.
phase: 6
---

# Phase 6 Codex handback

Start `042e7290d476f1ca232450f96583e4a2f439840f` on `amc/d0001/phase-6`. The phase checkout was clean, waves 1–3 were merged and there were no brief branches. The maintainer authorized keeping the separate clean review worktree. The [plan](plan.md) reached **ready** in [Claude lap 3](reviews/plan/lap-3.md).

Initial signed implementation `64e9fa5ff07b78047dcdd8fc47ff9398bf22b2f2`, Codex tree `b234bd4272b26f789b98f39f3cf8051f3525c486`. Full status returns cached account windows. The explicit usage report and read-only audit supply token counters and coverage across the project. New sessions and alias registrations carry no deliverable ID. Both report modes omit obsolete IDs from historical usage rows while preserving the stored evidence. The migration and two wave-decision writers now acquire the same exclusive run lock as common. Contention, write failure and stale-lock decisions have regression coverage.

[Claude implementation lap 1](reviews/implementation/lap-1.md) requested three minor edits. Signed correction `c426b50e01e62e23c3160cd8cc874b35835e4bac` (Codex tree `b88c2a1823ecfcea5d9f463f93f3e46a754c7222`) updates both export references and checks the precise held-lock diagnostic in the wave test.

[Implementation lap 2](reviews/implementation/lap-2.md) confirmed those fixes and requested a positive control for the skipped hook and direct lock-write failure coverage. Signed correction `5f10e3ce4090462031ecd8f027fbf9317fd5122a` (Codex tree `c42b2d869f769f6ff297429d3762487646cabe24`) adds those assertions for full and compact status and all three run-lock callers. [Implementation lap 3](reviews/implementation/lap-3.md) returned **ready**, with no open findings.

## Verification

- All four suites passed at the final reviewed product `5f10e3ce`. The Codex suite ran 307 tests in 146.360 seconds, zero skipped. The other totals were 137 common, 56 Claude and 32 tools. All three focused status and lock-write tests also passed.
- Baseline Codex suite at the start passed all 304 tests in 141.885 seconds.
- At signed implementation `64e9fa5f`, `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests` passed all 307 tests in 143.000 seconds with zero skips. No Codex test failed against the phase's common tree. Running the full and compact status commands in the phase checkout confirmed phase 6, stage `merge`, full `usage.windows` and the absence of a compact usage key.
- After those edits all four suites passed again at `c426b50e`. The Codex suite ran 307 tests in 147.686 seconds with zero skips. The common, Claude and tools counts were 137, 56 and 32. The phase checkout was clean and the diff from the start in common, claude and tools was empty.
- The focused run passed all 22 tests. The first run exposed a missing wave number in the new synthetic fixture. The corrected fixture reaches the simulated commit failure in both wave writers.
- The common, Claude and tools suites passed at the signed implementation with 137, 56 and 32 tests respectively. Each suite ran in its own process with bytecode disabled and its own disposable TMPDIR under `~/Projects/amc-probes`.
- The backlog check returned 62 entries and zero errors. `claude plugin validate claude` exited 0 with an author warning. Its separate directory-submission checks reported a missing README and license and an icon warning.
- At the signed implementation, `git status --porcelain` and `git diff --stat 042e7290..HEAD -- common claude tools` both produced empty output.

## Unsettled

The handoff's three searches over `codex/` still return **16, 21, 0**. No Codex caller needed a shared API replacement. The compact JSON omits `usage`. The `None` in handoff sections 3 and 4 is the intermediate value before common builds that JSON. The optional local Codex page continues to show committed facts. Cached windows are available in full native status. The Claude page owns the three meters described in the phase plan.

The handoff omitted the controller's window-only use of the old summary and two test pins, the historical-usage test and the ambiguous-alias coverage test below. Production presence checks also occur in `amc_manage.py` (now lines 222, 281, 334). Its lock acquisition is now line 144. The wave acquisitions are at `amc_run.py` lines 462 and 505, its other lock checks at 331 and 873. The window-only controller read is at 228. The usage summary was removed and the explicit report still calls coverage (`amc_usage.py` lines 306 and 321).

Line shifts in the handoff's call searches, in the same order as their original lines:

| File | Call | Original lines | Implementation lines |
|---|---|---|---|
| amc_run.py | start_deliverable | 751 | 748 |
| amc_run.py | project_status | 709, 817, 884, 922 | 706, 814, 881, 919 |
| test_deliverables.py | project_status | 379, 400, 425, 444 | 390, 411, 436, 455 |
| test_iteration.py | project_status | 445, 467 | 485, 507 |
| test_runtime.py | project_status | 334 | 346 |

The compact-status reference in the README's repeated-deliverables section moved from line 196 to 198. The shared known-issue provenance, review admission and lap-location tests passed at baseline.

Every changed Codex test is listed here. New tests are marked as such.

| Test | Change |
|---|---|
| ReviewFixes.test_status_reads_only_cached_windows | Replaces test_status_uses_cached_bounded_summary. Checks full and compact output, cached readings and the hook call count in both modes. |
| DeliverableRuntime.test_usage_reports_omit_deliverable_and_preserve_historical_rows | Replaces test_new_usage_identity_does_not_relabel_historical_session. Checks both report modes and stored historical and new rows. |
| NativeUsage.test_actual_alias_shape_resolves_and_sequential_reuse_keeps_counters | Checks stored new registrations and sessions and resolution of an old tagged registration. |
| NativeUsage.test_ambiguous_missing_and_legacy_identities_are_explicitly_unresolved | Exercises coverage through the explicit report and preserves the migrated historical alias. |
| NativeUsage.test_controller_usage_tool_exposes_account_refresh_failure | Verifies the selected provider's cached windows alongside the failed refresh. |
| ReviewerSettingMigration.test_guarded_and_ordinary_management_preserve_work_and_history | Checks the contention diagnostic and the existing lock's contents. |
| ReviewerSettingMigration.test_migration_releases_its_shared_lock_on_error | New. Checks cleanup after the lock write or migration fails. |
| Wave.test_wave_writers_preserve_held_lock_and_release_their_own_on_error | New. Exercises both wave writers under contention, lock-write failure and commit failure. |
| Controller.test_stale_lock_recovery_displays_old_and_current_records | New. Exercises retain and release for plain text, old JSON with a pid and shared JSON with a timestamp. |

The Codex handoff is complete. The release checker reports phase 6 and the next command `/amc:merge` on this branch. The maintainer retains the phase merge decision.
