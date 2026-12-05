---
type: log
summary: build-phase-4-wave-2-approved: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Wave 2 of phase 4 is done and merged into the phase branch. Codex handoff 1 is written (docs/deliverables/d0001-release-3-cleanup/phase-4/codex-handoff-1.md). It lists the Codex calls and pins that must stop before waves 3 and 4 remove the Codex-only review code and the controller and brief parameters from common. Its counts were re-measured after wave 1 and none moved. A few per-file figures differ from the plan's because the plan's search was wider, and the handoff says why. Gate: two full checker rounds passed with no notes. The first round read the plan only in excerpts, so a second round read it whole. Codex lap 1: ready, no findings (1 of 5 laps). The brief's test and the spec's five checks pass. By the plan, Codex makes its change in codex/ from handoff 1 next, on amc/d0001/phase-4. Wave 3 (removing the Codex-only review code from the check script) starts only once that change is committed and git status is clean. Approve wave 2?

**Options:** Continue, Codex next — Wave 2 is recorded as approved and this run ends. You start Codex on handoff 1. Once its change is committed on the phase branch, type /clear, then /amc:pbbm, and wave 3 starts. | Stop — Nothing is approved. A handoff note is committed and the run stops; the next /amc:pbbm asks this again.

**Answer:** Continue, Codex next
