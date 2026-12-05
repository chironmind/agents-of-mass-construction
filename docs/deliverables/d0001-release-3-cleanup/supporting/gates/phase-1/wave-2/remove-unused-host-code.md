---
type: log
summary: Pre-review gate of phase-1/wave-2/remove-unused-host-code: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-1/wave-2/remove-unused-host-code

## Round 1 (full)

- Checked: `519cc527`
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `519cc527`, all pass): the brief's `test` (27, 8 and 24 tests; 61 entries, 0 errors); `python3 -m unittest discover -s common/tests` (152 tests); `python3 -m unittest discover -s claude/tests` (67 tests); `python3 -m unittest discover -s tools` (33 tests); `claude plugin validate claude` (passed with warnings); `python3 tools/backlog.py check` (61 entries, 0 errors); `diff` against `amc/d0001/phase-1` (ok).

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-1-remove-unused-host-code/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/remove-unused-host-code.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-1-remove-unused-host-code/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-1-remove-unused-host-code/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-1-remove-unused-host-code/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-1-remove-unused-host-code/claude/AGENTS.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-1-remove-unused-host-code/claude/reference/host-claude.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-1-remove-unused-host-code/claude/scripts/amc_host.py, ~/Projects/amc/.git/amc-worktrees/d0001/phase-1-remove-unused-host-code/claude/tests/test_host_layer.py, ~/Projects/amc/.git/amc-worktrees/d0001/phase-1-remove-unused-host-code/claude/tests/test_takeover.py, ~/Projects/amc/.git/amc-worktrees/d0001/phase-1-remove-unused-host-code/claude/tests/test_usage.py

pass

## Round 2 (recheck)

- Checked: `5e6b9bf9`
- Send-backs: 0 of 2, revision: fix of candidate C12 (the owner's standing answer that minor findings are fixed now)
- Commands (orchestrator, in the worktree at `5e6b9bf9`, all pass): the brief's `test` (27, 8 and 24 tests; 61 entries, 0 errors); `python3 -m unittest discover -s common/tests` (154 tests); `python3 -m unittest discover -s claude/tests` (67 tests); `python3 -m unittest discover -s tools` (33 tests); `claude plugin validate claude` (passed with warnings); `python3 tools/backlog.py check` (61 entries, 0 errors); `diff` against `amc/d0001/phase-1` (ok).
- Why a second round after the merge: the change merged into the phase branch in `081b033c` after round 1 and lap 1. C12 (`supporting/issue-candidates.md`) was reported afterwards by the approval brief's writer and confirmed by the orchestrator, who classed it minor. The brief's worktree was made again from the phase branch at `e6c1d3e7`, and a fresh builder fixed C12 there in `5e6b9bf9` (one line removed from `claude/tests/test_usage.py`).
- The open note given to the checker, word for word: C12 [minor] — candidate issue: Boundary test repeats one assertion; no trigger, a redundant line in `claude/tests/test_usage.py`; code path; new functionality; none needed — `claude/tests/test_usage.py` (`Boundary`) — not a defect, covered by the owner's standing word that minor findings are fixed now — worth fixing at the next edit of that test.
- The diff given: `git diff e6c1d3e7..HEAD` over the brief's six files. `e6c1d3e7` is the worktree's revision before the fix, not round 1's `519cc527`: the brief merged between the two rounds.

The diff removes the duplicated `self.assertEqual(self.pending(), pending)` line in `Boundary.test_brief_markers_and_worktrees` (`claude/tests/test_usage.py`). One assertion remains and nothing else changed, so C12 is resolved. I found no new note.

pass
