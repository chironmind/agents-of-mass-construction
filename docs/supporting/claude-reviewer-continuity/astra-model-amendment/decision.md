---
type: decision-proposal
summary: Exact pending choice for Astra, the weaker tool-use acceptance rule, one additional review and conditional continuation.
status: awaiting-owner
---

# Decision needed

**Recommended: use Astra and reject any review that attempts tool use.** Astra at xhigh passed the small three-turn window check: a process-only request for 500,000 tokens produced a reported usable window of 475,000. Your normal Codex settings are unchanged. This was not a maximum-size test or qualification of the future Claude-edition adapter.

The remaining issue is the CLI's tools. Even with an empty environment selection, it still advertises ten tools to the reviewer. The strict draft therefore stops before implementation. The recommended draft keeps the existing sandbox restrictions, checks the exact declared tool set, and rejects any review with attempted or executed tool activity. **The reviewer could read something outside its supplied packet before detection. Discarding that review does not undo the access.** This deliberately offers a weaker guarantee than making tools unavailable.

The requested approval covers these exact actions, bound by the hashes in `decision-proposal.json`:

1. Select `candidate-validated-review.md`, accepting the stated tradeoff. The alternative `candidate-strict.md` retains the blocked no-tools requirement.
2. Allow exactly one additional RC2-plan review, lap6. Keep the five completed laps, the 600,000-byte ceiling including its 12,000-byte reserve, and normal usage limits.
3. Use the existing qualified Sol/xhigh work-review route for that one independent review. The planned product reviewer is Astra/xhigh. This is an explicit transitional choice, with no automatic model switch and no claim that the future Astra adapter is already qualified.
4. Approve adoption and continuation **only if lap6 returns ready with no open findings and the exact candidate and proposal are unchanged**. That condition becomes effective after the independent result is validated. If it does not pass unchanged, this conditional approval does not activate; any changed candidate or further review needs a new decision.
5. Once the condition is met, resume the same Claude author under the plan's remaining gates: first the bounded O2 observation, then the complete implementation-review estimate, then implementation only if those gates pass. RC2-code retains its separate five-lap allowance. RC3 and P3–P7 retain their existing order and authority.

The conditional approval avoids asking you to approve the same unchanged draft again after a successful review. It authorizes no unreviewed change, failed qualification, extra review beyond lap6, quota extension, installation, push, merge or publication.

**Why a decision is needed:** `common/CHARTER.md`, RULE-12 limits this review subject to the five laps already used; RULE-25 requires the maintainer's plan approval. The original approved plan's §10 stops on an unavailable required boundary. Your “Agreed” authorized the Astra amendment and window check; it did not choose this different boundary guarantee or extend the review count.

The full author explanation is in `proposal.md`. The old ready candidate and all prior signed reviews remain unchanged. `validation.json` records the final hashes, complete packet measurements and checks before this question is delivered.
