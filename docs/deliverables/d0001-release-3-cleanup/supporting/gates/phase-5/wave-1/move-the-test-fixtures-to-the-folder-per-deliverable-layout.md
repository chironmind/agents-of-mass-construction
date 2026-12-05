---
type: log
summary: Pre-review gate of phase-5/wave-1/move-the-test-fixtures-to-the-folder-per-deliverable-layout: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-5/wave-1/move-the-test-fixtures-to-the-folder-per-deliverable-layout

## Round 1 (full, incomplete)

- Checked: `c15ba4a0`
- Send-backs: 0 of 2, revision: draft
- Missing: the two touched files, read whole. The checker's own `read:` line says it read them only in part: "claude/tests/test_usage.py (the diff hunks plus a grep of its path constants), common/tests/test_amc_check.py (the diff hunks plus greps)". The same reading was recorded as incomplete in phase 4, wave 1 (`docs/supporting/amc-notes.md`, 2026-11-24).
- Commands (orchestrator, in the worktree at `c15ba4a0`, all pass): the brief's `test`, exactly as written; `python3 -m unittest discover -s common/tests`; `python3 -m unittest discover -s claude/tests`; `python3 -m unittest discover -s tools`; `claude plugin validate claude`; `python3 tools/backlog.py check`; `amc_check.py diff <brief> --base amc/d0001/phase-5 --repo <worktree>` (ok).
- Disposition (orchestrator, 2026-11-28): incomplete. Its note G1-1 stays open until a later round settles it. Round 2 runs as `full` with a fresh checker, told to read each touched file whole and given G1-1 word for word. Evidence for G1-1's unverified point, found by the orchestrator: `git -C ~/Projects/amc-probes rev-parse --show-toplevel` fails ("not a git repository (or any of the parent directories)"), and neither `~/Projects/.git` nor `~/.git` exists; the brief's `test` puts every suite's `TMPDIR` there.

**Replay.** It cannot be run as the brief writes it. `common/tests/test_amc_check.py:18` sets `REPO = Path(__file__).resolve().parent.parent`. It loads `REPO/scripts/amc_check.py` and reads `REPO/templates`, `reference`, `schemas` and `PROPOSALS.md`. `claude/tests/test_usage.py:18` does the same with `CLAUDE = Path(__file__).resolve().parent.parent`. A copy under `docs/supporting/temp/<name>/` makes `REPO` that folder's parent, `docs/supporting/temp`, which holds no `scripts/`. The builder's report matches this. I did not run the replay myself.

Skipping the replay leaves little unchecked. The gate and the builder both ran the same suites in place, against the same fixtures and the same code, with 0 failures. Two things the brief meant the replay to show are not shown:
- the before-and-after comparison of the baseline (29 of 98 and 2 of 27 failures before the change);
- the check that the tests don't depend on the enclosing repo's `.git`, which `GIT_CEILING_DIRECTORIES` was meant to provide.

The second is covered in part because the tests build their own temp repos. I could not confirm the isolation point, so it is `unverified`.

**Leftover check.** Confirmed. S5 over `common/tests/test_amc_check.py` at HEAD returns nothing (grep exit 1). The `test` field already covers `test_usage.py`.

**Diff.** I found no contradiction with the brief, no weakened or removed assertion, and no `codex/` edit. The one expected-value change beyond paths is `'deliverable': 'd0001'` added to the admission JSON, which the brief asks for. The brief's `:954-1007` list is moved under `D1`, and `body.txt` is not in the diff.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-1/move-the-test-fixtures-to-the-folder-per-deliverable-layout.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-move-the-test-fixtures-to-the-folder-per-deliverable-layout/docs/GLOSSARY.md, diff, claude/tests/test_usage.py (the diff hunks plus a grep of its path constants), common/tests/test_amc_check.py (the diff hunks plus greps)

notes:
G1-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-5/wave-1/move-the-test-fixtures-to-the-folder-per-deliverable-layout.md:49 — The brief's replay step cannot run as written. Trigger: copying the two test files to `docs/supporting/temp/<name>/` makes their `REPO`/`CLAUDE` path (`parent.parent` of the file) resolve to a folder with no `scripts/`, `templates/` or `schemas/`. Consequence: the builder skipped the step and ran the suites in place, which gives the same 0-failure result as the gate. Only the pre-change baseline comparison and the `GIT_CEILING_DIRECTORIES` isolation are unchecked. Evidence: `code path` (`common/tests/test_amc_check.py:18`, `claude/tests/test_usage.py:18`). Origin: brief defect, new in this work. — No code change. Record that the replay was replaced by the in-place run. A future brief should copy the whole tree, or drop the step.

## Round 2 (full)

- Checked: `c15ba4a0`
- Send-backs: 0 of 2, revision: draft
- Commands: as round 1, unchanged at `c15ba4a0`.
- Disposition (orchestrator, 2026-11-28): complete; no blocking note. G1-1 stands as minor, as raised, and is settled by its own handling, with no code change: the code needs none (both checkers), the in-place run at `c15ba4a0` with `TMPDIR` under a folder in no git repository gives what the replay was for (this round), and the before counts are in plan lines 167-169. This record is that handling's "record that the replay was replaced by the in-place run"; its "a future brief should copy the whole tree or drop the step" is in `docs/supporting/amc-notes.md` (2026-11-28). Nothing is deferred, so `docs/KNOWN-ISSUES.md` gains nothing. The gate passes; review lap 1 follows.

Round 2 `full` for phase-5/wave-1/move-the-test-fixtures-to-the-folder-per-deliverable-layout. I found no new notes. G1-1 stands, with no residual risk.

