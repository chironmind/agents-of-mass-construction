---
type: review
summary: Independent review of the phase 6 Codex plan
phase: 6
lap: 2
verdict: ready with edits
reviewer: claude
claude_session: 913acc15-ad03-4bce-a789-de9918d2823c
reviewer_model: claude-opus-5-5
reviewer_effort: xhigh
---

# Claude lap 2

## Prompt

Independently review the plan for phase 6 Codex handoff 1. Assess correctness against the handoff and approved spec, observable status and report behavior, historical ledger rows, lock ownership and test coverage. Use the AMC review schema. Give concrete, in-scope findings or ready. Use only the supplied evidence.

Packet SHA-256 `9713531062c9b5b6bc38a4cba749134c3e89015a4f4b6f0a720d1f6ec1b389b0`. Claude CLI `2.1.332`, StructuredOutput only. Native effort probe confirmed xhigh.

## Reply

### Earlier findings

1. **RESOLVED** — plan.md:19 sets the hook's return to exactly {"windows": read_ledger(root)["windows"]} ({"windows": {}} before a reading) and says renderMeters reads usage.windows; plan.md:20 replaces the status test with a windows-only full-status check before and after a reading.
2. **RESOLVED** — plan.md:21 says both report modes leave the old field out of returned rows while a stored old row keeps it, with its counters and other fields kept through refresh, and tests old session and registration rows that carry a stored deliverable.
3. **RESOLVED** — plan.md:19 replaces the amc_run.py:228–229 summary read with the provider's entries from read_ledger(root)["windows"] after refresh and the budget check, and plan.md:20–21 name the replaced status test, the NativeUsage report test and the DeliverableRuntime test, recording both extra tests under Unsettled.
4. **RESOLVED** — plan.md:20 runs the Codex host's compact status command, checks the usage hook is never called and records the usage=None versus missing-key difference under Unsettled; the missing key comes from common's compact_status (amc_check.py:1266-1276), which the end check keeps unchanged.
5. **RESOLVED** — plan.md:23 places the three meters on the Claude page that reads full status, where Codex's hook keeps the cached windows, notes that Codex's optional page has no meters under codex/reference/sites.md, and has the docs say where each reading is available.
6. **RESOLVED** — plan.md:22 tests stale-lock recovery with a plain-text lock, a {what, pid} lock and a {time, what} lock, each shown as text, and states no lock reader needs a pid; plan.md:13 keeps older lock text displayable.

### Findings

1. **MINOR** — `docs/supporting/codex-d0001-phase-6/plan.md:21` — For new rows written after a start, the DeliverableRuntime test checks only report output, and both reports strip 'deliverable' from every returned row. So it would still pass if amc_usage.py:70, 75 or 241 (handoff line 108) kept writing the field into new stored rows, which is the main change in step 2. **Fix:** Have the test read the stored ledger directly after a start and check that the new session, registration and resolved-alias rows have no 'deliverable' key, apart from the report-output checks.

**Verdict:** ready with edits

## Open findings

1. **L2-1** **MINOR** — `docs/supporting/codex-d0001-phase-6/plan.md:21` — For new rows written after a start, the DeliverableRuntime test checks only report output, and both reports strip 'deliverable' from every returned row. So it would still pass if amc_usage.py:70, 75 or 241 (handoff line 108) kept writing the field into new stored rows, which is the main change in step 2. **Fix:** Have the test read the stored ledger directly after a start and check that the new session, registration and resolved-alias rows have no 'deliverable' key, apart from the report-output checks.
