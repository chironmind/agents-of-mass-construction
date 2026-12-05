---
type: review
summary: Codex lap 2 of the change that removes the index guards
phase: 5
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a223f3-c054-7322-a39d-6ac13a2dd519
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: cda6137a3da8baa47e0a0d10fbd0952f37c4f0dd
---

# Codex lap 2

## Prompt

You are the adversarial reviewer (RULE-3) of the change for one brief, in this worktree.
Read only: docs/deliverables/d0001-release-3-cleanup/phase-5/wave-4/remove-the-index-guards.md, the diff from `git diff amc/d0001/phase-5...HEAD`, the files that diff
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

This is lap 2; the change has been revised since lap 1. Read
everything the first paragraph lists, in full. These findings were open after lap 1;
`resolved` uses their numbers:
1. **L1-1** **BLOCKING** — `common/scripts/amc_check.py:659` — Confirmed regression: when d0001 has a committed spec/lap-1.md and active d0002 has no spec laps, recording lap 1 into d0001 now validates d0002's ledger and overwrites the working copy of d0001's committed review; the removed guard previously refused this, as reproduced with in-memory filesystem/Git doubles. This blocks because it violates review_admission's surviving requirement that committed laps cannot be recorded twice, allowing replacement of existing audit evidence. **Fix:** Pass the deliverable resolved from --out into review_admission and validate its committed subject ledger, preserving lap sequencing without restoring the inactive-deliverable guard.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Standing dispositions for this subject (orchestrator triage, `triage.md` beside lap 1): L1-1 is BLOCKING, as the reviewer says, a confirmed regression, and was sent to a fresh builder as a blocker fix, made in cda6137a; this lap reviews that fix. No finding is deferred or accepted.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Earlier findings

1. **RESOLVED** — common/scripts/amc_check.py:659 now passes the output deliverable ID into admission, which selects its committed ledger at common/scripts/amc_check.py:954; in-memory probes confirmed duplicate-lap rejection, valid next-lap admission, and preserved lap-limit enforcement.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome (2026-11-28)

- Raw verdict: ready, unchanged. Effective readiness: `readiness` reports `effective_verdict` ready and `gate_complete` true, with nothing open, deferred, accepted or not re-reviewed.
- L1-1 (BLOCKING, fixed in `cda6137a`): RESOLVED in this lap, which reviewed `cda6137a`. No new finding.
- Checks: at `cda6137a` in the worktree the brief's `test` (with the Codex suite), the spec's five checks and `diff` pass (gate round 2).
- Laps: 2 used of 5, 3 left. Follow-up: complete; nothing is due. The change merges into the phase branch.
