---
type: log
summary: briefs-phase-1-fourth-committed-check: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** The approved plan folds four copies of the "is this record committed and unchanged?" check into one shared check, with no behaviour change. Three fit. The fourth, the check on boundary decision records (used by start recovery and host-takeover withdrawal), cannot keep its behaviour: today a missing record fails as "Missing committed source" or a raw file error, and the shared check words both differently. No test covers those messages, and both automatic retries on this brief are used up. The spec has a later, not yet planned phase remove both things that call this check. What should the brief do with the fourth check?

**Options:** Leave it as is (Recommended) — Merge three, leave the fourth untouched. No behaviour changes anywhere. The plan then says three instead of four and lets two duplicate lines stay. One more writer pass on the brief and a small plan change. | Merge, new messages — Merge all four. A missing decision record then fails with the shared check's wording ("Missing review evidence"). The plan records that one exception to no behaviour change. | Merge, keep messages — Merge all four and keep today's exact messages, as the checker suggests. The fourth keeps its own two file reads and only the comparison is shared: more code at that spot than today. | Stop — Save everything and stop the run here. Nothing is lost; /amc:pbbm resumes at this question.

**Answer:** Let's stick to the plan
