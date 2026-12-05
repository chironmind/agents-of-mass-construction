---
type: log
summary: Pre-review gate of phase-3/wave-1/remove-deferral-from-the-templates: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-3/wave-1/remove-deferral-from-the-templates

## Round 1 (full)

- Checked: `9c904204`
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `9c904204`, all pass): the brief's `test`, exactly as written (158, 64 and 32 tests, OK; plugin validation passed with warnings; 61 backlog entries, 0 errors); `python3 -m unittest discover -s common/tests` (158 tests, OK); `python3 -m unittest discover -s claude/tests` (64 tests, OK); `python3 -m unittest discover -s tools` (32 tests, OK); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-3` (ok). The spec's checks ran with `TMPDIR` under `~/Projects/amc-probes/`.
- The paths in the reply below are absolute paths in the change's worktree. Its `read:` line holds every path of the task's `Must read:`.
- Disposition (orchestrator, 2026-11-24): pass, no note. The gate passes.

I found no new notes, and there were no given notes to settle. The change matches the brief.

- **Review templates:** In all three, the policy paragraph is replaced by the severity sentence, and the last sentence of the "No style or formatting findings" paragraph is deleted. Lap 3 keeps the diff command, "An incomplete fix keeps its ID." and "and the named affected-boundary evidence". The two policy sentences are gone. The verdict is now `"ready", "ready with edits" or "not ready".`
- **`closeout.md`:** The four fields are exactly as the brief lists, and the Known issues placeholder is adapted from the model text.
- **`known-issues.md`:** It follows the model's wording. It has no `- ` line other than the format example, and it carries no policy, deferral or rule-id text.
- **`test_common_layer.py`:** `OnePolicy` is replaced by `TemplatesFollowReviewRules`, with the expected strings written out as the brief says. The new assertions would fail on the old templates. The old `readiness.md` pins went with `OnePolicy`, as the brief intends.
- **`test_amc_check.py`:** It is unchanged, and the brief says no edit is needed.
- **Leftover grep:** On the changed templates, the grep terms (readiness, review-policy, triage, polic, defer, adoption) match only the new test's `assertNotIn` lines. I read the diff and the rendered template files, not the full-repo grep.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-templates/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-templates.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-templates/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-templates/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-templates/common/CHARTER.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-templates/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-templates/common/templates/closeout.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-templates/common/templates/known-issues.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-templates/common/templates/review-briefs.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-templates/common/templates/review-change.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-templates/common/templates/review-document.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-templates/common/tests/test_common_layer.py

pass
