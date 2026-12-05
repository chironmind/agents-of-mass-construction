---
type: log
summary: Pre-review gate of phase-3/brief/remove-deferral-from-the-templates: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): no blocking note. The two minor notes, G1-1 and G1-2, go to a fresh writer and are fixed now, none deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. The `read:` line holds every path under the task's `Must read:`.

Extra check 1 holds. The brief's `wave` (1), title and `files` (same seven paths, same order) match the plan's row. Extra check 2 holds. The brief's only new name is `TemplatesHoldNoDeferral`. The other four wave-1 briefs say `none` under `## New names` and none of them creates a class or file with that name. No file is shared across the wave: `common/tests/test_amc_check.py` and `common/tests/test_common_layer.py` appear only in this brief. I checked its line numbers and its model line numbers against HEAD `ddf51a43` and `f7e6c6cb^`, and they match. The severity text matches `common/CHARTER.md` → `## Review`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-templates.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/restore-the-review-rule-in-stage-common.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-stage-files.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-agents-and-the-build-stage.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-glossary-and-the-claude-guide.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, the five templates, `common/tests/test_common_layer.py`, `common/tests/test_amc_check.py` and `common/scripts/amc_check.py` (read-only lookups at HEAD), and `git show f7e6c6cb^` of the review-document, review-briefs, review-change, closeout and known-issues templates.

notes:
G1-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-templates.md:74-76 — The last-step grep cannot return only the lines the brief lists. Trigger: the builder runs it on `common/tests/test_amc_check.py` after this brief, before wave 3. Consequence: it also returns `:296-297` (`POLICY_RECORD`), `:316-318` (`adopt`), `:860-899` (`LapNeedsThePolicy`) and `:963` ("deferred under the policy"). The brief says "returns only" `:925` and the "Defer" answers `:1054-1103`, and tells the builder to report only hits outside its files in `unsettled:`. These hits are inside its own files, so the builder has no instruction for them and may try to edit them. Row 8 removes them in wave 3, and `:297-318` and `:957-971` are in row 8's list. Evidence: code path, `git grep -n -i -E "readiness|review-policy|triage|polic|defer|adoption" -- common/tests/test_amc_check.py` at HEAD. Origin: new in this work; the plan's S1 counts are phase-end figures. — Add that the hits at `test_amc_check.py:296-318, 860-899, 963` are row 8's and stay in this brief. They are not edited here and need no `unsettled:`.
G1-2 [minor] docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-templates.md:57 — The brief says `OnePolicy` "pins only `readiness.md` and the policy line". It also pins `assertNotIn("Under legacy", text)` in each of the three review templates (`test_common_layer.py:72`). Deleting the class as the brief says drops that pin. `TemplatesHoldNoDeferral` has no replacement for it, so the test no longer proves what it did. The text is absent today, so nothing breaks now. The missing pin could let a later edit bring it back unnoticed. Evidence: code path, `common/tests/test_common_layer.py:65-73`. Origin: new in this work. — Correct the claim, and either carry `assertNotIn("Under legacy", text)` into the three-template loop of `TemplatesHoldNoDeferral` or say why the pin is dropped.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): pass. G1-1 and G1-2 are reported resolved and no new note is raised; no note of this subject is open, deferred or accepted. The writer's correction of the same wrong claim in "Tests that pin this behaviour" was in the diff this round checked.

G1-1 [minor] resolved
G1-2 [minor] resolved

The diff settles both notes.

- **G1-1:** The last-step grep now also allows the hits at `test_amc_check.py:296-318, 860-899, 963`. It calls them row 8's, says they stay in this brief and are not edited, and says they need no `unsettled:`.
- **G1-2:** The `OnePolicy` description now lists the "Under legacy" pin (`:72`) along with the `readiness.md` legacy text (`:67-69`) and the policy line (`:73`). `TemplatesHoldNoDeferral` now carries `assertNotIn "Under legacy"` in its three-template loop. The "Tests that pin this behaviour" entry matches.

I raised no new notes on the changed lines. I did not read the affected-boundary files (`test_amc_check.py`, `test_common_layer.py`, plan row 8). I relied on the line citations already in the notes.

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1's minor finding
- Disposition (orchestrator, 2026-11-24): pass. L1-3 is reported resolved and no new note is raised; no note of this subject is open, deferred or accepted.

L1-3 [minor] resolved. The diff renames the class to TemplatesFollowReviewRules in all four places where it appeared. A read of the whole brief shows no TemplatesHoldNoDeferral left. The new name has none of S1's terms (readiness, review-policy, triage, polic, defer, adoption). I also checked the other names and lines the brief requires the builder to write: the severity sentence, the closeout field lines, the known-issues summary, the decision line and the candidates path. None of them matches S1 outside an assertNotIn line or a line the brief says stays. The remaining S1 terms the brief permits are the assertNotIn strings "triage", "polic" and "deferral", and those are allowed.

pass
