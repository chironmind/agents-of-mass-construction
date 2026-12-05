---
type: supporting
summary: Codex's fixes for the eight release-1 adaptation findings, their tests and the remaining step-2 bookkeeping for Claude.
---

# Release 1 · Codex session 2 handback

All eight minor findings are fixed on `codex/deliverable-plan`. Work started at
`f0b2f313`. The signed commits below are in order. The commit containing this handback
follows them. Claude's next step is the repeated adaptation review.
[Session instructions](codex-session-2.md) · [Review findings](review/codex-adaptation-lap-1.md)

| Commit | Backlog | Findings |
|---|---|---|
| `045c8dd8` | B3 | 3, 4, 6, 7 · Review dispatch, plugin input, saved sessions and admission diagnostics |
| `10389ce5` | B4 | 1, 2, 5 · Policy answers, branch checks and recovery of a Stop |
| `228bcf49` | B3, B4 | 8 · First passing commit in session 1 |

## Findings and verification

The controller tests below are in `ControllerAdoption`. The review-session tests are in
`ProductionSession`. [Controller tests](../../../codex/tests/test_review_readiness.py) ·
[Review-session tests](../../../codex/tests/test_review_sessions.py)

| Finding | Commit | Evidence |
|---|---|---|
| 1 · Fixed | `10389ce5` | `test_unmatched_policy_answer_is_kept_and_asked_afresh` checks that “yes” survives a restart with its original question ID, that the controller writes no decision and that a fresh answer can adopt. `test_policy_answer_loses_authority_when_scope_changes` checks that an Adopt received after the scope changes is retained as unapplied. |
| 2 · Fixed | `10389ce5` | `test_stage_requests_check_changed_branch_without_policy_tool` switches branches inside a dispatched stage. Each question path and each of the three approval paths checks adoption before presenting its request. `test_stage_stop_refuses_original_request_and_allows_paused_outcome` checks the refusal on the native RPC, the refusal of a subsequent stage question and the stage's clean pause. |
| 3 · Fixed | `045c8dd8` | `test_native_missing_sidecar_refuses` commits the sidecar deletion and requests lap 2 with Claude available and with Claude over quota. Both attempts raise the missing-sidecar error before either provider starts. |
| 4 · Fixed | `045c8dd8` | `test_explicit_claude_plugin_input_is_labelled_and_recorded` checks the manifest-backed input's label in the packet and its source, path and digest in the verified lap. The host guide now describes the fresh baseline and carried findings after a Claude-edition lap, and the owner's committed answer on the preceding lap to exceed the limit. Existing tests cover both procedures. [Cross-host history](../../../codex/reference/host-codex.md#cross-host-review-history-rule-3-rule-12) · [Lap limit test](../../../codex/tests/test_review_policy.py) |
| 5 · Fixed | `10389ce5` | `test_keep_interrupted_stop_commits_and_asks_again_next_run` verifies the committed Stop bytes, the pause before dispatch and adoption on the next invocation. [Codex review readiness](../../../codex/reference/host-codex.md#review-readiness-rule-11-rule-12-rule-36) |
| 6 · Fixed | `045c8dd8` | `test_saved_session_key_resumes_recorded_lap` computes the historical key with both null fields, reads the recorded session index under that name and verifies that lap 2 continues the saved session. |
| 7 · Fixed | `045c8dd8` | `test_continuity_probe_retains_admission_refusal_before_dispatch` verifies that a shared admission error leaves the probe unqualified, preserves its exact reason and makes no reviewer call. |
| 8 · Fixed | `228bcf49` | Ran `ReadinessSessionStatus.test_deferred_review_reports_ready_without_rewriting_transport_or_reply` against both historical commits. At `d8541ee4` it raised `AttributeError` for `_split_review_hash`. At `4435cb29` it passed. The same diff contains B3's “Review lap” passages. [Corrected handback](codex-handback-1.md#scope-and-step-2-bookkeeping) |

## Shared procedure

After Keep commits an interrupted Stop record, Codex ends that invocation. The next
command asks the policy question again. The shared procedure moves directly from
Recover to Read and Adopt in the same invocation. This is the difference for Claude
to adopt or reject during step 2. These fixes require no shared code change.
[Shared adoption check](../../../common/reference/session.md#adoption-check-rule-36)

## Release checks

All four suites passed at `228bcf49`. Each ran from the repository root with
`python3 -m unittest discover -s <suite>` and a separate `TMPDIR` under
`~/Projects/amc-probes/release-1/codex-session-2.iCJNA6ci/`.

| Suite | Tests passed |
|---|---:|
| `common/tests` | 150 |
| `claude/tests` | 104 |
| `codex/tests` | 295 |
| `tools` | 31 |
| **Total** | **580** |

There are no current failing test IDs. `python3 tools/backlog.py check` reported
57 entries and zero errors.

## Step-2 bookkeeping

After `045c8dd8`, incremental `drift B4` reported the shared “Review lap” passage.
Its change specifies the owner's answer on the preceding lap. `drift B6` was clean.
After `228bcf49`, both drift checks were clean.

The touch audit reports these additions for Claude to declare when updating the backlog.

- B3 · `codex/reference/host-codex.md` → “Cross-host review history” and
  `codex/tests/test_review_sessions.py` → `(module)`.
- B4 · `codex/scripts/amc_rpc.py` → `(module)`, `RequestRefused`, `AppServer.pump` and
  `codex/scripts/amc_run.py` → `Controller`, `Controller.__init__`, `Controller.stage_policy`.

The B3, B4 and B13 overlap on “Review lap” and the B3 and B13 overlap on
`amc_review_session.py` were checked. The known-issues entries and the B13 bullet
await Claude's verification in step 2.
