---
type: brief
summary: Cut tools/backlog.py to its check and list commands (no show, overlaps, commits, drift, touched, no Approved at, Commits or Touches) and cut tools/test_backlog.py to match.
phase: 8
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [tools/backlog.py, tools/test_backlog.py]
test: "export TMPDIR=$HOME/Projects/amc-probes/cut-the-backlog-tool-to-check-and-list && mkdir -p $TMPDIR && export PYTHONDONTWRITEBYTECODE=1 && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && python3 tools/backlog.py check | grep -qx '64 entries, 0 errors' && for c in 'show B1' overlaps 'commits B1' drift 'touched HEAD'; do python3 tools/backlog.py $c >/dev/null 2>&1; test $? -eq 2 || exit 1; done && test $(python3 tools/backlog.py list | grep -cxE 'Now|Next|Later') -eq 3 && ! grep -rnE 'overlaps|\\bdrift\\b|backlog\\.py (commits|show|touched)|Approved at|Touches|show B<n>|Shared with' tools --include='*.py'"
status: merged
---

# Cut the backlog tool to check and list

## Task

Cut `tools/backlog.py` to `check` and `list [--all]`, and cut `tools/test_backlog.py` to the tests of what stays. The tool stops knowing the `Approved at` and `Commits` fields and the `Touches` section. Add no new test, no guard, no fallback.

## Context

- Lines are at the phase's base `ba08956c` (`git merge-base main HEAD`) and are unchanged at HEAD (`grep -n`, `wc -l`: `tools/backlog.py` 667 lines, `tools/test_backlog.py` 419).
- Why: the spec's Decisions "Backlog tool" keeps only the check and the list; the plan (`docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md` → "Approach" → "The tool", "Waves" → "Wave 1" item 1). Release 3 removes the tracking of touches, approvals and commits.
- Today `python3 tools/backlog.py check` on `docs/BACKLOG.md` prints `64 entries, 0 errors`. At this wave `docs/BACKLOG.md` still has 64 entries with their `Approved at`, `Commits` and `### Touches` lines (a later row removes them), so the cut tool must still print exactly that on the file as it is. It does: a line not in `FIELDS` is ignored (`tools/backlog.py:219-221`) and an extra `###` section is not checked.
- `tools/backlog.py` today:
  - Constants `:26-37`. `FIELDS` `:31` and `SUBSECTIONS` `:32` each lose their tracking names (`'Approved at'`, `'Commits'` from `FIELDS`; `'Touches'` from `SUBSECTIONS`). `PRIORITIES`, `STATUSES`, `AREAS` and `WITH_PLAN` stay as they are (the spec names only tracking). `NONE` `:34`, `EMPTY_TREE` `:35` and `HUNK` `:37` go: only the removed code uses them.
  - Out whole: the git helpers and section keys `:40-187` (`git`, `resolve`, `expand`, `show`, `_heading`, `_is_test`, `_md_keys`, `_py_keys`, `section_keys`, `skipped`, `touched`); `Entry.touches`, `Entry.declared`, `Entry.is_open` `:253-285`; the `Approved at` and `Commits` checks in `check` `:357-367`; `cmd_show` `:420-432`; `_counted`, `_names`, `cmd_overlaps` `:437-500`; `_trailers`, `own_commits`, `_covered`, `cmd_commits`, `cmd_drift`, `cmd_touched` `:505-621`.
  - Stays: `without_fences`, `holds_entries`, `Entry` (`get`, `text`, `items`, `words`), `parse`, `load`, `_collapse`, `_inside`, `check` (ids, the six fields, sources, a plan at `planned` to `done`, the three subsections, quotes word for word, a Known gap's `docs/KNOWN-ISSUES.md` line), `_check_words`, `cmd_list`.
  - `main` `:626-663`: only the `check` and `list` sub-parsers; no `touched` early branch; the `FileNotFoundError` message and exit 2 stay. Any other command is refused by argparse with exit 2.
  - Imports `ast` and `subprocess` go (nothing left uses them). `argparse`, `re`, `sys`, `Path` stay.
  - Docstring `:2-18`: the two commands, and a line saying the entry format is in `AGENTS.md` → `## Backlog`. It names no other command, no commit spec, no section key, and not `docs/supporting/backlog/plan.md`.
- `tools/test_backlog.py` today:
  - `entry()` `:20-47`: drop the parameters `approved`, `commits`, `touches`, the lines `- Approved at:` and `- Commits:`, and the `### Touches` section with its `{touches}` format argument. `HEAD`, `Repo` (`:53-89`) stay as they are.
  - Classes out whole: `SectionKeys` `:183`, `Overlaps` `:232`, `Commits` `:278`, `Drift` `:328`, `Touched` `:357`, `Show` `:399`. `Check` and `List` stay.
  - In `Check`: `test_a_touches_item_naming_a_missing_section_or_file_passes_check` `:141-145` goes. `test_missing_field_and_bad_values_are_errors` `:98-105` removes the `Plan` line (`- Plan: none\n`, not `- Commits: —\n`) and expects `Plan missing` in the output. `test_status_needs_plan_approval_and_commits` `:147-155` keeps only the `B1` case (`status='planned'`, expecting `B1: plan required`); rename it for what it now checks. `test_every_check_error_names_its_entry_and_problem` `:157-172` loses the `commits='nope'` case `:161`.
  - Drop an import only if nothing left uses it (`subprocess` stays: `Repo.git`).
- Check commands exit codes: `show B1`, `overlaps`, `commits B1`, `drift`, `touched HEAD` all exit 0 or 1 today; after the cut each exits 2.
- The builder's permissions may refuse a command given here. Try no other form: report the refusal in `unsettled:`, a blocker for the owner.

## Tests that pin this behaviour

- `tools/test_backlog.py` (in `files`): pins every command of the tool; the cut above is its change. Its `Check` and `List` classes are what stay.
- No other test reads the tool: `grep -rn 'backlog' --include=*.py -l common claude codex tools` lists only `tools/backlog.py` and `tools/test_backlog.py`.

## New names

none

## Probe folder and leftover check

- `test` sets `TMPDIR` to `$HOME/Projects/amc-probes/cut-the-backlog-tool-to-check-and-list/`, outside the worktree and outside `/tmp`, and runs the spec's five `checks` first (the python ones with `PYTHONDONTWRITEBYTECODE=1`). It does not remove that folder. Write nothing else outside `files`.
- Then, in `test`: `check` prints `64 entries, 0 errors`; the five removed commands each exit 2; `list` prints the three headings `Now`, `Next`, `Later`.
- Last step: the leftover search S1 over `tools` (`*.py`): `overlaps|\bdrift\b|backlog\.py (commits|show|touched)|Approved at|Touches|show B<n>|Shared with`. Today it finds 40 lines (25 in `tools/backlog.py`, 15 in `tools/test_backlog.py`); after, none. A hit in another file of `tools/` goes in `unsettled:`. Hits elsewhere (`AGENTS.md`, `docs/BACKLOG.md`) belong to later rows of this phase; do not edit them.
