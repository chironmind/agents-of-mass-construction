---
type: log
summary: Pre-review gate of phase-1/wave-1/remove-the-demo-tools: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-1/wave-1/remove-the-demo-tools

Before round 1 (orchestrator, 2026-11-23): the build (`bc9a5339`) passed the brief's `test` and four of the five checks; `python3 -m unittest discover -s common/tests` failed with one test, `StageCommand.test_prints_the_marker_and_validates`, as it did on the phase branch without the change (`supporting/issue-candidates.md`, C10 and C11). A failed command is not a round, and no builder was sent back: the repair is not this brief's. The owner gave it to the phase's second brief (`supporting/decisions/20261123T040144Z-build-phase-1-failing-common-test.md`), which merged into the phase branch in `6c38026b`. The phase branch was then merged into this worktree (`8d67b8ac`), and the commands were run there.

## Round 1 (full)

- Checked: `8d67b8ac`
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `8d67b8ac`, all pass): the brief's `test`; `python3 -m unittest discover -s common/tests`; `python3 -m unittest discover -s claude/tests`; `python3 -m unittest discover -s tools`; `claude plugin validate claude` (passed with warnings); `python3 tools/backlog.py check` (61 entries, 0 errors); `diff` against `amc/d0001/phase-1` (ok).
- Disposition (orchestrator, 2026-11-23): pass, no note; no note of this subject is open, deferred or accepted. The `read:` line names every path under `Must read:`; the task told the checker to read each file whole, in parts where it is over the Read tool's limit (`docs/BACKLOG.md`, 1966 lines), and the reply names no file read in part.

read: W/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-1/remove-the-demo-tools.md, W/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, W/docs/deliverables/d0001-release-3-cleanup/spec.md, W/docs/GLOSSARY.md, diff, W/AGENTS.md, W/claude/AGENTS.md, W/claude/tests/test_host_layer.py, W/docs/BACKLOG.md

No new notes. The change matches the brief on every point I checked:
- The four files are deleted and `claude/demo/` no longer exists.
- `claude/AGENTS.md`:
  - The Layout row is rewritten to `common/demo/rough-idea.md` and "The demo project's rough idea (given to `/amc:intake`)".
  - The two Commands lines are gone.
  - The "Checked 2026-11-03" block's opening reads correctly without "for `demo/audit.py`". The "Cleanup" bullet keeps the `cleanupPeriodDays` facts and "it is unset here". The "Audit check" bullet is gone. The bullets citing runs 1 and 2 stay.
  - Step 4 of the release steps is removed.
- `AGENTS.md`: "demo tools, " is dropped from the `claude/` row, and the commands line now reads "(validate, load)".
- `test_host_layer.py`: `"demo"` is dropped from the folder list and the test stays.
- `docs/BACKLOG.md`: exactly the four Touches items are removed (B20 `cmd_deliverables;` and `; resolve_deliverable_boundary`, B21 `_saved_review_json; `, B24 `claude/tests/test_restart.py`). No other line changed.
- Leftover check: I ran the brief's `git grep -nwF` over `common claude codex tools AGENTS.md CLAUDE.md docs`, less `docs/supporting`, `docs/deliverables` and `docs/deliverables.md`. Only the `docs/GLOSSARY.md` "demo tools" row remains, which the brief allows. `git grep -n '"demo"' -- claude` has no hit.
- Leave-in-place items are untouched, as the brief requires: `docs/GLOSSARY.md`, `common/demo/rough-idea.md`, `codex/`, the `demo-restart/` folder name, and the notes citing runs 1 to 4.
- Only the deleted tests for the removed tools are gone. No other test is weakened or skipped.

pass
