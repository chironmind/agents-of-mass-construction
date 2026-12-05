---
type: decision
summary: Orchestrator applies existing owner approvals to adopt the RC2-code split rebased onto the readiness baseline. No new owner answer, review or finding acceptance.
---

# RC2-code resumption: adoption decision

The owner's latest message, verbatim: "Ok, are we able to proceed with the rest of the changes?"

These authorities are applied unchanged; none is re-asked:
- the approved base plan and gated execution (`astra-model-amendment/adoption.json`, `80f9032d…`);
- the owner's review stop (`sizing-amendment/owner-review-stop.json`, `53aa80ea…`): no seventh sizing review and no new amendment review; known issues may stay open;
- the adopted readiness policy (`docs/supporting/review-policy.md`, `39731d5f…`).

Decision: adopt `rc2-code/candidate-proposal.md` as the successor of the lap-7 split on the current baseline. It changes only these:
- the pinned base, `d10bf7bd`;
- the frozen producer binding: `f885d693`, identity `4dbbee7b…`;
- effective-readiness settlement;
- the reviewer severity rule;
- the commands.

Unchanged: the product inventory, the Astra/xhigh 500,000/475,000 profile, N1–N7, the native Codex gpt-6.1-sol/xhigh route (588,000 + 12,000 = 600,000), normal usage, and the five shared code laps (2+2+1), with no reset. L6-1 remains locally checked and not independently re-reviewed.
