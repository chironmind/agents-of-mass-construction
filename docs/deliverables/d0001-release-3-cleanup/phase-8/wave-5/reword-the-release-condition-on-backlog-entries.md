---
type: brief
summary: In the project's AGENTS.md, the release condition on backlog entries reads "no entry going in is `planned`, `approved` or `built`" where "each backlog entry going in is `done`" stood, one line.
phase: 8
wave: 5
model: sonnet
effort: low
depends_on: [wave-1/point-the-guides-at-the-cut-backlog-tool]
files: [AGENTS.md]
test: "mkdir -p $HOME/Projects/amc-probes/reword-the-release-condition-on-backlog-entries && export TMPDIR=$HOME/Projects/amc-probes/reword-the-release-condition-on-backlog-entries && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s common/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s claude/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools && claude plugin validate claude && PYTHONDONTWRITEBYTECODE=1 python3 tools/backlog.py check && [ \"$(grep -cxF '  - no deliverable is part-way: no entry going in is `planned`, `approved` or `built`' AGENTS.md)\" = 1 ] && ! git grep -n 'each backlog entry going in is' -- . ':!docs'"
status: merged
---

# Reword the release condition on backlog entries

## Task

In `AGENTS.md`, change the one line of the release conditions that says which backlog entries may go into a release. Edit nothing else in the file, and touch no other file.

## Context

- The line is `AGENTS.md:117`, the second item under "`main` reaches `release` only when all of these hold" (lines 114-119). Today, with two spaces, a dash, then the text:
  `  - no deliverable is part-way: each backlog entry going in is `done``
  After, same indentation, word for word:
  `  - no deliverable is part-way: no entry going in is `planned`, `approved` or `built``
  Lines 116 and 118 around it stay as they are.
- Why: this phase removes a finished entry from `docs/BACKLOG.md` (`AGENTS.md:174`: "A done or closed entry is removed from the file"), so no entry there shows `done`. The old line could never be met by an entry in the file. The new line keeps its meaning: an entry still `planned`, `approved` or `built` (review or adaptation pending) stays out of a release.
- The wording is the owner's, chosen 2026-11-30 in the merge stage over two answers: `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261130T165348Z-merge-phase-8-reword-the-release-condition.md` (reword in this run) and `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261130T165936Z-merge-phase-8-release-condition-wording.md` (name `built` too). Do not change the wording.
- These answers replace the kept-line decision of the merged brief `docs/deliverables/d0001-release-3-cleanup/phase-8/wave-1/point-the-guides-at-the-cut-backlog-tool.md`, which names line 117 as a line to keep. That brief is merged and is not edited.
- Stays byte for byte: the statuses list (`done` at line 171), "A done or closed entry is removed from the file" (line 174) and "When its last phase has merged: `done`" (line 179). `done` remains a status; only the condition changes.
- Codex's edition: `git grep -n 'going in is' -- . ':!docs'` returns only `AGENTS.md:117`, so no file under `codex/` holds the wording. Edit nothing there.
- Probe folder: `test` sets `TMPDIR` to `$HOME/Projects/amc-probes/reword-the-release-condition-on-backlog-entries/`, outside the worktree and outside `/tmp`. Write nothing else anywhere. Do not remove the folder.
- Leftover check, the last step of `test`: `git grep -n 'each backlog entry going in is' -- . ':!docs'` finds nothing. The old wording remains in records under `docs/` (plans, gates, decisions, the merged brief above); they are not edited, and a hit there is not yours. A hit outside `docs/` and outside `AGENTS.md` goes in your `unsettled:` line. Do not change that file.
- `claude plugin validate claude` is the one given command for the plugin check. If your permissions refuse it or any other command of `test`, try no other form: report the refusal in `unsettled:`, a blocker for the owner.
- Brief base for any comparison is `git merge-base amc/d0001/phase-8 HEAD`, never `git diff HEAD`.

## Tests that pin this behaviour

none. No test under `common/tests`, `claude/tests`, `codex/tests` or `tools` reads the release conditions or the old wording (`git grep -n 'part-way\|going in\|reaches .release' -- common/tests claude/tests codex/tests tools`: no hit). The tests that name the project's `AGENTS.md` (`common/tests/test_deliverables.py:221-224`) use a fixture file, not this line.

## New names

none
