---
type: review
summary: lap 3 ready: L1-2 resolved, no new finding
phase: 2
lap: 3
verdict: ready
reviewer: codex
codex_session: 01a23b85-32b9-75c3-8a0a-1008271c8e2d
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 3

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

This is lap 3. These findings were open after lap 2;
`resolved` uses their numbers:
1. **L1-2** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-issue-forms-and-pr-checklist.md:10` — New functionality: completion requires the fields, required validations and contribution checklist specified at lines 33–59. The exact Python assertions passed in-memory forms containing only one markdown element each and a PR template containing four identical generic checklist items. No input field, required validation, reporting instruction or substantive checklist item is enforced. This is blocking because unusable forms and an absent contribution checklist can satisfy the completion assertions; the leak check was not run in this probe. **Fix:** Assert each specified field’s type, edition options and required validation, plus the reporting notice and four substantive PR checklist requirements.
An incomplete fix keeps its ID.
Instead of the first paragraph's list, read only the relevant findings' files (a finding
that names a document by its role means its path in the first paragraph's list) and the
fix's diff, `git diff 36acda158119656f67d79b659ae5e9022e776265 -- docs/deliverables/d0002-release-4-open-source/phase-2/wave-*`, and the named affected-boundary evidence: the plan's `### Brief 2: the issue forms and PR checklist` and `### Every brief` sections in docs/deliverables/d0002-release-4-open-source/phase-2/plan.md. In
`resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems in that diff, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-issue-forms-and-pr-checklist.md:10 now checks field types, labels, required validations, edition options, notices and substantive checklist items; in-memory probes accepted complete content and rejected the reported deficiencies, while the leak check remains untested.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome

2026-12-03
- L1-2 (blocking): RESOLVED in lap 3.
- Lap 3 found nothing new. The gate's open minor note G3-1 (issue-forms brief) was fixed in `d572e426`, gate round 4 of `supporting/gates/phase-2/brief/add-the-issue-forms-and-pr-checklist.md` (resolved); lap 4 checks it, as the brief's content changed.
- Laps used: 3 of 5; left: 2.
- Reviewed: `32b97c55` (the briefs as of `250719ae`). Fixed: `d572e426`.
- follow-up review: due
