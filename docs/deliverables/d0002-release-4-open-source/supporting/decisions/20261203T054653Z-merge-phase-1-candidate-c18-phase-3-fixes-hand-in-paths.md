---
type: log
summary: merge-phase-1-candidate-c18-phase-3-fixes-hand-in-paths: the user's answer, word for word.
---

**Asked:** One more open item before the merge (candidate C18, from the closeout writer). AMC's stage procedures hand subagents their inputs by absolute path, so the gate and review records they write can quote your home path. This is the "hand-in paths" fix: your phase-3 answer didn't say where it goes. Today each record is leak-checked and cleaned by hand before it is committed. Once phase 2 adds the leak check to CI, any record that slips through fails CI. Now: it is in no phase and not on the backlog. Suggested: phase 3 fixes it, by changing the hand-in so subagents get repo-relative paths and are told to keep paths out of what they write, in line with your rule that phase 3 takes everything new from this release. Where should it go?

**Options:** Phase 3 fixes it (Recommended) — The /amc:spec change that adds phase 3 also lists this: the hand-in gives repo-relative paths and tells subagents to keep paths out of records. | Backlog entry only — Add a backlog entry for it, outside this release; phase 3 does not take it. | Leave it open — Not fixed and no entry; it goes on the known issues list, and records keep being cleaned by hand.

**Answer:** Phase 3 fixes it (Recommended)
