---
type: plan
summary: Proposed explicit R2-B/R2-I entry-rule amendment; preserve full-cycle risk forecasts and admit only a bounded next review, subject to independent review and conditional owner approval.
status: draft
---

# Remaining P2 entry gate

R2-A is independently ready at bbb71549, after three completed reviews and all thirteen
findings resolved. The source is f8901d31, reviewed in packet b7ac2300. Common 106,
Claude 69 and Codex 197 tests pass. No R2-B or R2-I implementation has started.
This proposal changes only the remaining P2 implementation-entry rule. It is not active.

## Measured reason

The original plan requires every projected lap in a component's complete review cycle
to fit before coding. Regenerating the shared dependency context from completed A and
including its actual review proofs makes B's current three-lap forecasts 491,756;
637,756; 611,756 bytes. The qualified ceiling remains 600,000 bytes. The entry gate fails.
The 37,726-byte increase measured in the preliminary dependency context exceeded B's
historical 14,000-byte allowance. The complete actual proof also exceeds the old reserve.

measure_remaining_entry.py retains every original required source/test/dependency input,
actual A proofs, and the original growth, patch, fix, findings and transport arithmetic.
It records the failure in r2-remaining-entry-estimates.json; it does not label it a pass.
The proposed next-review estimates below also reserve 32,000 bytes for this amendment's
actual approval/review evidence. I additionally reserves all 46,000 serialized bytes of
planned B source growth/new files and 32,000 for B completion proof. These are forecasts
for unwritten work, not already-measured implementation requests.

| Subject | First-review forecast | Lap 2 forecast | Lap 3 forecast | First-review headroom |
|---|---:|---:|---:|---:|
| R2-B | 523,756 | 669,756 | 643,756 | 76,244 |
| R2-I | 564,973 | 710,973 | 686,973 | 35,027 |

The complete-cycle forecasts still fail. This proposal does not reduce an allowance to
make them pass. It makes the next complete review's admission the implementation gate,
while retaining those later forecasts as an explicit risk. Actual fixes and resulting
packets may be smaller; that is not assumed to be true.

## Proposed bounded rule for B and I only

1. Before each component starts, regenerate all dependency context from actual committed
   source and substitute actual component/approval/review proof for its reserved slots.
   Estimate the complete first-review packet with full source, change diff/addition
   identities, all applicable authority and validation, planned source growth, schema,
   line labels, controls and the unchanged 12,000-byte transport reserve. The estimate
   must fit the qualified 600,000-byte route. If actual proof exceeds a reserve, add its
   full size and recalculate; never cap it at the allowance or silently omit it.
2. Keep the complete-cycle forecast and its failure visible in the entry record and
   handoff. It is a risk forecast, not an additional authorization to dispatch or add laps.
   B remains before I; the component-ready and required cross-part gates remain intact.
3. Before each follow-up fix, estimate the next complete packet from current source,
   every prior finding/native metadata, required change/fix diff, actual authority,
   validation and explicit planned fix growth. Only a fitting estimate permits that
   repair pass. The first two laps cover the complete component change; lap 3 remains
   findings/fix-only. The approval does not relax these review scopes.
4. Before every actual dispatch, serialize all required evidence and check the exact
   aggregate request with controls/schema/envelopes. The qualified 600,000-byte cap,
   native context guards and output/host/safety reserves still apply. A passing forecast
   is never a substitute for this actual admission check. Keep complete raw attempts.
5. If a next-packet estimate or actual packet does not fit, stop that component before
   further dependent implementation or dispatch and return a concrete revised proposal.
   Do not trim unique required evidence, raise the ceiling, reduce reserves, reset the
   subject, borrow laps, or retry an unchanged overflow. Preserve all completed laps,
   findings, owner decisions and actual source/check evidence.

This explicitly accepts the possibility of another owner decision after implementation
if a later packet will not fit. It does not promise that every future follow-up is feasible.
Keeping the current full-cycle gate instead leaves B unstarted until a different measured
partition or profile proposal is reviewed and approved; no such change is implied here.

## Unchanged scope and allocation

The original P2 inventory and A/B/I subjects are unchanged. A is complete at 3/3; B and
I each retain three unused laps, sharing the parent's remaining six of nine. No added
implementation or plan-review lap is requested. Normal usage only. Preferred/fallback
selection, fresh independent review, qualified provider-specific bindings, strict native
model/effort/JSON validation, all three suites and Claude-owned adaptation/landing gates
remain required. No installation, publishing, push, merge, live-project changes or quota
extension is authorized. No runtime product setting or charter rule changes here.

## Decision and conditional adoption

Repurpose the one unused R0 lap 11 for a full independent review of this precise entry
amendment. Its existing authorization covers only findings/fixes from the earlier
partition review, which returned ready, so it cannot currently review this new scope.
R0 remains capped at eleven. The existing normal RULE-3 route is used; no quota exception.

The owner may approve the exact amendment conditionally: adopt it only if that independent
review returns ready with no open findings and the bound proposal, entry-policy JSON and
schedule-patch bytes remain unchanged. Until then the existing complete-cycle gate remains
in force and B stays unstarted. If review requires changing those bound files or another
lap, return the concrete revised result for a new decision. No additional follow-up is
inferred from this approval. The exact proposed schedule change is
r2-entry-schedule-proposal.diff; r2-entry-gate-proposal.json captures the bounded rule.
