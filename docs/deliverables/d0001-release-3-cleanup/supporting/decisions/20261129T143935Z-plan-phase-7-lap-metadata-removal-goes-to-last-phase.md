---
type: log
summary: plan-phase-7-lap-metadata-removal-goes-to-last-phase: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Phase 7's plan is at 297 of its 300 lines, with the risk check still to add to it (phase 6's plan grew 29 lines at that step). It grew because it now removes leftover code in this phase: the shared script that writes a review record still accepts a record with no reviewer details, an old shape that only three Codex tests still use. The checker notes the spec wants such a removal after Codex has stopped using it, and the plan puts it before. Where should this removal go?

**Options:** Last phase takes it (Recommended) — This plan drops the removal and stays texts only, about 15 lines shorter (the writer's estimate, not measured). The last phase's plan (backlog and records) removes it with its own Codex handoff. That plan is not written yet: I carry it over in the records and hand it to that plan's writer. | This phase, after Codex — It stays in this phase as a fifth wave, after Codex's handoff: the order the spec gives. The plan will probably pass 300 lines at the risk check, and I would then ask you to raise the cap or split the phase. | This phase, as written — It stays before Codex's handoff. Four Codex tests fail from that merge until Codex's commit, and the plan says this reading of the spec is its own choice.

**Answer:** Last phase takes it (Recommended)
