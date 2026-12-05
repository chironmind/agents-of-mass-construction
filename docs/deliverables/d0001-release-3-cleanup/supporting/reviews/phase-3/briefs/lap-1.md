---
type: review
summary: Lap 1 of phase 3's brief set: not ready, two blocking findings on tests that would pass without their task done, one minor on a class name the phase's S1 sweep catches.
phase: 3
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a20cce-7a3d-7261-94c6-c5d3eed37402
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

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

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Findings

1. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/restore-the-review-rule-in-stage-common.md:10` — Origin unknown: this test and remove-deferral-from-the-glossary-and-the-claude-guide.md:10 end with cleanup without preserving the checks' exit status, so successful cleanup reports success after a required command fails. This violates the required passing-check gate and is therefore BLOCKING; the commands were inspected, not executed. **Fix:** In both commands, capture the checks' exit status before cleanup and exit with that status afterward.
2. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-stage-files.md:10` — Origin unknown: the declared test runs existing suites, while line 58 explicitly says none tests the wording being removed; the same completion-proof gap appears in restore-the-review-rule-in-stage-common, remove-deferral-from-the-glossary-and-the-claude-guide, and remove-the-adoption-check-and-readiness-md after OnePolicy is removed. On a passing baseline, leaving those tasks undone can therefore pass their tests—a BLOCKING violation of the required completion proof, based on the supplied coverage descriptions and not runtime verification. **Fix:** Add each affected brief's leftover checks and assertions for its required replacement wording or file deletion to its frontmatter test, making mismatches fail.
3. **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-templates.md:58` — New test-design inconsistency: the required class name TemplatesHoldNoDeferral matches S1's case-insensitive 'defer' pattern, but lines 65–66 and the final sweep allow these new matches only in assertNotIn lines. Completing the brief therefore creates a spurious unsettled report; this is MINOR because it does not prevent the edits or suites from succeeding. **Fix:** Rename the required class to TemplatesFollowReviewRules throughout this brief so it satisfies the existing S1 allowlist.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/restore-the-review-rule-in-stage-common.md:10` — Origin unknown: this test and remove-deferral-from-the-glossary-and-the-claude-guide.md:10 end with cleanup without preserving the checks' exit status, so successful cleanup reports success after a required command fails. This violates the required passing-check gate and is therefore BLOCKING; the commands were inspected, not executed. **Fix:** In both commands, capture the checks' exit status before cleanup and exit with that status afterward.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-stage-files.md:10` — Origin unknown: the declared test runs existing suites, while line 58 explicitly says none tests the wording being removed; the same completion-proof gap appears in restore-the-review-rule-in-stage-common, remove-deferral-from-the-glossary-and-the-claude-guide, and remove-the-adoption-check-and-readiness-md after OnePolicy is removed. On a passing baseline, leaving those tasks undone can therefore pass their tests—a BLOCKING violation of the required completion proof, based on the supplied coverage descriptions and not runtime verification. **Fix:** Add each affected brief's leftover checks and assertions for its required replacement wording or file deletion to its frontmatter test, making mismatches fail.
3. **L1-3** **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-templates.md:58` — New test-design inconsistency: the required class name TemplatesHoldNoDeferral matches S1's case-insensitive 'defer' pattern, but lines 65–66 and the final sweep allow these new matches only in assertNotIn lines. Completing the brief therefore creates a spurious unsettled report; this is MINOR because it does not prevent the edits or suites from succeeding. **Fix:** Rename the required class to TemplatesFollowReviewRules throughout this brief so it satisfies the existing S1 allowlist.

## Outcome (2026-11-24)

- Raw verdict: not ready, unchanged. Effective readiness: not yet ready; the gate completes only once a follow-up lap reviews the fixes (`readiness`: `gate_complete` false, L1-1 and L1-2 open as blocking, L1-3 fixed and not re-reviewed).
- Laps: 1 used of 5, 4 left. No extra lap was asked for.
- Reviewed revision: the brief set as committed at dd3bec79 (the lap file was added in d8694e2f). Fixed revision: 3926b3d0.
- L1-1 (BLOCKING): fixed by fresh writers. `restore-the-review-rule-in-stage-common` (gate round 3, 02ab2897) and `remove-deferral-from-the-glossary-and-the-claude-guide` (gate round 3, 3926b3d0) save the checks' exit status before the probe folder's cleanup and exit with it.
- L1-2 (BLOCKING): fixed by fresh writers in the four briefs it names. Each `test` now adds the brief's leftover check and assertions of its required wording or file deletion, matched by content: `remove-deferral-from-the-stage-files` (gate round 3, be87f7ec), `remove-the-adoption-check-and-readiness-md` (gate round 2, 359cf23d), `restore-the-review-rule-in-stage-common` (02ab2897), `remove-deferral-from-the-glossary-and-the-claude-guide` (3926b3d0). Each round's checker found the added checks fail at HEAD, where the task is undone, and pass for a correct build; for the glossary brief, after one send-back (gate round 2: an assertion a correct build could not meet), against probe copies of its two files built as the brief requires.
- L1-3 (MINOR): fixed now by the owner's standing answer at intake, in b67d6624 (the class is `TemplatesFollowReviewRules`); gate round 3 found it resolved. Reported as not re-reviewed until lap 2.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-3/briefs/triage.md`. No finding is deferred or accepted.
- Follow-up: due, lap 2 on the fixed set, to review the blocking fixes, the minor fix and the affected briefs.
