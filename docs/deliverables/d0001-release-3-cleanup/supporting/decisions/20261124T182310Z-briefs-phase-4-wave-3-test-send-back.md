---
type: log
summary: briefs-phase-4-wave-3-test-send-back: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** The checker passed the wave-3 brief (remove the Codex-only review code from the check script), but its test line won't run. It has notes in brackets inside the shell command, such as "(outside the worktree, …)" and "then run the leftover searches S1 and S2". A syntax-only parse (bash -n) stops on them, so the build would fail on that line, and a builder can't edit its own brief. The checker gave the controller-lock brief a blocking note for the same fault. Now: the procedure sends a brief back only on a checker note, so this brief would go to the Codex review lap unchanged. Suggested: send it back now on this evidence. Recommended: send it back now. How should I treat it?

**Options:** Send it back now (Recommended) — A fresh writer rewrites only the test line as a valid command (the notes move into the brief's text), then a recheck round. Your answer is recorded in the gate record. | Leave it to Codex — Go on to the review lap with the brief as it is. It is fixed only if Codex flags it. | Stop — Save the work and stop the run here.

**Answer:** Send it back now (Recommended)
