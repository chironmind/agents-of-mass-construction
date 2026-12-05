---
type: log
summary: Pre-review gate of phase-4/wave-2/write-codex-handoff-1: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: 3fc6edeb
- Send-backs: 0 of 2, revision: draft

read: docs/deliverables/d0001-release-3-cleanup/phase-4/wave-2/write-codex-handoff-1.md, docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md, docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-1.md, docs/GLOSSARY.md, diff, docs/deliverables/d0001-release-3-cleanup/phase-4/codex-handoff-1.md

I checked the handoff against the worktree at HEAD 3fc6edeb. Its base ebefb07a is the parent branch amc/d0001/phase-4. `plan.md` was read only through grepped lines, because the full output was truncated.

- S3, S4 and S5 counts re-measured with git grep: 16, 9 and 10 lines. They match the handoff.
- Per-file counts for `record_lap`, `verify_lap`, `prior_lap` and `subject_scope`: test_review_policy.py 18, test_review_sessions.py 9, test_deliverables.py 5, test_review_budget.py 6, test_iteration.py 2, test_runtime.py 0, test_shared_runtime.py 0. The handoff states the same.
- test_runtime.py:371-373 and test_shared_runtime.py:73-76 reach the removed code through `routed_fixture`, defined at test_review_policy.py:141. test_deliverables.py also uses it (`:242-246`).
- The plan's higher counts come from its wider grep, which also matched `routed_fixture` and `self.fallback()`. The handoff says so and says the files are the same.
- The handoff says no count and no line moved from the plan's. That agrees with the unchanged S3, S4 and S5 line lists.
- Spot-checked lines: amc_manage.py:22-28, amc_run.py:890, amc_core.py:19 and :22-23, stage-common.md:243, amc_review.py:258-268, codex-defaults.json:12, test_review_policy.py:191-195 and :229, test_iteration.py:549, test_deliverables.py:13. All hold.
- git grep finds no `review_fallback` or continuation text left in common/templates or common/reference, so the section on what wave 1 removed holds.
- Frontmatter is `type: log` with a summary line, all six headings are present, and `unsettled` is named in the closing line.

pass

## Round 2 (full)

- Checked: 3fc6edeb
- Send-backs: 0 of 2, revision: draft

I found no new notes. The handoff is complete and every count and line I checked holds at HEAD 3fc6edeb.

read: docs/deliverables/d0001-release-3-cleanup/phase-4/wave-2/write-codex-handoff-1.md (whole), docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md (whole, lines 1-100, 101-200, 201-300, and line 300 is the last), docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-1.md (whole), docs/GLOSSARY.md (read the first 60 lines, which cover the whole table), diff (stat plus the new file, whole), docs/deliverables/d0001-release-3-cleanup/phase-4/codex-handoff-1.md (whole)

I also ran `git grep` and `sed` on `codex/` and `common/` at HEAD, as the task allowed.

**Coverage against the plan's sections and row 3**
- **Start condition:** all four commands and Codex's write limits are there, and the wave-3 condition is in §1.
- **Checkable end:** it has S3, S4 and S5, the `codex/` function that must raise for the forged-metadata test and the 'redefines' assertion, and the Codex suite with `PYTHONDONTWRITEBYTECODE=1`. The commit must be on `amc/d0001/phase-4` with `git status --porcelain` empty.
- **What common removes:** the §3 list matches row 3, including the controller-lock note and the "removed by wave 1" text.
- **Calls and pins:** the §4 table has every row of the plan's "Codex in step" table with its row 4 or row 5 attribution. It also has the other tests that reach these calls, what Codex owns, and the `unsettled` close.
- **What stays:** the §5 list matches the plan.

**Counts and lines checked at HEAD**
- **S3:** 16 lines in 7 files, with the same lines as the handoff.
- **S4:** 9 lines in 5 files.
- **S5:** 10 lines in 3 files.
- **`review_policy` lines:** they match the table row.
- **Other pins and line references:** these match, including:
  - `redefines`, which has a single hit at `test_review_policy.py:229`;
  - the forged-metadata test at `:191-195`;
  - `amc_core.py:22-23`;
  - `amc_manage.py:22-28`;
  - `amc_run.py:890`;
  - `amc_review.py:258-268`;
  - `codex-defaults.json:12`.
- **Per-file helper counts:** the handoff gives 18, 9, 5, 6 and 2 for `test_review_policy.py`, `test_review_sessions.py`, `test_deliverables.py`, `test_review_budget.py` and `test_iteration.py`. A count with the four names `record_lap`, `verify_lap`, `prior_lap` and `subject_scope` gives exactly those figures. The handoff explains why they differ from the plan's per-file figures.
- **Wave 1 state:** at HEAD, `stage-common.md` "Review lap" at `:243` has only the lap-3 sentence. The three templates keep "Report missing necessary context instead of guessing.". No fallback, continued or vendor text remains in the files wave 1 changed. The controller parameter still sits in `amc_context.py`, as expected until row 5.

pass
