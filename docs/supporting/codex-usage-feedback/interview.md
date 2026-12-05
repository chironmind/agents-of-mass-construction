---
type: log
summary: Maintainer instructions for the deliverable lifecycle and Codex usage plan, preserved verbatim.
---

# Interview and authority

## I1 — Usage feedback

The initial user message is preserved verbatim in `proposal.md`, under
"Maintainer feedback, verbatim". No interview questions were asked before that proposal.

## I2 — Planning instruction

```text
You seem to get it, let's come up with a proper plan according to our own AMC standards
```

This authorizes planning and the other-provider plan review required by RULE-25.
It is not approval of the resulting implementation plan or of charter amendments.
No additional user answers have been inferred. The proposal's implementation choices
are recommendations presented for approval with the reviewed plan.

## I3 — Reviewer availability, 2026-11-13

```text
we should also allow the orchestrator to review from the same vendor, because claude is running low on tokens and we need a way to carry on doing work when one of them is out of tokens
```

This adds a reviewer-availability requirement to the ongoing work. The draft amendment
is `reviewer-fallback/plan.md`. Same vendor means a fresh independent reviewer, selected
by the orchestrator; it does not mean the author or orchestrator approves its own work.
The previous approved plan and review findings remain intact. No additional exhausted
review lap or protected charter edit is inferred from this requirement alone.

## I4 — P2 review allowance, 2026-11-13

```text
Yes, you can use Claude if you need
```

This answers the explicit question preserved at p2/review-allowance-question.md/.json.
It authorizes the stated three additional R0 document reviews, with normal usage and
existing history, not P2 implementation or additional provider quota.

## I5 — P2 compatibility amendment approval, 2026-11-13

```text
Approved
```

This accepts the reviewed policy question in p2/amendment-approval-question.md/.json.
The exact C3 paragraph patch is applied; P2's qualified-packet entry and other saved
gates remain in force.

## I6 — Conditional P2 partition approval, 2026-11-13

```text
- Approve conditional split
```

This selects the recommended choice in p2/r2-partition-question.md/.json at 05aeef1f.
The exact authority and adoption conditions are recorded in p2/r2-partition-approval.md/.json.


## I7 — Conditional remaining-P2 entry amendment approval, 2026-11-13

```text
Approved
```

This answers p2/r2-entry-amendment-question.md/.json at signed proposal 11f3f92b.
The actual receipt is p2/r2-entry-amendment-approval.md/.json. It repurposes the one
unused R0 lap 11 for full amendment review, with conditional unchanged ready adoption,
normal limits and no additional review laps. B implementation remains gated until then.


## I8 — Claude review instruction after the weekly usage stop, 2026-11-13

```text
Feel free to send this to Claude for review
```

This selects Claude for one R2-B implementation review after the reported normal weekly
stops. The bounded execution interpretation, separate from the verbatim instruction,
is in p2/r2-b-claude-authorization.md/.json. The pending broader Codex allowance is not
approved. Existing review allocations, packet/context limits and 3% saved reserve remain.


## I9 — Both providers through actual quota exhaustion, 2026-11-13

```text
ok, let's burn through both of our token quota, I'll manually reset them tomorrow, don't worry about token budget until they run out
```

Actual scoped usage authority: usage-through-exhaustion.md/.json. This supersedes earlier
account quota reservations for the current work/run. Packet/context guards and review
allocations are distinct and remain unchanged. No product/default/global settings change.
