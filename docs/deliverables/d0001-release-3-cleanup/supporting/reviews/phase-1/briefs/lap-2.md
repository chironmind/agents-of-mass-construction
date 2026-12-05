---
type: review
summary: Codex's review lap 2 of d0001's phase 1 brief set, after the fixes of lap 1's two blocking findings
phase: 1
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a20625-0a51-7410-9f0b-6b2df16687fa
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

## Prompt

You are the adversarial reviewer (RULE-3) of the brief set for phase 1 of the project in
this repository. Read only: docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, every brief under docs/deliverables/d0001-release-3-cleanup/phase-1/wave-*/,
the frontmatter of docs/deliverables/d0001-release-3-cleanup/spec.md, and docs/GLOSSARY.md. Do not look anywhere else. Review the
briefs together, as one set (RULE-8).

When the host identifies this as a continued reviewer session, use the verified retained
baseline together with every supplied delta. Check the stated lap scope; continuation
does not change it. Report missing necessary context instead of guessing. Do not request
another lap solely to remain active or to consume an allowance (RULE-3, RULE-12).

Each brief is one short task whose frontmatter states its model, effort, wave, dependencies,
the files it may change, the test that proves it is done, and its status (RULE-8).

Review as an adversary, but only for what matters:
1. A brief that does not match its row in the plan's table (wave, title, files).
2. Briefs in the same wave that change the same file, or a dependency on a brief in the
   same or a later wave (RULE-9).
3. A `test` that would pass without the task being done, or a task the `files` cannot hold.
4. A brief an agent could not carry out from its text alone, or one that does too much.
5. Keys, tokens or other secrets in any file you read (RULE-17).
Suggest no speculative edge cases.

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

This is lap 2; the briefs have changed since lap 1. Read everything the
first paragraph lists, in full. These findings were open after lap 1; `resolved` uses
their numbers:
1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-1/wave-3/remove-readiness-and-status-leftovers.md:10` — This test command and wave-4/merge-the-committed-checks-into-one.md:10 end with unconditional cleanup, so failed tests or backlog validation return success whenever cleanup succeeds. Origin is unknown; this blocks readiness because a required gate can report failed checks as passed. **Fix:** In both commands, capture the test chain's exit status before cleanup and exit with that status afterward.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/remove-unused-host-code.md:68` — Lines 38 and 42 require rejection tests containing the removed option names and the missing-hook error, but this exhaustive leftover allowlist excludes those occurrences and line 76 requires removing them. Origin is unknown; this blocks execution because the builder cannot preserve the required assertions and satisfy the mandatory leftover check. **Fix:** Allow those specific rejection-test literals and the takeover missing-hook assertion in both this allowlist and plan.md's brief-3 leftover row.
Standing decisions and committed triage for this subject (docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-1/briefs/triage.md):
L1-1 and L1-2 are both recorded as blocking, the reviewer's severity unchanged, and both were fixed. L1-1: the `test` of
wave-3/remove-readiness-and-status-leftovers.md (commit 67b4b1d8) and of wave-4/merge-the-committed-checks-into-one.md (commit 853da188)
now return the test chain's status after the clean-up. L1-2: the plan's `### Leftover checks` row for brief 3 was corrected (commits
7eeb5867 and 70c39301, a small correction that keeps the plan's meaning) and wave-2/remove-unused-host-code.md's leftover check follows it
(commit 039953de). No finding of this subject is deferred or accepted. On this deliverable the owner's standing decision is that every
finding, minor ones included, is fixed now. One owner decision on a brief stands from before lap 1: for the fourth caller of `committed`
in wave-4/merge-the-committed-checks-into-one.md the plan is not changed ("Let's stick to the plan"), so that brief keeps
`Lifecycle.decision`'s own two reads in order that no refusal changes.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-1/wave-3/remove-readiness-and-status-leftovers.md:10 and docs/deliverables/d0001-release-3-cleanup/phase-1/wave-4/merge-the-committed-checks-into-one.md:10 now capture the test-chain status before cleanup and preserve failure afterward.
2. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/remove-unused-host-code.md:74–75 and docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:134 now explicitly allow the required rejection-test literals and missing-hook assertion.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome (2026-11-23)

- Raw verdict: ready, unchanged. Effective readiness: ready (`readiness`: `gate_complete` true; nothing open, deferred, accepted or not re-reviewed).
- Laps: 2 used of 5, 3 left. No extra lap was asked for.
- Reviewed revision: the brief set and the plan as committed at 039953de, the fixed revision of lap 1's outcome (HEAD was 4bf8b367 when the lap ran; the lap file was added in b4bc3478).
- L1-1 (BLOCKING) and L1-2 (BLOCKING): the reviewer reports both RESOLVED, so both corrections are independently reviewed in this lap, the plan's corrected row for brief 3 included.
- New findings: none.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-1/briefs/triage.md` binds lap 1, whose two rows were `blocking`. This lap has no open finding, so it needs no row. No finding of this subject is deferred or accepted, and `docs/KNOWN-ISSUES.md` gains nothing.
- Checks: `frontmatter` and `caps` pass on every brief at its last gate round. The spec's `checks` run on each brief at the build's gate and at the merge.
- Follow-up: complete. No correction is waiting for a lap.
