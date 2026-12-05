---
type: log
summary: build-phase-1-failing-common-test: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Wave 1 is built, but one required check fails on the phase branch before either change, so neither change can pass its gate. Which repair do you approve?

Now: both wave 1 changes are committed in their worktrees and pass their own tests and four of the five checks. The common suite fails with 1 test of 151: the test of what the `stage` command prints (`common/tests/test_amc_check.py`, `StageCommand`) runs the command against the repository the suite runs from and expects no deliverable in the output. Since this repository got its first deliverable on 2026-11-22, the command prints `stage intake deliverable d0001`. I reproduced it on the phase branch without either change. A failing check cannot be waived, and neither wave 1 brief may edit that file.

Suggested: change the test only, so it no longer reads the repository the suite runs from. The `stage` command itself does not change.

Recommended: give that one task to the Codex-handoff brief, which already edits `common/`. Its files gain `common/tests/test_amc_check.py`, and the plan's row for it gains the same file, so the plan stays at its 300-line limit. It merges first; the demo-tools change then takes the phase branch in and runs its gate. A separate small brief would add a row to a plan already at its limit, so its writer would have to cut a line elsewhere.

**Options:** Add to handoff brief (Recommended) — The Codex-handoff brief gains one task and one file: repair the stage command's test in common/tests/test_amc_check.py so it does not read this repository. The plan's row for that brief gains the file. A fresh builder repairs it in that brief's worktree; then gate, Codex's review and merge, and the demo-tools change follows. | Separate fix brief — A new third brief in wave 1 holds only the test repair, and merges first. The plan gains a row, and since it is at its 300-line limit its writer must cut a line elsewhere. Costs one more brief document, builder, checker and Codex review. | Stop — Save everything and stop the run. Both changes stay committed in their worktrees; nothing merges. /amc:pbbm resumes at this question.

**Answer:** Add to handoff brief (Recommended)
