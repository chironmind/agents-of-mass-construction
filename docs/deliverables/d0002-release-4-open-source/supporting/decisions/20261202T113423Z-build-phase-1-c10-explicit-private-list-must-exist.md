---
type: log
summary: build-phase-1-c10-explicit-private-list-must-exist: the user's answer, word for word.
---

**Asked:** Candidate issue C10 on the new leak check: if you pass `--private-list` with a path that doesn't exist (a typo, say), the check quietly falls back to its committed patterns only. It skips your other projects' names and can pass. The only sign is the summary line "not checked (no private list)". Today: the code does what the approved plan says ("Absent private list: committed patterns only"), and the plan treats the default path and an explicit path the same way. No cleanup brief passes the flag; the wave-3 brief's test does. Suggested: a small change to the plan so that only an explicit path that doesn't exist stops the run with exit 2 and the builder's existing "cannot read the private list" message. A missing default path still means committed patterns only, which is how CI runs. A fresh builder would make the change, then the gate runs again. I recommend fixing it, because a leak check that passes quietly after a typo fails the wrong way. What should happen?

**Options:** Fix it now (Recommended) — Change the plan: an explicit --private-list path that doesn't exist exits 2 with "cannot read the private list"; a missing default path stays committed-patterns-only. A fix builder makes the change, with a test, before review goes on. | Leave it open — Keep the plan's behaviour. C10 becomes a line in docs/KNOWN-ISSUES.md that links this decision; you'd catch a typo from the summary line. | Stop — Save the work and stop the run here.

**Answer:** Fix it now (Recommended)
