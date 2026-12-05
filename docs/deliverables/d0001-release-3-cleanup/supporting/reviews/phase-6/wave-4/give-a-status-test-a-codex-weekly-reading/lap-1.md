---
type: review
summary: Codex lap 1 of the change that adds a status test with a Codex weekly reading
phase: 6
lap: 1
verdict: ready
reviewer: codex
codex_session: 01a22745-a6dd-7932-b6ef-1e219d504c05
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 2cce5550e59ebb510c6233adc7865eaac21c7b32
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of the change for one brief, in this worktree.
Read only: docs/deliverables/d0001-release-3-cleanup/phase-6/wave-4/give-a-status-test-a-codex-weekly-reading.md, the diff from `git diff amc/d0001/phase-6...HEAD`, the files that diff
touches, and docs/GLOSSARY.md. Do not look anywhere else. The change has already passed its
brief's test, the project's checks, and the check that it changes only the brief's files
(RULE-9).

When the host identifies this as a continued reviewer session, use the verified retained
baseline together with every supplied delta. Check the stated lap scope; continuation
does not change it. Report missing necessary context instead of guessing. Do not request
another lap solely to remain active or to consume an allowance (RULE-3, RULE-12).

Review as an adversary, but only for what matters:
1. Behavior that differs from what the brief asks for.
2. Correctness bugs: inputs or states that produce a wrong result or a crash.
3. A test that would still pass if the task were not done.
4. Keys, tokens or other secrets in the diff (RULE-17).
Suggest no speculative edge cases, and do not ask for work outside the brief.

Project policy: release-readiness-v1.
Under release-readiness-v1 a finding is BLOCKING only when evidenced impact prevents the
agreed deliverable or next authorized stage, violates an essential release constraint,
or is an unintended regression of previously working required behaviour. Other defects
and defensive improvements are MINOR and are recorded for later; they require no fix or
extra lap. A defensive safeguard against credible serious harm can still block.

No style or formatting findings. Report at most 10 findings, most important first, each
with its file, line (null if none), and one concrete remedy in `fix`. In `problem`, state
workflow/requirement, trigger, impact, evidence and reason for severity; distinguish a
confirmed regression (before revision and changed behaviour), an incomplete earlier fix,
an existing limitation, new functionality, or unknown origin. Label untested recovery and
uncertainty. First reported now does not establish a regression. The orchestrator records
the final disposition; do not rewrite raw history or claim a deferred issue is fixed.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome (2026-11-29)

- Raw verdict: ready, unchanged. Effective readiness: `readiness` reports `effective_verdict` ready and `gate_complete` true, with nothing open, deferred, accepted or not re-reviewed.
- No finding, so no fix and no follow-up lap. The checker raised no note either: gate round 1 (full, complete) passed.
- Checks: at `2cce5550` in the worktree, the brief's `test` as written (the new test alone, then the spec's five checks) and `diff` pass (gate round 1's commands; the worktree has not changed since).
- The lap ran under a minute (gpt-6-astra, xhigh, as its session file records); its events file gives 90 reasoning output tokens of 335 output tokens. Its session ran four commands: it read the project glossary, the whole diff, the brief and `claude/tests/test_usage.py` whole. As its prompt limits it, it read nothing else, so it did not read the code under test (`claude/scripts/amc_host.py`, `common/scripts/amc_check.py`); gate round 1's checker did not read those two files either.
- That the test exercises that code (orchestrator's own run, 2026-11-29, at `2cce5550`, read-only, scratch under `~/Projects/amc-probes/` and removed): `StatusUsageCodex` passes as written, and with `latest_codex_weekly` patched to return `None` it fails with `AssertionError: None != {'pct': 37, 'resets_at': '2100-01-01T00:00:00+00:00'}`, as the builder reported. An altered reading was not established: the run's patch for it returned a value of the wrong shape, so its failure (`TypeError`) shows nothing about the test.
- Laps: 1 used of 5, 4 left. Reviewed revision: `2cce5550`. Follow-up: not performed, none due. The change merges into the phase branch.
