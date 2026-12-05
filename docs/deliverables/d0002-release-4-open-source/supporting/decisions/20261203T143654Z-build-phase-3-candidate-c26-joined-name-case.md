---
type: log
summary: build-phase-3-candidate-c26-joined-name-case: the user's answer, word for word.
---

**Asked:** The new grep leak check has an open question about joined names.
Now: when a folder name starts with a capital, any lowercase letter just before it counts as a join, whatever the text's own case. A folder 'Notes' would flag 'footnotes'. 18 of your 41 project folders start with a capital. The whole repo has 0 hits today.
Suggested (by the builder): also require the text's own letter there to be a capital, so only a real case change like 'reportNotes' counts.
I recommend fixing it now. The glossary calls this "a case change", and a false hit would fail the checks and CI when nothing has leaked.
What should happen?

**Options:** Fix it now (Recommended) — A fresh builder changes the check, and its tests, so the text's own case must change. Then the brief goes through its checks and Codex's review as usual. | Leave it open — Keep the check as built. This goes on the known issues list with its reason: no false hit today, so revisit it when a real folder name gives one. | Stop — Save the work, write the handoff note and end this run.

**Answer:** Fix it now (Recommended)
