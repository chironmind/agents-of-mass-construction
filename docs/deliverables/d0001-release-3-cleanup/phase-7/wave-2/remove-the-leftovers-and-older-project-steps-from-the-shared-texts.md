---
type: brief
summary: Text edits in common: drop the leftover phrases (B27 T5, T6, T12, T20, T21), the older-project setup steps (intake Q27) and reword intake's run-lock sentence (C35); no script, no new name.
phase: 7
wave: 2
model: sonnet
effort: medium
depends_on: [wave-1/split-the-shared-stage-procedures-by-when-they-are-read]
files: [common/reference/stage-common.md, common/reference/stage-documents.md, common/reference/session.md, common/reference/settings.md, common/reference/stages/build.md, common/reference/stages/spec.md, common/GLOSSARY.md, common/schemas/review.schema.json, common/reference/stages/intake.md]
test: "D=$HOME/Projects/amc-probes/remove-the-leftovers-and-older-project-steps-from-the-shared-texts; mkdir -p $D && { export TMPDIR=$D; python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && python3 -c 'import json;json.load(open(0))' < common/schemas/review.schema.json && grep -qF 'The requirement, trigger, impact, evidence and reason for severity, as the prompt asks.' common/schemas/review.schema.json && ! git grep -n -E 'known issue:|execution store|executions/|attempt index|execution grants?|host sidecar|workflow grant|saved result may be reused|walkthrough|started before the list|drafted before it existed|set up before the host' -- common/reference/stage-common.md common/reference/stage-documents.md common/reference/session.md common/reference/settings.md common/reference/stages/build.md common/reference/stages/spec.md common/reference/stages/intake.md common/GLOSSARY.md && tr -s '[:space:]' ' ' < common/reference/stages/intake.md | grep -qF 'while any run holds it. A session holding it from' && ! tr -s '[:space:]' ' ' < common/reference/stages/intake.md | grep -qF 'this one included' && tr -s '[:space:]' ' ' < common/reference/settings.md | grep -qF 'Settings are project-wide. Starting another deliverable does not copy them.' && tr -s '[:space:]' ' ' < common/GLOSSARY.md | grep -qF 'prior approvals never authorize its scope.' && tr -s '[:space:]' ' ' < common/GLOSSARY.md | grep -qF 'the other provider by preference' && tr -s '[:space:]' ' ' < common/reference/session.md | grep -qF 'project notes, private scratch' && [ $(PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests 2>&1 | grep -c -E '^(FAIL|ERROR):') = 1 ]; s=$?; rm -rf $D; exit $s; }"
status: merged
---

# Remove the leftovers and older-project steps from the shared texts

## Task

Edit the nine shared texts below as listed; behaviour does not change, no script is touched. Then run the leftover search (S2) over your files.

## Context

