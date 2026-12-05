---
type: review
summary: lap 1 not ready: three briefs' tests would pass without their task done
phase: 2
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a23b79-7693-7d10-a711-34612d252091
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer of the brief set for phase 2 of the project in
this repository. Read only: docs/deliverables/d0002-release-4-open-source/phase-2/plan.md, every brief under docs/deliverables/d0002-release-4-open-source/phase-2/wave-*/,
the frontmatter of docs/deliverables/d0002-release-4-open-source/spec.md, and docs/GLOSSARY.md. Do not look anywhere else. Review the
briefs together, as one set.

Report missing necessary context instead of guessing.

Each brief is one short task whose frontmatter states its model, effort, wave, dependencies,
the files it may change, the test that proves it is done, and its status.

Review as an adversary, but only for what matters:
1. A brief that does not match its row in the plan's table (wave, title, files).
2. Briefs in the same wave that change the same file, or a dependency on a brief in the
   same or a later wave.
3. A `test` that would pass without the task being done, or a task the `files` cannot hold.
4. A brief an agent could not carry out from its text alone, or one that does too much.
5. Keys, tokens or other secrets in any file you read.
Suggest no speculative edge cases.

A finding is BLOCKING when it stops the deliverable or its next stage (the next agent unable to act included), breaks a constraint of the spec, or breaks behaviour that worked; any other finding is MINOR.

No style or formatting findings. Report at most 10 findings, most important first, each
with its file, line (null if none), and one concrete remedy in `fix`. In `problem`, state
workflow/requirement, trigger, impact, evidence and reason for severity; distinguish a
confirmed regression (before revision and changed behaviour), an incomplete earlier fix,
an existing limitation, new functionality, or unknown origin. Label untested recovery and
uncertainty. First reported now does not establish a regression.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-ci-workflow.md:10` — New functionality: the test must prove the CI workflow can run the required checks. Its exact Python assertions passed an in-memory workflow with no checkout, Node setup or TMPDIR setup, and with CLI installation after all checks. These steps and their order are required at lines 38–52, but the test checks only command membership. This permits accepting a workflow that cannot execute the repository checks, blocking the CI deliverable; hosted execution was not tested. **Fix:** Assert the ordered setup and check steps, including checkout, Node 24, TMPDIR setup, CLI installation before validation, and each check’s required condition.
2. **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-issue-forms-and-pr-checklist.md:10` — New functionality: completion requires the fields, required validations and contribution checklist specified at lines 33–59. The exact Python assertions passed in-memory forms containing only one markdown element each and a PR template containing four identical generic checklist items. No input field, required validation, reporting instruction or substantive checklist item is enforced. This is blocking because unusable forms and an absent contribution checklist can satisfy the completion assertions; the leak check was not run in this probe. **Fix:** Assert each specified field’s type, edition options and required validation, plus the reporting notice and four substantive PR checklist requirements.
3. **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-2/wave-2/write-the-readme-and-contributing-guide.md:10` — New functionality: the task requires installation instructions for both editions and a contributing policy. Static inspection shows that the test permits an empty tracked CONTRIBUTING.md: existence passes and its link loop has no iterations; it also checks neither edition’s installation commands in README.md. The slogan, command names, links and word threshold can all be satisfied without those instructions. This is blocking because the required onboarding and contribution guidance can remain unwritten when the brief passes; this counterexample was not executed against plugin validation. **Fix:** Extend the test to require both editions’ installation commands and the contributing guide’s acceptance process, vendor boundaries, check references and policy links.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-ci-workflow.md:10` — New functionality: the test must prove the CI workflow can run the required checks. Its exact Python assertions passed an in-memory workflow with no checkout, Node setup or TMPDIR setup, and with CLI installation after all checks. These steps and their order are required at lines 38–52, but the test checks only command membership. This permits accepting a workflow that cannot execute the repository checks, blocking the CI deliverable; hosted execution was not tested. **Fix:** Assert the ordered setup and check steps, including checkout, Node 24, TMPDIR setup, CLI installation before validation, and each check’s required condition.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-issue-forms-and-pr-checklist.md:10` — New functionality: completion requires the fields, required validations and contribution checklist specified at lines 33–59. The exact Python assertions passed in-memory forms containing only one markdown element each and a PR template containing four identical generic checklist items. No input field, required validation, reporting instruction or substantive checklist item is enforced. This is blocking because unusable forms and an absent contribution checklist can satisfy the completion assertions; the leak check was not run in this probe. **Fix:** Assert each specified field’s type, edition options and required validation, plus the reporting notice and four substantive PR checklist requirements.
3. **L1-3** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-2/wave-2/write-the-readme-and-contributing-guide.md:10` — New functionality: the task requires installation instructions for both editions and a contributing policy. Static inspection shows that the test permits an empty tracked CONTRIBUTING.md: existence passes and its link loop has no iterations; it also checks neither edition’s installation commands in README.md. The slogan, command names, links and word threshold can all be satisfied without those instructions. This is blocking because the required onboarding and contribution guidance can remain unwritten when the brief passes; this counterexample was not executed against plugin validation. **Fix:** Extend the test to require both editions’ installation commands and the contributing guide’s acceptance process, vendor boundaries, check references and policy links.

## Outcome

2026-12-03
- L1-1 (blocking): fixed in `6463e5b6`, gate round 2 of `supporting/gates/phase-2/brief/add-the-ci-workflow.md` (resolved); lap 2 checks it.
- L1-2 (blocking): fixed in `784a6eb5`, gate round 2 of `supporting/gates/phase-2/brief/add-the-issue-forms-and-pr-checklist.md` (resolved); lap 2 checks it.
- L1-3 (blocking): fixed in `8afb6218`, gate round 2 of `supporting/gates/phase-2/brief/write-the-readme-and-contributing-guide.md` (resolved); lap 2 checks it.
- The gates' open minor notes went to the same fix writers and were resolved in the same rounds: G1-1 of the issue-forms brief, G1-1 of the CI brief, G1-1 and G1-2 of the README brief. No gate note is open.
- Laps used: 1 of 5; left: 4.
- Reviewed: `4f0a2eb7` (the briefs as of `3b50e85b`). Fixed: `784a6eb5`, `6463e5b6`, `8afb6218`.
- follow-up review: due
