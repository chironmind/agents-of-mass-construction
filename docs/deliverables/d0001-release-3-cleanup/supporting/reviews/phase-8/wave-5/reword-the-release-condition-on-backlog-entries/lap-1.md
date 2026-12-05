---
type: review
summary: Codex lap 1 of the change that rewords the release condition on backlog entries
phase: 8
lap: 1
verdict: ready
reviewer: codex
codex_session: 01a22d7a-fe1f-7711-b75d-41751ac58ede
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 36af6e5fad6af82745e1c128cde25f509b802eb6
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of the change for one brief, in this worktree.
Read only: docs/deliverables/d0001-release-3-cleanup/phase-8/wave-5/reword-the-release-condition-on-backlog-entries.md, the diff from `git diff amc/d0001/phase-8...HEAD`, the files that diff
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
- No finding, so no fix and no follow-up lap: not performed, there being nothing to follow up. The gate before this lap had no checker note either (`supporting/gates/phase-8/wave-5/reword-the-release-condition-on-backlog-entries.md` → `## Round 1 (full)`).
- Checks: at `36af6e5f` in the worktree, the brief's `test`, run whole (the spec's five checks, the count of the new line and the leftover search), the spec's five checks and `diff` pass (gate round 1). The builder ran the same and reported pass.
- The lap ran on gpt-6-astra at xhigh, as its session file records. Its events show four commands, each ending with exit 0: the brief, the whole diff, `docs/GLOSSARY.md` and `AGENTS.md` whole with line numbers.
- Laps: 1 used of 5, 4 left. Reviewed revision `36af6e5f`; nothing was changed after it. The brief merges into the phase branch next.
