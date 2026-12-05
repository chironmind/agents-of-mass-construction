---
type: brief
summary: Take the review policy, policy deferral and triage out of the three review templates, the closeout and the known-issues templates, and put the severity, lap-3 scope, closeout fields and decision-record wording of release 3 in; swap the one test that pinned the policy line.
phase: 3
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [common/templates/review-document.md, common/templates/review-briefs.md, common/templates/review-change.md, common/templates/closeout.md, common/templates/known-issues.md, common/tests/test_common_layer.py, common/tests/test_amc_check.py]
test: "mkdir -p ~/Projects/amc-probes/remove-deferral-from-the-templates && export TMPDIR=~/Projects/amc-probes/remove-deferral-from-the-templates && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check; s=$?; rm -rf ~/Projects/amc-probes/remove-deferral-from-the-templates; exit $s"
status: merged
---

# Remove deferral from the templates

## Task

Edit the five templates so none lets a finding be deferred or mentions a policy or triage, and replace `OnePolicy` with a test that pins the new wording. Test folder `~/Projects/amc-probes/remove-deferral-from-the-templates/` is outside the worktree (`.git/amc-worktrees/`): a sandbox refusal shows at the first run.

## Context

- Model wording is the file before the readiness feature: `git show f7e6c6cb^:common/templates/<name>.md`
  (`git show --stat f7e6c6cb` lists what that commit changed). Adapt it, never copy it: no rule ids (`RULE-n`), paths as
  today (`<deliverable-root>/…`, not `docs/spec.md`). Keep every later change unrelated to deferral: the `fix`/`problem`
  evidence and origin sentences, the continued-session paragraph, "No style or formatting findings", the `<deliverable-root>`
  paths, "affected-boundary evidence". Where the model and `common/CHARTER.md` → `## Review` differ, the charter holds.
- Line numbers are at the phase branch HEAD `ddf51a43`; recheck them before editing. Plan: `docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md` → `### Wave 1` item 4 and `## Approach` → "Fixed between rows".
- Severity, written the same in all three review templates (no policy name anywhere): `A finding is BLOCKING when it
  stops the deliverable or its next stage (the next agent unable to act included), breaks a constraint of the spec, or
  breaks behaviour that worked; any other finding is MINOR.`
- `common/templates/review-document.md`, `review-briefs.md`, `review-change.md`, each, by today's text:
  - the "Project policy: release-readiness-v1." paragraph (`review-document.md:22-27`, `review-briefs.md:23-28`,
    `review-change.md:18-23`) becomes the severity paragraph above;
  - in the next paragraph ("No style or formatting findings. Report at most 10 findings …", `:29-35`, `:30-36`, `:25-31`)
    delete only its last sentence, "The orchestrator records the final disposition; do not rewrite raw history or claim a
    deferred issue is fixed.";
  - lap 2's paragraph (`:38-43`, `:39-44`, `:34-39`) is already the model's: leave it;
  - lap 3's paragraph (`:44-56`, `:45-57`, `:40-52`) becomes the model's lap-3 paragraph (`f7e6c6cb^` `:34-41` of
    review-document, `:35-42` of review-briefs, `:31-38` of review-change): every open finding, listed verbatim, plus the
    fix's diff; keep today's diff command per template, the sentence "An incomplete fix keeps its ID." and the
    words "and the named affected-boundary evidence". Drop "Under release-readiness-v1 assess only …" and "Preserve the
    complete numbered carried list: for a deferred or accepted finding …";
  - the verdict paragraph (`:58-60`, `:59-61`, `:54-56`) becomes `Verdict: "ready", "ready with edits" or "not ready".`
- `common/templates/closeout.md`: the entry's fields (`:11-15`) are exactly `Built`, `Why`, `Findings that changed
  something`, `Findings the user chose to leave unfixed` (delete "Policy-deferred findings and consequences" and "Risks
  explicitly accepted by the owner"). The Known issues placeholder (`:25`) becomes the model's, adapted: each issue the
  user decided to leave open that the phase added, with its decision record, and what it means in practice, or none; an
  undecided candidate issue blocks closeout. Keep the headings, "Changes to the approved documents" and "Extra review laps" included.
- `common/templates/known-issues.md`, whole file (`:1-16`), the model's wording adapted:
  - summary (`:3`): `<project>'s known issues: limitations the user decided to leave open, not fixed until the user moves one into work.`
  - `:8` ends `— decision: <the decision record's path>`; lines `:9-10` as the model (the fixing work "removes its line");
  - replace `:12-16` with the model's `:12-14`: only the user's decision enters the list; a limitation an agent finds is a
    candidate in `<deliverable-root>/supporting/issue-candidates.md` until the user decides it; a worker's report is not acceptance.
  - no "policy", "deferral", "adopted", "triage" or rule id remains. `common/scripts/amc_check.py:701-729`
    (`issue_provenance`) skips every line of this template, so the whole new text must be template text: do not add a line
    starting `- `.
