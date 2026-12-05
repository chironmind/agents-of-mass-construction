---
type: review
summary: lap 2 not ready: L1-1 and L1-3 resolved, L1-2 not resolved (issue-form labels and notices unchecked)
phase: 2
lap: 2
verdict: not ready
reviewer: codex
codex_session: 01a23b80-7dfb-7a02-8705-701b067b3290
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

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

This is lap 2; the briefs have changed since lap 1. Read everything the
first paragraph lists, in full. These findings were open after lap 1; `resolved` uses
their numbers:
1. **L1-1** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-ci-workflow.md:10` — New functionality: the test must prove the CI workflow can run the required checks. Its exact Python assertions passed an in-memory workflow with no checkout, Node setup or TMPDIR setup, and with CLI installation after all checks. These steps and their order are required at lines 38–52, but the test checks only command membership. This permits accepting a workflow that cannot execute the repository checks, blocking the CI deliverable; hosted execution was not tested. **Fix:** Assert the ordered setup and check steps, including checkout, Node 24, TMPDIR setup, CLI installation before validation, and each check’s required condition.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-issue-forms-and-pr-checklist.md:10` — New functionality: completion requires the fields, required validations and contribution checklist specified at lines 33–59. The exact Python assertions passed in-memory forms containing only one markdown element each and a PR template containing four identical generic checklist items. No input field, required validation, reporting instruction or substantive checklist item is enforced. This is blocking because unusable forms and an absent contribution checklist can satisfy the completion assertions; the leak check was not run in this probe. **Fix:** Assert each specified field’s type, edition options and required validation, plus the reporting notice and four substantive PR checklist requirements.
3. **L1-3** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-2/wave-2/write-the-readme-and-contributing-guide.md:10` — New functionality: the task requires installation instructions for both editions and a contributing policy. Static inspection shows that the test permits an empty tracked CONTRIBUTING.md: existence passes and its link loop has no iterations; it also checks neither edition’s installation commands in README.md. The slogan, command names, links and word threshold can all be satisfied without those instructions. This is blocking because the required onboarding and contribution guidance can remain unwritten when the brief passes; this counterexample was not executed against plugin validation. **Fix:** Extend the test to require both editions’ installation commands and the contributing guide’s acceptance process, vendor boundaries, check references and policy links.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-ci-workflow.md:10 now asserts all eleven steps in order, checkout, Node 24, TMPDIR setup, CLI installation and each check’s condition; hosted execution remains untested.
2. **NOT RESOLVED** — The incomplete fix at docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-issue-forms-and-pr-checklist.md:10 still passes an in-memory probe with every field labelled “Details”, no privacy warning and no feature acceptance notice, despite now enforcing types, required flags, options and checklist content; the leak check was not run.
3. **RESOLVED** — docs/deliverables/d0002-release-4-open-source/phase-2/wave-2/write-the-readme-and-contributing-guide.md:10 now requires both editions’ installation commands and contributing-guide text covering backlog acceptance, vendor boundaries, check references and policy links.

### Findings

None.

**Verdict:** not ready

## Open findings

1. **L1-2** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-issue-forms-and-pr-checklist.md:10` — New functionality: completion requires the fields, required validations and contribution checklist specified at lines 33–59. The exact Python assertions passed in-memory forms containing only one markdown element each and a PR template containing four identical generic checklist items. No input field, required validation, reporting instruction or substantive checklist item is enforced. This is blocking because unusable forms and an absent contribution checklist can satisfy the completion assertions; the leak check was not run in this probe. **Fix:** Assert each specified field’s type, edition options and required validation, plus the reporting notice and four substantive PR checklist requirements.

## Outcome

2026-12-03
- L1-1 (blocking): RESOLVED in lap 2.
- L1-2 (blocking): NOT RESOLVED in lap 2; fixed again in `d27f8fa0`, gate round 3 of `supporting/gates/phase-2/brief/add-the-issue-forms-and-pr-checklist.md` (resolved); lap 3 checks it. That round left one minor note open (G3-1), for the minor fix.
- L1-3 (blocking): RESOLVED in lap 2.
- Laps used: 2 of 5; left: 3.
- Reviewed: `36acda15` (the briefs as of `4af95477`). Fixed: `d27f8fa0`.
- follow-up review: due
