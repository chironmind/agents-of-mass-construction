---
type: log
summary: Pre-review gate of phase-1/wave-4/merge-the-committed-checks-into-one: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-1/wave-4/merge-the-committed-checks-into-one

## Round 1 (full)

- Checked: `d68082ea`
- Send-backs: 0 of 2, revision: draft
- Before the round: the builder's commit is `4c702db1`. The brief's `test`, as it was approved, exited 1 there and on the phase branch before the change (two test files do not load by dotted module name; `supporting/issue-candidates.md`, C15). The field was corrected as a RULE-16 small correction (`bbd69445`) and rechecked in round 6 of the brief's own gate (`supporting/gates/phase-1/brief/merge-the-committed-checks-into-one.md`). The phase branch was then merged into the worktree (`d68082ea`, "merge phase 1 before the gate"), which brought in only the corrected brief and records, so the gate reads the brief as it now stands.
- Commands (orchestrator, in the worktree at `d68082ea`, all pass): the brief's `test`, exactly as written (31, 101, 19 and 8 tests; 61 entries, 0 errors); `python3 -m unittest discover -s common/tests` (157 tests); `python3 -m unittest discover -s claude/tests` (67 tests); `python3 -m unittest discover -s tools` (33 tests); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-1 --repo <worktree>` (ok). The suites ran with `TMPDIR` under `~/Projects/amc-probes/`, removed after.
- The paths in the reply below are relative to the change's worktree, `.git/amc-worktrees/d0001/phase-1-merge-the-committed-checks-into-one`, as the checker's task named them. Its `read:` line holds every path of the task's `Must read:`.
- Disposition (orchestrator, 2026-11-23): G1-1 is blocking, as the checker tagged it: a refusal that worked before the change no longer happens, and the brief orders no behaviour change. The session read the one hunk it names and confirms the code path: before the change `_review` raised "Triage review identity changed" whenever the ref's `sha256` differed from the review's hash, a null included; now `digest is not None and digest != current` lets a null `sha256` through, and `triage`'s shape check accepts any value under that key. It goes to a fresh builder in the same worktree, word for word, then round 2 as a recheck.

read: docs/deliverables/d0001-release-3-cleanup/phase-1/wave-4/merge-the-committed-checks-into-one.md, docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, docs/deliverables/d0001-release-3-cleanup/spec.md, docs/GLOSSARY.md, diff, common/scripts/amc_check.py, common/scripts/amc_context.py, common/scripts/amc_readiness.py, common/tests/test_amc_check.py, common/tests/test_readiness.py

What I checked:
- Scope (1): `committed(src, path)` and `NotCommitted(CheckError)` are in `amc_check.py` as the brief's `## New names` says. The four sites call it, and nothing else changed.
- Four sites (2): I compared old and new paths line by line. Refusals, texts, error types and their order are unchanged at `_bound_review_record` (hash check first), `_saved`, `Lifecycle.decision` and `issue_provenance`.
  - `decision` keeps the HEAD read first and the bare working-copy read for its `OSError`.
  - Missing at HEAD, missing in the working copy, changed since commit and outside the supporting folder all give the same results as before.
  - `issue_provenance` now catches any `CheckError` and decodes the bytes. It gives the same text for every refusal, as the brief says.
- `_review` (2): the shape check moved into `triage` correctly, and `effective` calls `_review(core, src, review_path)` as the brief says. One regression comes with the new `digest=None` default: G1-1 below.
- Tests (3): no test is weakened, skipped or deleted; the test files have additions only. All five `CommittedBytes` tests fail without `committed` and pin what the brief lists. `test_a_triage_review_ref_without_its_hash_is_refused` is in the brief's `## Tests that pin this behaviour` and `## New names`. It pins the shape check that moved from `_review` to `triage`, so it is a regression guard that also passes on the old code. I raise no note on it, but it does not cover a `null` hash (G1-1).
- Leftover check (4): I ran the brief's `-F` searches over `common/scripts`. The only hits are `committed`'s own HEAD read (`amc_check.py:1073`) and `_review`'s hash check (`amc_readiness.py:58`). `HEAD:{record}`, `read_bytes() != raw` and `'sha256': core._review_hash` have no hits. The wide search shows only Codex's three `check.Source(root, 'HEAD')` lines (`codex/scripts/amc_policy_adoption.py:121, 131, 180`), which the brief lets stay. `codex/` is untouched by the diff. I ran the wide search with the glob `docs/*.md` rather than "less `docs/supporting`", because my task forbids naming that folder.
- Names (5): the new names match the brief and the glossary. I found no orphaned code, dead parameter or stale docstring.

