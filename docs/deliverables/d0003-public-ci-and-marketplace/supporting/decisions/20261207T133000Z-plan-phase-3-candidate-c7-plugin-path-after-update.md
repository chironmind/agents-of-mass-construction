---
type: log
summary: plan-phase-3-candidate-c7-plugin-path-after-update: the user's answer, word for word.
---

**Asked:** Plugin path after an update. Now: setup writes AMC's folder path into a project's AGENTS.md (the status command) and CLAUDE.md, and never rewrites that section later. For a marketplace install that folder is versioned (~/.claude/plugins/cache/<marketplace>/amc/<version>/), and Claude Code's plugin docs say an old version's folder is deleted 14 days after an update, so those lines break. The /amc: commands still work, since Claude Code fills in the current path for them. The draft plan doesn't fix it, and the checker says it falls outside this phase as the spec words it. Suggested and recommended: fix it in this phase. The phase exists to make the marketplace install work, the install-texts brief already rewrites the CLAUDE.md template, and the fix goes in before Codex's first review. Fix it here, leave it open, or stop?

**Options:** Fix in this phase (Recommended) — A writer adds it to the plan before Codex reviews it: setup's texts stop naming the versioned folder, or setup refreshes them. About 10-15 more plan lines (now 233 of 300). | Leave it open — A known-issues line and a backlog entry; after an update, marketplace users fix those lines by hand. | Stop — Stop the run here; everything so far is committed.

**Answer:** Fix in this phase (Recommended)
