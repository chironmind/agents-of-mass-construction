---
type: log
summary: Pre-review gate of phase-8/brief/reword-the-release-condition-on-backlog-entries: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- The draft: a fix brief the merge stage added by a change the owner approved on 2026-11-30 (the plan's row, `80fe4c98`; the plan's gate, round 13). Questions and answers word for word: `supporting/decisions/20261130T165348Z-merge-phase-8-reword-the-release-condition.md` and `supporting/decisions/20261130T165936Z-merge-phase-8-release-condition-wording.md`. The writers stray check passed.
- Disposition (orchestrator, 2026-11-30): pass; no note, and the `read:` line holds every Must-read path. Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` (both ok), and ran its last two checks on the tree as it is: they return 1, as they should before the build. The suites in the `test` were not run at this gate; the build stage's gate runs the whole `test`.

I found no notes on the brief. Each of the six extra checks holds against the tree as it is.

1. The brief's `wave: 5`, its title and `files: [AGENTS.md]` match the plan's last `## Briefs` row.
2. No other brief is in wave 5, so nothing is created twice.
3. The task is the owner's second answer word for word. In `~/Projects/amc/AGENTS.md` the old line is at line 117, the second item of the list at lines 114-119, with two spaces and a dash. Every other cited line is right:
   - line 171 is `done` in the statuses list
   - line 174 is "A done or closed entry is removed from the file"
   - line 179 is "When its last phase has merged: `done`"
   - lines 116 and 118 are the neighbouring items
   - `common/tests/test_deliverables.py:221-224` use a fixture, not this line
4. The `test` proves the task. Its last two checks fail today and pass once line 117 is changed:
   - `grep -cxF` of the whole new line, indentation included, returns 0 today, so `= 1` fails.
   - `! git grep -n 'each backlog entry going in is' -- . ':!docs'` fails today, because it hits `AGENTS.md:117`.

   The rest of the `test` is the spec's five checks. It has no removal step, and its `TMPDIR` is `$HOME/Projects/amc-probes/reword-the-release-condition-on-backlog-entries`.
5. "Tests that pin this behaviour: none" holds. `git grep -n 'part-way\|going in\|reaches .release'` over `common/tests`, `claude/tests`, `codex/tests` and `tools` returns nothing. The only tests that name `AGENTS.md` are `common/tests/test_deliverables.py:221-224`, which write their own fixture, and a docstring at `common/tests/test_amc_check.py:124`.
6. "Codex needs no change" holds. `git grep -n 'going in is' -- . ':!docs'` returns only `AGENTS.md:117`.

The brief's reasons agree with the plan row and with both decision records (`Reword in this run`, then `Name built too`). I found no contradiction, and no term is used other than as the glossaries define it. I found no citation by line numbers into another document. The brief cites `AGENTS.md` line numbers, but the file it has the builder change is `AGENTS.md`, and the plan cites it that way too.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-5/reword-the-release-condition-on-backlog-entries.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261130T165348Z-merge-phase-8-reword-the-release-condition.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261130T165936Z-merge-phase-8-release-condition-wording.md, ~/Projects/amc/AGENTS.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md

pass
