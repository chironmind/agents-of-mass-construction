---
type: log
summary: merge-phase-1-spec-change-first-after-merge: the user's answer, word for word.
---

**Asked:** Phase 1's closeout has passed its checks, and all six of the spec's checks pass. The merge approval comes next. After the merge, AMC by default goes straight on to phase 2's plan. Your recorded plan is that phase 3 gets added through /amc:spec. It must be added before phase 2 merges, because once the last phase merges, d0002 is done and can't be reopened. Now: no /amc:spec request is written yet. Suggested: right after the merge, run /amc:spec with your five merge-stage decisions as the request, quoted word for word. Those are: phase 3 fixes phase 1's code, keeps phase 2 as it is, takes d0002's new backlog entries and known issues, adds the Codex sandbox probe (C4) and fixes the hand-in paths (C18); the marketplace stays separate. Phase 2's plan then starts once that spec change is approved. What should run after the merge?

**Options:** Spec change first (Recommended) — The approval's handoff sets the next command to /amc:spec with your five recorded decisions as the request, word for word; phase 2's plan comes after the spec change is approved. | Phase 2's plan first — After the merge the run goes on to phase 2's plan as usual; you type /amc:spec <change> yourself later, before phase 2 merges. | Stop after the merge — The merge is done and the run ends; you type /amc:spec with your own words when you are ready.

**Answer:** Spec change first (Recommended)
