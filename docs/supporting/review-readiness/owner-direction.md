---
type: decision-record
summary: Owner directs release-focused review, deferred known issues and protection against regressions; further review calls remain stopped.
---

# Owner direction — 2026-11-15

The owner supplied this direction without a question from the orchestrator. It authorizes
developing the methodology change for AMC itself and projects using AMC. The concrete
charter wording and implementation below are proposals, not already installed rules.

**Owner message, verbatim:**

> So you see the latest review (6-1) said was a minor defensive fix, and I think that we need to distinguish between both during the review. And I think this part is important and is probably the right time to look into this and address this, when reviewing we should probably be aware of what is or isn't a defensive fix, while defensive fixes have their place, minor defensive fixes should be recorded in a known issues markdown to be addressed later on, or just to acknowledge the limitation of the application. In this instance 6-1 could just be an accepted risk, it doesn't need to be fixed, and people should be aware that if it happens, they'll probably loose some progress. This holds not just for writing code here, but for code that uses AMC, as part of our new methodology we need to accept that not everything is going to be fixed. Everything is going to be recorded, but only what is stopping us from being able to go live is going to be fixed. Everything else should be recorded and the user can decided when (if) they're going to fix it.
> However one thing in your feedback has concerned me, you said that the changes introduced more defects. That is hugely concerning, when we fix an issue we shouldn't be introducing more issues. I'm ok with us finding minor defensive concerns but I'm not ok if we're breaking the code by making a change

The earlier stop remains in force: [owner-review-stop.json](../claude-reviewer-continuity/sizing-amendment/owner-review-stop.json).
No reviewer call or subagent was launched for this proposal. No review allowance was reset.

Recorded direction:

- Classify findings by whether they prevent the current deliverable going live.
- Record non-blocking defects and defensive concerns in `docs/KNOWN-ISSUES.md`; defer
  their fixes by default, leaving scheduling to the owner.
- Apply the same method to the plugin and projects developed with it.
- Do not allow a fix to break previously working required behaviour and silently defer
  the regression as a minor concern.
- Continue preserving findings and evidence, including accepted limitations.

Factual clarification: the reviewer labelled L6-1 **BLOCKING**. The orchestrator later
judged deferral proportionate. Its demonstrated consequence was inability to resume the
work review automatically after a narrow interruption. The finding did not demonstrate
loss of project code or saved user work. The local correction already exists; this
direction does not request reverting it or falsely claiming another independent review.

## Subsequent clarification

**Owner question, verbatim:**

> Ok, and before we proceed with enforcing the proposal, who reviews the review feedback and decides which in to implement/fix vs to log in a MD for later

The orchestrator explained its responsibility for a single triage pass: the reviewer
provides evidence and a severity recommendation, the orchestrator applies the release
criteria and records a disposition, the builder implements selected fixes, and the owner
decides material risk/scope tradeoffs and deferred priorities. This explanation is now
explicit in proposal.md; it is not an additional independent review.

**Owner response, verbatim:**

> Ok, so it seems like we're back on the same page, how do we proceed from here?

This requests the next sequence. It does not itself restart independent reviews; the
two-call authorization proposed in proposal.md remains for the owner's decision.
