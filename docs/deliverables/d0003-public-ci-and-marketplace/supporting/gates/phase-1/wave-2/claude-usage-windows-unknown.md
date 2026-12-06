---
type: log
summary: "Pre-review gate of phase-1/wave-2/claude-usage-windows-unknown: each round's checker notes, word for word."
---

## Round 1 (full)

- Checked: fbd795d
- Send-backs: 0 of 2, revision: draft
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's six `checks` and `amc_check.py diff` against `amc/d0003/phase-1`, all ok; suites ran with `TMPDIR` set to a `temp --root <worktree>` folder inside the worktree (git-ignored) and `PYTHONDONTWRITEBYTECODE=1`.

I found no new notes. The diff matches the brief on every point I checked, and I did not rerun the gate.

- **Script and test removal:** `claude/scripts/amc_statusline.py` and `claude/tests/test_amc_statusline.py` are deleted.
- **`amc_host.py`:**
  - `SNAPSHOT_MAX_AGE`, the `claude_usage` path, the `importlib.util` import and the module load are gone.
  - `_epoch` now lives in `amc_host.py` with the same body as the old one, and its callers are unchanged.
  - `read_windows` returns only `codex_weekly`.
  - `cmd_budget` handles the Claude kind as the brief says: it prints the exact unknown line, exits 0, appends its ledger record, and runs no `_estimate` for Claude.
  - `usage_status` is unchanged and now returns the one-window block through `read_windows`.
- **`claude/defaults.json`:** the three dead keys are removed; `common/scripts/amc_check.py` and its key list are untouched, as the brief says.
- **`common/tests/test_amc_check.py`:** the `AMC_CLAUDE_USAGE` line is removed from `setUp` with the comma fixed, and lines 1387 and 1401 are left alone.
- **`test_usage.py`:**
  - The five new tests are present, plus the renamed `_epoch` test.
  - The Claude-snapshot tests are removed and replaced by Codex-window versions.
  - I worked the numbers by hand. 92 + 1 + 3 = 96 stops, and 90 + 1 + 3 = 94 fits.
  - A `--codex-laps 3` call at 90% gives `fits 1 of 3`, and the reset date 1794000000 is 2026-11-06T21:20.
  - The expired case (1793000000) is earlier than NOW.
- **Dead code:** none left. `_is_num`, `_iso`, `NEXT_WEEK` and `RESET` all still have callers, and a `git grep` of the removed names across the scripts and tests finds only the allowed leftovers.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/claude-usage-windows-unknown.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/GLOSSARY.md, diff, .git/amc-worktrees/d0003/phase-1-claude-usage-windows-unknown/claude/defaults.json, .git/amc-worktrees/d0003/phase-1-claude-usage-windows-unknown/claude/scripts/amc_host.py, .git/amc-worktrees/d0003/phase-1-claude-usage-windows-unknown/claude/tests/test_usage.py, .git/amc-worktrees/d0003/phase-1-claude-usage-windows-unknown/common/tests/test_amc_check.py

pass

## Round 2 (recheck)

- Checked: 344c5ac
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker, in the worktree at 344c5ac: the brief's `test` (whole), the spec's six `checks` and `amc_check.py diff` against `amc/d0003/phase-1`, all ok; suites ran with `TMPDIR` in a `temp --root <worktree>` folder and `PYTHONDONTWRITEBYTECODE=1`. Notes given: lap 1's L1-1. Diff: `git -C .git/amc-worktrees/d0003/phase-1-claude-usage-windows-unknown diff fbd795d..HEAD -- <the brief's files>`, with `cmd_budget` as boundary evidence. The phase branch was merged into the worktree before the fix (c3bad77).

L1-1 [minor] resolved. The diff removes the unknown-window suffix from the partial-fit print in `cmd_budget`. `unknown_text` and `unknown` are still used: `unknown` is filled in the loop, and `unknown_text` feeds the final `print(unknown_text or "ok")`. A partial fit needs `held`, which is set only for a readable window. Codex checks one window, so `unknown` is empty whenever a partial fit is possible.

I raised no new note.

pass
