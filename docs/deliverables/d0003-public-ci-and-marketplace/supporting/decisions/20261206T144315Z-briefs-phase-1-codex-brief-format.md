---
type: log
summary: briefs-phase-1-codex-brief-format: the user's answer, word for word.
---

**Asked:** Phase 1's plan has a writer draft the phase's Codex brief, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/codex-brief.md, at this briefs stage. Row codex-brief-step then adds that step to the briefs stage for later phases. Neither the plan nor any template says what the Codex brief's file looks like. AMC's checks treat a `type: brief` file as work for a Claude builder, so its model must be on Claude's list (sonnet, opus, haiku, fable). Today no format is set. The suggestion is the normal brief template with Codex's own model and effort. I recommend that, because you asked for "a brief" at intake (Q3). Which format should the Codex brief take?

**Options:** Brief template (Recommended) — type: brief, phase 1, wave 1, no dependencies, a Codex model and effort from the Codex edition's list, codex/ files and a codex/tests command. Its gate checks the frontmatter against the Codex edition's model list. It is approved with the set, and row codex-brief-step writes the same format into the step. | Brief body only — type: log, with the brief's sections (task, context, pinning tests, new names, test) but no model, effort or wave, so Codex plans it and picks those itself. No checks change, and the approval commits it unchanged. | Stop — Save the work and stop the briefs stage here. Resume later with /amc:pbbm.

**Answer:** Brief template (Recommended)
