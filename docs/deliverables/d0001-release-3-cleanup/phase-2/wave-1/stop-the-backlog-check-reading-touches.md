---
type: brief
summary: Remove the Touches check from tools/backlog.py (_check_touches, its call, sections_of) and its tests, add a test that a missing Touches section passes check; Touches stay parsed for overlaps, drift, commits, touched.
phase: 2
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [tools/backlog.py, tools/test_backlog.py]
test: "mkdir -p ~/Projects/amc-probes/p2b2 && TMPDIR=~/Projects/amc-probes/p2b2 python3 -m unittest discover -s tools && python3 tools/backlog.py check && ! git grep -nE '_check_touches|sections_of|.Touches. has no item|touch file' -- common claude codex tools AGENTS.md CLAUDE.md; rc=$?; rm -rf ~/Projects/amc-probes/p2b2; exit $rc"
status: merged
---

# Stop the backlog check reading Touches

## Task

Make `python3 tools/backlog.py check` stop validating Touches, so it keeps passing when a later phase renames a heading or file a Touches line names. Delete the check and its tests; add one test for the new behaviour.

## Context

- Decision: the owner stopped the Touches check at the phase 2 plan stop (`docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md` → `### The Touches decision (owner, at this stop)`; spec → `## Decisions` → "Rule ids"). Touches stay as written, unchecked, until phase `backlog-and-records` removes them.
- `tools/backlog.py`: delete `_check_touches` (412-441, a function; it reads each Touches item of an entry and reports a missing file or section, a bad line, an empty Touches) and its call in `check` (380, `_check_touches(root, e, err, revs)`). Delete `sections_of` (158-162): only `_check_touches` calls it (verify with `grep -n sections_of tools/backlog.py`).
- Keep: `'Touches'` in `SUBSECTIONS`, `Entry.touches`, `Entry.declared` and the Touches parser; `overlaps`, `drift`, `commits`, `touched` read them. Keep `section_keys`, `show`, `git`, `expand` (other callers: 169-180, 562, 656).
- In `check` (368-373) `revs` comes from `expand(root, commits)` and was passed only to `_check_touches`. Keep the `expand` call and its `commit spec ... does not resolve` error (test 'commit spec' case, `tools/test_backlog.py` 176 area); drop the `revs` name only if nothing else in `check` reads it.
- Keep the empty-subsection loop (`"<name>" is empty`, 375-377): it still requires a non-empty Touches subsection, which is not the Touches check.
- `tools/test_backlog.py`, class `Check`: delete `test_touch_sections_must_exist_unless_new` (141-148) and `test_a_built_entry_may_name_a_section_its_commits_deleted` (150-157). In `test_every_check_error_names_its_entry_and_problem` (167-187) delete the three Touches cases `touch line ...`, `touch file ...`, `'"Touches" has no item'` (178-180). Do not touch other tests; none is weakened or skipped.
- Add to `Check` a test, e.g. `test_a_touches_item_naming_a_missing_section_or_file_passes_check`: an entry whose Touches is `- docs/src.md → Missing; (new) Later`, `- docs/nope.md` and `- docs/src.md → Part` makes `check` return 0. Expected from the decision, not from the code. Use the `entry(...)`, `self.backlog`, `self.run_cmd` helpers as the neighbouring tests do.
- Update `tools/backlog.py`'s module docstring only if it says check validates Touches (docstring starts line 1; line 12 describes `touched`, which stays).
- `docs/GLOSSARY.md` → "Touches check" row already describes the removal; no edit.
- Scratch: `TMPDIR=~/Projects/amc-probes/<dir>` for the suite, removed after (`AGENTS.md` → `## Commands`).
- Leftover check after the suite: `git grep -nE '_check_touches|sections_of|"Touches" has no item|touch file' -- common claude codex tools AGENTS.md CLAUDE.md` must return no hit. Hits in records (`docs/`: plans, `supporting/`) are allowed and never edited (the plan's `### Leftover checks`, brief 2; none stays). Note `docs/GLOSSARY.md`'s row names no function.

## Tests that pin this behaviour

- `tools/test_backlog.py`: `Check.test_touch_sections_must_exist_unless_new`, `Check.test_a_built_entry_may_name_a_section_its_commits_deleted`, and the three Touches cases of `Check.test_every_check_error_names_its_entry_and_problem`. All in this brief's files; searched `git grep -n "Touches\|touch" -- '*test*'`: no test outside `tools/` runs the backlog check.

## New names

- `Check.test_a_touches_item_naming_a_missing_section_or_file_passes_check` in `tools/test_backlog.py` (name free to adjust): proves `check` no longer reads Touches.
