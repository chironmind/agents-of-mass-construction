---
type: review
summary: Independent review of the phase 6 Codex implementation
phase: 6
lap: 2
verdict: ready with edits
reviewer: claude
claude_session: 292618f5-9163-486c-9387-b298517dd2b9
reviewer_model: claude-opus-5-5
reviewer_effort: xhigh
reviewed: ec0fafc691a7f1ddb57318d9f1f37b077b304766
---

# Claude lap 2

## Prompt

Independently review the implementation for phase 6 Codex handoff 1. Assess correctness against the handoff and approved spec, observable status and report behavior, historical ledger rows, lock ownership and test coverage. Use the AMC review schema. Give concrete, in-scope findings or ready. Use only the supplied evidence.

Packet SHA-256 `4d0d9c594e04938e2dac753a60db6f798053f198b6f4ad4d5ded0b239212f660`. Claude CLI `2.1.332`, StructuredOutput only. Native effort probe confirmed xhigh.

## Reply

### Earlier findings

1. **RESOLVED** — codex/reference/sites.md:17-19 now sends readers to full status `usage.windows` for cached account readings, `amc_usage.py report` for session counters and `amc_audit.py` for read-only totals, matching host-codex.md.
2. **RESOLVED** — codex/reference/host-codex.md:384 now reads "This exports only the allowlisted committed facts", which restores the limit from plan step 4 and keeps the report/audit pointer.
3. **RESOLVED** — codex/tests/test_iteration.py:291-292 builds the controller with `output=messages.append`, and :303 asserts the exact held-lock message, so the False return is tied to the branch at amc_run.py:463-464.

### Findings

1. **MINOR** — `codex/tests/test_runtime.py:360` — The compact case's only check that tells "hook skipped" apart from "hook called and discarded" is `hook.assert_not_called()`, because compact_status (amc_check.py:1266-1273) never copies `usage` and `assertNotIn('usage', compact)` passes either way. Nothing shows that patching `check.HOST_MODULE.usage_status` intercepts the hook common resolves, so a mis-aimed patch would pass vacuously. **Fix:** Inside the same `patch.object(check.HOST_MODULE, 'usage_status')` block, also run `check.main(command)` without `--compact` and assert `hook.call_count == 1` before the compact call, so the mock is shown to be the hook common calls.
2. **MINOR** — `codex/tests/test_review_migration.py:217` — No Codex test pins the `unlink_on_error=True` that all three callers pass (amc_manage.py:144, amc_run.py:462, 505): the new tests fail inside the critical section after the lock is written, so changing the flag to False would still pass. For the migration this flag is a real behaviour change, since its old `open('x')` write sat outside the unlinking `finally`, yet handback.md:11 says write failure has regression coverage. **Fix:** Add a case that patches `check.os.fdopen` with a failing stand-in like common's `failing_fdopen` (common/tests/test_amc_check.py:1274-1277) around `amc_manage.initialize` and one wave writer, asserting the OSError propagates and no lock remains, or else reword handback.md:11 to say only critical-section failure is covered in Codex.

**Verdict:** ready with edits

## Open findings

1. **L2-1** **MINOR** — `codex/tests/test_runtime.py:360` — The compact case's only check that tells "hook skipped" apart from "hook called and discarded" is `hook.assert_not_called()`, because compact_status (amc_check.py:1266-1273) never copies `usage` and `assertNotIn('usage', compact)` passes either way. Nothing shows that patching `check.HOST_MODULE.usage_status` intercepts the hook common resolves, so a mis-aimed patch would pass vacuously. **Fix:** Inside the same `patch.object(check.HOST_MODULE, 'usage_status')` block, also run `check.main(command)` without `--compact` and assert `hook.call_count == 1` before the compact call, so the mock is shown to be the hook common calls.
2. **L2-2** **MINOR** — `codex/tests/test_review_migration.py:217` — No Codex test pins the `unlink_on_error=True` that all three callers pass (amc_manage.py:144, amc_run.py:462, 505): the new tests fail inside the critical section after the lock is written, so changing the flag to False would still pass. For the migration this flag is a real behaviour change, since its old `open('x')` write sat outside the unlinking `finally`, yet handback.md:11 says write failure has regression coverage. **Fix:** Add a case that patches `check.os.fdopen` with a failing stand-in like common's `failing_fdopen` (common/tests/test_amc_check.py:1274-1277) around `amc_manage.initialize` and one wave writer, asserting the OSError propagates and no lock remains, or else reword handback.md:11 to say only critical-section failure is covered in Codex.
