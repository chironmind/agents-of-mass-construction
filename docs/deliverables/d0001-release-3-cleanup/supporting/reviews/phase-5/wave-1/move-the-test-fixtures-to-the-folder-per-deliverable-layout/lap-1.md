---
type: review
summary: Codex lap 1 of the change that moves the test fixtures to the folder-per-deliverable layout: ready, one minor finding
phase: 5
lap: 1
verdict: ready
reviewer: codex
codex_session: 01a22280-e887-7621-981e-e9c5462c0727
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: c15ba4a034ee924b414ddae23791c7e9a25ba25c
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of the change for one brief, in this worktree.
Read only: docs/deliverables/d0001-release-3-cleanup/phase-5/wave-1/move-the-test-fixtures-to-the-folder-per-deliverable-layout.md, the diff from `git diff amc/d0001/phase-5...HEAD`, the files that diff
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

1. **MINOR** — `common/tests/test_amc_check.py:270` — The brief requires preserving behavioural coverage, but the allowed directory moved to `docs/deliverables/d0001-fixture/design/` while the rejected fixture remains `docs/designs/c.md`, so it no longer exercises a sibling sharing the directory prefix. This confirmed coverage regression would let an incorrect `startswith(directory.rstrip('/'))` matcher pass this test; it is MINOR because no current runtime regression or blocked next stage is evidenced. **Fix:** Move the rejected fixture and its expected error path to `docs/deliverables/d0001-fixture/designs/c.md`.

**Verdict:** ready

## Open findings

1. **L1-1** **MINOR** — `common/tests/test_amc_check.py:270` — The brief requires preserving behavioural coverage, but the allowed directory moved to `docs/deliverables/d0001-fixture/design/` while the rejected fixture remains `docs/designs/c.md`, so it no longer exercises a sibling sharing the directory prefix. This confirmed coverage regression would let an incorrect `startswith(directory.rstrip('/'))` matcher pass this test; it is MINOR because no current runtime regression or blocked next stage is evidenced. **Fix:** Move the rejected fixture and its expected error path to `docs/deliverables/d0001-fixture/designs/c.md`.

## Outcome (2026-11-28)

- Raw verdict: ready, unchanged. Effective readiness: `readiness` reports `gate_complete` true, with L1-1 under `not_re_reviewed` until lap 2 reviews the fix.
- L1-1 (MINOR, a confirmed regression of test coverage; triage `triage.md` beside this lap: fixed, by the owner's standing answer that minor findings are fixed now): fixed by a fresh builder in `5edb95f7` on `amc/d0001/brief/phase-5/move-the-test-fixtures-to-the-folder-per-deliverable-layout`, after the phase branch was merged over the change (`c1206330`). The directory-entry test's rejected sibling is now `docs/deliverables/d0001-fixture/designs/c.md`, beside the allowed `design/`.
- Checks: at `5edb95f7` in the worktree the brief's `test`, the spec's five checks and `diff` pass. Gate round 3 (recheck) finds L1-1 settled, no new note. The builder's throwaway matcher edit (`startswith(pattern.rstrip("/"))`, not committed) made the fixed test fail; the checker reasoned the same result without repeating it.
- Laps: 1 used of 5, 4 left. Reviewed revision: `c15ba4a0`; fixed revision: `5edb95f7`.
- Follow-up: due. Lap 2 reviews the fix while laps remain, by the owner's word that every fix gets another lap.
