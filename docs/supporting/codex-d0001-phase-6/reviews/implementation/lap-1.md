---
type: review
summary: Independent review of the phase 6 Codex implementation
phase: 6
lap: 1
verdict: ready with edits
reviewer: claude
claude_session: 0e4e909e-8fa0-4f16-a4f8-0e2dc6eb8505
reviewer_model: claude-opus-5-5
reviewer_effort: xhigh
reviewed: b16c15c0cb9951c1d46456755a23e5311b22744d
---

# Claude lap 1

## Prompt

Independently review the implementation for phase 6 Codex handoff 1. Assess correctness against the handoff and approved spec, observable status and report behavior, historical ledger rows, lock ownership and test coverage. Use the AMC review schema. Give concrete, in-scope findings or ready. Use only the supplied evidence.

Packet SHA-256 `f1bde00b612feb3eedbb74deba3f8bbc7bf76d929e727b52ec155567345c6a82`. Claude CLI `2.1.332`, StructuredOutput only. Native effort probe confirmed xhigh.

## Reply

### Findings

1. **MINOR** — `codex/reference/sites.md:17` — The export reference still says to "use native status for the live counters", but full status now returns only cached `usage.windows`. Token counters come from `amc_usage.py report` and the read-only audit, as the updated README and host-codex.md now say. **Fix:** Change the sentence so it points to full status `usage.windows` for account readings and to the native usage report and read-only audit for counters, matching host-codex.md:384-385.
2. **MINOR** — `codex/reference/host-codex.md:384` — The rewritten Update line says the export "exports committed project facts". It drops the earlier "only ... allowlisted" limit, which plan step 4 keeps ("exports committed facts only") and sites.md:13-18 enforces. **Fix:** Restore the limit, e.g. "This exports only committed allowlisted facts.", and keep the new sentence on where the usage report and audit give counters.
3. **MINOR** — `codex/tests/test_iteration.py:301` — For `refresh_wave_gate`, the held-lock case is checked only by `assertFalse`. That function also returns False at amc_run.py:457, 470 and 476, so the test does not show that the held-lock branch is the one that ran. **Fix:** Build the controller with a capturing `output` and assert that it received 'Wave continuation remains unresolved while a stage lock exists.' along with the False return.

**Verdict:** ready with edits

## Open findings

1. **L1-1** **MINOR** — `codex/reference/sites.md:17` — The export reference still says to "use native status for the live counters", but full status now returns only cached `usage.windows`. Token counters come from `amc_usage.py report` and the read-only audit, as the updated README and host-codex.md now say. **Fix:** Change the sentence so it points to full status `usage.windows` for account readings and to the native usage report and read-only audit for counters, matching host-codex.md:384-385.
2. **L1-2** **MINOR** — `codex/reference/host-codex.md:384` — The rewritten Update line says the export "exports committed project facts". It drops the earlier "only ... allowlisted" limit, which plan step 4 keeps ("exports committed facts only") and sites.md:13-18 enforces. **Fix:** Restore the limit, e.g. "This exports only committed allowlisted facts.", and keep the new sentence on where the usage report and audit give counters.
3. **L1-3** **MINOR** — `codex/tests/test_iteration.py:301` — For `refresh_wave_gate`, the held-lock case is checked only by `assertFalse`. That function also returns False at amc_run.py:457, 470 and 476, so the test does not show that the held-lock branch is the one that ran. **Fix:** Build the controller with a capturing `output` and assert that it received 'Wave continuation remains unresolved while a stage lock exists.' along with the False return.
