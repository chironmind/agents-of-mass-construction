---
type: brief
summary: Remove the review-policy, adoption-check, triage and policy-deferral wording from the intake, spec, plan, briefs and merge stage files and settings.md, writing the decision-record and closeout-field wording the plan fixes.
phase: 3
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [common/reference/stages/intake.md, common/reference/stages/spec.md, common/reference/stages/plan.md, common/reference/stages/briefs.md, common/reference/stages/merge.md, common/reference/settings.md]
test: "mkdir -p ~/Projects/amc-probes/remove-deferral-from-the-stage-files && TMPDIR=~/Projects/amc-probes/remove-deferral-from-the-stage-files python3 -m unittest discover -s common/tests && TMPDIR=~/Projects/amc-probes/remove-deferral-from-the-stage-files python3 -m unittest discover -s claude/tests; s=$?; cd common/reference; ! grep -n -i -E 'readiness|review-policy|triage|polic|defer|adoption' stages/intake.md stages/spec.md stages/plan.md stages/briefs.md stages/merge.md settings.md || s=1; grep -qF 'Settings are project-wide.' settings.md || s=1; grep -qF 'decision record that an added issue or a decided candidate links' stages/merge.md || s=1; grep -qF 'Findings the user chose to leave unfixed' stages/merge.md || s=1; grep -qF 'Findings that changed something' stages/merge.md || s=1; cd ../..; rm -rf ~/Projects/amc-probes/remove-deferral-from-the-stage-files; exit $s"
status: merged
---

# Remove deferral from the stage files

## Task

Remove every text in the six files that lets a finding or note be deferred without the user's own decision, or that reads the review policy or its adoption record. Write the wording below in its place.

## Context

Plan: `docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md` → `## Approach` ("What goes", "Model wording", "Fixed between rows", "Leftover check") and `### Wave 1` item 2. Spec: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions`. Terms: `docs/GLOSSARY.md` → "deferral machinery". Line numbers below were checked at the phase branch HEAD (`ddf51a43`) and match the plan's.

The model for wording is the file before the readiness feature: `git show f7e6c6cb^:common/reference/stages/<file>`. Adapt, never copy: no rule ids (`RULE-n`); paths as today (`<deliverable-root>/supporting/…`, `<branch-root>`); "a change to an approved document" where the model says RULE-16; keep every later change unrelated to deferral. Where the model and `common/CHARTER.md` → `## Review` differ, the charter holds.

Fixed wording (write to it; other rows write to it too):
- A finding or note is blocking when it stops the deliverable or its next stage (the next agent unable to act included), breaks a spec constraint, or breaks behaviour that worked; any other is minor. No policy name.
- Closeout entry fields: `Built`, `Why`, `Findings that changed something`, `Findings the user chose to leave unfixed`.
- Known issues: one line per issue the user decided to leave open, with a decision record's path. A candidate issue is fixed within scope or put to the user: fix it, leave it open with a reason, or stop.
- "Triage" and "policy" leave every text you touch.

Edits, per file:
- `common/reference/stages/intake.md`:
  - `:55-60` the review-policy question bullet (reads `readiness.md` → "The project's policy", prepares `docs/supporting/review-policy.md`): delete the whole bullet through its last line, `... stop without it.` (`:60`). The model has none.
  - `:98` Finish: drop "the selected policy adoption" from the list of what the commit holds; the list is the proposals list and the AMC notes (model: `git show f7e6c6cb^:common/reference/stages/intake.md`, Finish).
- `common/reference/stages/spec.md`:
  - `:14-18` delete the "Adoption check" sentence after the switch to `main` and the bullet at `:16-18` about reading the project policy; keep the first bullet's switch rule. The `intake.md must be committed` bullet at `:19` stays.
  - `:36` delete "the recorded review-policy choice," from the writer's inputs.
- `common/reference/stages/plan.md:10-11`, `common/reference/stages/briefs.md:9-10`, `common/reference/stages/merge.md:10-11`: delete the sentence "When this changed the branch, run `session.md` → "Adoption check" parts 2 and 3 on it now (`session.md` → "The loop" step 7)." and its line break; `session.md` → "The loop" keeps its steps.
- `common/reference/stages/briefs.md:60-63` (step 3): to the model's wording: each fix round and the minor fix give a brief's findings and its gate's open minor notes to a fresh writer for that brief, then its gate (a recheck). Say "a fix", not "selected blocker fix"; delete "Policy-deferred notes require records, not extra edits or laps."
- `common/reference/stages/merge.md`:
  - Inputs `:16` (step 4) and Closeout inputs `:29`: "decision record that an added issue or a decided candidate links" in place of "provenance record … triaged candidate".
  - Closeout `:36-55`: the "Tell it" paragraph to the closeout fields above; `## Known issues` lists the lines the phase added, each with its decision record, or none, and the candidates decided in the phase. The gate paragraph (`:46-55`): the checker reads each newly linked decision record, matches its issue, where it is and the user's actual answer, and confirms no candidate is undecided; a link alone is no consent. An `issues` failure, or missing consent, follows `stage-common.md` → "Known issues", not a send-back: ask the user to fix it within scope, leave it open with a reason (a committed decision record, then `issues` and the check again), or stop; a scope change goes back through "Changes to approved documents". Delete "silently deferred", "valid policy deferral", "adopted-policy triage evidence" and "triage history"; keep the rejected line's history in the candidates file, and the closing commit sentence. Keep the existing unrelated lines of the paragraph.
  - Approval `:80`: the question carries the minor checker notes still open on the closeout and phase changes (last round of each gate record), not "policy deferral from individual acceptance"; keep "say the closeout is on the progress page".
  - Merge `:98-101`: delete the sentence on `docs/supporting/review-policy.md` held by both branches with different bytes.
- `common/reference/settings.md:78`: "Settings are project-wide." (drop "and policy").

Keep the `test_deliverables.py` count: `stages/plan.md` must still hold the `` `<deliverable-root>/supporting/phase-<N>-spec-change.md` `` path at least twice. Do not remove a heading another text cites; `stage-common.md` keeps all its headings.

Leftover check, last step after the suites: `grep -n -i -E "readiness|review-policy|triage|polic|defer|adoption"` over the six files returns nothing. Report any hit outside your files under `unsettled:`.

Checks: run the test command above (`TMPDIR` is a folder outside the worktree, `.git/amc-worktrees/`, so a sandbox refusal shows at the first run). Also run the spec's `checks` the same way.

## Tests that pin this behaviour

- `common/tests/test_deliverables.py:20` (`ScopedProcedures`): counts the spec-change path in `stages/plan.md` (≥2). Read, not edited; keep it true.
- `common/tests/test_common_layer.py` → `References` and `claude/tests/test_host_layer.py` → `References`: resolve every `` `<file>.md` → "<heading>" `` in these texts. Removing the "Adoption check" and `readiness.md` references adds none to a removed heading. Read, not edited.
- No existing test names the policy, adoption or triage wording of these six files (`grep -rn` over `common/tests`, `claude/tests`, `tools`, `codex/tests`). The frontmatter `test` adds, after the suites, the leftover grep (fails on any hit) and `grep -qF` assertions for the new wording (settings sentence, decision-record input, two closeout fields); their status joins the exit status.

## New names

none
