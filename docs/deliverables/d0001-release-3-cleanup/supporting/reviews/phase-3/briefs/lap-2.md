---
type: review
summary: Lap 2 of phase 3's brief set: ready, lap 1's three findings resolved, one new minor finding on the phase sweep's S1 allowlist.
phase: 3
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a20cd9-e565-7e81-98b1-b426b4ff2d0e
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

## Prompt

You are the adversarial reviewer (RULE-3) of the brief set for phase 3 of the project in
this repository. Read only: docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, every brief under docs/deliverables/d0001-release-3-cleanup/phase-3/wave-*/,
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
1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/restore-the-review-rule-in-stage-common.md:10` — Origin unknown: this test and remove-deferral-from-the-glossary-and-the-claude-guide.md:10 end with cleanup without preserving the checks' exit status, so successful cleanup reports success after a required command fails. This violates the required passing-check gate and is therefore BLOCKING; the commands were inspected, not executed. **Fix:** In both commands, capture the checks' exit status before cleanup and exit with that status afterward.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-stage-files.md:10` — Origin unknown: the declared test runs existing suites, while line 58 explicitly says none tests the wording being removed; the same completion-proof gap appears in restore-the-review-rule-in-stage-common, remove-deferral-from-the-glossary-and-the-claude-guide, and remove-the-adoption-check-and-readiness-md after OnePolicy is removed. On a passing baseline, leaving those tasks undone can therefore pass their tests—a BLOCKING violation of the required completion proof, based on the supplied coverage descriptions and not runtime verification. **Fix:** Add each affected brief's leftover checks and assertions for its required replacement wording or file deletion to its frontmatter test, making mismatches fail.
3. **L1-3** **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-templates.md:58` — New test-design inconsistency: the required class name TemplatesHoldNoDeferral matches S1's case-insensitive 'defer' pattern, but lines 65–66 and the final sweep allow these new matches only in assertNotIn lines. Completing the brief therefore creates a spurious unsettled report; this is MINOR because it does not prevent the edits or suites from succeeding. **Fix:** Rename the required class to TemplatesFollowReviewRules throughout this brief so it satisfies the existing S1 allowlist.

Standing triage dispositions for this subject (the orchestrator's, committed in docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-3/briefs/triage.md; no classification differs from the reviewer's): L1-1 BLOCKING, disposition blocking, fixed in restore-the-review-rule-in-stage-common and remove-deferral-from-the-glossary-and-the-claude-guide; L1-2 BLOCKING, disposition blocking, fixed in the four briefs it names; L1-3 MINOR, disposition fixed (the owner's standing answer that minor findings are fixed now), fix commit b67d6624. No finding is deferred or accepted, and no owner decision stands on any of them.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Earlier findings

1. **RESOLVED** — wave-1/restore-the-review-rule-in-stage-common.md:10 and wave-1/remove-deferral-from-the-glossary-and-the-claude-guide.md:10 now capture failure status before cleanup and exit with it; commands were inspected, not executed.
2. **RESOLVED** — The frontmatter tests at wave-1/remove-deferral-from-the-stage-files.md:10, wave-1/restore-the-review-rule-in-stage-common.md:10, wave-1/remove-deferral-from-the-glossary-and-the-claude-guide.md:10 and wave-2/remove-the-adoption-check-and-readiness-md.md:10 now enforce leftover checks and replacement wording or deletion.
3. **RESOLVED** — wave-1/remove-deferral-from-the-templates.md:58 now requires TemplatesFollowReviewRules, consistently referenced at lines 82, 87 and 91, avoiding the S1 pattern.

### Findings

1. **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-3/wave-4/update-the-progress-page-and-sweep-the-phase.md:37` — Origin unknown: the final S1 allowlist names assertNotIn additions from rows 3 and 8 and this brief, but omits row 4's required assertions containing S1 terms (remove-deferral-from-the-templates.md:59–66). Following this list therefore reports required assertions as unsettled; this is MINOR because it creates a false report without preventing the edits or suites. **Fix:** Include row 4's assertNotIn lines in the final S1 allowlist, consistent with the plan.

**Verdict:** ready

## Open findings

1. **L2-1** **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-3/wave-4/update-the-progress-page-and-sweep-the-phase.md:37` — Origin unknown: the final S1 allowlist names assertNotIn additions from rows 3 and 8 and this brief, but omits row 4's required assertions containing S1 terms (remove-deferral-from-the-templates.md:59–66). Following this list therefore reports required assertions as unsettled; this is MINOR because it creates a false report without preventing the edits or suites. **Fix:** Include row 4's assertNotIn lines in the final S1 allowlist, consistent with the plan.

## Outcome (2026-11-24)

- Raw verdict: ready, unchanged. Effective readiness: ready (`readiness`: `gate_complete` true, no finding open), with L2-1 fixed and not re-reviewed until lap 3.
- Laps: 2 used of 5, 3 left. No extra lap was asked for.
- Reviewed revision: the brief set as committed at 3421afaa (the lap file was added in 2e906802). Fixed revision: 0ce58f4f.
- Lap 1's L1-1, L1-2 and L1-3: RESOLVED by this lap.
- L2-1 (MINOR): fixed now by the owner's standing answer at intake, in 0ce58f4f: the phase sweep's S1 allowed lines in `update-the-progress-page-and-sweep-the-phase` name the `assertNotIn` lines of rows 3, 4 and 8; gate round 2 of that brief found it resolved.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-3/briefs/triage.md`. No finding is deferred or accepted.
- Follow-up: due, lap 3 on the fix, by the owner's word that every fix gets another lap while laps remain.
