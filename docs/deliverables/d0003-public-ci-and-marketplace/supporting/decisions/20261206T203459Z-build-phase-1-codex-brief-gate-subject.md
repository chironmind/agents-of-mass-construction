---
type: log
summary: build-phase-1-codex-brief-gate-subject: the user's answer, word for word.
---

**Asked:** Codex's lap 2 on codex-brief-step (the new Codex brief step in the briefs stage) is "not ready" with 2 blocking findings.

• L2-1 (new): "go to Finishing" checks only that codex-brief.md exists, not that it is approved. A fresh builder can fix this within the brief.
• L1-2 (not resolved): the text must name which gate subject checks the Codex brief. The fix named `phase-<N>/brief/codex-brief`, the subject this phase's own Codex brief was actually gated under. Codex rejects it because the approved brief (phase-1/wave-3/codex-brief-step.md, Context change 3) says the Codex brief "has no `phase-<N>/brief/<slug>` subject". That clause is the brief's rationale, not a phrase its test requires, but it contradicts the records.

Now: the brief rules out the only existing subject that fits. The checker earlier suggested a new subject, `phase-<N>/codex-brief`, which would also need the gate-subject list in stage-common.md, a file outside this brief. I recommend correcting the brief: its clause becomes "its gate subject is `phase-<N>/brief/codex-brief`". Then a fixer handles L2-1 and lap 3 runs.

How should L1-2 be settled?

**Options:** Correct the brief (Recommended) — Replace the brief's clause with subject `phase-<N>/brief/codex-brief`, as this phase did. The corrected brief gets a recheck, a fixer fixes L2-1, then lap 3. | New subject — Add the new subject `phase-<N>/codex-brief`. This means adding stage-common.md to the brief's files and the subject list, a larger change to the approved brief and its plan row. | Accept L1-2 as is — Leave the gate subject unnamed. A known-issues line links this decision. A fixer still fixes L2-1. | Stop — Save the work and stop the run here.

**Answer:** Correct the brief (Recommended)
