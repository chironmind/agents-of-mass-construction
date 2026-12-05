---
type: log
summary: Pre-review gate of phase-6/wave-4/give-a-status-test-a-codex-weekly-reading: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: 2cce5550
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator), at `2cce5550` in the worktree: the brief's `test` as written passed, exit 0 (the new test alone, 1 test; common 137 tests, claude 57, tools 32; `claude plugin validate claude` passed with warnings; `backlog.py check` 62 entries, 0 errors); `amc_check.py diff` returned ok. The spec's five checks ran only inside the brief's `test`, which sets `TMPDIR` under `~/Projects/amc-probes/`; they were not run a second time outside it.
- Disposition (orchestrator, 2026-11-29): complete, pass. The `read:` line names every path under `Must read:` (the brief, the spec, the candidates file, the decision record that added the brief, the project glossary, the diff and the one touched file). `claude/scripts/amc_host.py` and `common/scripts/amc_check.py` were given, not required; the checker says it did not read them. No note, so nothing to fix and no send-back. The change goes to review lap 1.

I found no notes. The diff adds only `StatusUsageCodex(UsageFixture).test_status_reports_a_codex_weekly_reading` to `claude/tests/test_usage.py`, and it matches the brief.

- **Codex session:** it uses a session with a weekly limit of 37% resetting at 4102444800.
- **Assertions:** `codex_weekly` must equal `{"pct": 37, "resets_at": "2100-01-01T00:00:00+00:00"}`, and both Claude windows must be `None`.
- **Class placement:** the new class sits after `UsageFixture`, as the brief says.
- **Existing tests:** `StatusUsage` and every other test are unchanged, so nothing is weakened.
- **No test passing without the task:** the reset date is in the future, so an altered or lost `codex_weekly` reading would fail the test.
- **Terms and citations:** I saw no term used against the glossary and no citation by line number. The brief's line numbers are explicitly "at the branch HEAD".

I did not read `amc_host.py` or `amc_check.py`. The brief's claims about them were enough, and the gate already ran the test.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-give-a-status-test-a-codex-weekly-reading/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-4/give-a-status-test-a-codex-weekly-reading.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-give-a-status-test-a-codex-weekly-reading/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-give-a-status-test-a-codex-weekly-reading/docs/deliverables/d0001-release-3-cleanup/supporting/issue-candidates.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-give-a-status-test-a-codex-weekly-reading/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261129T121550Z-merge-phase-6-add-fix-brief.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-give-a-status-test-a-codex-weekly-reading/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-give-a-status-test-a-codex-weekly-reading/claude/tests/test_usage.py

pass
