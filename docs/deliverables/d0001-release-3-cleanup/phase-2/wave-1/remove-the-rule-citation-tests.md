---
type: brief
summary: Delete class CharterCitations, whole, from the common and Claude test files; no other change.
phase: 2
wave: 1
model: sonnet
effort: low
depends_on: []
files: [common/tests/test_amc_check.py, claude/tests/test_host_layer.py]
test: "mkdir -p ~/Projects/amc-probes/b1 && TMPDIR=~/Projects/amc-probes/b1 python3 -m unittest discover -s common/tests && TMPDIR=~/Projects/amc-probes/b1 python3 -m unittest discover -s claude/tests; rc=$?; rm -rf ~/Projects/amc-probes/b1; if git grep -nE 'CharterCitations|cites no charter rule|cites unknown rules|_each_cited|key_existing_rules' -- common claude codex tools AGENTS.md CLAUDE.md; then rc=1; fi; exit $rc"
status: merged
---

# Remove the rule-citation tests

## Task

Delete `class CharterCitations` whole in `common/tests/test_amc_check.py` and in `claude/tests/test_host_layer.py`. Change nothing else except removing the then-unused `import re` in the common file.

## Context

- The spec removes both classes: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions`, "Rule ids". The lean charter (brief 5) numbers rules from 1 and no text cites ids, so these tests would fail it.
- `common/tests/test_amc_check.py:1410-1428`: `CharterCitations` has `test_plugin_files_cite_existing_rules` and `test_the_v12_rules_are_each_cited`. It is the last class before the `if __name__ == "__main__":` block; keep that block and two blank lines before it.
- `claude/tests/test_host_layer.py:273-301`: `CharterCitations` has `test_claude_files_cite_existing_rules`, `test_the_addendum_and_glossary_key_existing_rules` and `test_the_v12_rules_are_each_cited`. Same position before the `__main__` block.
- Delete the class with its docstring and every method. Delete no other test, helper or constant.
- After the delete, check `import re` in each file (common line 13, Claude line 12): remove it only if no other `re.` call is left. In `common/tests/test_amc_check.py` the only `re.` calls are in `CharterCitations` (lines 1414, 1418), so the import is left unused and must be removed. `claude/tests/test_host_layer.py` uses `re` elsewhere (lines 19, 28, 61 and others), so it keeps the import.
- Leftover check, in the `test` command after the suites: `git grep -nE` for `CharterCitations`, `cites no charter rule`, `cites unknown rules`, `_each_cited`, `key_existing_rules` over `common`, `claude`, `codex`, `tools`, `AGENTS.md`, `CLAUDE.md`. It must print nothing (`docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md` → `### Leftover checks`, brief 1).
- Ignore the baseline failure `StatusCommand.test_revision_tracks_head_independently_of_working_tree` if it appears (it needs a git checkout).
- `TMPDIR` under `~/Projects/amc-probes/`, removed after (`AGENTS.md` → `## Commands`). Weaken, skip or delete no test beyond these two classes.

## Tests that pin this behaviour

- `common/tests/test_amc_check.py`: `CharterCitations`, the thing being deleted (the plugin files cite existing charter rules).
- `claude/tests/test_host_layer.py`: `CharterCitations`, the thing being deleted (Claude files, addendum and glossary key existing rules).
- No other test reads this behaviour (the plan's simulations 1 and 2 broke only these classes in `common` and `claude`; `tools` none; Codex's one failure is in `codex/tests/test_host_layer.py`, not changed here).

## New names

none
