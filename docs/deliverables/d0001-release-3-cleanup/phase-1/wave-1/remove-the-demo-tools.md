---
type: brief
summary: Delete the two Claude demo tools (restart.py, audit.py) and their tests, remove every line naming them, and drop four Touches items from their backlog entries.
phase: 1
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [claude/demo/restart.py, claude/demo/audit.py, claude/tests/test_restart.py, claude/tests/test_audit.py, claude/AGENTS.md, AGENTS.md, claude/tests/test_host_layer.py, docs/BACKLOG.md]
test: "mkdir -p $HOME/Projects/amc-probes/brief-1 && TMPDIR=$HOME/Projects/amc-probes/brief-1 python3 -m unittest claude.tests.test_host_layer && python3 tools/backlog.py check && ! git grep -nwF -e restart.py -e audit.py -e test_restart.py -e test_audit.py -e 'claude/demo' -e 'demo tools' -- common claude tools AGENTS.md CLAUDE.md"
status: merged
---

# Remove the demo tools

## Task

Delete `claude/demo/restart.py`, `claude/demo/audit.py`, `claude/tests/test_restart.py` and `claude/tests/test_audit.py` (also the untracked `claude/demo/__pycache__`, so the folder goes). Remove every line in the files above that names them, and four `### Touches` items of `docs/BACKLOG.md`. Do nothing else. The leftover check is the last step, below.

## Context

Plan: `docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md` → `### What each item removes` (row "Demo"), `### Notes for the brief writers` (brief 1), `### Leftover checks` (brief 1). Spec: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions`, "Demo logic removed".

- Nothing in `common/`, `codex/`, `tools/` or `claude/scripts` calls the two tools; only each other (`claude/demo/restart.py:162, 245, 300-301` call `audit.py`) and their tests (`claude/tests/test_restart.py:14`, `test_audit.py:14`).
- Lines to remove or edit (line numbers at the start of this brief):
  - `claude/AGENTS.md` → `## Layout`, line 37: the row is `common/demo/rough-idea.md`, `claude/demo/`. Drop the `claude/demo/` part, `restart.py` and `audit.py` with their descriptions. The rough-idea part stays (`common/demo/rough-idea.md` is in no phase's line): rewrite the row as `common/demo/rough-idea.md` and "The demo project's rough idea (given to `/amc:intake`)".
  - `claude/AGENTS.md` → `## Commands`, lines 53-54: the `restart.py` and `audit.py` lines.
  - `claude/AGENTS.md` → `## Verified tool facts`, block "Checked 2026-11-03 on runs 1 and 2's transcripts": drop ", for `demo/audit.py`" from its opening (lines 179-180; keep the sentence valid), the `restart.py` clause of the "Cleanup" bullet (197; keep what `cleanupPeriodDays` does and that it is unset here), and the whole "Audit check" bullet (198-200). The other bullets of the block stay: they cite runs 1 and 2 as evidence (spec "Demo logic removed", kept notes).
  - `claude/AGENTS.md` → `## At each new Claude Code or Codex release`, step 4 (311-313): remove it.
  - `AGENTS.md` → `## Areas and who edits them`, line 23: drop "demo tools, " from the `claude/` row. `AGENTS.md` → `## Commands`, line 146: "Each edition's own commands (validate, load, demo tools) are in its guide." becomes "(validate, load)".
  - `claude/tests/test_host_layer.py:215`: drop `"demo"` from the folder list in `test_the_removed_route_is_named_nowhere`.
  - `docs/BACKLOG.md` `### Touches` (`python3 tools/backlog.py check` fails on a Touches name that is missing, `tools/backlog.py:412-441`; Change 1 of the plan allows this): remove `cmd_deliverables;` (line 795, B20) and `; resolve_deliverable_boundary` (798, B20), `_saved_review_json; ` (825, B21) and the line `- claude/tests/test_restart.py` (909, B24). Edit nothing else in the file (B20's, B21's, B24's status and other items stay).
- Stay, do not edit: `docs/GLOSSARY.md` → "demo tools" row (Change 2, applied at the plan's approval); `common/demo/rough-idea.md`; the record folder name `demo-restart/` in `claude/AGENTS.md` → `## How changes are made`; the notes citing runs 1-4 as evidence; everything under `codex/` (never change it).
- Run the suite with `TMPDIR=~/Projects/amc-probes/<dir>` (outside `/tmp` and the repo). Create the folder first (`mkdir -p $HOME/Projects/amc-probes/<dir>`: Python's `tempfile` silently falls back to `/tmp` when `TMPDIR` is not a directory) and remove it after the last suite and the leftover check.
- **Last step**, after `python3 -m unittest discover -s claude/tests`, `-s common/tests`, `-s tools`, `claude plugin validate claude` and `python3 tools/backlog.py check` pass: the leftover check. Run `git grep -nwF -e restart.py -e audit.py -e test_restart.py -e test_audit.py -e 'claude/demo' -e 'demo tools'` (`-wF`, so Codex's `amc_audit.py` and `test_restart_…` do not match) and `git grep -n '"demo"' -- claude`, over `common claude codex tools AGENTS.md CLAUDE.md docs` less `docs/supporting`, `docs/deliverables` and `docs/deliverables.md`. Only the `docs/GLOSSARY.md` "demo tools" row may remain. Another hit in this brief's files: remove it. Any other, `codex/` included: a blocker in your report, never edited.

## Tests that pin this behaviour

- `claude/tests/test_restart.py`, `claude/tests/test_audit.py`: exist only for the removed tools; deleted with them (spec → `## Constraints`).
- `claude/tests/test_host_layer.py:215` (`test_the_removed_route_is_named_nowhere`): scans a `demo` folder; the entry goes, the test stays.
- `python3 tools/backlog.py check`: pins the four Touches items.
- No other test names the tools (`git grep` over `common/tests`, `claude/tests`, `tools`, `codex/tests`).

## New names

none
