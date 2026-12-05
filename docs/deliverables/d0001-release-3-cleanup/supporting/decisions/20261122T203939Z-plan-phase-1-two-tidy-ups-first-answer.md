---
type: log
summary: plan-phase-1-two-tidy-ups-first-answer: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** The first phase's plan found two tidy-ups the spec asks for that later phases of this release undo. Skip them, build them now, or change the spec first?

Both come from the backlog entry "leftovers of removed features":
- merging six small helpers that each read a committed file into one;
- folding the readiness script into the main check script.

Now: the approved spec says that whole entry is done in the first phase. So the plan would build both, and Codex would adapt to the second, before the "minors always fixed" phase removes the readiness checks and the "reviewer and deliverables" phase removes the start-journal code they sit in.

Suggested (the plan's writer and its checker): skip both here. The checker adds two cautions. Skipping narrows what the first phase delivers, which the process normally sends back through the spec stage. And one function of the readiness script (it checks the known-issue lines you accepted) may outlive the later phase, so that phase's plan must say where it goes.

I recommend skipping both, as a spec change you approve together with the plan.

**Options:** Skip both (Recommended) — The plan drops them. The spec's decision on that entry changes when you approve the plan, and says the phase's "leftovers done" holds without them. The phase that removes the readiness checks settles what is left of that script. | Build both now — Follow the spec as written: a sixth brief builds both and Codex adapts to the second. Later phases then delete most of that work. | Back to the spec stage — Treat it as a change to the phase itself: this run stops, and the spec command takes the change through its own review and your approval before the plan is redone.

**Answer:** I don't understand the issue of just proceeding as planned
