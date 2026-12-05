---
type: review-responses
summary: Lap-2 author responses to rc2-sizing-plan lap 1 findings L1-1 to L1-6.
status: draft
---

# Responses to rc2-sizing-plan lap 1

Carried by identity from `reviews/rc2-sizing-plan-lap-1/reply.json` (`8c1d5924…`). This is cycle lap 1 of 10; nothing resets.

## L1-1 (BLOCKING) `sizing-decision-proposal.md`:183

**Problem:** The proposed RC2-code parent cannot use the unchanged common split admission API: review_admission calls _split_source_revision, whose _split_requirements requires a canonical phase/wave/brief parent for a change. RC2-code satisfies none of the supported canonical parent forms, so both child admissions would fail.

**Requested fix:** Specify a compatible admission and recording path for these exact work subjects, including its authoritative scope, pinned source snapshot and preserved five-lap ledger, and require its compatibility checks before code.

**Fix:** Work admission, not the common split API (proposal A2). Each child gets the unchanged ReviewLedger (limit = allocation). Records sit outside docs/supporting/reviews/, so common cmd_review records them without review_admission. rc2_code_split.py binds the shared limit of 5, the next child lap, the scope, the candidate trees and the evidence digests. The work route dispatches at its exact qualified binding. Before code: adoption, tests, regenerated estimate, unchanged product trees.

**Evidence:** test_rc2_code_split.py, 11 tests OK. Work records never call review_admission (patched to refuse). _split_requirements refuses RC2-code here (no docs/spec.md). Laps 3+2 = 5, a 4th transport and a 3rd host lap are refused, a ledger limit change is refused, one session cannot count twice, and an unregistered result blocks dispatch.

## L1-2 (BLOCKING) `sizing-decision-proposal.md`:106

**Problem:** The common declaration requires exactly one cross_part child, but neither child is designated or assigned the independent review of cross-child correctness and integration findings. The deterministic integration gate does not supply that review responsibility.

**Requested fix:** Designate one existing child as cross_part and explicitly assign its integration review scope and finding ownership within the unchanged 3+2 allocation.

**Fix:** Host is the declared cross_part child (declaration, A3). It reviews every agreement between the parts and the receipt N1-N7, and owns every integration finding even when the fix is transport code. Allocations stay 3+2; tests are not counted as integration review.

**Evidence:** rc2-code-split-declaration.draft.json; load() refuses zero or two cross_part children, a broken path partition, or allocations other than 5.

## L1-3 (BLOCKING) `sizing-decision-proposal.md`:137

**Problem:** The opposite-child surfaces lack complete candidate-source selection rules: transport receives four base functions plus a growth placeholder, while host receives an unspecified 12,000-byte surface. The retained common-interface set also omits review_admission and the split/source/finding helpers activated by this amendment, leaving no reconstructible definition of the evidence needed to judge these boundaries.

**Requested fix:** Define deterministic candidate excerpts covering registration, handler contracts, shared paths, record schemas and result contracts, together with the applicable common admission helpers, dependency context and revision/range/hash bindings.

**Fix:** selection.json defines every excerpt by line range or AST name, with omitted ranges and blocks hashed. Transport sees host's complete register, _usage_paths, read_windows and every host name its modules use, with complete callees; the allowance is base + 7,000. Host sees every transport definition that amc_host.py references or that contains a contract token (handlers, result lines, records, paths), with callee signatures; the allowance is 20,000, and anything over it stops. The applicable helpers in both are ReviewLedger, rc2_code_split.py and the declaration. Common review_admission is shown to be inapplicable, not omitted.

**Evidence:** estimate.json lists every child input with raw and serialized bytes and its sha256 or allowance; manifest.json holds the private generated hashes. The plan union covers 1151/1151 lines, and the parent union covers all 323 RC2-relevant lines.

## L1-4 (BLOCKING) `sizing-decision-proposal.md`:108

**Problem:** The repair rule schedules the defining child’s next lap but does not require follow-up for a consumer whose reviewed interface changed. Such a repair also leaves the sibling’s ready lap at an earlier source_revision, with no specified sequence for restoring the required common candidate within the remaining allocations.

**Requested fix:** Specify a repair sequence that pins the new candidate, refreshes affected evidence, reruns checks and qualification, re-reviews every affected child within its allocation, and stops for an owner decision when the integration gate cannot be completed.

