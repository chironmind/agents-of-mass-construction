---
type: log
summary: build-phase-4-stop-for-codex: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Wave 3 of phase 4 can't start yet. It removes the Codex-only review code from the check script. The plan lets it start only after Codex has made its handoff-1 change in codex/ and committed it on amc/d0001/phase-4. Nothing has been committed since you approved wave 2 at 20:55. No Codex session has run since then. The search the handoff ends on still finds 16 Codex lines that call the code wave 3 removes; after Codex's change it should find 0. How do you want to go on?

**Options:** Stop, Codex first (Recommended) — I write a short handoff note, commit it and release the run lock. You run Codex on docs/deliverables/d0001-release-3-cleanup/phase-4/codex-handoff-1.md. Once its change is committed on the phase branch, type /clear, then /amc:pbbm, and wave 3 starts. | Wait here — This run keeps the lock and waits while you run Codex in another terminal. When you tell me its change is committed, I check the handoff's end condition and that git status is clean, then start wave 3 in this context.

**Answer:** Stop, Codex first (Recommended)
