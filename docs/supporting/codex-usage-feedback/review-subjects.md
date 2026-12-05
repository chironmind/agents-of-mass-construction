---
type: supporting
summary: Preplanned RULE-12 implementation review subjects, bounded inputs, dependency gates and budgets; no automatic lap reset on later partitioning.
---

# Implementation review schedule

These subjects are authorized only by approval of the final plan. Unless the explicit
owner-approved R2 allocation below applies, each starts at lap 1 with a maximum of five
completed laps; failed transports consume no completed lap. R2's conditional approval,
exact scopes and declaration are recorded in p2/r2-partition-proposal.md and its receipt.
Within each subject, lap 1/2 cover its complete change; lap 3 onward covers carried
findings and the fix diff under RULE-12. Fixes require follow-up laps while budget remains.
Zero findings/accepted dispositions and no follow-up due are required to pass a gate.
Accepted findings or more laps need actual recorded user decisions.

Every packet includes the applicable approved plan/contract sections, pinned source
revision, relevant checker/validation evidence, full reviewed changes/diff and all unique
source context necessary to judge them. A boundary extract names its original path,
revision and line range; do not omit changed code or replace required source with hashes.
Preflight packet size before dispatch. Further splits are plan amendments, with C3's
single remaining parent budget and explicit finding ownership, not fresh five-lap resets.

| Subject/type | Provider | Complete subject and bounded inputs | Timing/gate | Lap budget |
|---|---|---|---|---|
| R0 / document | Claude | P0 capability report, synthetic probe results, selected profile parameters, baseline fixture/packet inventory, qualification pass/fail evidence | Before P1; material profile/plan change also needs maintainer approval | 1–5 |
| R1 / change | Claude | P1 question helper and changed controller/relay/terminal/record functions; complete associated test changes and native question-schema evidence; C2 | Before P2 or separate P1 release consideration | 1–5 |
| R2 / split parent | RULE-3 route | Parent of R2-A/R2-B/R2-I; original P2 inventory and C3 scope preserved | All three required children ready/settled under C3 before P3; no direct parent review | 9 total shared, explicitly owner-approved; 3 per child |
| R2-A / change | RULE-3 route | Shared split/admission/status/procedure and common tests; complete changed common source and host-boundary context | Before R2-B; all three suites separately; no shared landing | 1–3, from R2 parent |
| R2-B / change | RULE-3 route | Codex budget/assembler/preflight/settings and associated tests; C3 and reviewed shared API | Before R2-I; all three suites and actual qualification; no landing | 1–3, from R2 parent |
| R2-I / change, cross-part | RULE-3 route | Complete interface-relevant common/host code, integration test changes, component proofs and exact integration fixes | Required R2 aggregate gate before P3; all three suites and synthetic in-flight/partition continuity | 1–3, from R2 parent |
| R3 / change | Claude | P3 resolver/shared command changes, shared procedure/template changes, fixture host and tests; C1 plus approved amendments | After R2 and, when continuity is adopted, RC1–RC3 settlement; before P4. Common/legacy suites must pass; no shared landing yet | 1–5 |
| R4 / change | Claude | P4 Codex caller/adaptor/authority/package changes and tests; C1, R3 API and required shared context; controller legacy/nested proofs | Before Claude's P5 implementation. Pending cross-edition qualification is explicit; no landing | 1–5 |
| R5 / change | Codex | P5 Claude adapter diff/full changed files, Claude-approved adapter plan and common API, tests and legacy/nested proofs | After Claude's separately reviewed/maintainer-approved adapter plan; before integration gate | 1–5 |
| RI / change | Both, separate verdicts | P3–P5 integration: full interface-relevant common/host code, contract delta, composed integration diff, both-direction takeover and stale-state/identity/marker tests; component review dispositions | After R3/R4/R5 pass, before P6 or any shared landing | 1–5 per provider, independently recorded |
| R6 / change | Claude | P6 Sites projection/settings/relay/export changes, complete tests/template and C4; actual optional hosted trial receipt or explicit disabled-release evidence | Before P7; native-only release if hosting qualification absent/failed | 1–5 |
| R7 / document | Claude; Codex for Claude-authored records | P7 final validation/handoff, exact source/package hashes, all review dispositions, adoption/qualification limits and owner-trial status | Before maintainer acceptance/release decision; no push/install/merge implied | 1–5 per owning vendor's document |

RI reviews integration as a distinct preplanned code change subject, not another review
of every component detail. Provide full bodies for interface code under review and the
complete integration test changes; prior component findings remain owned by their subjects.
If RI finds a component defect, open a stable RI finding with the affected component
linked, fix it under its owning vendor, and review the fix and interactions in RI.
Do not claim a prior component reviewed new bytes. Additional component re-review required
by a scope change is recorded explicitly, preserving that component's remaining budget.

RI code/test fixes use the existing P3–P5 file inventories and the proper vendor owner.
Codex writes required cross-host cases in its P4 test files; Claude writes its P5 tests.
All three suites and actual bidirectional nested/legacy takeover must pass before RI
review; individual component gates never waive the final integration requirement.

No packet is assumed to fit merely because a subject has been named. Before implementation
of each subject, estimate its planned evidence against R0's qualified routine-packet
profile. If it cannot fit, bring a concrete partition/amendment for review and maintainer
approval before coding that subject. Required evidence is not truncated to meet a cap.


The owner-approved remaining-P2 entry amendment, when activated as recorded in
p2/r2-entry-amendment-adoption.md, makes the next complete review packet the entry gate
for R2-B and R2-I only. Preserve the full-cycle forecast and its overage as explicit
risk. Before component implementation and every follow-up repair, estimate the next
complete required packet with actual prior source/proofs and planned growth; it must
fit the unchanged qualified 600,000-byte route. Before every dispatch, the complete
exact serialization must fit too. All required evidence, original review scopes,
allocations, context/output/host/safety reserves and normal usage remain unchanged.
An oversized next estimate or actual packet stops the component for a concrete revised
proposal; no silent truncation, cap change, lap reset or additional allowance. See the
bound proposal and entry policy for the exact conditions. This exception does not
apply before its actual owner approval and unchanged independent ready review exist.


Reviewer-continuity ordering is activated only by an actual maintainer decision adopting
`reviewer-continuity/plan.md` and binding `reviewer-continuity/review-schedule.diff` by
hash. An approval of only the separate I inventory amendment does not activate it.
When active, the serial order is P2 settlement, RC1–RC3 settlement, then P3–P7. RC
settlement requires its approved component and both `RC-integration/codex` and
`RC-integration/claude` verdicts, no outstanding required fixes/follow-up, qualification
and all three suites. P3 pins that settled source; its later subjects review every new
or rebased byte and RC interaction. No interleaved implementation lineage is authorized,
and earlier verdicts never certify later bytes. This changes no R0/R2/RI allocation.
If continuity is deferred, only separately approved I inventory changes apply and P3–P7
follow the original gates. RC may restart after intervening work only under an updated
reviewed and maintainer-approved ordering pinned to that settled source. A later deferral
of an already adopted RC gate requires an explicit recorded maintainer decision; it is
not inferred from unavailable continuation or a stalled review.
