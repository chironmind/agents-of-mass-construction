---
type: log
summary: plan-phase-2-touches-check: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Phase 2 renumbers the charter from 1. The backlog check (`tools/backlog.py check`, one of the spec's checks) fails whenever a backlog entry's "Touches" line names a file section that no longer exists. The renumbering breaks 10 such lines, which name 26 charter rules, and later phases rename more sections (for example the split of stage-common.md and host-claude.md). Touches lines go away entirely in the backlog-and-records phase. Until then, how should the check keep passing? I recommend stopping it now: re-pointing by meaning is work in several phases on lines a later phase deletes, and it makes some briefs wait for one another. Codex's lap 2 found the plan ready either way.

**Options:** Stop the check now (Recommended) — One small wave-1 brief removes only the Touches part of the backlog check, with its helper and tests. Touches lines stay as written, unchecked, until backlog-and-records deletes them. The plan stays as reviewed: 12 briefs. | Re-point in each phase — The charter brief re-points the 26 rule ids in the 10 Touches lines by meaning, and Codex re-points one line. Later, every brief that renames a section a Touches line names re-points it, and those briefs can't share a wave. 11 briefs; a fresh writer rewrites the plan before approval.

**Answer:** Stop the check now (Recommended)
