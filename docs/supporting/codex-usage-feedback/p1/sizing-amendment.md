---
type: supporting
summary: Corrected P1-only 500000-byte sizing proposal after R0 lap 7; fixes checked locally but not re-reviewed or approved.
---

# Corrected P1 sizing amendment

R0 lap 7 resolved all five prior findings, then returned **not ready** with one blocking
and one minor finding. No further lap is authorized. This is a proposed repair, not an approved replacement
for the 350,000-byte ceiling. The original unsent R1 packet remains 358,197 bytes.
Reviewed versions and replies remain in `reviews/r0-lap-6/`, `reviews/r0-lap-7/`
and their pinned commits. The new reviewer-fallback proposal is a separate scope change.

## Proposed ceiling and evidence

Use a **500,000-byte ceiling for every complete P1/R1 prompt plus schema**. Keep the
single R1 subject and its five completed laps; failed transports do not consume a lap.
Lap 1/2 cover the complete change; lap 3 onward checks prior findings and their fix diff.
No source body, required context, approval or prior finding may be dropped to meet the
cap. Measure/hash each complete request before dispatch; overflow requires another
reviewed amendment and owner decision. This grants no product profile or P2 exception.

`review_plan.py:assemble` now provides the single serializer used by both actual native
dispatch and `--measure-only`. `dispatch-preflight.json` pins its execution hash and
checkpoint, reconciles instruction/notice/file-section/separator/schema bytes exactly,
and reproduces the original 358,197-byte packet hash. The original estimate used
`amc_review.evidence`, which differs in formatting. Cross-serializer growth comparisons
are retired; `sizing-projections.json` uses only the dispatch serializer.

The R1 authority inventory is explicit: retain the complete current sizing amendment,
extra-review-question.md, sizing-repair-question.md, both lap-6 and lap-7 replies,
both disposition records, and the recorded R1 usage stop, plus the final owner ceiling
and usage decision. Old reviews are never removed to make the packet fit. A measured
proxy copies the larger actual sizing-repair-question.md (with a non-authority banner)
until the real final decision exists. Remeasure that real decision before dispatch.

Reserve a further **32,000 serialized bytes for later authority**: additional sizing
review/approval receipts, the new same-vendor policy decision and any required provider
qualification record. This reserve is counted in every lap projection. It is not an
unlimited permit: a larger actual authority set is measured in full and can block dispatch.
The fallback proposal is separate; this sizing exception covers the Claude route only.
A Codex fallback requires its own model/context/transport admission evidence.

For lap 2, reserve **10,000 serialized changed-code bytes three times**: growth in full
files, growth in the complete base-to-current modified-file patch, and the lap-1-to-2
fix diff. Add 3,000 bytes of numbering/hunk/header/context overhead to each occurrence
(39,000 total), plus 15,000 for prior findings and 10,000 for dispositions. Thus lap 2
adds 64,000 bytes, as well as the 32,000 authority reserve, to the measured amended
lap-1 packet. These are planning allowances, not permission to truncate larger fixes.

For each lap N from 3 through 5, include **(N-1) x 13,000 bytes of accumulated full-file
growth**, 13,000 for that lap's fix diff, 25,000 for carried findings/dispositions, and
the 32,000 authority reserve. Remove only the original complete modified-file patch and
addition manifest, whose role ends after lap 2. Retain full affected files as context;
review remains limited to carried findings and their fix diff, never a new broad review.
`sizing-projections.json` reports separate lap-1 through lap-5 totals and headroom.
Every actual packet is measured again before dispatch; estimates never waive that gate.
P1's 167-test result and native probe still bind unchanged source checkpoint `c7b7d02f`.

## Observed basis and limits

The nearest and largest observed successful R0 packet is **389,765 visible bytes**
(R0 lap 2), with **155,885 input tokens including cache and 53,534 output tokens**.
The proposed ceiling is 110,235 bytes above it; the earlier 361,671-byte plan success
is secondary evidence. Neither proves arbitrary packets will fit. Candidate arithmetic
at one token per visible byte gives 500,000 + 128,000 output + 100,000 host + 100,000
safety = 828,000, leaving 172,000 against the observed million-token window. This is
not tokenizer measurement or a hidden-host guarantee. Provider limits remain binding.
The candidate still fails project-p compatibility; P2 remains blocked.

## Owner decision and remaining gates

The owner must choose whether to accept these exact post-lap-7 repairs without another
review, authorize one further findings/fix-diff lap, or keep work stopped. Bind the final
amendment SHA-256 and `sizing-lap-7-fixes.diff` SHA-256 in that question and decision.
Explicitly disclose that the repairs are **not re-reviewed**, and that the completed
lap-7 verdict remains not ready. Do not treat local checks as a new Claude verdict.

Ceiling approval alone does not clear R1 usage admission. The fresh post-review normal
gate is **stop at 93 percent weekly usage**, with reset **2026-11-14 07:00 UTC**. The
short-window reading was zero percent. P0's exception does not cover R1. R1 is expected
to remain stopped on fresh weekly readings until that reset unless the owner explicitly
extends the allowance. A later stale/unknown reading and dispatch would rely on the
existing warn-and-continue rule, not confirmed headroom; never present it as confirmed
capacity. No provider limit, persistent setting, installation or publication changes.
