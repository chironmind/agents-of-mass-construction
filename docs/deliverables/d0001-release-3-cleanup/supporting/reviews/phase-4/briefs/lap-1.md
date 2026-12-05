---
type: review
summary: Lap 1 of phase 4's brief set: not ready, one blocking finding on the Codex handoff brief's test, one minor on the sweep brief.
phase: 4
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a20ece-a88d-7202-904e-3df17cb4de1d
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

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

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Findings

1. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-4/wave-2/write-codex-handoff-1.md:10` — For this new handoff task, the completion test accepts a frontmatter-only file: it checks existence/type and prints a line count, while lines 120–121 state that the suites do not inspect handoffs. This blocks the required completion proof because it can pass with all migration instructions and start/end conditions absent, leaving Codex's next authorized stage without its required handoff. **Fix:** Add content assertions to `test` covering the recorded base, start/end conditions, removal/call map, retained behavior and S3–S5 commands, so a frontmatter-only handoff fails.
2. **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-4/wave-4/remove-the-controller-and-brief-parameters-and-sweep-the-phase.md:36` — The S2 allowlist omits the "continued reviewer session" test entry required by wave 1 and explicitly allowed by plan.md:133; wave 3's leftover instruction at line 54 also excludes it. This new cross-brief inconsistency makes a correctly completed set report a required assertion as an unexpected leftover, a MINOR false diagnostic rather than a demonstrated behavior regression. **Fix:** Allow wave 1's retained `gone` entry explicitly in both wave 3's and wave 4's S2 instructions.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-4/wave-2/write-codex-handoff-1.md:10` — For this new handoff task, the completion test accepts a frontmatter-only file: it checks existence/type and prints a line count, while lines 120–121 state that the suites do not inspect handoffs. This blocks the required completion proof because it can pass with all migration instructions and start/end conditions absent, leaving Codex's next authorized stage without its required handoff. **Fix:** Add content assertions to `test` covering the recorded base, start/end conditions, removal/call map, retained behavior and S3–S5 commands, so a frontmatter-only handoff fails.
2. **L1-2** **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-4/wave-4/remove-the-controller-and-brief-parameters-and-sweep-the-phase.md:36` — The S2 allowlist omits the "continued reviewer session" test entry required by wave 1 and explicitly allowed by plan.md:133; wave 3's leftover instruction at line 54 also excludes it. This new cross-brief inconsistency makes a correctly completed set report a required assertion as an unexpected leftover, a MINOR false diagnostic rather than a demonstrated behavior regression. **Fix:** Allow wave 1's retained `gone` entry explicitly in both wave 3's and wave 4's S2 instructions.

## Outcome (2026-11-24)

- Raw verdict: not ready, unchanged. Effective readiness: not yet ready; the gate completes only once a follow-up lap reviews the fixes (`readiness`: `gate_complete` false, L1-1 open as blocking, L1-2 fixed and not re-reviewed).
- Laps: 1 used of 5, 4 left. No extra lap was asked for.
- Reviewed revision: the brief set as committed at 1e171184 (the lap file was added in d1cae52b). Fixed revision: 95c2a164.
- L1-1 (BLOCKING): fixed by a fresh writer of `write-codex-handoff-1` (gate round 2, 95c2a164). Its `test` now asserts the handoff's content: a `Base:` line whose hash resolves, the six fixed headings, `S3`/`S4`/`S5` line counts re-measured with `git grep … | wc -l` over `codex`, the start and end conditions, the removal and call-map names, and the Codex files; the task now spells out the wording it greps. The round's checker found the assertions fail on a frontmatter-only probe handoff and pass on one written as the task requires.
- L1-2 (MINOR): fixed now by the owner's standing answer at intake, in both briefs it names: `remove-the-codex-only-review-code-from-the-check-script` (gate round 3, 4df44677) and `remove-the-controller-and-brief-parameters-and-sweep-the-phase` (gate round 3, a7452d13) allow wave 1's `"continued reviewer session"` `gone` entry as an S2 line. Reported as not re-reviewed until lap 2.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-4/briefs/triage.md`. No finding is deferred or accepted.
- Follow-up: due, lap 2 on the fixed set, to review the blocking fix, the minor fix and the affected briefs.
