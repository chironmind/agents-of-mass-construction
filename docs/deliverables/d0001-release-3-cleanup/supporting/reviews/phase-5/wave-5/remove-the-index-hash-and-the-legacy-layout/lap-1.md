---
type: review
summary: Codex lap 1 of the change that removes the index hash and the legacy layout
phase: 5
lap: 1
verdict: ready
reviewer: codex
codex_session: 01a2240f-a81a-7f60-815e-eeab322b3cdb
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 25a34504c991982527b678a80bd2079dfb363c95
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of the change for one brief, in this worktree.
Read only: docs/deliverables/d0001-release-3-cleanup/phase-5/wave-5/remove-the-index-hash-and-the-legacy-layout.md, the diff from `git diff amc/d0001/phase-5...HEAD`, the files that diff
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

1. **MINOR** — `common/tests/test_amc_check.py:1204` — The mark test checks phase/slug/state/time, and the lock test at line 1247 checks only `what`; both would pass if the required `deliverable` field were omitted or retained its old object shape. This is an existing assertion gap affecting the changed contract, not a demonstrated runtime regression; MINOR because both writers currently emit the correct ID. **Fix:** Assert that both the marker JSON and lock-show JSON contain `deliverable` equal to the literal string `d0001`.

**Verdict:** ready

## Open findings

1. **L1-1** **MINOR** — `common/tests/test_amc_check.py:1204` — The mark test checks phase/slug/state/time, and the lock test at line 1247 checks only `what`; both would pass if the required `deliverable` field were omitted or retained its old object shape. This is an existing assertion gap affecting the changed contract, not a demonstrated runtime regression; MINOR because both writers currently emit the correct ID. **Fix:** Assert that both the marker JSON and lock-show JSON contain `deliverable` equal to the literal string `d0001`.
