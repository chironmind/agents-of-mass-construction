---
type: log
summary: merge-phase-7-codex-suite-failure: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Phase 7 (procedures): the closeout is written and passed its checker, and the five checks pass on the phase branch. The Codex suite fails one of its 307 tests: Codex's host file still points at the "Approval" section of the shared stage procedures, which this phase moved into the new stage-documents file. The spec does not let the phase merge until that suite passes. Now: Codex's matching change is not on the branch. The plan's way: Codex makes it from the handoff file this phase wrote, which names this fix first. I recommend that. Who fixes the failure?

**Options:** Codex adapts (Recommended) — This run stops with everything committed. You start Codex on the handoff file and it makes its matching change on the phase branch. The second worktree (~/Projects/amc-review-handoff) must be closed before Codex starts. Then /amc:pbbm reruns every suite and asks the merge question. | Fix brief in common — Add a Claude brief to this phase's plan that makes the shared texts answer Codex's old reference again, built and reviewed here. Codex's other matching changes from the handoff are still owed before the merge. | Stop — End the run with nothing decided and everything committed. /amc:pbbm asks this again.

**Answer:** Codex adapts (Recommended)