notes:
G1-1 [blocking] common/scripts/amc_readiness.py:56 — The new `_review(core, src, path, digest=None)` treats `digest=None` as "no identity check". `triage` (line 131) passes `ref['sha256']`, and the shape check at line 129 accepts any value for that key. A committed triage whose `review` ref is `{"path": P, "sha256": null}` therefore skips "Triage review identity changed". The old code refused it, because `None != digest`. Consequence: a triage with a null hash is accepted as bound to the lap, though it binds no hash. The unchanged-since-commit check and the finding-id checks still apply. This regresses a previously working refusal, which the brief says must not change. Evidence: `code path` (`triage` line 131 → `_review` line 56); not reproduced. Origin: regression, new in 4c702db1; before this commit the identity check ran for every triage ref. Remedy: make "no digest given" distinct from a null `sha256`. Either use a sentinel default in `_review`, or have `triage` refuse a non-string `ref['sha256']` with "Triage needs a bound review record". Add a test to `common/tests/test_readiness.py` for a `sha256: null` ref, which must be refused. That test would fail on the current code.

## Round 2 (recheck)

- Checked: `d291cba0`
- Send-backs: 1 of 2, revision: draft
- Sent back: G1-1, word for word, to a fresh builder in the same worktree, after the phase branch was merged into it (`f1ece6ff`, "merge phase 1 before fix"). Its fix is `d291cba0`: `_review`'s default is now a sentinel, `_UNBOUND`, so a null `sha256` reaches the comparison and is refused with "Triage review identity changed", as before the change; and a new test, `test_a_triage_review_ref_with_a_null_hash_is_refused`. By the builder's report the test failed at `f1ece6ff` with "AssertionError: CheckError not raised" and passes after the fix, and it also passes on the phase branch's `amc_readiness.py`, the code before the change. The builder did not take the note's other remedy, which would have given a null hash a different text than the old code did.
- Commands (orchestrator, in the worktree at `d291cba0`, all pass): the brief's `test`, exactly as written (32, 101, 19 and 8 tests; 61 entries, 0 errors); `python3 -m unittest discover -s common/tests` (158 tests); `python3 -m unittest discover -s claude/tests` (67 tests); `python3 -m unittest discover -s tools` (33 tests); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-1 --repo <worktree>` (ok). The suites ran with `TMPDIR` under `~/Projects/amc-probes/`, removed after.
- Diff given to the checker: `git -C <worktree> diff d68082ea..HEAD -- common/scripts/amc_check.py common/scripts/amc_readiness.py common/scripts/amc_context.py common/tests/test_readiness.py common/tests/test_amc_check.py common/tests/test_deliverables.py claude/tests/test_takeover.py` (the brief's `files`): two files, 17 insertions and 4 deletions.
- Disposition (orchestrator, 2026-11-23): the checker finds G1-1 resolved and raises no new note. No note is open, and every command passes: the gate passes. The review lap reads the whole change, the fix included.

G1-1: resolved. `_review` now uses the `_UNBOUND` sentinel. A null `sha256` reaches `digest != current` and raises 'Triage review identity changed', the same type and text as the old code. The other inputs are unchanged. The shape check still refuses a missing or extra key. A wrong hash is refused and a right hash passes. `effective` (line 216) passes no digest and gets the sentinel, so it skips the check as before. The only other caller is `triage` (line 135), which always passes `ref['sha256']`.

1. G1-1 settled, as above.
2. The new test writes a committed triage whose `review` is `{path, sha256: None}`. That passes the shape check, so it exercises the null hash. It expects 'Triage review identity changed'. Without the fix `digest=None` skips the check, which matches the builder's `CheckError not raised` result. The test is not redundant with the "ref without its hash" test, which fails at the shape check.
3. The diff adds the test and the sentinel. It weakens no test, and I found no dead parameter or orphaned code. The docstring is true: "a null DIGEST never does" hash-match.

read: diff

pass
