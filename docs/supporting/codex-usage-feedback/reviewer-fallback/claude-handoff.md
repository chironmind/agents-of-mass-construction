---
type: supporting
summary: RF2 handoff for Claude-owned review fallback adaptation; RF1 is independently ready and shared landing remains gated.
---

# RF2 handoff

The maintainer approved reviewer-fallback/plan.md and the exact common/Codex authority
wording in approval.md. Codex applied those protected edits under that explicit scoped
permission. It does not cover editing claude/. The proposed Claude addendum wording is
in charter-amendment.md; its maintainer action remains separate. No Claude source changed.

RF1 passed independent RF-code lap 3, with no open findings, at reviewed revision
bf36676e (product source f5c4c9d7). All suites pass: common 80, Claude 69, Codex 186.
Native source qualification and the full synthetic fallback/recording workflow passed.
See code-review-closeout.md and implementation-validation.json. These results do not
constitute RF2 adaptation or shared landing approval. Latest native Claude weekly usage
was 94 percent, with normal admission stopped until approximately November 14, 07:00 UTC;
refresh before dispatch. RF2 inherits no older P0/R0 usage allowance.

Claude should plan its own adapter, obtain independent plan review under adopted RULE-3,
and obtain maintainer approval before implementation, as RF2 in the approved plan states.
The proposed area is claude/reference/host-claude.md, claude/scripts/amc_host.py, its defaults,
tests and Claude-owned hard-coded review guidance. Confirm the exact inventory in that plan.
Codex-owned scripts can be read as evidence but must not become a runtime dependency.
Keep the work on the integration branch; do not edit codex/.

Shared contract:

- common/defaults.json adds review_fallback: usage-only or never, default usage-only.
  Existing explicit preferences win. Model/effort bindings remain host-owned.
- common/scripts/amc_review_policy.py supplies pure select/receipt/validate_receipt.
  Preferred-provider unknown readings retain the host's existing unknown policy. A
  known usage stop or explicit native quota refusal can choose the alternate provider;
  a verdict, model-binding failure, auth error or packet refusal cannot.
- New routed metadata binds actual provider/model/effort/session, requested binding,
  selection receipt, configuration hash and usage evidence. Canonical subject/lap paths
  and limits stay independent of provider. Historic metadata remains readable. New records
  bind native submissions and immutable findings; owner appendices cannot redefine them.
  Explicit extra-lap receipts bind verbatim consent and extend one subject without reset.
- One subject has one total lap budget and carries all findings and owner decisions.
  Failed/interrupted transport attempts preserve evidence but do not create a lap.
  Completed unrecorded results must be validated/imported before another model call.
- The native reviewer is fresh, independent and read-only. Preserve existing tool-free
  and durable failed-attempt requirements. Qualify each route/model/CLI/serializer
  separately. Do not copy the Codex byte/context profile into a Claude adapter.
- Record the actual route and reason in progress/handoff. Ordinary configured fallback
  needs no repeated owner question. Neither usage reserves nor account/auth policy changes.

Tests must cover both route directions, both stopped, unknown usage, fallback disabled,
quota errors vs negative verdicts, inherited/self-authored session rejection, native
binding and packet-profile failures, interrupted attempts, mixed-provider lap/finding
continuity and legacy records. Run all three suites as separate processes. Shared
changes land only when both editions have adapted and all suites pass; release/install,
push, publication and merge remain outside the current authority.

The original feedback work (P1 questions, P2 review admission, P3/P4 deliverable cycles,
P5 Claude adoption and P6 Sites) remains its original set of subjects and gates. RF2 does
not reset or silently absorb them. R1/P1 still has five unused laps and its separate
350,000-byte accepted ceiling; a larger native route needs a concrete recorded decision.
