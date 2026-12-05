---
type: log
summary: Pre-review gate of phase-4/wave-1/drop-the-controller-lock-from-the-deliverable-start: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-4/wave-1/drop-the-controller-lock-from-the-deliverable-start

## Round 1 (full, incomplete)

- Checked: `4ecbc395`
- Send-backs: 0 of 2, revision: draft
- Missing: the spec's `## Decisions`, the part the brief names (its `## Context`). The checker's own reply says it did not open the spec: ~/Projects/amc/.git/amc-worktrees/d0001/phase-4-drop-the-controller-lock-from-the-deliverable-start/docs/deliverables/d0001-release-3-cleanup/spec.md
- Commands (orchestrator, in the worktree at `4ecbc395`, all pass, with `TMPDIR` under `~/Projects/amc-probes/`): the brief's `test`, exactly as written (it includes `codex/tests`); `python3 -m unittest discover -s common/tests`; `python3 -m unittest discover -s claude/tests`; `python3 -m unittest discover -s tools`; `claude plugin validate claude`; `python3 tools/backlog.py check`; `amc_check.py diff <brief> --base amc/d0001/phase-4 --repo <worktree>` (ok).
- Disposition (orchestrator, 2026-11-24): incomplete. It raised no note. Round 2 runs as `full` with a fresh checker.

read: docs/deliverables/d0001-release-3-cleanup/phase-4/wave-1/drop-the-controller-lock-from-the-deliverable-start.md, docs/deliverables/d0001-release-3-cleanup/spec.md (not opened: the spec's `## Decisions` section was not read, and I only counted its lines), docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md (only lines 40-51 and 166-220, the parts about this brief and wave 1), docs/GLOSSARY.md, diff, common/scripts/amc_context.py, common/tests/test_deliverables.py

I read the brief, the diff, the glossary and both touched files whole. I read the plan only in the parts named above. I did not open the spec's body, so none of the notes or the pass rests on it.

The diff matches the brief. `locked(self)` has no `controller` parameter, no controller flock and no `fcntl` import, and it keeps the run lock. `start` calls `self.locked()`. `start`'s and `boundary`'s `controller` parameters and `controller_pid` are untouched, as the brief says. Nothing outside the two files is touched. The leftover check holds: `git grep` for `fcntl` and `amc-controller.lock` in `common/scripts` returns nothing. `controller` appears only in `boundary` (`:244`, `:250`) and `start` (`:286`, `:310`).

The first new test would fail before the change. It holds the flock from a second open file, so the old code would have refused the start. The second test pins the run-lock refusal and that the lock file stays. It would also pass before the change, which is fine, since its job is to pin behaviour the change keeps.

pass

## Round 2 (full)

- Checked: `4ecbc395`
- Send-backs: 0 of 2, revision: draft
- Commands: round 1's, at the same `4ecbc395`, all pass; the change is unchanged since.
- The paths in the reply below are relative to the change's worktree. Its `read:` line holds every path of the task's `Must read:`, each read whole.
- Disposition (orchestrator, 2026-11-24): pass. No note is open.

read: docs/deliverables/d0001-release-3-cleanup/phase-4/wave-1/drop-the-controller-lock-from-the-deliverable-start.md, docs/deliverables/d0001-release-3-cleanup/spec.md, docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md, docs/GLOSSARY.md, diff, common/scripts/amc_context.py, common/tests/test_deliverables.py

I read every must-read file whole with the Read tool, and the diff in full. I did not read the plugin glossaries.

The change matches the brief and the plan's Wave 1, item 2.
- Code: `locked(self)` has no `controller` parameter and no `amc-controller.lock` flock, and `import fcntl` is gone. The run-lock block is dedented, still uses `O_CREAT | O_EXCL`, and still unlinks the lock in `finally`. `start` calls `self.locked()`. `start`'s `controller` parameter, `boundary`'s, `controller_pid` and `self.boundary(current, controller)` are left alone, as the brief says.
- Tests: the two new tests in `Deliverables` are named for one outcome each, and their expected values are written out. The first holds `flock(LOCK_EX)` on a second open of `.git/amc-controller.lock` and expects `id == 'd0001'`. With the old code that flock would have refused the start, so the test fails without the task. The second creates `amc-run.lock` and expects `ContextError` containing "Project run lock is held", with the lock file still present. It passes before the change too, but the brief asks it to pin the run lock being kept.
- Spec: nothing in `## Decisions` is contradicted. Removing the flock is the plan's own choice, which the plan flags for the owner at the plan stop. It is not a defect in this change.
- Glossary: I found no term used other than as `docs/GLOSSARY.md` defines it.

pass
