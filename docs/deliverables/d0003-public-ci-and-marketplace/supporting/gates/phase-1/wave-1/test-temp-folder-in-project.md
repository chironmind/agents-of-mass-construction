---
type: log
summary: "Pre-review gate of phase-1/wave-1/test-temp-folder-in-project: each round's checker notes, word for word."
---

## Round 1 (full, incomplete)

- Checked: a465561
- Send-backs: 0 of 2, revision: draft
- Missing: every path under the task's `Must read:` (the reply has no `read:` line): docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-1/test-temp-folder-in-project.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, .git/amc-worktrees/d0003/phase-1-test-temp-folder-in-project/common/scripts/amc_check.py, docs/GLOSSARY.md, diff, .git/amc-worktrees/d0003/phase-1-test-temp-folder-in-project/AGENTS.md, .git/amc-worktrees/d0003/phase-1-test-temp-folder-in-project/common/tests/test_amc_check.py, .git/amc-worktrees/d0003/phase-1-test-temp-folder-in-project/tools/test_backlog.py
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's six `checks` and `amc_check.py diff` against `amc/d0003/phase-1`, all ok; suites ran with `TMPDIR` set to a `temp --root <worktree>` folder inside the worktree (git-ignored) and `PYTHONDONTWRITEBYTECODE=1`.

I found no new notes. The diff matches the brief's three items:
- **Ceiling patch:** `StatusCommand.test_revision_tracks_head_independently_of_working_tree` now patches `GIT_CEILING_DIRECTORIES` to `self.dir.parent` with `mock.patch.dict` and stops it with `addCleanup`.
- **New tests:** `TempCommand` gains `test_temp_adds_missing_gitignore` and `test_temp_in_worktree_is_ignored`, named and built as the brief says. They assert only exit codes, file existence and `git check-ignore`. Both would fail if `cmd_temp` stopped writing the `.gitignore`.
- **Text edits:** the `tools/test_backlog.py` docstring and the AGENTS.md "Run every suite" paragraph carry `temp --label`, `TMPDIR`, `nothing under /tmp` and `no suite needs a folder outside the repository`. Each is on one line or wrapped at a space, with no backticks inside the strings. The AGENTS.md text stays one paragraph, and neither file keeps `outside this repo` or `amc-probes/<dir>`.

The leftover check over `common`, `claude`, `tools`, `AGENTS.md` and `CLAUDE.md` returns only AGENTS.md:60, which the brief says stays. I did not search `docs` or `codex`.

The diff adds no suppression and no code under `common/scripts/`.

pass

## Round 2 (full)

- Checked: a465561
- Send-backs: 0 of 2, revision: draft
- Commands: round 1's, at the same commit, all ok. Round 1's incomplete reply raised no notes.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-1/test-temp-folder-in-project.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, .git/amc-worktrees/d0003/phase-1-test-temp-folder-in-project/common/scripts/amc_check.py, docs/GLOSSARY.md, diff, .git/amc-worktrees/d0003/phase-1-test-temp-folder-in-project/AGENTS.md, .git/amc-worktrees/d0003/phase-1-test-temp-folder-in-project/common/tests/test_amc_check.py, .git/amc-worktrees/d0003/phase-1-test-temp-folder-in-project/tools/test_backlog.py
notes:
G2-1 [minor] .git/amc-worktrees/d0003/phase-1-test-temp-folder-in-project/common/tests/test_amc_check.py:649 — Trigger: the test starts its `mock.patch.dict` after `TempDir.setUp` has already patched `os.environ`, so the saved copy includes the three `AMC_CLAUDE_*`/`AMC_CODEX_*` values pointing into `self.dir`. unittest runs `tearDown` (which stops `_env` and removes the folder) before cleanups, so `ceiling.stop` (via `addCleanup`) then restores that saved copy. Consequence: `AMC_CLAUDE_PROJECTS`, `AMC_CODEX_SESSIONS` and `AMC_CLAUDE_USAGE` stay set to deleted folders for every test that runs afterwards. A test that does not go through `TempDir.setUp` and reads the default usage paths would see the leaked values. Evidence: code path (`patch.dict` stop restores its start-time copy; the cleanup order is tearDown, then doCleanups). Not reproduced. Origin: new in this work. — Make the ceiling not outlive `tearDown`. For example, add `GIT_CEILING_DIRECTORIES` to the dict in `TempDir.setUp`, or have this test use `with mock.patch.dict(...)` around its body. Alternatively, stop it from `tearDown` before `_env.stop`, so that the order is last in, first out.

## Round 3 (recheck)

- Checked: eebee73
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker, in the worktree at eebee73: the brief's `test` (whole), the spec's six `checks` and `amc_check.py diff` against `amc/d0003/phase-1`, all ok; suites ran with `TMPDIR` in a `temp --root <worktree>` folder and `PYTHONDONTWRITEBYTECODE=1`. Notes given: G2-1 and lap 1's L1-1. Diff: `git -C .git/amc-worktrees/d0003/phase-1-test-temp-folder-in-project diff a465561..HEAD -- common/tests/test_amc_check.py tools/test_backlog.py AGENTS.md`, with `TempDir.setUp` and `tearDown` as boundary evidence.

Recheck of the fix diff plus `TempDir.setUp` and `tearDown` (lines 74-88).

Both notes are settled by the diff. In `test_revision_tracks_head_independently_of_working_tree`, the ceiling patch is now `with mock.patch.dict(os.environ, {"GIT_CEILING_DIRECTORIES": ...}):` around the whole body. The `addCleanup` form is gone. The `with` block exits when the test body ends, before `tearDown` runs. At that point `patch.dict` restores the environment as it was when the block began, which still holds the three `AMC_*` values set in `setUp`. Then `tearDown` calls `self._env.stop()`, which restores the incoming environment. This is last in, first out, so no `AMC_*` values or `GIT_C*` keys outlive the test. The builder's probe evidence agrees.

The diff changes no other lines in `common/tests/test_amc_check.py`. It touches nothing in `tools/test_backlog.py` or `AGENTS.md`. The re-indented body is otherwise unchanged. I raised no new note.

G2-1 [minor] resolved
L1-1 [minor] resolved

pass
