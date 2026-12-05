---
type: plan
summary: Proposed measured partition of P2 into shared accounting, Codex admission and integration, with explicit parent budget and conditional adoption only after independent ready review.
status: draft
---

# R2 bounded implementation proposal

This changes only the execution/review partition of the approved P2 implementation.
The C3 policy approved at 4459a6f3 remains unchanged. The original implementation-plan
approval still covers its listed local work, subject to its gates; this document grants
no new authority until the owner records the decision below. No P2 product code exists.

## Why this amendment is needed

The required unsplit estimate fails: the five projected packets range from 629,845 to
786,845 bytes against the existing qualified native 600,000-byte route. Current context
alone measures 473,845 bytes. r2-entry-report.md explains assumptions and duplication
rules; measure_entry.py and r2-entry-estimates.json reproduce the complete arithmetic.
This proposal keeps required changed source and tests and does not raise the byte cap,
reduce reserves, waive qualification or claim an equivalent Claude profile.

## Parent, children and lap allocation

Parent: **R2**, type **change**, completed laps **0**, open finding IDs **none**.
Current parent allowance: **5** total. Proposed owner-authorized allowance: **9** total,
adding **4**, allocated as follows. This is an explicit budget increase, not three new
independent five-lap allowances. There is no borrowing or automatic replenishment.

| Subject | Type | Starting effective lap | Allocation | Carried finding IDs | Gate |
|---|---|---:|---:|---|---|
| R2-A | change | 1 | 3 | none | Shared split/accounting ready before B starts |
| R2-B | change | 1 | 3 | none | Codex admission ready before I starts |
| R2-I | change, cross-part | 1 | 3 | none | Required integration gate before P3 |

The three allocations sum to the parent's nine proposed remaining laps. A validated
completed lap consumes both child and parent remaining quota, irrespective of provider.
Failed transports preserve the unfinished lap and all evidence. From each child's
third effective lap, review only its earlier findings and fix diff. Every actual new
finding has exactly one child owner and stable ID. Parent completion derives from all
three required reviews under the approved C3 settlement/follow-up rules; no ready child
can pass the parent alone. Existing verdicts and accepted/exhausted-fix disclosures
remain visible. After declaration, no direct parent lap may be dispatched or recorded.
Extra laps or changed allocations require an actual owner decision.

## R2-A — Shared review accounting

Codex may edit only the original P2 common inventory:

- common/scripts/amc_check.py
- common/reference/stage-common.md
- common/tests/test_amc_check.py
- common/tests/test_common_layer.py

Implement the shared committed split declaration and owner-decision binding, allocation
and carried-finding ownership checks, dispatch/record refusal for split parents,
child/shared budget admission, effective lap numbering and aggregate stage/status gate.
Preserve unsplit legacy output and the existing host override contract. Cover explicit
acceptance, exhausted-budget fixes and follow-up-due behavior exactly as C3 requires;
do not call a checked-but-unreviewed fix reviewer-resolved. Both hosts use the common
checks; their current command-wrapper boundaries are supplied in full as context.

Run common, Claude and Codex suites as separate processes before review. Keep Claude
source read-only and redirect its bytecode/temp output to ignored work scratch. Review
A before B implementation. This is a local component checkpoint, not shared landing or
completion of Claude's separately owned RF2/P5 adaptations.

## R2-B — Codex admission and qualification

Codex may edit the following original P2 host inventory:

- codex/scripts/amc_review_budget.py (new), amc_review.py, amc_state.py, amc_preflight.py
- codex/codex-defaults.json
- codex/reference/host-codex.md
- codex/tests/test_review_budget.py (new), test_runtime.py, test_evidence.py

Implement C3's closed settings and provider-specific admission over exact complete
serialization; content deduplication retains every source label and unique body.
Keep byte resource guards, diagnostics, immutable attempts, prompt-too-long handling
and no unchanged-overflow retry. Add finite native requalification and exact resume
commands, preserving the original unfinished review subject/lap. Integrate A's common
admission/record API and RF1's existing route selector/ledger; do not create a parallel
fallback policy or lap counter. Keep qualified bindings, usage and native permissions.
The proposed implementation changes no model, effort, reserve or native profile ceiling.

