---
type: plan
summary: Draft amendment enabling an independent same-vendor reviewer when the preferred reviewer has no admitted usage budget; current-work bridge and permanent host implementation are separate.
status: draft
---

# Review continuity when a provider is unavailable

Source: interview I3, 2026-11-13, preserved verbatim. This is an amendment to the ongoing
AMC feedback work, not a replacement for its four original outcomes or review findings.
No product implementation or charter change is approved by this draft.

## Result and decisions proposed

The orchestrator prefers the other vendor. When that provider's measured usage gate
stops the next review, or the provider returns an explicit quota/rate-limit refusal,
it may select a fresh independent reviewer from its own vendor under the project policy.
Once that policy is approved, ordinary fallback does not ask the user on every lap.
The orchestrator announces and records the switch, then continues the same subject.

The reviewer must not be the orchestrator, a writer, builder or checker of that subject.
Start a new native session with a scoped evidence packet and no inherited conversation;
record its actual provider, model, effort and session ID. Keep the reviewer read-only
and preserve the host's permission policy. For a route that promises no tools, verify
that configuration/behavior rather than infer it from a prompt. Model names and effort
are configured per provider; there is no silent downgrade to an available weaker role.
The Codex edition retains its existing explicit tool-free evidence-bundle requirement
and durable evidence for every attempt, including failed attempts. A permanent native
adapter must qualify those controls; the bounded bridge's observed no-tool behavior is
not a claim that every undisclosed built-in tool was absent from its catalog.

Proposed project setting: `review_fallback: "usage-only" | "never"`, default `usage-only`
after the maintainer adopts the charter change. Existing explicit project preferences
win; an upgrade/installation remains separately authorized. Each host retains its
existing opposite-vendor reviewer binding and adds a separate same-vendor binding.
The default does not itself extend either provider's quota or saved usage reserve.

Fallback is a response to a provider availability/usage decision, never to a negative
review verdict. A prompt overflow, invalid reply, missing source or failed model binding
is an evidence/transport problem to fix, not a reason to shop for a different verdict.
Unknown usage is not proof of exhaustion or spare capacity; retain the configured
unknown-reading policy and state the uncertainty. Check the selected provider's own
usage and packet/context admission before dispatch. If neither provider is admitted,
save the work and stop normally. Do not use another account, API billing or secret route.

One subject keeps **one total lap budget across providers**, its current lap number,
all unresolved findings, exact prior replies and owner decisions. A failed transport
is an attempt, not a completed lap. A later available preferred reviewer may take the
next lap, but from lap 3 it still reviews only carried findings and their fix diff.
Do not create a new subject or reset a five-lap counter on a vendor switch. A structured
same-vendor verdict has the same gate semantics; it is labelled honestly as same-vendor,
without claiming the different-training benefit of a cross-vendor review.
Use a provider-neutral completed-lap ledger whose entries bind canonical prompt, reply,
metadata and validated lap records. A Claude lap/metadata pair imports without requiring
a bridge-specific attempt.json. Both adapters validate and register into the same ledger
before further admission; missing/unregistered results stop rather than reset the count.

## Authority change

`charter-amendment.md` gives exact proposed replacements for the charter/addenda and
related ownership guidance. RULE-3 currently mandates the other provider, RULE-25 does
the same for plugin development, and the charter explicitly excludes other reviewers
from v1 until demand exists. The new user request supplies that demand. Only the
maintainer changes the protected charter/addenda; this plan does not edit them.

To avoid requiring scarce Claude capacity merely to review this proposal, offer the
maintainer a **work-record-only exception to RULE-3/RULE-25** for fresh Codex review of
this amendment. It uses a new RF-plan subject (five total completed laps), because this
is a newly requested feature; it does not reopen the original approved plan's budget.
Separately request **one R0 lap 8** for the two remaining sizing findings, preserving
the seven completed R0 laps. No extra R0 lap is implied by provider fallback itself.
This temporary exception changes no installed plugin or other project's review policy.

## RF0 — Qualify the bounded current-work route

Owner: Codex, records only; requires the explicit temporary exception above.

- Inspect the installed native Codex transport/model/effort/schema and usage interfaces.
  Configure the proposed reviewer `gpt-6.1-sol` / `xhigh` only if native metadata confirms
  it; otherwise stop for an explicit binding decision. No inherited writer conversation.
- Qualify a fresh read-only review with a tiny synthetic strict-schema fixture, record
  actual session/model/effort/context evidence and prove source files are not edited.
  Keep raw streams private under this work's ignored `dump/`; retain safe prompt/reply
  and metadata under this work's review records. An unvalidated result is not a review.
