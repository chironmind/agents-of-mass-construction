---
type: brief
summary: Remove every RULE-<n> citation from claude/scripts/amc_host.py, claude/scripts/amc_statusline.py and the three Claude tests that carry them, turning inline mentions into words; no behaviour or test logic changes.
phase: 2
wave: 3
model: sonnet
effort: low
depends_on: [wave-2/write-the-lean-charter-and-its-claude-addendum]
files: [claude/scripts/amc_host.py, claude/scripts/amc_statusline.py, claude/tests/test_usage.py, claude/tests/test_amc_statusline.py, claude/tests/test_takeover.py]
test: "mkdir -p ~/Projects/amc-probes/b10 && TMPDIR=~/Projects/amc-probes/b10 python3 -m unittest discover -s claude/tests; rc=$?; rm -rf ~/Projects/amc-probes/b10; [ $rc -eq 0 ] && ! git grep -nE 'RULE-[0-9]+' -- claude/scripts claude/tests/test_usage.py claude/tests/test_amc_statusline.py claude/tests/test_takeover.py"
status: merged
---

# Remove rule citations from Claude's scripts and their tests

## Task

In the five files, delete each `RULE-<n>` id and each `(RULE-…)` list. Where the id stood for a
rule the line still means, say it in words (the rule's subject, not a number); where the line says
the same without it, just drop the parenthesis. Change comments, docstrings and help text only.

## Context

- Why: the lean charter renumbers the rules from 1, so release 2's ids would point at the wrong
  rules (`docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions` → "Rule ids"). The
  plan: `docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md` → `### Notes for the brief
  writers`, "Briefs 6 to 10", and `### Leftover checks` row "6, 7, 9, 10".
- No old-to-new mapping is used: ids become words. Phrase from the line's own context; do
  not look the lean charter up.
- Hits (all comments or docstrings, `grep -nE 'RULE-[0-9]+'` at the plan's base):
  - `claude/scripts/amc_host.py` lines 2, 11, 15, 18, 19, 21, 44, 167, 638 (module docstring
    list at 2-21, the section comments at 44 and 638, one docstring at 167; 638 also cites a
    record path, `docs/supporting/deliverables-claude/plan.md`, which stays).
  - `claude/scripts/amc_statusline.py` lines 5-6 (module docstring).
  - `claude/tests/test_usage.py` lines 2-3, 250, 274, 462, 508, 556.
  - `claude/tests/test_amc_statusline.py` lines 82, 108.
  - `claude/tests/test_takeover.py` line 8.
- Keep the docstring column alignment in `amc_host.py` 2-21 readable after the edit.
- The `D25 (...)` and `contracts C1` labels are not rule ids: leave them.
- Run the leftover search `git grep -nE 'RULE-[0-9]+'` over the five files after the suite: no
  hit may remain. A hit outside these files is a blocker for the report, never edited.
- Suites use `TMPDIR=~/Projects/amc-probes/<dir>`, removed after (`AGENTS.md` → `## Commands`).
  No test weakened, skipped or deleted. The plan's simulation 3 passed the Claude suite with this
  brief's files done alone.

## Tests that pin this behaviour

none: the plan's simulations (1) and (3) removed these files' ids and every suite passed; a
`git grep` for `RULE-` in `claude/tests` finds ids in these three files only apart from
`test_host_layer.py`, which brief 8 holds. The suite named in `test` runs the five files' tests
to confirm nothing reads the edited text.

## New names

none
