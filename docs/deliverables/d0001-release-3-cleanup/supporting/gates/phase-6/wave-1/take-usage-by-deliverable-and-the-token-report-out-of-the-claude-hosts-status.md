---
type: log
summary: Pre-review gate of phase-6/wave-1/take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: 69a6bff1
- Send-backs: 0 of 2, revision: draft

I found no new notes, so the result is `pass`. I did not rerun the gate's tests or checks.

- **Brief match:** The diff matches every part of the brief, and I found no behaviour that differs from it.
  - **Removed code:** `STAGE_MARK`, `_session_deliverable`, the deliverable tracking in `read_claude_messages`, `WINDOWS`, `import subprocess` and `HOST`'s own `_epoch` are gone.
  - **Reports and budget:** `usage_report`, `format_usage` and `_lap_sessions` carry no deliverable. `cmd_budget` records none, and no longer calls `core.deliverable_context`.
  - **Status:** `usage_status` returns only `{"windows": ...}` and makes no `usage_report` call or transcript read.
  - **`_epoch`:** `HOST` loads the status-line script's `_epoch` by path. I checked that script for import-time side effects: it has only definitions and an `if __name__ == "__main__"` guard, so there are none. Its `_epoch` gives the same results as the old one for numbers, booleans, ISO strings and unparseable text.
  - **`_main_root_time`:** it now calls `core._git_run(root, [...])`. That has the same `returncode` and `stdout` fields as the old `subprocess.run`, so the return value is unchanged.
- **Tests:** The new tests assert expected values written in the brief, and the changes to `StatusUsage` follow it.
  - **Status test (a):** it patches `read_claude_messages`, `read_codex_sessions` and `usage_report` to raise, then calls `core.project_status`. It would fail on the old code, which ran the report.
  - **Test (b):** it asserts the exact key set of a report row and the new header, and would fail on the old `deliverable` column.
  - **Tests (c) and (d):** these cover the laps, the budget log and `_epoch` as the brief lists. The helpers `CHECK`, `call`, `result` and `usage` moved into `UsageCommand`.
  - **No weakening:** `DeliverableAttribution` is removed only with the code it tested. No other test was weakened or skipped.
- **Real-use evidence:** none of this was exercised against real transcripts. My judgement rests on reading the code paths.
- **Not read:** none of the required files.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-1/take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status/docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status/claude/scripts/amc_host.py, ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status/claude/tests/test_usage.py

pass
