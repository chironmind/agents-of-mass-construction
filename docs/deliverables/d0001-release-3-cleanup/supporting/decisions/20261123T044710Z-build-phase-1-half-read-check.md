---
type: log
summary: build-phase-1-half-read-check: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** The check of the Codex-handoff change found nothing, but neither checker read every changed file whole, so the gate stops for you. How should it finish?

Now: the change passes its own test and all five checks, the common suite included. Two checkers in a row passed it with no note. The first read the two large files (the check script and its tests) only around the edits. The second read those two whole, then read the third, `common/tests/test_readiness.py`, only to line 120 of 529; the one test this change adds there is at lines 62 to 71. By their own reports, every changed file was read whole by one of the two, at the same commit. After two incomplete rounds in a row, AMC asks you.

Suggested: the second checker reads the remaining 409 lines and gives its verdict again; or a third full check; or accept the two as they stand.

Recommended: the second checker finishes its reading. It is the cheapest way to end with one checker having read everything, and Codex's review of the change follows either way.

**Options:** Finish the reading (Recommended) — The second checker is continued, reads lines 121 to 529 of common/tests/test_readiness.py and gives its verdict again. Recorded as the next round of this gate. Then Codex's review. | Third full check — A fresh checker reads everything again, every file whole in parts. The most thorough, and costs another full read like the last one. | Accept as they stand — No more checking. The two rounds are recorded as accepted by you, and Codex's review of the change follows. | Stop — Save everything and stop the run. Both wave 1 changes stay committed in their worktrees; nothing merges. /amc:pbbm resumes at this question.

**Answer:** Finish the reading (Recommended)
