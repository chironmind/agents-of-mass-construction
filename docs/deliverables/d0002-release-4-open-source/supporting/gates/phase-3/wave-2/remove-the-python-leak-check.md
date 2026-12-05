---
type: log
summary: "Pre-review gate of phase-3/wave-2/remove-the-python-leak-check: each round's checker notes, word for word."
---

## Round 1 (full)

- Checked: 3b315c5f
- Send-backs: 0 of 2, revision: draft (the builder's commit c58a0b50, then a merge of the phase branch bringing the brief's small correction of its known-issues counts, daa1788c, and the blank line before the newline-path entry, 24fb42fd)
- Commands before the checker, in the worktree: the brief's `test` (whole, as corrected; it holds no removal), the spec's six `checks` and `amc_check.py diff` against `amc/d0002/phase-3`, all ok (whole repo: `leak check: 0 hits; run-time names: read`); suites ran with `TMPDIR` under `~/Projects/amc-probes/` and `PYTHONDONTWRITEBYTECODE=1`. Before the correction, the builder's run of the brief's `test` failed on the stale counts only.

read: docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/remove-the-python-leak-check.md, docs/deliverables/d0002-release-4-open-source/phase-3/plan.md, docs/GLOSSARY.md, .github/workflows/ci.yml, docs/KNOWN-ISSUES.md, diff

I found no notes.

- Deleted files: the diff deletes `tools/leak_check.py`, `tools/test_leak_check.py` and `tools/test_leak_rewrite.py`.
- `ci.yml`: the only changed line is `run: python3 tools/leak_check.py` to `run: bash tools/leak-check.sh`. The file is still 46 lines, and the step keeps its `if: ${{ !cancelled() }}` line.
- `KNOWN-ISSUES.md`: the diff removes exactly the four C11 to C14 entries, with a blank line after each. The seven other entries remain, including C6 and the newline-path entry. The file went from 28 to 20 lines, with one blank line between entries and no doubled or missing one.
- Leftovers: `git grep -n -e leak_check.py -e test_leak_check -e test_leak_rewrite -e leak-check-labels` finds hits only in `docs/GLOSSARY.md` and `docs/deliverables/`, as the plan allows. A wider `git grep -l leak_check` outside those two finds nothing.
- Test against an undone change: the test would fail if the change were undone. Restoring the three files trips the existence loop. Restoring the old CI command trips the `leak_check` count and the new-run-line check. Restoring any of the four entries trips the entry strings, the count of 7, the line count of 20 or the `leak_check` check on the known-issues file.

pass
