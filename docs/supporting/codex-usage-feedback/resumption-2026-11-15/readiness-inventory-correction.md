---
type: supporting
summary: Necessary P3 inventory correction for readiness code added after the approved lifecycle plan; no behavior or authority expansion.
status: prepared
---

# P3 readiness integration inventory

Before P3 implementation, add these existing files to its execution inventory in
`../plan.md`, alongside the already listed common checker and lifecycle tests:

- `common/scripts/amc_readiness.py`
- `common/tests/test_readiness.py`

They were introduced by the subsequently approved readiness work. This note does not
edit the plan or those files. It records a routine integration correction within P3's
approved responsibility to resolve shared review/decision/issue paths through C1.

Required adaptation is limited to the existing readiness behavior:

- `_checked_resolution` must use the pinned authoritative deliverable context instead
  of assuming `docs/spec.md`; retain the affected-scope/check binding through
  `_split_requirements` and the recorded source commit.
- Settlement subject derivation currently using `core.REVIEW_ROOT` must identify the
  resolved review root and preserve historical subject identity and decision provenance.
- `docs/supporting/review-policy.md` remains the project adoption record, and
  `docs/KNOWN-ISSUES.md` remains the project list linking actual scoped provenance.
  Do not duplicate policy adoption per deliverable or reinterpret historical reviews.
- Extend the existing readiness evidence to legacy and nested contexts using P3's
  lifecycle fixtures, retaining blocker/minor classification, explicit acceptance,
  checked-resolution evidence and required-check behavior.

No change to readiness policy, review budgets, provider selection, protected-file
ownership or approval semantics is proposed. Existing tests stay in place. No tests
were run during this proposal preparation.
