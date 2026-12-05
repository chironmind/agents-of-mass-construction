---
type: supporting
summary: Proposed native Codex R1 review basis; replaces no accepted ceiling until the owner explicitly approves it.
status: draft
---

# Native R1 review basis

R1/P1 remains one unstarted implementation review subject with five total completed laps.
Its accepted ceiling is 350,000 bytes. The separately reviewed 500,000-byte Claude proposal
remains unapproved. This proposal instead requests a **600,000-byte native Codex ceiling**
for each complete serialized R1 packet, using the independently qualified staged adapter.
It does not extend any provider's usage allowance or saved reserve. The maintainer's
approved fallback policy applies; fresh normal Claude usage must actually stop, or a
native quota refusal must exist, before selecting Codex. Unknown preferred usage retains
the configured unknown-reading policy rather than pretending exhaustion.

RF-code passed independent lap 3 with no open findings (code-review-closeout.md). Reuse the
qualified adapter only while source/model/effort/CLI bindings match. The native profile
is gpt-6.1-sol / xhigh, 475,000 context tokens, ordered complete evidence chunks and one
final strict-schema verdict. Before each turn, admission includes the prior observed
native input plus output, every next serialized UTF-8 byte, 128,000 output, 64,000 host
and 64,000 safety reserves. Check normal native usage each turn. Missing context,
compaction, changed binding or aggregate overflow stops the attempt without a lap.
No required evidence is dropped. This is not the Claude million-token profile or an
approval of P2's currently incompatible general review-budget candidate.

The reviewed R0 sizing method is reused with the native serializer: all actual authority,
complete P1 source/dependencies, original diff and addition manifest, native schema/probe
proof, prior findings and dispositions stay in scope. The complete current host guidance
and state module include separately reviewed RF1 context; that does not expand P1's
implementation subject or count RF-code as an R1 review. Lap 1/2 cover the complete P1
change; from lap 3 review only carried findings and their fix diff, with complete affected
source supplied as context. Every actual request is measured again before dispatch.

Planning reserves retain the previously reviewed method: 32,000 bytes for later authority
in every lap; lap 2 adds 13,000 each for full-source growth, complete-patch growth and fix
diff, plus 15,000 prior findings and 10,000 dispositions. From lap N=3 through 5, retain
(N-1)*13,000 accumulated source growth, 13,000 fix diff and 25,000 findings/dispositions,
removing only the original full diff/addition manifest whose role ends after lap 2.
Reserve another 12,000 bytes for staged wire envelopes in every lap. These are estimates,
not truncation limits. An actual overflow requires a revised proposal.

The final decision must bind this proposal, exact input inventory and measurement hashes.
The combined native R1 basis is new: R0 reviewed the sizing method and RF-code reviews
the adapter, but neither independently reviewed this exact combined amendment. The owner
may expressly accept that bounded basis without another sizing review, or authorize one
additional R0 sizing lap. Eight R0 laps are complete; no ninth is currently authorized.
A marked owner-decision proxy reserves space until the actual question/answer is recorded;
replace it and remeasure before dispatch. All five laps stay in R1's provider-neutral
ledger. Failed native attempts are preserved and consume no completed lap. No extra R0
lap, R1 reset, general profile approval, installation, merge or publication is implied.

Dispatch preparation uses a work-record wrapper around the already reviewed native
adapter, with the same assembler and native serializer used for measurement. It verifies
committed input hashes, approved authority, current provider usage and next R1 lap;
records actual session/binding/context, prompt/reply and checker-validated R1 result.
Synthetic preparation checks do not consume an R1 lap or represent owner approval.
