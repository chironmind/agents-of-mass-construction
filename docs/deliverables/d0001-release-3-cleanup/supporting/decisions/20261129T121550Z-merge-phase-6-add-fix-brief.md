---
type: log
summary: merge-phase-6-add-fix-brief: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Phase 6 (scripts) is one step from its merge question. Every check passes on the branch: common 137 tests, Claude 56, tools 32, Codex 307, plugin validation (with warnings) and the backlog check. The closeout is written and passed its gate.

One thing is open, found while writing the closeout.
Now: no test gives the status a Codex weekly reading. The two status tests run with no Codex session and expect an empty Codex meter, so an edit to the status code that loses or alters that meter's value would pass every suite. The reading itself is pinned by the usage gate's tests.
Suggested (by the closeout's writer; I confirmed it in the code): add a Codex session to one status test.
I recommend: fix it before the merge, as one small fix brief in a new last wave of phase 6's plan, because your standing answer for this deliverable is that minor findings are fixed now. It needs your approval because it changes the approved plan (on the progress page). It takes a writer and a checker for the brief, a builder, a checker and one Codex review; then the closeout and the checks run again and I ask you to merge. Codex's weekly window is at 15%.

Approve adding this fix brief to phase 6's plan?

**Options:** Add the fix brief (Recommended) — The plan gets one row in a new last wave: a status test with a Codex session. The build runs it, then the merge stage runs again and asks you to merge. | Stop — Nothing changes. Everything is committed, and /amc:pbbm resumes at this question.

**Answer:** Add the fix brief (Recommended)
