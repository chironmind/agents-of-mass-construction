---
type: log
summary: plan-phase-2-candidate-c6-claude-lap-on-progress-page: the user's answer, word for word.
---

**Asked:** When the Claude reviewer takes a review lap instead of Codex, the progress page shows it like a Codex lap (lap count and verdict only); the lap's file and a chat line say who reviewed. Showing it on the page needs the shared status code and the page changed, plus one more Codex lap of the plan (Codex's week is at 97%). Fix it in this phase, or leave it open?

**Options:** Leave it open (Recommended) — One line in the known issues list; revisit when you want fallback laps visible on the page. | Fix it in this phase — The plan's writer adds it to the rows, then the checker and one more Codex lap of the plan. | Stop — Save everything and stop the run here.

**Answer:** Leave it open (Recommended)

Candidate C6 (docs/deliverables/d0003-public-ci-and-marketplace/supporting/issue-candidates.md → ## C6), raised by the plan writer's draft of phase 2's plan: "a lap taken by the Claude reviewer can't be told apart on the progress page; trigger: any Claude lap; impact: the reviews panel shows laps and verdict only, not who reviewed; evidence: code path (`common/scripts/amc_check.py` `_reviews` → status `reviews`); origin: new functionality; recovery: the lap file's `reviewer:` field — `claude/templates/progress.html` and common status — not asked for by the spec — worth fixing when users want to see fallback laps on the page."
