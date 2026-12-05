---
type: log
summary: Codex handoff 2 for phase 3 (fixture adoption records): what Codex removes in codex/ now that review-admit needs no adoption record, with its checkable end and what stays.
---

# Codex handoff 2

Measured at `d4009f9a` (phase 3 base after Codex's first change). Every count and line below was
re-measured there. Line numbers that moved from the plan are named. Work from this file, not from
the plan.

## 1. Start condition

- Codex starts only when every Claude brief of waves 1 to 3 (row 8 included) has merged to
  `amc/d0001/phase-3`, no Claude brief is building and `git status` is clean.
- Claude's wave 4 starts only when Codex's change is committed on that branch, meets the end below
  and `git status` is clean.
- Codex writes only in `codex/` and its own `docs/supporting/<work>/` folders.

## 2. Why

Handoff 1 kept fixtures that commit an adoption record, because `review-admit` refused a project
with none until row 8 landed. Row 8 removed that check from `common/scripts/amc_check.py`
(`review_admission`). Now `review-admit` with no `docs/supporting/review-policy.md` returns
`{"subject": "spec", "lap": 1, "limit": 5}`, so the fixtures are dead weight.

## 3. The one checkable end

Complete when S4 returns nothing and `python3 -m unittest discover -s codex/tests` passes at
Codex's commit, committed on `amc/d0001/phase-3` with `git status` clean. S3 and S2 (below) over
`codex/` still return nothing, as after Codex's first change.

- S4 `git grep -n -E "review-policy\.md|\.adopt\(\)|def adopt\(self\)|release-readiness-v1|amc-review-policy" -- codex`
  S4: 16 lines in 8 files now. After: 0.
- S3 `git grep -n -E "check\.(readiness_adoption|review_readiness|POLICY_PATH|_review_hash)\b" -- codex`
  S3: 0 lines now and after.
- S2 over `codex/`, with `<names>` the names row 8 removed from `common/scripts/amc_check.py`
  (`POLICY_PATH POLICY ROW NEEDS ORIGINS _UNBOUND readiness_adoption readiness_triage
  readiness_known_issue readiness_effective review_readiness cmd_readiness _review_hash
  _bound_review_record _saved_review_text gate_complete effective_verdict deferred_findings
  accepted_findings resolved_findings not_re_reviewed POLICY_RECORD LapNeedsThePolicy`, joined with
  `|`, and the prefix alternative `_readiness_[[:alnum:]_]*`, so a complete prefixed identifier
  matches):
  `git grep -n -E "\b(check|amc_core)\.(<names>)\b|from amc_core import .*\b(<names>)\b" -- codex`
  S2: 0 lines now and after. Codex's own `POLICY` is not a hit.

## 4. What Codex removes (the 16 lines)

Each test keeps its other steps. `adopt` also committed: a test that relied on that commit needs its
own. Codex's plan judges this.

- `codex/tests/test_runtime.py:45-49` (`def adopt`: writes `docs/supporting/review-policy.md`, then
  `self.commit()` at `:50`) and its 3 calls (`:52` in `spec()`, `:380`, `:463`; the last two moved
  from `:312` and `:395`).
- The other 6 calls to `.adopt()` (9 calls in 7 files in all):
  - `codex/tests/test_deliverables.py:20` (the `review-policy.md` existence check and the call, in
    `spec_for`)
  - `codex/tests/test_iteration.py:608` (moved from `:610`)
  - `codex/tests/test_review_budget.py:31`
  - `codex/tests/test_review_policy.py:157`
  - `codex/tests/test_review_sessions.py:122`
  - `codex/tests/test_shared_runtime.py:76`
- `codex/scripts/amc_review_session.py:574-577` (the continuity fixture's `review-policy.md`,
  written before `value.txt`; moved from `:584-587`).

The 16 lines of S4: `amc_review_session.py:574, 575, 577`; `test_deliverables.py:20`;
`test_iteration.py:608`; `test_review_budget.py:31`; `test_review_policy.py:157`;
`test_review_sessions.py:122`; `test_runtime.py:45, 46, 47, 49, 52, 380, 463`;
`test_shared_runtime.py:76`.

## 5. What stays

- `docs/supporting/review-policy.md` (release 2 reads it while it runs).
- `review_policy`'s `select`, `receipt`, `policy_hash`, `_Core` and `Lifecycle` (phase
  `reviewer-and-deliverables`).
- A test that pins `review-admit`'s lap numbers, `limit` or scope keeps its assertions.

If Codex finds a count or line that differs, or cannot finish a part, it says so in `unsettled`
when it hands back.
