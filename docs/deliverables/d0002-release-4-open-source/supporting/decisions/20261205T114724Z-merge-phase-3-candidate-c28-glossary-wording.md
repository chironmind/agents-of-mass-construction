---
type: log
summary: merge-phase-3-candidate-c28-glossary-wording: the user's answer, word for word.
---

**Asked:** The closeout's writer found stale wording in the project glossary (docs/GLOSSARY.md).
Now: on the phase branch, two entries still describe the state before phase 3 merges. 'leak check' says it is 'python3 tools/leak_check.py' until phase 3 merges, but that file is already gone on the branch. 'hand-in' says it gives absolute paths until phase 3 merges. The 'rewrite mode' and 'labels file' entries already read correctly after the merge.
Suggested (by the writer): reword these entries at this merge.
I recommend fixing it now as a small correction. The meaning doesn't change and it's two sentences. Without it, main's glossary would describe a removed script as the current check.
What should happen?

**Options:** Fix it now (Recommended) — A fresh writer rewords the two entries to describe the merged state, as a small correction checked by the gate. The closeout then reports it. | Leave it open — Add a line to the known issues list, linked to this decision, to revisit when the glossary is next edited. The closeout lists it. | Stop — Save the work, write the handoff note and end this run.

**Answer:** Fix it now (Recommended)
Scope: candidate C28 (docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md): docs/GLOSSARY.md entries 'leak check' and 'hand-in' worded as before phase 3 (leak-check-rework) merges; merge stage of d0002 phase 3.
