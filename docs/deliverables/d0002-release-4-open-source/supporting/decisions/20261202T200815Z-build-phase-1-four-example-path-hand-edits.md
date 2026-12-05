---
type: log
summary: build-phase-1-four-example-path-hand-edits: the user's answer, word for word.
---

**Asked:** Wave 5's rewrite is done and committed, and the five checks pass. But its test still fails on 4 leak-check hits, all in wave 2's review records of the rewrite tool. None of them is your data. They are made-up example paths a reviewer quoted: a fake user's home folder (3 times) and the placeholder `/home/user` with a full stop straight after it (once). The rewrite only changes your own home path, and the brief (line 81) says to stop rather than edit those by hand. Now: the whole-repo check cannot pass, so wave 5 cannot merge. Suggested: change the brief to allow exactly these 4 hand edits. The fake user's name becomes `<name>` (`/home/<name>.`), and the other one becomes `/home/user` followed by the words "a full stop", so each sentence keeps its meaning. A fresh builder then makes them and reruns the test. How should these 4 lines be handled?

**Options:** Allow the 4 edits (Recommended) — Change the brief to allow these 4 hand edits as described. A checker rechecks the brief, then a fresh builder edits the 4 lines and reruns the brief's test and the checks. | Leave them — Keep the 4 lines as they are and list them as a known issue. The whole-repo leak check keeps failing, so phase 2's CI would fail on them too. | Stop the run — Save the work and a handoff note. Wave 5 stays unmerged in its worktree.

**Answer:** Allow the 4 edits (Recommended)