**Fix:** Proposal A5, steps 1-9: freeze the candidate as the claude/ tree, refresh, check, requalify, find affected children by evidence digest (consumers included), measure, dispatch, settle, and stop for an owner decision. A metadata-only commit keeps the candidate; a ready lap carries only across identical evidence. The candidate is the whole claude/ tree, so every repair, including a test-only one, makes every earlier ready lap stale. A5 step 7 orders the laps within 3+2, and the settling-paths table states when a repair cannot settle.

**Evidence:** rc2_code_split.gate names the next lap or an owner decision, and requires zero canonical open findings. Tests: ef7094d7 and f7da3707 give equal trees; a claude/-changing commit differs; a stale ready is refused.

## L1-5 (BLOCKING) `split-proposal-manifest.json`:None

**Problem:** Both inventories retain the Astra base authority and unsplit draft framing without allowances for the amended requirements, their owner adoption, or the split declaration and decision; neither supplies common/CHARTER.md despite the draft naming it as authority. These omissions leave the actual amended packets unestimated, particularly with only 29,982 bytes of transport L2 headroom and 24,659 bytes in the conservative host L2 forecast.

**Requested fix:** Add the applicable amended contract, governing text, owner/split authority and child-specific framing to the inventories with explicit allowances, then require regenerated complete estimates and forecasts to pass after adoption and before code.

**Fix:** Both inventories add the complete common/CHARTER.md and the helpers, plus allowances: instructions 4,000, requirements 12,000 (actual part 8,830), adoption 3,000, decision 2,000, and per-child checks 10,000. Corrections: the receipt moves to host (cross_part); transport keeps O0 complete and drops the O1 step-1 blocks superseded by O2 (hashed); host takes O1/O2 excerpts; the guard and driver are bound in metadata, not sent. Regeneration after adoption is required before code (A2).

**Evidence:** Transport: L1 513,463 LOW, L2 573,364 MEDIUM, L3 378,601 LOW. Host: L1 475,411 LOW (486,302 at a later candidate), L2 535,312 LOW (567,985 conservative, MEDIUM). Context fits at 3.699 and 3.0 bytes/token. Forecasts separate the lower-bound and context-limited chunks.

## L1-6 (MINOR) `sizing-decision-proposal.md`:179

**Problem:** The usage gate rejects equality, so 92% is not admissible and a 23% starting reading permits only 68 further calls at the 1% planning value, rather than 69. The forecast also retains “RC2-plan is ready; none planned” despite this new amendment review cycle, omitting its calls from the remaining usage forecast.

**Requested fix:** Use the strict less-than-92% boundary and account separately for amendment review calls when forecasting the remaining code cycles.

**Fix:** Strict rule: reading + calls + 3 < 95. The 23% reading allows 68 calls. The signed sizing review recorded only 'unknown codex_10080', so 23% (O2) is the last numeric reading; less O2 and sizing lap 1, that leaves 66. Amendment calls (1 planned, 9 worst case) and code calls (53 worst case: 13 + 14 + 14 on the longest settling path, plus one 12-call requalification for a fix after the limit) are separate: 62 in total.

**Evidence:** forecast.json usage.

## Author corrections before lap 2 (orchestrator acceptance checks)

**C1. Open findings could pass the gate** (`lap-2-root-probe.json`, gate `16a9f9a1…`).
- **The gap.** A raw `ready` verdict left a carried L1-1 open in the canonical `review.md`, yet `gate()` returned `[]`.
- **The fix.** `gate()` now reads each child's last canonical `review.md` with the unchanged common `read_open_findings`, and refuses any open finding.
- **The fixture.** It resolves carried findings only by identity, writing one `resolved` entry per carried id.
- **Tests:**
  - a raw `resolved=[]` is refused;
  - `NOT RESOLVED` stays open;
  - resolving L1-1 by identity is accepted.

  The two negative tests fail against the old gate (2 failures). `ReviewLedger` and common code are unchanged.

**C2. Full-tree identity in A5.**
- **The gap.** The earlier note said a test-only transport third lap could settle after host's second lap. That contradicted the gate's whole `claude/` tree check.
- **The fix.** A5 now:
  - marks every earlier ready lap stale on any tree change;
  - orders the laps within 3+2 (transport alone until it is ready or has one lap left, then both on one tree);
  - lists every settling path;
  - says that a repair after those last laps goes to the owner.
- **The forecast.** Its C1–C3 counts are now 13, 14 and 14 (plus 12 after the limit), still 53. The tree and evidence checks are unchanged.
