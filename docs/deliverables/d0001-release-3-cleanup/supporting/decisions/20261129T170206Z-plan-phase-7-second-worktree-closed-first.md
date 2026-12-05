---
type: log
summary: plan-phase-7-second-worktree-closed-first: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** The risk check found a second Codex worktree open on this machine: ~/Projects/amc-review-handoff, on a Codex fix branch that is 2 commits ahead of main and 973 behind, and that edits the same Codex host file this phase hands to Codex. May it stay open while Codex makes this phase's change? Now: the plan lets Codex start only when the main checkout is the only worktree, unless you say yes. Phase 6's handoff had that same rule, that worktree was open then too, and no word of yours on it is on record. Either way the handoff tells Codex to look at that branch's edit first and keep its paragraphs intact; the checker confirmed the two edits sit in different parts of the file today.

**Options:** It may stay open (Recommended) — The handoff names that worktree as allowed by this answer. Codex still starts only when no brief is building. That fix branch needs a rebase onto main whenever it lands, with or without this phase. | Close it first — Phase 6's rule: Codex starts only when the main checkout is the only worktree, so that branch is merged or its worktree removed before Codex's part of this phase. That is work for you or Codex outside this run.

**Answer:** Close it first