**G1-1 (round 1)**
- The brief's replay step (`:49`) still cannot run as written. `REPO` and `CLAUDE` are `parent.parent` of each test file (`common/tests/test_amc_check.py:18`, `claude/tests/test_usage.py:18`). A copy under `docs/supporting/temp/<name>/` therefore has no `scripts/`, `templates/` or `schemas/` beside it. So the note stands as a brief defect, and the code needs no change.
- The in-place run shows what the replay was for:
  - The replay ran the post-change tests against HEAD's code, which still has the legacy layout. The in-place run at c15ba4a0 is that same run, and it exits 0.
  - The `GIT_CEILING_DIRECTORIES` isolation was meant to keep temp repos from finding an enclosing git repository. Every suite's `TMPDIR` is under `~/Projects/amc-probes/`, and the orchestrator's evidence is that no `.git` exists above it. The tests build their repos with `tempfile`, so they cannot find an enclosing repository. This is the point `StageCommand` (`:1184`) makes with its comment about a root with no deliverable index.
  - The before counts (29 of 98, 26 of `GitRepo`'s 46, and 2 of 27) are recorded in plan lines 167-169. They were a one-time baseline, not a check the change has to repeat.
  - Nothing that matters is left unchecked.
- Origin: a brief defect, new in this work.
- Suggested handling: record that the replay was replaced by the in-place run. A future brief should copy the whole tree or drop the step.

**Whole-change check**
- **Index and helper:**
  - `write_index` and the `INDEX` text match the brief's literal text exactly.
  - `GitRepo.setUp` calls the helper before its base commit.
  - `StatusCommand`'s walk, open-intake and compact tests call it before their first record, and earlier steps keep no index.
- **Moved paths:** I found no path S5 should have moved but left in place.
  - The S5 grep over both files, minus lines naming `deliverables/d000…`, returns only the three `Boundary` lines in `test_usage.py` (552, 553 and 555). Those stay by the brief.
  - `ApproveCommand`'s extra paths, the list at `:983`, and the three admission JSON values (`'deliverable': 'd0001'`) are all moved or added as the brief says. `body.txt` stays.
  - The `:1045` regex, the marker path with `d0001`, the `amc/d0001/phase-1` branch and the compact handoff path are all as the brief says.
  - The names `amc`, `FIXTURE`, `SPEC` and `run` remain.
- **`test_usage.py`:**
  - `UsageCommand.setUp` writes the two files as literal text, and the lap moved under D1. The expected values are unchanged.
  - `DeliverableAttribution` now has a nested `d0001-first` entry, with its own `intake.md` and its lap moved. The expected `laps` are unchanged.
  - There is no cross-suite import.
- **Behaviour:** no behavioural assertion is weakened, skipped or removed.
- **Tests and fakes:** no test would pass without the task, and there are no new fakes.
- **Terms:** I found no misuse of the glossary terms, and no citation by line numbers was added.

I read every line of both test files and the full diff. I did not read the plugin glossaries, which you listed as given but not required. The only other file I read besides the brief and the project glossary was `plan.md` lines 150-189, for the replay counts.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-1/move-the-test-fixtures-to-the-folder-per-deliverable-layout.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-move-the-test-fixtures-to-the-folder-per-deliverable-layout/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-move-the-test-fixtures-to-the-folder-per-deliverable-layout/claude/tests/test_usage.py, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-move-the-test-fixtures-to-the-folder-per-deliverable-layout/common/tests/test_amc_check.py

notes:
G1-1 [minor] open — The brief's replay step (`:49`) still cannot run as written, because copying the two test files breaks their `REPO`/`CLAUDE` path (`common/tests/test_amc_check.py:18`, `claude/tests/test_usage.py:18`; evidence: code path). The in-place run at c15ba4a0 (exit 0, `TMPDIR` under a folder with no enclosing git repository) gives the same after-count as the replay would, and the before counts are recorded in plan lines 167-169, so nothing is left unchecked. Origin: a brief defect, new in this work. Suggested handling: no code change; record that the replay was replaced by the in-place run, and in a future brief copy the whole tree or drop the step.

## Round 3 (recheck)

- Checked: `5edb95f7`
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Commands (orchestrator, in the worktree at `5edb95f7`, all pass): the brief's `test`, exactly as written; the spec's five checks; `amc_check.py diff <brief> --base amc/d0001/phase-5 --repo <worktree>` (ok). Diff checked: `git -C <worktree> diff c15ba4a0..HEAD -- common/tests/test_amc_check.py claude/tests/test_usage.py`.
- Note: the revision is the fix of review finding L1-1 (MINOR), fixed now by the owner's standing answer that minor findings are fixed (triage `triage.md` beside lap 1), so it is recorded here under the stage's "blocker fix" revision name.

I read the diff and the test at HEAD, and read `_allowed` at `common/scripts/amc_check.py:365-368`. I did not repeat the builder's throwaway-edit probe, so the mutation result is reasoned, not reproduced.

The diff touches only `common/tests/test_amc_check.py` in `test_directory_entry_matches_everything_under_it`. `claude/tests/test_usage.py` is unchanged. The allowed entry stays `docs/deliverables/d0001-fixture/design/`. The rejected fixture and its expected error path are now `docs/deliverables/d0001-fixture/designs/c.md`. That sibling shares the directory prefix text, which is what L1-1 asked for.

Reasoned result: `_allowed` uses `path.startswith(pattern)` when the pattern ends in "/". For `.../designs/c.md` against `.../design/` that is False, so the diff check exits 1 and the test passes. Under an `rstrip("/")` matcher the prefix `.../design` would match `.../designs/c.md`. The diff check would then exit 0 and the `assertEqual(code, 1)` would fail, which agrees with the builder's reported `0 != 1`. L1-1 is settled. I found no new notes.

read: diff, common/tests/test_amc_check.py, common/scripts/amc_check.py

notes:
L1-1 [minor] resolved