Plan: `docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md` → `## Approach` ("The phase line's items", "Leftover check" S2, "Codex in step", "Checks") and `## Waves` → "Wave 2", item 5. Spec: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions`, "No compatibility with earlier releases". Wave 1's brief `split-the-shared-stage-procedures-by-when-they-are-read` has merged: `common/reference/stage-documents.md` (SD) exists; "Risk check", "Approval" and "Spec-change proposal" moved from `stage-common.md` (SC) into it. Lines marked "before wave 1" are today's (base `04969a7e`); find the text by its quote after the move. Recheck each at your base. Keep every heading.

Leftovers (B27, `docs/BACKLOG.md` → B27):
- T12: `common/reference/stage-common.md:495-496`, in "Known issues" (before wave 1): delete "(an older `known issue:` line is one too)", keeping the sentence otherwise as is. `common/reference/stages/build.md:58-59`: delete "(an older `known issue:` line too)".
- T21: `common/reference/session.md:65`, "Reviewer preflight": "(its preflight, and whether a saved result may be reused)" becomes "(its preflight)". In SD → "Approval" (before wave 1: `stage-common.md:384-385`, the bullet "The question holds the approval brief"): delete "A host may offer a walkthrough of the document, as `<host>` → "Approval" says; a walkthrough answer is not an approval." Wave 1 may have changed its `stage-common.md` → qualifiers; leave those as wave 1 wrote them.
- T20: `session.md:29`: delete "private execution store" so the list reads "... usage ledger and run lock remain project-wide." (keep the sentence grammatical). `session.md:44`: the line `amc-notes.md, executions/, temp/        project notes, attempt index, private scratch` reads `amc-notes.md, temp/` and `project notes, private scratch`, columns kept aligned with the lines around it. `common/reference/settings.md:74-77`, "Deliverable settings scope": the paragraph reads "Settings are project-wide. Starting another deliverable does not copy them. Resolve the active intake/spec through `context`; record setup choices as project decisions." (the execution-grant and host-sidecar sentences go). `common/GLOSSARY.md:69-70`, in the paragraph "A new deliverable has a fresh intake/spec ...": the end `prior approvals and execution grants never authorize its scope.` reads `prior approvals never authorize its scope.`
- T5: `common/GLOSSARY.md:44`, row **reviewer**, becomes: "The independent agent that reviews the builder's documents and code, the other provider by preference: Codex in the Claude edition, Claude in the Codex edition."
- T6: `common/schemas/review.schema.json:32`, the `problem` property: `"description": "The requirement, trigger, impact, evidence and reason for severity, as the prompt asks."` (replaces "One or two sentences."); the file stays valid JSON, `required` and keys unchanged.

Older projects (intake Q27):
- `session.md:178-180`, "The loop" step 6: end the step at `"Resume".`; the clause "Then, in a project set up before the host's project settings existed: ... that section names." goes.
- `stage-common.md:520-522`, "Known issues" (before wave 1): delete the bullet "A project started before the list existed has no file: ... no stage meets it uncommitted." Keep the bullets around it.
- `common/reference/stages/spec.md:56-57`, step 4 "Approve as" (before wave 1, line numbers move): the documents list ends "`docs/KNOWN-ISSUES.md`:" with no "when it exists (a spec drafted before it existed has none)"; its "Draft" 1 creates the file.

C35, `common/reference/stages/intake.md:26-29` (step 4): replace "It takes the run lock itself and fails "Project run lock is held" while any run, this one included, holds it (`session.md` → "The loop", step 4): release this session's idle lock before it and take it again after success." with: "It takes the run lock itself and fails "Project run lock is held" while any run holds it. A session holding it from `session.md` → "The loop" step 4, sent here by step 5's exception, releases it first and takes it again after success." Keep "Never release another run's lock. Re-resolve context after success." Add no lock take.

Kept, do not change: `session.md` → "Project setup" 5's `AMC:START` marker fallbacks; "Setup" 3's install repair.

Leftover check, last step after the suites (plan S2): `git grep -n -E 'known issue:|execution store|executions/|attempt index|execution grants?|host sidecar|workflow grant|saved result may be reused|walkthrough|started before the list|drafted before it existed|set up before the host' -- <your files>` prints nothing. A hit outside your files (`claude/reference/host-claude.md` is wave 2's other brief; Codex's texts) goes in `unsettled:`.

Codex: removing the walkthrough sentence means Codex's own text must say it; the Codex suite's single expected failure (`codex/tests/test_host_layer.py` → `References.test_every_section_reference_resolves`, on `codex/reference/host-codex.md:37`) stays until Codex's commit. Do not add a second.

## Tests that pin this behaviour

- `common/tests/test_deliverables.py:19-27`: SC and `stages/plan.md` name `<deliverable-root>/supporting/phase-<N>-spec-change.md` (kept; wave 1 changed its SC entry).
- `common/tests/test_common_layer.py:46-57`: shared files hold no host-only token or model alias (new text must not).
- `common/tests/test_common_layer.py:87-101`: every `file` → "section" in common resolves (keep every heading; intake's quoted `session.md` → "The loop").
- `claude/tests/test_host_layer.py:53-69`: every section reference in the Claude edition resolves.
- `claude/tests/test_host_layer.py:159-168`: reads `build.md` from "**Report.**" to "Without them", before the T12 text.
- `common/tests/test_amc_check.py:572-580`: reads the review schema's `required` keys only.
- Codex's, read-only, never in `files`: `codex/tests/test_review_budget.py:32` and `test_review_policy.py:112` load the schema (keys only); no other test pins a phrase removed here.

## New names

none
