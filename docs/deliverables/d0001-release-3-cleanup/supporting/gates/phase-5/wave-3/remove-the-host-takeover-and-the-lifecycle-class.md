---
type: log
summary: "Pre-review gate of phase-5/wave-3/remove-the-host-takeover-and-the-lifecycle-class: each round's checker notes, word for word (RULE-11)."
---

# Gate: phase-5/wave-3/remove-the-host-takeover-and-the-lifecycle-class

## Round 1 (full, incomplete)

- Checked: `b94397cf`
- Send-backs: 0 of 2, revision: draft
- Missing: every file the change touches, read whole (`common/scripts/amc_check.py`, `common/scripts/amc_context.py`, `claude/scripts/amc_host.py`, `common/tests/test_deliverables.py`, `claude/tests/test_usage.py`, `claude/tests/test_host_layer.py`); the project's `docs/GLOSSARY.md` ("not opened"); and the plan's `## Briefs` section, absent from the `read:` line (plan "lines 11-124, 195-234"). All are named in the task's `Must read:`; the checker's own text and `read:` line say so.
- Commands (orchestrator, in the worktree at `b94397cf`, all pass): the brief's `test`, exactly as written (the five spec checks and the Codex suite); `python3 -m unittest discover -s common/tests`; `python3 -m unittest discover -s claude/tests`; `python3 -m unittest discover -s tools`; `claude plugin validate claude`; `python3 tools/backlog.py check`; `amc_check.py diff <brief> --base amc/d0001/phase-5 --repo <worktree>` (ok).
- Disposition (orchestrator, 2026-11-28): incomplete. No note was raised. Round 2 runs as `full` with a fresh checker, told each file's line ranges to read.

I found no problems in this change. I did not read the six touched files whole, so the gate's `read:` check against `Must read:` may not match.

I read the brief, the plan sections (Approach, Wave 3, Briefs), the full diff, and these parts of the touched files:
- `common/scripts/amc_check.py`: lines 800-900 and 1290-1310, plus greps.
- `common/scripts/amc_context.py`: lines 1-40, plus greps.
- `claude/scripts/amc_host.py`: imports and greps only.
- The three test files: the hunks, the import blocks, and `common/tests/test_deliverables.py` lines 55-95.

**Leftover check:** I ran it over the seven files. It returned only the allowed hits:
- `amc_check.py:125` (`module.core = _Core()`).
- `test_host_layer.py:97-98`, the brief's new "not in the host file" test.
- `test_deliverables.py:161-175`, the brief's new tests naming removed things.

The brief also allows `claude/tests/test_host_layer.py:243`. It no longer matched, because the pattern `deliverable_boundary` is not on that line. It is outside the diff, and the brief says it stays until the Claude texts brief.

I found no other hit outside the seven files in the paths I searched. `AGENTS.md:220-223` still names `deliverable_boundary` and `resolve_deliverable_boundary`. The plan assigns that to the common-texts brief (row 5), so it is not a problem here.

**Behaviour against the brief:**
- **`_run_lock`:** it uses the same `O_EXCL` open and the same `ContextError` text. It writes `'deliverable start'` and unlinks in `finally`. A held lock is left in place, because the `FileExistsError` is raised before the `try`.
- **Hook and commands:** `start_deliverable` calls no hook. `context` prints the context only. `--boundary` and `deliverable-resolve` are removed.
- **Dead code and fixture:** `Lifecycle`, the boundary section of the Claude host, `test_usage.Boundary` and the fixture host `amc_host.py` are removed.
- **Imports:** every import that remains in `amc_context.py` and `amc_host.py` is still used.
- **`_Core` and `_require_common`:** both stay, as the brief says.
- **New tests:** each new test matches the brief, and phase 4's held-lock test is unchanged.

read: docs/deliverables/d0001-release-3-cleanup/phase-5/wave-3/remove-the-host-takeover-and-the-lifecycle-class.md, docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md (lines 11-124, 195-234), diff, common/scripts/amc_check.py (lines 800-900, 1290-1310 only), common/scripts/amc_context.py (lines 1-40 only), common/tests/test_deliverables.py (lines 1-20, 55-95 only); NOT whole: claude/scripts/amc_host.py, claude/tests/test_usage.py, claude/tests/test_host_layer.py, docs/GLOSSARY.md (not opened)

pass

## Round 2 (full)

- Checked: `b94397cf`
- Send-backs: 0 of 2, revision: draft
- Commands: as round 1, unchanged at `b94397cf`.
- Disposition (orchestrator, 2026-11-28): complete. Every `Must read:` path is on the `read:` line, the plan with the three ranges the task named. No note is open; the gate passes. Review lap 1 follows.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-host-takeover-and-the-lifecycle-class/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-3/remove-the-host-takeover-and-the-lifecycle-class.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-host-takeover-and-the-lifecycle-class/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md (partial: 11-124, 195-234, 290-300), ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-host-takeover-and-the-lifecycle-class/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-host-takeover-and-the-lifecycle-class/common/scripts/amc_check.py, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-host-takeover-and-the-lifecycle-class/common/scripts/amc_context.py, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-host-takeover-and-the-lifecycle-class/claude/scripts/amc_host.py, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-host-takeover-and-the-lifecycle-class/common/tests/test_deliverables.py, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-host-takeover-and-the-lifecycle-class/claude/tests/test_usage.py, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-host-takeover-and-the-lifecycle-class/claude/tests/test_host_layer.py

Leftover check, run as written over the brief's seven files in the worktree:
- It returns `common/scripts/amc_check.py:125` (`module.core = _Core()`). The brief allows it.
- It returns the new test lines in `common/tests/test_deliverables.py:161, 169-175`. They name removed things to show them gone, which the brief allows.
- It returns `claude/tests/test_host_layer.py:97-98`. That is the new `"def deliverable_boundary"` test, which the brief allows.
- Nothing is returned for `common/scripts/amc_context.py`, `claude/scripts/amc_host.py` or `claude/tests/test_usage.py`. The fixture host file is deleted.

The Codex C1 pattern (`Lifecycle|_Core\(\)|require_current_context|'--boundary'|\.index_hash\b|\.pin\b|\.layout\b`) over `codex/` printed nothing.

Round 1's report about `claude/tests/test_host_layer.py:243` is not a difference from the brief.
- That line is now `test_host_layer.py:235`: `"the deliverable boundary hook"` in the `Host-specific files` test list. Removing the `Boundary` test shifted its line number.
- The text has a space between "deliverable" and "boundary", so the pattern's `deliverable_boundary` never matched it. The brief's mention of `:243` in the leftover check was inexact.
- The line was not changed and stays until row 8 drops it, as the brief says.

pass
