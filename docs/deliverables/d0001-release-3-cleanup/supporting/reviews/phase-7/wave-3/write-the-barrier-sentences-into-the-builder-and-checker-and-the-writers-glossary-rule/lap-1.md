---
type: review
summary: Codex lap 1 of the change that writes the barrier sentences into the builder and checker, and the writer's glossary rule
phase: 7
lap: 1
verdict: ready
reviewer: codex
codex_session: 01a22901-8d0c-7f71-9ab2-78e1ae9350d7
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: a1155ff548391f84e9c3110ea7a3c74819657971
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of the change for one brief, in this worktree.
Read only: docs/deliverables/d0001-release-3-cleanup/phase-7/wave-3/write-the-barrier-sentences-into-the-builder-and-checker-and-the-writers-glossary-rule.md, the diff from `git diff amc/d0001/phase-7...HEAD`, the files that diff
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
- No finding from Codex and no checker note, so no fix and no follow-up lap. The gate took two rounds: round 1's checker had read the plan and the spec only in part, so that round was recorded incomplete and its `pass` not used; round 2's fresh checker read every input whole and passed (`supporting/gates/phase-7/wave-3/write-the-barrier-sentences-into-the-builder-and-checker-and-the-writers-glossary-rule.md` → `## Round 1 (full, incomplete)`, `## Round 2 (full)`). The change is the same revision in both rounds and in this lap.
- Checks: at `a1155ff5` in the worktree, the brief's `test`, the spec's five checks and `diff` pass (gate round 1; round 2 reuses them at the same revision). The session ran the `test` without its last step, the removal of its own probe folder, which Claude Code's built-in removal check refuses; the builder ran it whole and reported pass.
- The lap ran on gpt-6-astra at xhigh, as its session file records.
- Laps: 1 used of 5, 4 left. Reviewed revision: `a1155ff5`. Follow-up: not performed, none due. The change merges into the phase branch.
