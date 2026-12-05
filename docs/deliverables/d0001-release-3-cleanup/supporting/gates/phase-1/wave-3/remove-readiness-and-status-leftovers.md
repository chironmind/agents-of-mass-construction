---
type: log
summary: Pre-review gate of phase-1/wave-3/remove-readiness-and-status-leftovers: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-1/wave-3/remove-readiness-and-status-leftovers

## Round 1 (full)

- Checked: `6095ce6f`
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `6095ce6f`, all pass): the brief's `test`, exactly as written (30, 96, 19 and 6 tests; 61 entries, 0 errors); `python3 -m unittest discover -s common/tests` (151 tests); `python3 -m unittest discover -s claude/tests` (67 tests); `python3 -m unittest discover -s tools` (33 tests); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-1 --repo <worktree>` (ok). The suites ran with `TMPDIR` under `~/Projects/amc-probes/`, removed after.
- The paths in the reply below are relative to the change's worktree, `.git/amc-worktrees/d0001/phase-1-remove-readiness-and-status-leftovers`, as the checker's task named them. Its `read:` line holds every path of the task's `Must read:`.
- Disposition (orchestrator): G1-1 is minor and is fixed now, by the owner's standing word that every minor finding on this deliverable's own changes is fixed (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`). It goes to a fresh builder in the same worktree, word for word, then round 2 as a recheck.

read: docs/deliverables/d0001-release-3-cleanup/phase-1/wave-3/remove-readiness-and-status-leftovers.md, docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, docs/deliverables/d0001-release-3-cleanup/spec.md, docs/deliverables/d0001-release-3-cleanup/phase-1/codex-handoff-1.md, docs/GLOSSARY.md, diff, common/reference/readiness.md, common/scripts/amc_check.py, common/scripts/amc_context.py, common/scripts/amc_readiness.py, common/tests/test_readiness.py

The change matches the brief on every point I checked.
- Removals: S6, S7, S10 and S12 are removed as the brief describes. The `_saved_review_json` deletion leaves no caller.
- Tests: the three settlement tests are dropped and the older-fields test is renamed. Every other test is kept, and the older-fields test still asserts the `fix_commit` and `note` refusals.
- Leftover check: I re-ran its searches. Every remaining hit is one the brief allows: Codex's own `DECISIONS` and `evidence=`, the reviewer-reply `'evidence': '` entries, `import base64` in `start`, `_resume` and `_abandon`, and the older-field names in the one refused row at `test_readiness.py:261-262`. `hasattr` has no hit in `amc_context.py`.

One note, a stale docstring.

notes:
G1-1 [minor] common/tests/test_readiness.py:383 — The `ResolutionLifecycle` docstring still says "what a settlement saved earlier still counts for". The change deleted the only two tests that exercised settlements, so it now describes behaviour that no longer exists. It does not match `-w settlements`, so the leftover check misses it. Trigger: a reader of the test file. Consequence: the docstring misleads about what the class pins. Evidence: code path, since the class holds only `test_line_removed_by_a_later_commit_needs_no_proof` and `test_deferral_never_listed_is_not_settled`. Origin: new in this work, left behind by the S10 test removal. — Reword it to describe only what a removed known-issues line means, dropping the settlement clause.

## Round 2 (recheck)

- Checked: `f9b448af`
- Send-backs: 1 of 2, revision: draft
- Sent back: G1-1, word for word, to a fresh builder in the same worktree, after the phase branch was merged into it (`c3585db3`, "merge phase 1 before fix"). Its fix is `f9b448af`, one line in `common/tests/test_readiness.py`. Its first final message held only the word "placeholder"; continued once, as the build's "Report" step says, it gave its report with every line.
- Commands (orchestrator, in the worktree at `f9b448af`, all pass): the brief's `test`, exactly as written (30, 96, 19 and 6 tests; 61 entries, 0 errors); `python3 -m unittest discover -s common/tests` (151 tests); `python3 -m unittest discover -s claude/tests` (67 tests); `python3 -m unittest discover -s tools` (33 tests); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-1 --repo <worktree>` (ok). The suites ran with `TMPDIR` under `~/Projects/amc-probes/`, removed after.
- Diff given to the checker: `git -C <worktree> diff 6095ce6f..HEAD -- common/scripts/amc_check.py common/scripts/amc_readiness.py common/scripts/amc_context.py common/tests/test_readiness.py common/tests/test_amc_check.py common/reference/readiness.md` (the brief's `files`).

The diff changes one line, the `ResolutionLifecycle` docstring in `common/tests/test_readiness.py`. It now reads "What a removed known-issues line means." and the settlement clause is gone, so G1-1 is settled. The diff adds no new note.

notes:
G1-1 [minor] resolved
