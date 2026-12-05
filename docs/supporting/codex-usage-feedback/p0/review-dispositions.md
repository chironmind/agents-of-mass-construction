---
type: log
summary: Cumulative R0 review outcomes and finding dispositions; exact replies preserve each checkpoint.
---

# R0 capability review

Lap 1: Claude Opus 5.5, requested xhigh and separately confirmed effort status.
Complete 219,871-byte visible request; verdict **not ready**, two blocking and ten minor
findings. Exact exchange: `../reviews/r0-lap-1/`. One of five completed laps used.
The entries below describe repairs for review, not reviewer-confirmed resolutions.

| Lap-1 finding | Repair / current disposition |
|---|---|
| 1 — P1 entry lacks qualified profile | `p1-entry-proposal.md` inventories 344,472 estimated bytes and proposes a 350,000-byte complete-packet ceiling for P1/R1 only. Explicit maintainer acceptance remains pending; P1 blocked. P2 remains independently blocked. |
| 2 — missing baseline writer fixtures | `capture_fixtures.py` asserts unchanged eced6859 runtime, invokes actual baseline controller/relay writers, and captures pending, envelope, events, decisions and joined-label state. Inventory includes their hashes plus completed-checkpoint hashes; full synthetic bodies in `baseline-records.md`. |
| 3 — owning-chat correlation | Report/inventory disclose absent question/option IDs, overlapping manual prompts and answer unequal to displayed labels; P1 needs one outstanding saved question. `usage-question.md` included in follow-up. |
| 4 — native schema limits | Report/inventory qualify experimental 0.167.2 plan-mode-only proof, isOther free text, and zero/multiple answer handling. |
| 5 — wrong-ID probe | Renamed `wrong_id_rejected`; explicitly excludes consumed/expired/duplicate replay. Original raw probe unchanged. |
| 6 — effort evidence | Report distinguishes requested flags and separate status confirmation from absent per-request effort metadata. |
| 7 — provenance | Retrospective annotations bind known execution revisions and retained script hashes; attempt 2 binds exact committed scripts, profile hash and counter method. Initial historical attempt explicitly lacks exact script bytes. `source-provenance.json` records empty approved-runtime diff and retained help hash. |
| 8 — arithmetic predicate | `analyze_probes.py` reproduces both exact predicates; analysis binds generator and input hashes. |
| 9 — unknown admission | Report discloses stale/unknown initial attempt-2 windows and cites normal warn-and-continue policy, included in source context. No claim that unknown enforced a fresh limit. |
| 10 — historical counters | `compatibility-failure.json` includes separate input/cache/output counters and local successful/failed complete-packet sizes. Failed zero/absent usage is explicitly not context size. |
| 11 — reserves | Report and compatibility evidence show only 62,929 tokens remain after successful input and output reserve; exact counting alone cannot satisfy candidate reserves. |
| 12 — Sites dependencies | Four additional exposed declarations retained; unavailable access-group listing identified. Report names credential fields and publish-default constraints; no service invoked. |

The authorizing P0 usage extension covers required R0 follow-ups within five completed
laps. It does not extend to R1, change persistent settings or waive provider limits.

## Lap 2 and repairs for lap 3

Lap 2 completed on Claude Opus 5.5 with requested/separately confirmed xhigh. Exact
389,765-byte packet and reply: `../reviews/r0-lap-2/`. Verdict **not ready**. Original
findings 2–12 are explicitly resolved. Original finding 1 stayed open because the packet
predated the actual owner answer. Two of five completed laps used; no accepted findings.

The owner subsequently answered **Accept bounded P1 review basis**, recorded verbatim
in `p1-entry-decision.md`, signed `2dba4758`. That acceptance covers the unchanged
350,000-byte complete-packet ceiling and stop rule. Correcting the estimated packet from
344,472 to 348,776 bytes changes neither ceiling nor scope and does not require repeating
that already received approval. The original question/answer remain verbatim.

