---
type: supporting
summary: Codex's release-1 step-1 adaptation, verification and handback for Claude's step-2 review.
---

# Release 1 · Codex session 1 handback

Work began at `ccffab4b` on `codex/deliverable-plan`. The following local commits are
in review order. The commit containing this handback follows them. [Session instructions](codex-session-1.md)

| Commit | Change |
|---|---|
| `d8541ee4` · B3 | Use shared committed-lap admission, retire split reviews and the obsolete foreign transport marker, and allow the two archive-excluded Git reads. Adapt review fixtures and the synthetic continuity probe. |
| `4435cb29` · B4 | Recover or obtain policy adoption before acting on stage answers, check again after a branch switch, and update the checker, host procedure and controller tests. |
| `459498e2` · B4 | Correct the 2026-11-12 plan's approval and implementation state and record the maintainer's RC3 deferral under B37. |

## Verification

All four suites passed from the repository root with a separate `TMPDIR` for each
under `~/Projects/amc-probes/release-1/codex-session-1.CJuTR5XI/`. Each command
was `python3 -m unittest discover -s <suite>`.

| Suite | Tests | Result |
|---|---:|---|
| `common/tests` | 150 | OK |
| `claude/tests` | 104 | OK |
| `codex/tests` | 287 | OK |
| `tools` | 31 | OK |

572 tests passed. No failing test IDs remain. `python3 tools/backlog.py check`
reported 57 entries and zero errors.

Step 0 listed 58 failure rows across 55 distinct Codex test IDs. Four rows came from
subtests of the same foreign-marker test. Of the 55 IDs, 41 remain under the same name.
Seven tested retired split behavior. Six depended on the former Claude transport sidecar,
including the combined tampering/missing-sidecar test. The remaining ID was replaced
by a two-host test that reads a historical lap before adoption and admits its follow-up
after adoption. The native missing-sidecar refusal also has its own test. Across the
suite, 14 old IDs were removed or replaced and 11 new IDs were added. [Step-0 IDs](plan.md#codexs-failing-tests-at-step-0-58)

A separate synthetic call passed lap 1 with an output named `lap-2.md` to the Codex
recording wrapper. The shared writer refused it and the wrapper left neither the Markdown
file nor the sidecar. The continuity fixture test exercised its actual first commit and
shared admission, then stopped at the mocked reviewer boundary.

The native session log reported Codex weekly usage of 0% at 12:57 UTC and 1% at
13:07 UTC on 2026-11-21, with reset at 12:53 UTC on 2026-11-28. This supplies the
fresh reading requested by the release plan. Step 3 checks usage again before each lap.

## Reviewer reading

- For B3, follow `subject_scope`, `prior_lap` and `_review_selected` in
  `codex/scripts/amc_review.py`, then `Session.packet` and `_qualify` in
  `codex/scripts/amc_review_session.py`. Ordinary saved session keys retain their
  historical null slot. Both saved-lap readers accept earlier scope fields. New laps
  take the limit and deliverable from shared admission. Tests cover the committed answer
  granting exactly the next lap, a plain Claude lap with carried findings, historical
  sidecars, and a brief-branch fix under archive exclusion.
  [Readiness handover](../readiness-records/codex-handover.md) · [Receipt handover](../lap-past-limit/codex-handover.md) · [Marker handover](../reviewer-route-removal/codex-handover.md)
- For B4, follow `Controller.recover`, `Controller.question` and the stage branch-switch
  tool in `codex/scripts/amc_run.py`, and the record handling in
  `codex/scripts/amc_policy_adoption.py`. The controller uses its existing question
  envelopes. Tests in `codex/tests/test_review_readiness.py` exercise a saved Adopt
  answer through stale-lock recovery, a saved stage question, a Stop followed by a
  fresh question, file-scoped keep/stash, and copying the highest numbered phase's
  committed bytes in both branch directions. [One-policy handover](../one-policy/codex-handover.md)
- For the maintainer's decision, read the updated approval state and the dated addition
  to the Codex delivery closeout. B37 defers the native self-test for release 1.
  P7 qualification and owner acceptance remain open.
  [Plan state](../codex-usage-feedback/plan.md#review-and-approval-state) · [RC3 decision](../codex-usage-feedback/resumption-2026-11-16/delivery-closeout.md#rc3-release-decision-on-2026-11-20)

## Scope and step-2 bookkeeping

The handovers' step-1 requests are covered. Product changes are confined to `codex/`.
The release package and reinstall belong to step 6. The project trial and the deferred
native qualification were outside this session. No common change is requested.

The Codex suite passes only from `4435cb29`, which also carries B3’s “Review lap” changes in `host-codex.md` and the `_review_hash` rename in `ReadinessSessionStatus`.

Incremental `drift B4` and `drift B6` from `ccffab4b` both passed after the B3
implementation commit. The touch audit found these additions to declare at step 2:

- B3 · `codex/tests/test_deliverables.py` (DeliverableRuntime),
  `test_runtime.py` (Repo, ReviewFixes, FinalReviewFixes), and
  `test_shared_runtime.py` (SharedHost). The host guide and readiness-status test
  changes landed in the companion B4 commit.
- B4 · `codex/scripts/amc_host.py` (_boundary_items), `amc_policy_adoption.py`
  (new module), and `amc_run.py` (tool declaration and controller question, recovery,
  request, prompt and run paths). Tests also touch `codex/tests/test_review_readiness.py`
  (module, ControllerAdoption, ReadinessSessionStatus) and `test_runtime.py` (Controller).

The release plan assigns backlog touch updates and the independent adaptation review to
Claude in step 2. [Step 2](plan.md#step-2-check-and-review-codex-adaptation-claude)
