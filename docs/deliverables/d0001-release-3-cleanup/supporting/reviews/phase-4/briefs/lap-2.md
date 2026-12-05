---
type: review
summary: Lap 2 of phase 4's brief set: ready, lap 1's blocking and minor findings resolved, no new finding.
phase: 4
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a20ed4-7165-7a82-b609-6ff2f292e93e
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

## Prompt

You are the adversarial reviewer (RULE-3) of the brief set for phase 4 of the project in
this repository. Read only: docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md, every brief under docs/deliverables/d0001-release-3-cleanup/phase-4/wave-*/,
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

This is lap 2; the briefs have changed since lap 1. Read everything the first paragraph lists, in full. These findings were open after lap 1; `resolved` uses
their numbers:
1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-4/wave-2/write-codex-handoff-1.md:10` — For this new handoff task, the completion test accepts a frontmatter-only file: it checks existence/type and prints a line count, while lines 120–121 state that the suites do not inspect handoffs. This blocks the required completion proof because it can pass with all migration instructions and start/end conditions absent, leaving Codex's next authorized stage without its required handoff. **Fix:** Add content assertions to `test` covering the recorded base, start/end conditions, removal/call map, retained behavior and S3–S5 commands, so a frontmatter-only handoff fails.
2. **L1-2** **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-4/wave-4/remove-the-controller-and-brief-parameters-and-sweep-the-phase.md:36` — The S2 allowlist omits the "continued reviewer session" test entry required by wave 1 and explicitly allowed by plan.md:133; wave 3's leftover instruction at line 54 also excludes it. This new cross-brief inconsistency makes a correctly completed set report a required assertion as an unexpected leftover, a MINOR false diagnostic rather than a demonstrated behavior regression. **Fix:** Allow wave 1's retained `gone` entry explicitly in both wave 3's and wave 4's S2 instructions.

Standing triage dispositions for this subject (the orchestrator's, committed in docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-4/briefs/triage.md; no classification differs from the reviewer's): L1-1 BLOCKING, disposition blocking, fixed in write-codex-handoff-1 (95c2a164); L1-2 MINOR, disposition fixed (the owner's standing answer that minor findings are fixed now), fixed in remove-the-codex-only-review-code-from-the-check-script and remove-the-controller-and-brief-parameters-and-sweep-the-phase, fix commit a7452d13. No finding is deferred or accepted, and no owner decision stands on any of them.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-4/wave-2/write-codex-handoff-1.md:10 now checks the base commit, measured S3–S5 counts, content sections and required commands/names, rejecting a frontmatter-only handoff.
2. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-4/wave-3/remove-the-codex-only-review-code-from-the-check-script.md:54 and docs/deliverables/d0001-release-3-cleanup/phase-4/wave-4/remove-the-controller-and-brief-parameters-and-sweep-the-phase.md:36 explicitly allow wave 1’s retained "continued reviewer session" test entry.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome (2026-11-24)

- Raw verdict: ready, unchanged. Effective readiness: ready (`readiness`: `gate_complete` true, no finding open, none deferred or accepted, none left not re-reviewed).
- Laps: 2 used of 5, 3 left. No extra lap was asked for.
- Reviewed revision: the whole brief set as committed at 8badef27 (the lap file was added in 6170921f).
- L1-1 (BLOCKING): RESOLVED by this lap; it was fixed in 95c2a164.
- L1-2 (MINOR): RESOLVED by this lap; it was fixed in 4df44677 and a7452d13 by the owner's standing answer at intake.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-4/briefs/triage.md`; this lap has no finding to triage. No finding of this subject is deferred or accepted, and `docs/KNOWN-ISSUES.md` gains nothing.
- Follow-up: complete. Every fix of this subject has been reviewed.
