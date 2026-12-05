---
type: supporting
summary: RF1 shared/Codex fallback passes independent RF-code lap 3 with no open findings; Claude adaptation and landing remain separate.
---

# RF1 independent review closeout

Result: **ready**, no open blocking or minor findings. RF-code used three of five total
completed laps. Two remain unused; no follow-up lap is due. No finding was owner-waived.
This closes RF1 only, preserving R0's eight completed laps and R1's five unused laps.

The first review found six blocking and one minor issue. Lap 2 resolved five, retained
two and added the original-instruction CLI mismatch. Focused lap 3 resolved all three
remaining findings with no new findings. Full prompts/replies/metadata are in
`../reviews/rf-code-lap-1/`, `rf-code-lap-2/` and `rf-code-lap-3/`; the provider-neutral
`../reviews/rf-code-ledger.json` and common-checker records retain the complete accounting.

Final reviewer: native Codex gpt-6.1-sol / xhigh, fresh independent session
`01a1d304-8393-7cc1-9f6b-a0e94f2e5cb6`. Reviewed source revision: `bf36676e7ea82ea78a6ff8888ede540e340f762f`;
product source was committed at f5c4c9d7 after the earlier 5fa80767 implementation and
02b1ca4f fixes. Product hashes still match implementation-validation.json. The final
packet was 376,535 logical visible bytes and
379,072 aggregate serialized bytes, within the qualified 600,000
ceiling; final native context was 107,917 tokens. Normal
Codex usage passed. Fresh native Claude usage stopped at 94 percent, so the approved
usage-only policy selected the independent same-vendor route.

All suites pass separately: **80 common, 69 Claude, 186 Codex**. Native product-probe-3
requalified the final source and passed first-use parent/probe linkage, actual fallback,
original-instruction recording, native reply binding and canonical ledger verification.
Qualification is synthetic evidence, not an R1 review or owner acceptance.

New records require a scoped routed native attempt. Existing historical canonical pairs
remain readable; removing route fields cannot turn a new result into a legacy import.
Immutable findings, canonical subject paths, explicit owner-authorized extra laps,
unknown-usage behavior and interrupted qualification records are covered by regression
checks. Every reviewed implementation change stays in common/Codex; Claude is untouched.

RF2's bounded handoff is claude-handoff.md. Claude must plan and adapt its own edition,
with its independent review and maintainer approval, before shared changes land. No
installation, publication, push or merge occurred. Original P1 is still unreviewed with
the accepted 350,000-byte ceiling; the proposed native R1 basis needs its own decision.
