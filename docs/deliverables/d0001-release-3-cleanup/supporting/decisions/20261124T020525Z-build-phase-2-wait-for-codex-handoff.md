---
type: log
summary: build-phase-2-wait-for-codex-handoff: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Wave 3 of phase 2 can't start yet. The approved phase plan says wave 3 waits until Codex's handoff change (re-keying codex/ to the lean charter and removing the demo profile) is committed on amc/d0001/phase-2. The only uncommitted file is Codex's plan for that work, docs/supporting/codex-d0001-phase-2/plan.md (untracked, written 01:37). The Codex session is paused there. Its last message asks you whether it may send the plan, handoff, charters, source excerpts and, later, its diff to a Claude reviewer. Nothing under codex/ has changed. What should this run do?

**Options:** Stop (Recommended) — Leave Codex's plan file untouched, release the lock and stop. You answer Codex in its session. After Codex commits and its checks pass, run /amc:pbbm and wave 3 starts. | Stash Codex's plan — Stash the file (git stash push -u). This hides it from the waiting Codex session. Wave 3 still can't start, because Codex's change isn't committed. | Keep, start wave 3 — Start the 7 wave-3 briefs now, before Codex's commit. That goes against the approved plan's order, so it needs a recorded change to the plan first. Not recommended.

**Answer:** Stop (Recommended)
