---
type: log
summary: Pre-review gate of phase-1/wave-2/close-the-review-bypass-and-drop-unused-options: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-1/wave-2/close-the-review-bypass-and-drop-unused-options

## Round 1 (full)

- Checked: `0f36379c`
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `0f36379c`, all pass): the brief's `test` (96 and 6 tests; 61 entries, 0 errors); `python3 -m unittest discover -s common/tests` (154 tests); `python3 -m unittest discover -s claude/tests` (66 tests); `python3 -m unittest discover -s tools` (33 tests); `claude plugin validate claude` (passed with warnings); `python3 tools/backlog.py check` (61 entries, 0 errors); `diff` against `amc/d0001/phase-1` (ok).
- W, in the reply below, is the change's worktree, `.git/amc-worktrees/d0001/phase-1-close-the-review-bypass-and-drop-unused-options`, as the checker's task named it.

read: docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/close-the-review-bypass-and-drop-unused-options.md, docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, docs/deliverables/d0001-release-3-cleanup/spec.md, docs/GLOSSARY.md, diff, common/reference/readiness.md, common/scripts/amc_check.py, common/tests/test_amc_check.py (all under W)

I raised no notes. I checked the following by reading the code and running read-only `git grep`. I did not rerun any test.

- **Production code (`amc_check.py`):**
  - `cmd_review` now always runs `review_location`, the context check, the `lap-N.md` name check and `review_admission`. The dedent is correct.
  - The `deliverables` command is gone: its handler, its parser and its entry in the `commands` table. `deliverable_states` and status's `deliverables` key remain, as the brief says.
  - `context --deliverable` is gone, and `deliverable_context(deliverable=)` and `Source(deliverable=)` remain.
  - `--reviewer`, `--reviewer-session`, `--codex-session` and their two checks are gone. `--reviewed` and `REVIEWERS` remain, and `REVIEWERS` is still read by `validate_meta`.
  - The scope keys `authorizations`, `split` and `source_revision` are out of `validate_review_scope`, and its comment is cut to the last sentence. The `review_source` branch is out of `render_lap`.
  - The `readiness --review` help and `readiness.md` line 103 are reworded, and the new text adds no "legacy".
- **Tests:**
  - `ReviewCommand` is now a `GitRepo` with `adopt()` in `setUp`, and each lap goes to `docs/supporting/reviews/spec/lap-N.md`. `POLICY_RECORD` and `GitRepo` moved above it, and `LapPastTheLimit` and `LapNeedsThePolicy` still reach `ReviewCommand.META`.
  - The committed prior laps carry `lap: N` and a verdict, and the tests that run laps in a row commit between them.
  - The `--previous` check for lap 1 now runs first, in a ledger with no committed lap, and asserts the message "--previous must not be given for lap 1". The old case was moved, not dropped.
  - Only the two mismatch cases for the removed options were deleted.
  - Expected values are unchanged.
  - The out-of-ledger test would fail on the old code, which skipped admission and wrote the file.
  - `deliverables` and `context --deliverable` are asserted to raise `SystemExit` with code 2, and plain `context` is asserted to still print.
  - The renamed `ReviewRecords` test asserts that each of the three old scope keys is refused with 'subject/lap budget'.
- **Leftover check:** every name in the brief's list returns only what the brief allows. In `common`, `authorizations` and `source_revision` remain only in the refused-key lines of the `ReviewRecords` test, plus `_split_source_revision` in `docs/BACKLOG.md:127`. In `codex/`, only its own receipt file, its sites' `source_revision` and `host-codex.md:166` remain. No other hit exists for `deliverables`, `--deliverable`, `--reviewer`, `--codex-session` or `pre-v1`.

pass
