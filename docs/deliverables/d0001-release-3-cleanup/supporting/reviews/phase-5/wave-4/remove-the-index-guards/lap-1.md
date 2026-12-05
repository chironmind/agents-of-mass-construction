---
type: review
summary: Codex lap 1 of the change that removes the index guards
phase: 5
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a223e6-d916-7500-b1aa-387aa52c61c3
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 20c99481c517625c048c4d7138f07c85f5729cea
---

# Codex lap 1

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

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Findings

1. **BLOCKING** — `common/scripts/amc_check.py:659` — Confirmed regression: when d0001 has a committed spec/lap-1.md and active d0002 has no spec laps, recording lap 1 into d0001 now validates d0002's ledger and overwrites the working copy of d0001's committed review; the removed guard previously refused this, as reproduced with in-memory filesystem/Git doubles. This blocks because it violates review_admission's surviving requirement that committed laps cannot be recorded twice, allowing replacement of existing audit evidence. **Fix:** Pass the deliverable resolved from --out into review_admission and validate its committed subject ledger, preserving lap sequencing without restoring the inactive-deliverable guard.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `common/scripts/amc_check.py:659` — Confirmed regression: when d0001 has a committed spec/lap-1.md and active d0002 has no spec laps, recording lap 1 into d0001 now validates d0002's ledger and overwrites the working copy of d0001's committed review; the removed guard previously refused this, as reproduced with in-memory filesystem/Git doubles. This blocks because it violates review_admission's surviving requirement that committed laps cannot be recorded twice, allowing replacement of existing audit evidence. **Fix:** Pass the deliverable resolved from --out into review_admission and validate its committed subject ledger, preserving lap sequencing without restoring the inactive-deliverable guard.

## Outcome (2026-11-28)

- Raw verdict: not ready, unchanged. Effective readiness: `readiness` reports `gate_complete` false, with L1-1 open as blocking until lap 2 reviews the fix.
- L1-1 (BLOCKING, a confirmed regression of the rule that a committed lap is never recorded twice; triage `triage.md` beside this lap: blocking): fixed by a fresh builder in `cda6137a` on `amc/d0001/brief/phase-5/remove-the-index-guards`, after the phase branch was merged over the change (`68d4e774`). `cmd_review` passes the deliverable `--out` resolves to into `review_admission`; `review-admit` still checks the active deliverable; the inactive-deliverable guard stays removed. New test `test_review_into_an_inactive_deliverable_is_admitted_against_its_own_ledger` in `common/tests/test_deliverables.py`; the builder reports it fails before the fix (admission not refused) and passes after.
- Checks: at `cda6137a` in the worktree the brief's `test` (with the Codex suite), the spec's five checks and `diff` pass. Gate round 2 (recheck) finds L1-1 settled, no new note.
- Laps: 1 used of 5, 4 left. Reviewed revision: `20c99481`; fixed revision: `cda6137a`.
- Follow-up: due. Lap 2 reviews the fix.
