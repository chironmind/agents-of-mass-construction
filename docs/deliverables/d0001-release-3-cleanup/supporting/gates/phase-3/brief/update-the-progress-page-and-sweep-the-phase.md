---
type: log
summary: Pre-review gate of phase-3/brief/update-the-progress-page-and-sweep-the-phase: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): no note, and the `read:` line names every path under `Must read:`: the gate passes. Nothing is deferred and no known-issues line is written.

I found no new notes on this brief. I checked the line numbers and claims against `claude/templates/progress.html` and `claude/tests/test_host_layer.py` at the phase branch HEAD.

- **Row match (check 1):** wave 4, the title and `files` match the plan's Briefs row.
- **Duplicate names (check 2):** the brief is the wave's only one, and its single new name, `test_the_progress_page_shows_the_raw_verdict_only`, is not created anywhere else.
- **Page line numbers:** the comment at `:234-235`, `verdictText` at `:236-244` (the lines to drop are `:238-242`), `verdictClass` at `:245`, the callers at `:406` and `:422`, and the empty-list text at `:581` all match. An S1-pattern grep of the page hits only `:234-235, 239-241, 581`, as the brief says.
- **Other page hits:** `:238`, `:242` and `:245` also hold `effective`, `unsettled` and `effective_verdict`, and the brief's edits cover those lines.
- **Test line numbers:** the two tests to keep passing sit at `:130` and `:245`, as the brief says. The `importlib` import is still at `:11` and `:167`, as expected, because wave 3 has not landed yet.
- **Other readers of the page:** only those two tests read `progress.html`.
- **Allowed S1 count:** the kept-line breakdown (10+6+8+2+4+1+2+2+2) sums to the stated 37.
- **Terms:** the brief's terms match the project glossary: "deferral machinery", "leftover check", "Codex handoff".

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-4/update-the-progress-page-and-sweep-the-phase.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/claude/templates/progress.html, ~/Projects/amc/claude/tests/test_host_layer.py

pass

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 2's minor finding
- Disposition (orchestrator, 2026-11-24): pass. L2-1 is reported resolved and no new note is raised; no note of this subject is open, deferred or accepted.

L2-1 [minor] resolved. S1's allowed list now names "rows 3, 4 and 8" and lists row 4's `assertNotIn` strings in `TemplatesFollowReviewRules`. The strings are "release-readiness-v1", "Project policy", "triage", "Under legacy", "Policy-deferred", "deferral" and "polic". They match wave-1 lines 59-64, and RULE- doesn't match the S1 pattern. The change also fits the plan's S1, which allows "any `assertNotIn` of a removed name a row adds". I found no new note: the diff changed only this one line.

pass
