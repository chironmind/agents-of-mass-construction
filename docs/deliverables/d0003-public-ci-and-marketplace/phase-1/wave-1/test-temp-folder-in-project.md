---
type: brief
summary: Make AMC's own suites pass with TMPDIR inside the project: fix the status test that finds the enclosing repo, pin temp folder behaviour, and rewrite the stale TMPDIR instructions.
phase: 1
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [common/tests/test_amc_check.py, tools/test_backlog.py, AGENTS.md]
test: "T=\"$(python3 common/scripts/amc_check.py temp --label brief-test)\" && TMPDIR=\"$T\" python3 -m unittest discover -s common/tests; r=$?; rm -rf \"$T\"; exit $r"
status: draft
---

# test-temp-folder-in-project

## Task

Run every suite with `TMPDIR` set to a `<check> temp` folder inside the project, and make that pass and stay pinned. Three edits, no code under `common/scripts/`:

1. `StatusCommand.test_revision_tracks_head_independently_of_working_tree` (common/tests/test_amc_check.py:622-637): its "No repository yet" assert (:623) finds the enclosing repo when `TMPDIR` is inside one. Set `GIT_CEILING_DIRECTORIES` for that test to the parent of its temp folder (`self.dir.parent`), using `mock.patch.dict(os.environ, …)` (as `TempDir.setUp` does, :79-83), so it passes with `TMPDIR` in a repo and in CI (`$RUNNER_TEMP`).
2. `TempCommand` (:581-605) gains two tests:
   - a `docs/supporting/temp/` folder that exists without a `.gitignore` gets one from `temp` (`cmd_temp`, common/scripts/amc_check.py:530-551, writes it when missing); assert the file exists and a new folder's file is accepted by `git check-ignore`.
   - in a git worktree of a fresh repo (init, one commit with `-c user.name=t -c user.email=t@t -c commit.gpgsign=false` as `StatusCommand.git` does, :611-613, then `git worktree add`), `temp --root <worktree>` prints a folder under the worktree whose file `git -C <worktree> check-ignore -q <file>` accepts (exit 0).
   New asserts use only `GIT_CEILING_DIRECTORIES`, exit codes of `git check-ignore` and file existence: none on git's message text or on defaults that differ between git 2.43.0 and 2.56.1.
3. tools/test_backlog.py:3 (docstring) and `AGENTS.md` → "Commands", the "Run every suite" paragraph (:145-147): replace "`TMPDIR` outside `/tmp` and outside this repo (on this machine `~/Projects/amc-probes/<dir>`, removed after)" and the sentence on a folder outside any repository failing when `TMPDIR` is inside this repo, with: run each suite with `TMPDIR` set to a `<check> temp` folder (`T="$(python3 common/scripts/amc_check.py temp --label <x>)"`), nothing under `/tmp`; no suite needs a folder outside the repository. Keep paths and personal data rules of that file (no absolute paths).

## Context

- Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `## Checks`; plan row 5 (`docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md` → `### Rows`).
- Measured 2026-12-06 with `TMPDIR` in `docs/supporting/temp/`: common 137 tests, 1 failure (the test in item 1); claude 59 OK; tools 27 OK. With `GIT_CEILING_DIRECTORIES` set to that folder: 137 OK. So the only code fix is item 1.
- Proving test, run twice, each git version and result in your report: (a) this machine's git 2.43.0; (b) with `PATH` led by `~/Projects/amc-probes/git-2.56.1-build/install/bin` (a tool build the plan names for this proving test; read and run only from that path, writes only in `$T`):
  `T="$(python3 common/scripts/amc_check.py temp --label brief-test)" && TMPDIR="$T" python3 -m unittest discover -s common/tests`
  Before your change (a) fails with the 1 failure above: confirm it first and report it. After: both pass. Remove `$T` after. Nothing may be written under `/tmp`.
- Also run, each with `TMPDIR` in a `<check> temp` folder: `python3 -m unittest discover -s claude/tests`, `python3 -m unittest discover -s tools`, `python3 tools/backlog.py check`, `claude plugin validate claude`, `bash tools/leak-check.sh` (spec `checks`).
- Leftover check (`docs/GLOSSARY.md` → "leftover check"): `git grep -n -e 'outside /tmp' -e 'outside this repo' -e 'amc-probes/<dir>' -- common claude codex tools docs AGENTS.md CLAUDE.md` must return only the lines in the plan's `### Lines that stay` that apply (none for these strings; dated records under `docs/deliverables/` and `docs/BACKLOG.md` history are records and stay). Report any other hit.
- Wave 1 comes first: later briefs' common suites rely on this.

## Tests that pin this behaviour

- common/tests/test_amc_check.py:622-637 (`StatusCommand`): "No repository yet" needs a folder outside any repository; item 1 fixes it.
- common/tests/test_amc_check.py:584-602 (`TempCommand`): temp folder is ignored in a plain repo; extended by item 2.
- Searched (`git grep` of `GIT_CEILING`, `No repository yet`, `"temp"`, `TMPDIR` in common/tests, claude/tests, tools, codex/tests): no other test in common, claude or tools depends on `TMPDIR` being outside a repository. The Codex suite (codex/tests) was not run with `TMPDIR` in the project; none of its files matched `No repository yet`/`GIT_CEILING`. Not editable here.

## New names

- `StatusCommand`/`TempCommand` test methods for the missing `.gitignore` and the worktree case (names your choice, in `TempCommand`); no other new names.
