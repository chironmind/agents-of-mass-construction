---
type: log
summary: build-phase-2-g1-1-keep-the-tree: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** The gate on the lean charter change is down to one minor checker note. The records tree the brief moved from the charter into session.md (under Setup) still lists legacy-d0001-handoff.md, review-policy.md, start-recovery/ and "legacy d0001 stays above". The checker wants those four lines dropped because this deliverable removes them. I checked: today's code still uses three of them. amc_context.py writes the legacy handoff and start-recovery/, and session.md's own adoption check reads review-policy.md. The builder did drop the old separate legacy tree, as the brief asked. Now: the tree matches today's code. Suggested: drop the four lines now. Recommended: keep them; each later phase that removes that code also removes its line, and that brief's leftover check (a git grep of every name it removes) catches the line. Which do you want?

**Options:** Keep the tree (Recommended) — Your answer is recorded as the decision on G1-1. The gate passes and Codex's first review lap starts. | Drop the four lines now — A fresh builder removes them, then a recheck. Until later phases remove the code, session.md's tree won't list records the code still writes, and its adoption check will name a file the tree leaves out. | Stop — Save the work, write the handoff note and end the run.

**Answer:** Keep the tree (Recommended)