Test safe routine/legacy in-flight admission, unsafe hash packets including prompt/
schema overhead, changed bindings, missing/failed profiles, refusal without dispatch/
completed lap, exact dedup coverage, strict actual-model/effort/JSON and failed streams.
Use synthetic historical packet shapes and keep live project content local. Requalify
any native binding invalidated by changed source before using it for the actual review.
Run all three suites and review B before integration work.

## R2-I — Required cross-part integration

Primary edit: codex/tests/test_iteration.py from the original P2 inventory. The prior
A/B code is supplied in full where its interfaces are relevant, with component review
identities/hashes and complete integration test changes. Full common checker source
is included. Exact unchanged Claude host interface excerpts are contextual evidence;
A already includes that whole unchanged dependency. No Claude-owned code is edited.

Prove both-host common commands and Codex dispatch/record/status cooperate: split an
in-flight brief-set after lap 2, retain every finding under one owner, respect shared
remaining quota, refuse direct parent reviews, keep an unstarted cross-part gate
closed, and complete the aggregate only when all required children/cross-part work is
settled under C3. Exercise qualification/retry continuity and the unsafe historical
packet class through synthetic explicit split declarations. Compare normal legacy
status/admission with the preserved baseline. Mock checks alone cannot establish native
qualification; retain actual synthetic native evidence for the selected route.

If integration exposes a component defect, own it as an R2-I finding linked to its
component; fixes may touch only the original P2 A/B inventory and their associated
checks. Supply the full affected source and exact integration fix diff. The I review
covers the new bytes and interactions; do not claim A/B reviewed them. A material
scope change beyond this plan requires a new decision. All three suites run separately;
R2-I cannot waive pending Claude-owned adaptation or any shared landing gate.

## Packet and execution gates

Each child is serialized: A, then B, then I. The current three-lap maxima are 575,353;
586,828; and 582,253 bytes respectively, including full planned patch/source growth,
validation, a 32,000-byte later-authority reserve every lap, carried findings/fixes and
12,000 transport bytes. These are projections, not a promise that unknown future code
will fit. B reserves 14,000 for A's new interface; I reserves 45,000 for component growth.
The exact formulas, source inventories and complete dependency excerpts are in the
measurement artifacts. No required changed source/test body is replaced with a hash.

Before each child starts, regenerate dependency excerpts from actual committed source
and remeasure its planned full review cycle, including actual approval/component proofs.
Before every dispatch, serialize the exact complete current packet. If either gate
fails, stop with a concrete revised proposal; do not quietly trim evidence, add laps,
change the profile or proceed because a previous estimate passed. Provider availability
is chosen only under the approved usage-only policy; use normal quota limits throughout.

## Proposed owner decision and conditional adoption

R0 lap 9 is ready, leaving authorized laps 10–11 unused but currently restricted to
findings/fixes of the previous C3 amendment. Proposed decision: repurpose those two
unused document laps for this concrete partition, permitting full scope at lap 10 and
only resulting findings/fixes at lap 11. This adds no R0 laps. Separately approve the
nine-lap R2 parent allocation above (four more than its current five).

To avoid another approval for identical reviewed wording, the owner may approve this
exact partition conditionally now: adoption occurs only when independent plan review
returns ready with no open findings and the bound proposal/declaration/schedule-patch bytes remain
unchanged. Both owner authority and independent review must exist before coding.
If review requires changes to the approved proposal, declaration or schedule patch, use the authorized
follow-up as applicable and return the changed plan for approval before implementation.
No conditional approval is inferred from earlier decisions. Approval does not authorize
installation, publication, pushing, merging, live project changes or a quota extension.

The exact schedule change is r2-review-schedule-proposal.diff. It replaces only the R2
row with its explicit parent/child allocation and clarifies the existing default-budget
preamble. The schedule is not changed until conditional adoption actually activates.
