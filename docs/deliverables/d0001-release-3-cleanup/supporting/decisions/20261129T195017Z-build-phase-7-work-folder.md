---
type: log
summary: build-phase-7-work-folder: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** A cd in one of my commands left my shell inside the worktree of the builder that split the Claude host file. Claude Code now counts that worktree as this session's folder and tells me not to cd back to ~/Projects/amc. The build needs the main checkout: gate records, commits and merges go there. Both wave 2 builders have finished and committed in their own worktrees; nothing else has changed. Where should I work from?

**Options:** Back to ~/Projects/amc (Recommended) — I cd back and carry on the build from the main checkout, as before the slip. Not checked: whether Claude Code then counts ~/Projects/amc as the session's folder again. | Stay in the worktree — I never cd back and act on the main checkout by full paths only. Subagents would start inside the builder's worktree, which risks a stray write into its change. | Stop the run — I change nothing more. The run lock stays held; after you restart Claude Code in ~/Projects/amc, /amc:pbbm asks to take the lock over and goes on from the two built changes.

**Answer:** Back to ~/Projects/amc (Recommended)