| Lap-2 finding | Repair supplied for verification |
|---|---|
| 1 — actual maintainer acceptance | Actual signed decision linked from the proposal/report. No inferred answer; P1 still requires R0 passing and P2 remains blocked. |
| 2 — numbering overhead | `measure_p1_packet.py` uses the actual baseline assembler; per-file sizes, lines and hashes in `p1-packet-estimate.json`. Existing numbered source 192,832; numbered context 32,530. Exact wrapper measurement replaces its generic allowance. Lap 2 total 348,776 <350,000. |
| 3 — every lap / lap 2 | Proposal explicitly applies the ceiling to every R1 dispatch, budgets prior findings/dispositions/fix diff in lap 2 and requires measured visible bytes + packet hash per actual attempt. |
| 4 — retry-lap-2 residual / byte units | Report, fixture comparison and compatibility arithmetic use complete visible bytes consistently, retain separate bundle sizes, and state the 43,589 residual and required explicit P2 routine-versus-partition decision. No P2 waiver. |
| 5 — stale pending labels | Local colour probe annotated closed unanswered; usage-question summary says answered/superseded. Native measurements unchanged. |
| 6 — provenance strength | Per-record exact/later-assumed/missing binding labels; capture's execution hash matches committed `999d3835` bytes. Revised annotation generator records its own execution hash; repair validation distinguishes the original unbound annotation run. |
| 7 — EOF and resume lineage | Added actual baseline Relay EOF pending/events and Controller recovery on an isolated clone. Relay preserves ID; controller re-asks with a new UUID. Full synthetic records/report explicitly disclose original unanswered supersession and loss of native ID/separate descriptions. |
| 8 — Sites hashes/audience | Each exact retained declaration has a reproducible hash. No advertised tool/plugin version is claimed. Report requires declaration+skill hashes and stops on audience mismatch instead of automatic general deployment. |
| 9 — absolute locators | Current safe compatibility/native records use project-relative or placeholder locators. Annotation generator accepts the external root as an argument; absolute lookup is kept only in ignored scratch. Historical dispatched review exchanges remain unchanged. |

The actual P1 response additionally supplied a `questionItemId` reference; report and
capability inventory now distinguish that wrapper from ordinary text without a reference.
This is a correction to the earlier correlation finding, not a new review subject. The
raw answer is an exact label match, not an option ID or UI-click claim.

## Lap 3 and repairs for lap 4

Lap 3 completed: **ready with edits**, three of five completed laps used. It explicitly
resolved the P1 acceptance/numbered-size/lap-2/scope blockers and all other carried
findings except the documentation of committed generator-hash comparisons. Exact reply:
`../reviews/r0-lap-3/reply.json`. No blocking finding remains, but four minor findings
must be fixed and re-reviewed before P1. No user acceptance of unfixed findings is sought.

1. Provenance: actual `33559a4d` committed hash comparisons are now recorded as PASS,
   not future instructions. The new estimator labels execution-time binding explicitly;
   hand-annotated fixture sections identify their source and transformation. Current
   revised estimator also gets an actual committed-byte comparison before lap 4 dispatch.
2. Composition: new files appear once in full with addition metadata; modified existing
   files have a complete patch. Patch/manifest estimate is 25,000; lap-2 overhead 30,000
   uses comparable actual reply/disposition sizes; the exact 326-byte preamble is added.
   With the current decision clarification, totals are 314,283 / 344,283, leaving 5,717
   under the unchanged accepted ceiling. No evidence was dropped or ceiling raised.
3. Current summaries: report states lap 3 ready with edits and accepted P1 basis, while
   entry still awaits R0. Question summary says answered/superseded; verbatim historical
   question and answer stay unchanged.
4. Correlation: exactly one owning-chat question is outstanding regardless of expected
   reply shape. Future P1 stores any available ask-side tool/item reference and rejects
   unmatched/unbound supplied references as no decision, using a supported fallback.
   This manual P0 ask lacked an independently retained ask-side reference; the observed
   reply is host-asserted and consistent with the sole outstanding question, not proof.
   The owner answer remains explicit approval; no native option or physical click claimed.

## Lap 4 and final bounded follow-up

Lap 4 completed: **ready with edits**, four of five completed laps used. All four lap-3
findings were explicitly resolved. One new minor finding concerns current status wording
in this record, `repair-validation.md` and the report's P1 boundary paragraph. The fix
uses cumulative summaries and states that the actual P1 decision was already confirmed
by lap 3; only remaining minor repairs need follow-up. Exact reply is
`../reviews/r0-lap-4/reply.json`. No technical or blocking finding remains.

Local check: all three requested wording changes are present; no native measurements,
source, authority, ceiling, owner answer or prior exchange changed. The final R0 lap is
limited to this wording finding and its fix diff under RULE-12.
