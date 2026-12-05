---
type: review
summary: Codex lap 1 of wave 4's change: the controller and brief parameters removed, the phase's sweep run
phase: 4
lap: 1
verdict: ready
reviewer: codex
codex_session: 01a2100f-7c94-73f0-994d-cd9530c70fab
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 6a6246e988ba50aa46f03aeaaec86b75dc0a5e1e
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of the change for one brief, in this worktree.
Read only: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/wave-4/remove-the-controller-and-brief-parameters-and-sweep-the-phase.md, the diff from `git diff amc/d0001/phase-4...HEAD`, the files that diff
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

## Outcome (2026-11-25)

- Raw verdict: ready, unchanged. Effective readiness: ready (`readiness`: `gate_complete` true; nothing open, deferred, accepted or not re-reviewed).
- Laps: 1 used of 5, 4 left. No extra lap was asked for.
- Reviewed revision: the change at `6a6246e9` on `amc/d0001/brief/phase-4/remove-the-controller-and-brief-parameters-and-sweep-the-phase`: the build's one commit. The lap file was added in 06d51f50. The lap read the whole change.
- New findings: none, so no triage record is written and `docs/KNOWN-ISSUES.md` gains nothing. The builder reported no candidate issue.
- Brief correction: the builder's run of the brief's `test` failed at its S3 step, whose `-w` and `import .*review_policy` also matched Codex's own `import amc_codex_review_policy` lines (8). The step was set to the plan's S3 pattern as a RULE-16 small correction (`321df538`), gated on `phase-4/brief/remove-the-controller-and-brief-parameters-and-sweep-the-phase` (round 4, recheck, pass, `9b5e745e`). The change itself was not altered.
- Checks: at `6a6246e9` in the worktree the corrected brief's `test` (signature asserts, the spec's five checks, S3 and the Codex suite), each of the spec's five checks run alone, and `diff` pass. The gate (`supporting/gates/phase-4/wave-4/remove-the-controller-and-brief-parameters-and-sweep-the-phase.md`): round 1, full, passed with no note.
- Sweep: S1 and S2 return only the plan's allowed lines (the three `test_deliverables.py` lines moved from 156, 159 and 238 to 171, 174 and 253, unchanged), plus the lines of wave 1's `assertNotIn` and wave 3's new tests, which plan line 133 allows. S3 returns nothing. S4 (5 lines) and S5 (2 sites) are unchanged since `d7027dd5`, as checked against Codex's plan at wave 3's start (wave 3's lap-1 outcome).
- Follow-up: complete. Nothing was fixed, so no correction is waiting for a lap. The change merges into the phase branch.