- For the bridge's small document reviews, initially cap complete visible prompt/schema
  at 180,000 UTF-8 bytes. Conservative provisional arithmetic uses one token per byte,
  128,000 output, 64,000 host and 64,000 safety reserves (436,000 total). The historical
  P1 native fixture reported a 475,000 context window; recheck the actual selected route
  before dispatch. This is a bounded bridge, not product-profile qualification.
- The same exact assembler must measure and dispatch the packet. Unknown/failing
  context/model binding or a larger required packet blocks this route; never truncate.
  Native input/context/output counters are retained after each completed attempt.
- Review RF-plan and, if expressly authorized, R0 lap 8 in separate fresh sessions.
  The owner still approves the reviewed implementation plan and any resulting sizing
  amendment. No work-record script is imported into the product runtime.

## RF1 — Codex implementation and shared policy

Owner: Codex in Codex/common; requires reviewed amendment, owner implementation approval
and the maintainer's required charter edits. Do not mix this new code into unreviewed P1.

- Add a deterministic shared provider-selection function and closed fallback setting.
  Return preferred/fallback/stopped plus the evidence-backed reason; actual host calls
  stay in adapters. Preserve old settings and historic opposite-provider metadata.
- Add a native Codex review adapter beside the existing Claude adapter. A common evidence
  contract supplies complete inputs, diff, schema and prior findings to either route.
  Qualify packet/context budgets separately per provider, model, CLI and serializer;
  the proposed Claude 500,000-byte exception is never reused as a Codex context limit.
- Generalize Codex metadata recording/verification from its hard-coded Claude provider
  to the selected authorized route. Reject spoofed provider/model/session, missing
  evidence hashes and a reviewer known to have authored/checked/orchestrated the subject.
  Record preferred and actual provider, selection reason, policy hash, usage snapshot,
  context profile, packet hash, subject/lap and actual native session/role binding.
- Recheck fallback admission before each actual attempt. Switching provider preserves
  the same pending lap and finding IDs. Resume restores the selected route and attempt;
  interrupted/native-failed attempts never create a successful verdict or extra lap.
- Expose reviewer choice and reason in progress/handoff; do not change owner approvals,
  native permissions, accepted findings, or shared vendor source ownership.

Proposed Codex/common inventory: `common/defaults.json`, `common/scripts/amc_check.py`,
new `common/scripts/amc_review_policy.py`, `common/reference/stage-common.md`,
`common/reference/settings.md`, `common/tests/test_amc_check.py`, `common/tests/test_common_layer.py`; `codex/codex-defaults.json`,
`codex/scripts/amc_state.py`, `amc_review.py`, `amc_preflight.py`, `amc_usage.py`,
new `amc_review_codex.py`, `codex/reference/host-codex.md`, `codex/tests/test_runtime.py`,
`test_evidence.py`, new `test_review_policy.py`. Confirm exact existing schema owner
before implementation; a changed inventory is recorded in the reviewed final plan.
These overlaps require coordination with P2's new review-budget adapter and P4 paths.

## RF2 — Claude adaptation and integration

Owner: Claude for its area; Codex supplies a bounded handoff. Claude plans its adapter,
gets an independent review under the adopted policy, and obtains maintainer approval.
It adapts `claude/reference/host-claude.md`, `claude/scripts/amc_host.py`, defaults and
tests so a fresh Claude reviewer can replace an unavailable Codex reviewer. Codex never
edits Claude-owned files. Shared runtime changes land only after both editions adapt
and all three suites pass. The records-only bridge can be used before that integration;
do not claim the installed plugin has the permanent fallback yet.

## Verification and review accounting

Test both directions; preferred admitted; preferred usage stop/fallback admitted; both
stopped; unknown windows; native quota refusal; fallback disabled; negative verdict
does not trigger a retry with another vendor; stale/forged model/session; same-session
self-review refusal; mixed-vendor carried findings and total lap cap; interrupted attempt
and resume; distinct packet profiles; legacy settings/metadata. Run common, Claude and
Codex suites separately for shared changes, plus actual bounded native adapter probes.

RF-plan: five completed laps for this new feature's design; RF-code: five for the scoped
shared/Codex implementation; Claude's adapter follows its separately approved subject;
RF-integration checks the cross-host interface without resetting component findings.
The RF0 work-record route may investigate a larger provider-specific qualified profile
or an explicit R1 partition before permanent RF1 code; it must not depend on RF1 to
review RF1 itself. Such a partition keeps R1's one shared remaining budget and requires
a concrete reviewed amendment. The initial small-packet bridge does not admit R1's
larger packet merely because Claude is unavailable.

Estimate every complete subject before coding; any partition shares its parent's
remaining budget. Provider changes never create extra laps. R0 and R1 remain their
existing subjects with all prior findings and budgets. R0's proposed lap 8 is an explicit
extra-lap decision, not part of RF-plan. Release/install/merge remain separate.
