---
type: supporting
summary: Draft maintainer-only review-availability wording; no charter/addendum or vendor-owned guidance changed.
---

# Proposed authority wording

These are exact proposed replacements for maintainer review, not applied edits. Keep
the existing rule IDs. The original lifecycle/Sites amendments remain separately tracked.

Common charter introduction, replace its final sentence:

> It comes in one edition per host. Each prefers the other provider for review and may
> use an independent reviewer from its own provider under the recorded review policy
> when the preferred provider cannot admit the review's usage.

Common RULE-3, replace the current bullet:

> **RULE-3 The reviewer** is independent of the orchestrator and the agents that wrote,
> built or checked the subject. Prefer the other provider for its different training.
> When that provider's measured usage gate or explicit quota refusal prevents a review,
> a recorded project policy may select a fresh reviewer from the host's own provider.
> The selected provider must pass its own usage, capability and packet/context checks.
> The reviewer receives the complete scoped evidence in a fresh read-only session;
> the orchestrator and authors do not review their own work. Each lap records the actual
> provider, model, effort, session and fallback reason. A provider switch preserves the
> subject, lap count, findings and owner decisions. A reviewer remains required in v1;
> if no configured reviewer is admitted, the plugin saves its work and stops.

Common RULE-25, replace only “the other provider under RULE-12” with:

> an independent reviewer selected under RULE-3, within RULE-12

Common RULE-32, append before its final stop sentence:

> When the preferred review provider cannot admit a batch, evaluate the configured
> RULE-3 fallback before stopping. This never extends a quota or waives usage reserves.

Common “Not in v1”: remove only the bullet excluding reviewers other than the opposite
provider; I3 supplies the demand. Leave the other exclusions intact.

Codex addendum RULE-3/RULE-12, proposed replacement:

> **RULE-3, RULE-12** Prefer Claude for independent review. Under the project fallback
> policy, an independent fresh Codex reviewer may review when Claude usage is blocked.
> Both routes independently review explicit tool-free evidence bundles. Every attempt,
> failed attempts included, retains durable evidence. Each route has native model/effort/
> session binding and separate packet admission. Completed laps require validated
> metadata and a verdict; switching provider never resets the subject's budget or findings.

Claude addendum RULE-3, proposed replacement:

> **RULE-3 The reviewer** normally uses Codex, read-only. Under the project fallback
> policy, use an independent fresh Claude reviewer when Codex usage is blocked. Keep
> the actual provider, native model/effort/session and reason in each lap's record;
> preserve the same subject, lap budget, findings and approval gates.

After approval, update root and edition AGENTS/host guidance statements that hard-code
the opposite provider to refer to RULE-3's preferred/fallback policy. Preserve the
vendor source ownership table and protected-file ownership. Maintainer applies charter
and addenda; each vendor adapts only its own edition's guidance and scripts.

The current-work bridge needs a separately recorded, bounded maintainer exception
before formal same-vendor reviews can satisfy the existing RULE-3/RULE-25 gates.
The bridge changes no installed plugin or live-project policy.
