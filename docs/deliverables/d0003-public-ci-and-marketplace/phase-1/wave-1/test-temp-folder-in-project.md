---
type: brief
summary: Make AMC's own suites pass with TMPDIR inside the project: fix the status test that finds the enclosing repo, pin temp folder behaviour, and rewrite the stale TMPDIR instructions.
phase: 1
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [common/tests/test_amc_check.py, tools/test_backlog.py, AGENTS.md]
test: "T=\"$(python3 common/scripts/amc_check.py temp --label brief-test)\" && O=\"$(TMPDIR=\"$T\" python3 -m unittest discover -s common/tests -v 2>&1)\" && printf '%s\\n' \"$O\" | grep -q '^OK' && [ \"$(printf '%s\\n' \"$O\" | grep -cE '^test_temp_(adds_missing_gitignore|in_worktree_is_ignored) .* [.][.][.] ok$')\" = 2 ] && for X in \"$(awk -v RS= '/Run every suite/' AGENTS.md | tr -s '[:space:]' ' ')\" \"$(sed -n 1,5p tools/test_backlog.py | tr -s '[:space:]' ' ')\"; do for S in 'temp --label' TMPDIR 'nothing under /tmp' 'no suite needs a folder outside the repository'; do printf '%s' \"$X\" | grep -qF -- \"$S\" || exit 1; done; if printf '%s' \"$X\" | grep -qE -e 'outside this repo([^a-z]|$)' -e 'amc-probes/<dir>'; then exit 1; fi; done"
status: approved
---

# test-temp-folder-in-project

## Task

Run every suite with `TMPDIR` set to a `<check> temp` folder inside the project, and make that pass and stay pinned. Three edits, no code under `common/scripts/`:

1. `StatusCommand.test_revision_tracks_head_independently_of_working_tree` (common/tests/test_amc_check.py:622-637): its "No repository yet" assert (:623) finds the enclosing repo when `TMPDIR` is inside one. Set `GIT_CEILING_DIRECTORIES` for that test to the parent of its temp folder (`self.dir.parent`), using `mock.patch.dict(os.environ, …)` (as `TempDir.setUp` does, :79-83), so it passes with `TMPDIR` in a repo and in CI (`$RUNNER_TEMP`).
2. `TempCommand` (:581-605) gains two tests, named exactly:
   - `test_temp_adds_missing_gitignore`: `git init -q` of `self.dir` (as :585 does), create `self.dir/docs/supporting/temp/` (mkdir, parents) with no `.gitignore`; `run("temp", "--label", "x", "--root", self.dir)` exits 0 (`cmd_temp`, common/scripts/amc_check.py:530-551, writes the `.gitignore` when missing); assert `self.dir/docs/supporting/temp/.gitignore` exists; write a file in the printed folder, then `git -C <self.dir> check-ignore -q <file>` exits 0.
   - `test_temp_in_worktree_is_ignored`: `git init -q` of `self.dir`, one commit with `-c user.name=t -c user.email=t@t -c commit.gpgsign=false` (as `StatusCommand.git` does, :611-613; an empty commit is enough, `--allow-empty`), then `git -C <self.dir> worktree add <self.dir>/wt` (a child folder `wt` of `self.dir`); `temp --root <worktree>` exits 0 and prints a folder under the worktree; write a file there, then `git -C <worktree> check-ignore -q <file>` exits 0.
   New asserts use only `GIT_CEILING_DIRECTORIES`, exit codes of `git check-ignore` and file existence: none on git's message text or on defaults that differ between git 2.43.0 and 2.56.1.
3. tools/test_backlog.py:3 (docstring) and `AGENTS.md` → "Commands", the "Run every suite" paragraph (:145-147): replace "`TMPDIR` outside `/tmp` and outside this repo (on this machine `~/Projects/amc-probes/<dir>`, removed after)" and the sentence on a folder outside any repository failing when `TMPDIR` is inside this repo, with: run each suite with `TMPDIR` set to a `<check> temp` folder (`T="$(python3 common/scripts/amc_check.py temp --label <x>)"`), nothing under /tmp; no suite needs a folder outside the repository. Both files must contain these exact strings, each on one line or wrapped at a space, with no backticks inside them: `temp --label`, `TMPDIR`, `nothing under /tmp`, `no suite needs a folder outside the repository`; neither may keep `outside this repo` (as a word group) or `amc-probes/<dir>`. The AGENTS.md paragraph stays one paragraph (no blank line inside). Keep paths and personal data rules of that file (no absolute paths).

## Context

- Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `## Checks`; plan row 5 (`docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md` → `### Rows`).
- Measured 2026-12-06 with `TMPDIR` in `docs/supporting/temp/`: common 137 tests, 1 failure (the test in item 1); claude 59 OK; tools 27 OK. With `GIT_CEILING_DIRECTORIES` set to that folder: 137 OK. So the only code fix is item 1.
- Proving test, run twice, each git version and result in your report: (a) this machine's git 2.43.0; (b) with `PATH` led by `~/Projects/amc-probes/git-2.56.1-build/install/bin` (a tool build the plan names for this proving test; read and run only from that path, writes only in `$T`):
  `T="$(python3 common/scripts/amc_check.py temp --label brief-test)" && TMPDIR="$T" python3 -m unittest discover -s common/tests`
  Before your change (a) fails with the 1 failure above: confirm it first and report it. After: both pass. Leave `$T` (git-ignored by its own `.gitignore`; the `test` removes nothing). Nothing may be written under `/tmp`.
- Also run, each with `TMPDIR` in a `<check> temp` folder: `python3 -m unittest discover -s claude/tests`, `python3 -m unittest discover -s tools`, `python3 tools/backlog.py check`, `claude plugin validate claude`, `bash tools/leak-check.sh` (spec `checks`).
- Leftover check (`docs/GLOSSARY.md` → "leftover check"): `git grep -n -e 'outside /tmp' -e 'outside this repo' -e 'amc-probes/<dir>' -- common claude codex tools docs AGENTS.md CLAUDE.md` must return only lines that stay: AGENTS.md:60 ("a file outside this repo", about copying a backlog entry's text; unrelated to `TMPDIR`), dated records under `docs/deliverables/` and `docs/supporting/`, and `docs/BACKLOG.md` history. None is in the plan's `### Lines that stay`; do not edit any of them. Report any other hit.
- Wave 1 comes first: later briefs' common suites rely on this.

## Tests that pin this behaviour

- common/tests/test_amc_check.py:622-637 (`StatusCommand`): "No repository yet" needs a folder outside any repository; item 1 fixes it.
- common/tests/test_amc_check.py:584-602 (`TempCommand`): temp folder is ignored in a plain repo; extended by item 2.
- Searched (`git grep` of `GIT_CEILING`, `No repository yet`, `"temp"`, `TMPDIR` in common/tests, claude/tests, tools, codex/tests): no other test in common, claude or tools depends on `TMPDIR` being outside a repository. The Codex suite (codex/tests) was not run with `TMPDIR` in the project; none of its files matched `No repository yet`/`GIT_CEILING`. Not editable here.

## New names

- `StatusCommand`/`TempCommand` test methods for the missing `.gitignore` and the worktree case (the two names in item 2, in `TempCommand`); no other new names.