- `common/tests/test_common_layer.py:65-73`, class `OnePolicy`, pins `readiness.md`'s legacy text (`:67-69`), in each review template `assertNotIn("Under legacy", text)` (`:72`) and the policy line (`:73`): delete it and
  write `TemplatesFollowReviewRules(unittest.TestCase)` in its place:
  - each of the three review templates: `assertNotIn` "release-readiness-v1", "Project policy", "triage", and "Under legacy" (carried from `OnePolicy`);
    `assertIn` the severity sentence's start `A finding is BLOCKING when it stops the deliverable or its next stage`;
  - `closeout.md`: `assertIn` the four field lines `- **Built:**`, `- **Why:**`, `- **Findings that changed something:**`,
    `- **Findings the user chose to leave unfixed:**`; `assertNotIn` "Policy-deferred" and "Risks explicitly accepted";
  - `known-issues.md`: `assertIn` "decision: <the decision record's path>" and "<deliverable-root>/supporting/issue-candidates.md";
    `assertNotIn` "deferral", "polic", "RULE-".
  - Expected strings written out in the test. The test must fail on today's templates. These `assertNotIn` terms are the
    only S1 terms (plan `## Approach` → S1) the edit may leave.
- `common/tests/test_amc_check.py:188-193` (frontmatter check of `known-issues.md`) and `:1094-1100` (the template alone, and the
  template plus an extra line, through `issues`) read the template; no edit: they pass with the new text (frontmatter valid,
  every template line skipped). Its `policy_config` (`:925`) and "Defer" decision fixtures (`:1054-1103`) stay (S1's kept lines).
- `codex/tests/test_iteration.py:250-256` (Codex's area, never edit) reads `common/templates/known-issues.md` the same way
  and runs `check.issue_provenance` on it: it passes while every line of the new template is also in the file the script reads
  (`amc_check.py:714`); no `- ` line, no `Project`/`project` placeholder other than `<Project>`/`<project>` (the test replaces those two).
  Run it once from the repo root with the same `TMPDIR`: `python3 -m unittest discover -s codex/tests -k known_issue_prose`.
- Last step, after the suites: `git grep -n -i -E "readiness|review-policy|triage|polic|defer|adoption" -- common/templates/review-document.md common/templates/review-briefs.md common/templates/review-change.md common/templates/closeout.md common/templates/known-issues.md common/tests/test_common_layer.py common/tests/test_amc_check.py`
  returns only: the new test's `assertNotIn` lines, and in `test_amc_check.py` `policy_config` (`:925`) and the "Defer" answers
  (`:1054-1103`), plus the hits at `test_amc_check.py:296-318, 860-899, 963` (`POLICY_RECORD`, `adopt`, `LapNeedsThePolicy`,
  "deferred under the policy"): those are row 8's (wave 3), stay in this brief, are not edited here and need no `unsettled:`.
  Any other hit outside these files goes in `unsettled:` in your report.

## Tests that pin this behaviour

- `common/tests/test_common_layer.py` → `OnePolicy`: pins "Project policy: release-readiness-v1." and the absence of "Under legacy" in the three review templates, and `readiness.md`'s legacy text; replaced here (the "Under legacy" pin is carried into `TemplatesFollowReviewRules`).
- `common/tests/test_common_layer.py` → `References`: scans `templates/` for `` `<file>.md` → "<heading>" ``; none in these five, keeps passing.
- `common/tests/test_amc_check.py:188-193, 1094-1100`: read `known-issues.md` (frontmatter; template lines skipped by `issues`); keep passing.
- `codex/tests/test_iteration.py:250-256`: same read, Codex's area; keeps passing as above. Not edited.
- `claude/tests/test_host_layer.py:117-128`: names `closeout.md`'s path only in the Claude texts; unaffected.
- No test reads the closeout template's fields or the review templates' lap or verdict text; `TemplatesFollowReviewRules` is the pin.

## New names

- `TemplatesFollowReviewRules` (class, `common/tests/test_common_layer.py`): pins that the review, closeout and known-issues templates hold the new wording and none of the removed policy words.
