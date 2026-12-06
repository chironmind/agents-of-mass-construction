---
type: log
summary: Pre-review gate of phase-1/brief/test-temp-folder-in-project: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok, and it holds an `rm`

Checks 1, 2, 3 and 5 pass. The wave, title, `files` and `depends_on: []` match the plan, and the wave has one brief. The line ranges in the brief match the code. Checks 4, 6 and 8 fail.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-1/test-temp-folder-in-project.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, common/tests/test_amc_check.py, AGENTS.md, tools/test_backlog.py, common/scripts/amc_check.py

notes:
G1-1 [blocking] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-1/test-temp-folder-in-project.md:10 — Problem: the `test` ends with `rm -rf "$T"`. Trigger: the gate runs each brief's test itself. Consequence: the gate refused a removal step in an earlier deliverable (extra check 8), so the gate cannot run this test. The folder is git-ignored by its own `.gitignore` and needs no clean-up. Evidence: code path, the `test` frontmatter line. Origin: new in this work. — Change: drop `r=$?; rm -rf "$T"; exit $r`. Also drop "Remove `$T` after" at line 33, or say it applies only to the builder's own proving runs, not the `test`.
G1-2 [blocking] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-1/test-temp-folder-in-project.md:10 — Problem: the `test` only runs the whole common suite with `TMPDIR` in a `<check> temp` folder. The suite fails before the change only because of item 1, so it passes once item 1 alone is done. A builder who skips both new `TempCommand` tests (item 2) passes it. A builder who skips the AGENTS.md and tools/test_backlog.py rewrite (item 3) also passes it. Extra checks 4 and 6, and "a test that would pass without the task". Evidence: code path, the `test` command against Task items 2 and 3. Origin: new in this work. — Change: append assertions that fail before the change, with expected values from the Task and Context, not from the code under test.
  - Item 2: run the new tests by their names and fail if none ran. Either make the Task fix the two test names, or have the `test` grep for them anchored.
  - Item 3: normalise whitespace first (extra check 7), for example `tr '\n' ' ' | tr -s ' '`.
    - Require in tools/test_backlog.py:3 and in the AGENTS.md "Run every suite" paragraph: `temp --label`, `TMPDIR`, `nothing under /tmp`, and `no suite needs a folder outside the repository`.
    - Require that the old strings `outside this repo` and `amc-probes/<dir>` are gone from those two files. Line 60 of AGENTS.md is a different context, see G1-3, so scope that check to the paragraph, or use a pattern that does not match line 60.
G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-1/test-temp-folder-in-project.md:35 — Problem: the leftover check is said to return only lines in the plan's `### Lines that stay`, which has none for these strings. Run now, the `git grep` also returns AGENTS.md:60 ("a file outside this repo", about copying a backlog entry's text). That line is unrelated to `TMPDIR` and not named in the brief or in `### Lines that stay`. It also returns docs/supporting/ hits (amc-builds-amc, release-1, release-3, backlog/review). The brief names only `docs/deliverables/` and BACKLOG history as records that stay. The builder cannot tell whether to edit AGENTS.md:60, which the brief does not allow, or to report it. Evidence: reproduced with the brief's `git grep`. Origin: existing text; the brief's account of what stays is incomplete. — Change: say that AGENTS.md:60 and the dated records under `docs/supporting/` also stay and are not to be edited, or narrow the grep to the strings the brief removes.
G1-4 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-1/test-temp-folder-in-project.md:21 — Problem: item 2 leaves the setup of the two new tests unstated. The first test (a temp folder without `.gitignore`) asserts with `git check-ignore`, which needs a repository, but the Task does not say to `git init` the test folder as the existing test at :585 does. The worktree test does not say where `git worktree add` puts the worktree, or that the file must be created in the temp folder before `check-ignore` runs. A builder could produce a test that fails for lack of a repository, or one that does not cover the case. Evidence: code path, common/tests/test_amc_check.py:584-602 and the Task text. Origin: new in this work. — Change: state the setup for each test: `git init` of `self.dir`, the worktree path (a sibling or child of `self.dir`), and writing the file before the `check-ignore` call.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the decoded `test` parses with `bash -n -c` and holds no `rm`; the writers' stray check passed

All four notes are settled by the diff, and I raised no new note.

- G1-1: the `rm -rf "$T"` step is gone from the `test`, and the Context line now leaves `$T` in place.
- G1-2: the `test` now fails without the change in three ways.
  - It requires `^OK` in the verbose run.
  - It requires both named tests, `test_temp_adds_missing_gitignore` and `test_temp_in_worktree_is_ignored`, to show `... ok` (count of 2).
  - It checks the "Run every suite" paragraph of AGENTS.md and lines 1-5 of tools/test_backlog.py, after whitespace is collapsed. Each must contain `temp --label`, `TMPDIR`, `nothing under /tmp` and `no suite needs a folder outside the repository`. Neither may contain `outside this repo` or `amc-probes/<dir>`, so AGENTS.md:60 is not hit.
  - I checked the scoping: "Run every suite" matches one paragraph, at AGENTS.md:145, and the current test_backlog.py docstring is in lines 1-5.
- G1-3: the leftover-check line now lists AGENTS.md:60, the dated records under `docs/deliverables/` and `docs/supporting/`, and BACKLOG history as lines that stay, and says not to edit them.
- G1-4: item 2 now states the setup for each test: `git init` of `self.dir`, the `docs/supporting/temp/` folder created with no `.gitignore`, the `--allow-empty` commit, the worktree at `<self.dir>/wt`, and the file written before `check-ignore`.

G1-1 [blocking] resolved
G1-2 [blocking] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved

pass
