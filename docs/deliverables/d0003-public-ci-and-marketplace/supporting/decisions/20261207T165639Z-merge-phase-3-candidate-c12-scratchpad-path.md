---
type: log
summary: merge-phase-3-candidate-c12-scratchpad-path: the user's answer, word for word.
---

**Asked:** Phase 3 merge, one open builder note to decide before the merge approval.

Now: claude/reference/host-claude.md → "Scratch" gives Claude Code's scratchpad folder only as /tmp/claude-<uid>/<project>/<session>/scratchpad. On Claude Code 2.1.337 it is /tmp/claude-<uid>/s/<12 digits>/scratchpad. This session's own scratchpad has that form. The section's rule, "write nothing under /tmp", still holds. Only the example path is out of date.
Suggested (the builder): name both forms the next time that section is edited.
Recommended: leave it open now. Fixing it in this phase means a new fourth wave with one brief, a build with Codex's review, then this merge stage again. Codex's weekly window is at 99%: one lap fits, and a second would stop the run until 10 December.

Fix it in this phase, or leave it open?

**Options:** Leave it open (Recommended) — A known-issues line linked to this decision: the example path is out of date and the rule still holds; worth fixing at the next edit of "Scratch". The merge goes on now. | Fix in this phase — A one-brief fourth wave names both scratchpad forms in "Scratch". It is built with Codex's review, then this merge stage runs again. A second Codex lap would stop the run until 10 December. | Stop — Save the work, release the lock and end the run; resume later with /amc:pbbm.

**Answer:** Leave it open (Recommended)

Candidate C12 (docs/deliverables/d0003-public-ci-and-marketplace/supporting/issue-candidates.md → ## C12), raised by the builder of phase 3, wave-3/tool-facts-recheck: "claude/reference/host-claude.md → "Scratch" gives the scratchpad only as `/tmp/claude-<uid>/<project>/<session>/scratchpad`; trigger: a subagent on 2.1.337 gets the form `claude-<uid>/s/<12 digits>/scratchpad`; impact: the description is incomplete, but the rule still holds because nothing under `/tmp` is written; evidence: reproduced in this builder's own prompt and in the binary's strings; origin: existing limitation; recovery: name both forms — host-claude.md, outside this brief's files — not in this brief's files — at the next edit of "Scratch""
