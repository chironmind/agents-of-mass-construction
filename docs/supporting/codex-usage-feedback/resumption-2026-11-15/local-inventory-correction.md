---
type: log
summary: Routine file inventory corrections for the already-approved Codex/shared deliverable implementation.
---

# Implementation inventory

Authority remains the approved plan P3/P4/P6/P7 and `codex-first-decision.md`;
the owner's current instruction is “Ok, let's proceed”. This is an implementation
record, not a fabricated new owner approval or a review-budget reset.

The approved behavior requires these file inventory corrections:

- P3 fixture hook is `common/tests/fixture_host/scripts/amc_host.py`, because the
  real loader loads `scripts/amc_host.py`; the original row omitted `scripts/`.
- P4 includes `codex/scripts/amc_questions.py` and `amc_review_session.py`.
  These were introduced by preceding approved work after the original inventory;
  their pending scope, historical ledger and session paths need the same ID binding.
- P4's focused lifecycle tests are in `codex/tests/test_deliverables.py` rather
  than enlarging every older runtime test module. Existing integration tests are
  retained; the new local transition contract test explicitly uses hook fixtures.
- The earlier `readiness-inventory-correction.md` covers the shared readiness
  resolver. Its nested deferral regression uses the existing readiness test helper.

No new feature, host ownership, reviewer allocation, release, installation or
hosting scope is added. The plan's protected wording was applied only to common
and Codex; reverse-applicability verifies it matches the exact approved patch.
