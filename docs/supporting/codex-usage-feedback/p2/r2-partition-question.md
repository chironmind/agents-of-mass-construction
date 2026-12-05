---
type: decision
summary: Pending explicit decision on the measured R2 split, four added implementation laps, and repurposing two unused document-review laps.
---

# Pending partition decision

Approve the measured three-part P2 plan with nine total implementation-review laps (four more than the current five), and allow the two unused plan-review laps to check it? This permits a full partition review at R0 lap 10 and findings/fixes only at lap 11. Coding starts only if independent plan review is ready with no open findings, the bound plan/declaration/schedule patch remain unchanged, and each implementation-entry check passes. If the review changes the plan, I will return it for approval. Normal usage limits and existing ownership/landing gates remain.

- Approve conditional split (recommended)
- Review proposal only

Actual answer: **not received**. Current R2 limit remains five; no child or new review
is started. The policy approval at 4459a6f3 is complete and is not being asked again.

The recommended choice conditionally approves the exact bound partition and nine-lap
parent allocation, effective only after unchanged independent ready review and entry
checks. The alternative authorizes only the two existing document reviews of this
proposal and leaves all implementation adoption/budget decisions pending. Unused laps
are ceilings, not a target to consume. Review findings that change the bound proposal
require a new approval before coding; no conditional adoption is inferred.

Why a decision is required: the approved review-subjects.md entry rule requires a
reviewed/approved partition when planned evidence cannot fit; C3 requires the actual
parent/children/allocation/finding-ownership decision and express added-lap authority.
The two remaining R0 laps currently cover only the prior amendment's findings/fixes,
so using lap 10 for this full partition also needs an explicit scope change.
