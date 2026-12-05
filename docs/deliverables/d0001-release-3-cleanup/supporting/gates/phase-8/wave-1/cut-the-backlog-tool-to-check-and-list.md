---
type: log
summary: Pre-review gate of phase-8/wave-1/cut-the-backlog-tool-to-check-and-list: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: 170da3e4
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `170da3e4`, all pass): the `test` of the brief, whole; the five checks of the spec; `amc_check.py diff <brief> --base amc/d0001/phase-8 --repo <worktree>` (ok).
- The report of the builder: one commit, `170da3e4`, `unsettled: none`, no candidate issue. It said the `tools` test run printed three usage errors from a test of another script and still ended OK, and that `claude plugin validate claude` passed with warnings (no author, README, LICENSE or icon).
- Disposition (orchestrator, 2026-11-30): complete, pass. The `read:` line of the reply holds every path of the `Must read:` of the task. No note, so nothing is fixed, deferred or accepted. Lap 1 is next.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-cut-the-backlog-tool-to-check-and-list/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-1/cut-the-backlog-tool-to-check-and-list.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-cut-the-backlog-tool-to-check-and-list/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-cut-the-backlog-tool-to-check-and-list/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-cut-the-backlog-tool-to-check-and-list/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-cut-the-backlog-tool-to-check-and-list/tools/backlog.py, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-cut-the-backlog-tool-to-check-and-list/tools/test_backlog.py

The change matches the brief and I have no notes. I read the cut tools/backlog.py and tools/test_backlog.py whole, and listed the removed tests from the diff against the phase branch.

tools/backlog.py:
- It keeps only `check` and `list [--all]`.
- FIELDS and SUBSECTIONS have lost their tracking names.
- `ast`, `subprocess`, NONE, EMPTY_TREE and HUNK are gone.
- `main` has only the two sub-parsers, so any other command exits 2 through argparse.
- The FileNotFoundError message and its exit 2 are kept.
- The docstring names the two commands and points to AGENTS.md -> "## Backlog".
- I added no new test, guard or fallback.

Removed tests. Each one belonged to a removed command, field or section:
- SectionKeys, 7 tests: the section keys.
- Overlaps, 4 tests: `overlaps`.
- Commits, 4 tests: `commits`.
- Drift, 1 test: `drift`.
- Touched, 2 tests: `touched`.
- Show, 2 tests: `show`.
- Check.test_a_touches_item_naming_a_missing_section_or_file_passes_check: the Touches section.

Three tests were edited, not removed:
- test_status_needs_plan_approval_and_commits is renamed test_a_planned_status_needs_a_plan and keeps the B1 case ("plan required"). The cases it dropped were the Approved at and Commits ones, which the brief removes.
- test_missing_field_and_bad_values_are_errors now removes the `Plan` line and expects "Plan missing".
- test_every_check_error_names_its_entry_and_problem loses only the `commits='nope'` case.

Kept unchanged: the other 9 Check tests, List.test_order_by_priority_and_closed_only_with_all, Repo and HEAD. The entry() helper lost its approved, commits and touches parameters and their lines, as the brief says. No test for `check` or `list` was weakened.

Imports in the test file: every one that remains has a user. `subprocess` stays for Repo.git.

pass

## Round 2 (recheck)

- Checked: 2f2eee06
- Send-backs: 0 of 2, revision: fix of lap 1 (L1-1, minor)
- Before the fix the phase branch was merged over the change (`ff343cdc`, "merge phase 8 before fix"). The fix is one commit, `2f2eee06`, by a fresh builder given L1-1 word for word: the two lines `if __name__ == '__main__':` and `unittest.main()` are back at the end of `tools/test_backlog.py`. Its fix evidence: before, at `ff343cdc`, `python3 -B tools/test_backlog.py` printed nothing and exited 0; after, it ran 11 tests and ended OK. `unsettled: none`, no candidate issue.
- Commands (orchestrator, in the worktree at `2f2eee06`, all pass): the `test` of the brief, whole; the five checks of the spec; `amc_check.py diff <brief> --base amc/d0001/phase-8 --repo <worktree>` (ok).
- The recheck was given L1-1 word for word and the diff `git diff 170da3e4..HEAD -- tools/backlog.py tools/test_backlog.py`.
- Disposition (orchestrator, 2026-11-30): pass. L1-1 is settled by the checker, which ran the file itself (11 tests, OK) and found nothing in the diff beyond the finding. Nothing is deferred or accepted. Lap 2 reviews the fix.

L1-1 is settled. The fix diff (170da3e4..HEAD, restricted to the two files) adds only the `if __name__ == '__main__': unittest.main()` block at the end of `~/Projects/amc/.git/amc-worktrees/d0001/phase-8-cut-the-backlog-tool-to-check-and-list/tools/test_backlog.py`. It matches the file's pre-change ending at 9aaea3bc. I ran `python3 -B tools/test_backlog.py` from the worktree root with the TMPDIR set. It ran 11 tests and ended OK. The diff changes nothing in `tools/backlog.py` and nothing else beyond the finding.

L1-1 [minor] resolved

pass
