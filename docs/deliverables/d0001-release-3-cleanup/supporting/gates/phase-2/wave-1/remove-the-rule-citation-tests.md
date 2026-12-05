---
type: log
summary: Pre-review gate of phase-2/wave-1/remove-the-rule-citation-tests: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-2/wave-1/remove-the-rule-citation-tests

## Round 1 (full)

- Checked: `c8c54403`
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `c8c54403`, all pass): the brief's `test`, exactly as written (156 and 64 tests; the leftover grep finds nothing); `python3 -m unittest discover -s common/tests` (156 tests); `python3 -m unittest discover -s claude/tests` (64 tests); `python3 -m unittest discover -s tools` (33 tests); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-2 --repo <worktree>` (ok). The suites ran with `TMPDIR` under `~/Projects/amc-probes/`, removed after.
- The paths in the reply below are relative to the change's worktree, `.git/amc-worktrees/d0001/phase-2-remove-the-rule-citation-tests`, as the checker's task named them. Its `read:` line holds every path of the task's `Must read:`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-the-rule-citation-tests.md, docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, docs/deliverables/d0001-release-3-cleanup/spec.md, AGENTS.md, CLAUDE.md, ~/Projects/amc/docs/GLOSSARY.md, diff, common/tests/test_amc_check.py, claude/tests/test_host_layer.py

The diff matches the brief and I have no notes.
- Both `CharterCitations` classes are removed whole, with their docstrings and every method. The `__main__` block and two blank lines before it stay in each file.
- `import re` is removed in `common/tests/test_amc_check.py`, where no other `re.` call remains. It stays in `claude/tests/test_host_layer.py`, which still uses `re` at many other lines.
- No other test, helper or constant is touched. The Claude file's `ADDENDUM` and the RULE-id strings pinned by other tests are unchanged, as the plan leaves them to briefs 5 and 8.
- The leftover `git grep` for `CharterCitations`, `cites no charter rule`, `cites unknown rules`, `_each_cited` and `key_existing_rules` over `common`, `claude`, `codex`, `tools`, `AGENTS.md` and `CLAUDE.md` returns nothing in the worktree.

pass
