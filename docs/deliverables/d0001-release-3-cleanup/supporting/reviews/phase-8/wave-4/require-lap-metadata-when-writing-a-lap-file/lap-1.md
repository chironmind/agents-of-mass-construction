---
type: review
summary: Codex lap 1 of the change that requires lap metadata when a lap file is written
phase: 8
lap: 1
verdict: ready
reviewer: codex
codex_session: 01a22d47-407a-7910-beb7-17b5bc9f74b9
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 2f5ec56a8ba3abd45b25aa4c0efe594d1ccdd835
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of the change for one brief, in this worktree.
Read only: docs/deliverables/d0001-release-3-cleanup/phase-8/wave-4/require-lap-metadata-when-writing-a-lap-file.md, the diff from `git diff amc/d0001/phase-8...HEAD`, the files that diff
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

## Outcome (2026-11-30)

- Raw verdict: ready, unchanged. Effective readiness: `readiness` reports `effective_verdict` ready and `gate_complete` true, with nothing open, deferred, accepted or not re-reviewed.
- No finding, so no fix and no follow-up lap: not performed, there being nothing to follow up. The gate before this lap had no checker note either (`supporting/gates/phase-8/wave-4/require-lap-metadata-when-writing-a-lap-file.md` → `## Round 1 (full)`).
- Checks: at `2f5ec56a` in the worktree, the brief's `test`, run whole (the spec's five checks, the Codex suite with 315 tests, the signature check, the `ast` walk and the leftover search), the spec's five checks and `diff` pass (gate round 1). The builder ran the same and reported pass, in its second final message; its first was the single word "placeholder".
- The lap ran on gpt-6-astra at xhigh, as its session file records. Its events show seven commands: `docs/GLOSSARY.md`, the brief, the whole diff, `common/tests/test_amc_check.py` lines 780-900 and 325-490, `common/scripts/amc_check.py` lines 580-745, and one search of those two files for `render_lap(`, `validate_meta(`, `reviewer_model` and `reviewer_effort`. It did not search `codex/` for callers by a command of its own. That no caller in `common`, `claude`, `tools` or `codex` is left without metadata was checked by the gate's checker (`git grep` over those four folders) and by the brief's `test` (the `ast` walk over `common/tests` and `codex/tests`, and the Codex suite).
- Laps: 1 used of 5, 4 left. Reviewed revision `2f5ec56a`; nothing was changed after it. The brief merges into the phase branch next.
