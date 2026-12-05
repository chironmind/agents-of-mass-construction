---
type: supporting
summary: Proposed repairs for R0 lap 6; one blocking and four minor findings locally addressed, not re-reviewed or accepted.
---

# R0 lap 6 dispositions

Actual verdict: **not ready**, one blocking and four minor findings. The structured
reply and deterministic checker result are in `reviews/r0-lap-6/`. Six completed R0
laps are now used, including the one explicitly authorized extra. No R1 lap has run.
The following are proposed/local repairs; none is labelled resolved by Claude.

| Finding | Repair and verification |
|---|---|
| 1 BLOCKING: authority estimate and repeated fix growth | Replace the guessed 7,000 bytes with actual serialized amendment, extra-review record, lap-6 reply, dispositions and usage result, plus a measured prior owner-decision proxy. The exact dispatch serializer projects lap 1, lap 2 and findings-only lap 3+. Count a 10,000-byte fix allowance in full files, complete patch and fix diff separately, with 3,000 overhead each. Findings/dispositions add 25,000; propose 450,000 rather than claim 400,000 fits. Exact arithmetic is in `sizing-projections.json`. Owner acceptance or one further authorized review is required. |
| 2 MINOR: serializer mismatch and incomplete preflight | Share `review_plan.py:assemble` between actual native dispatch and `--measure-only`. Capture checkpoint, driver hash, input hashes and separate wrapper costs in `dispatch-preflight.json`; the original complete packet hash/358,197 bytes reproduce exactly. Retain the historical preflight unchanged; stop comparing growth across two serializers. |
| 3 MINOR: closest successful basis omitted | Cite R0 lap 2: 389,765 visible bytes, 155,885 input including cache, 53,534 output. The 450,000 proposal is 60,235 bytes above that observation, with no profile qualification inferred. |
| 4 MINOR: owner not told usage still blocks | Fresh normal R1 gate is `stop: claude_10080 93.0% resets 1794639600`, reset 2026-11-14 07:00 UTC. The amendment and owner question must state this independently of ceiling approval and distinguish stale warn/continue from confirmed headroom. |
| 5 MINOR: unreviewed fix acceptance unbound | Bind the exact post-fix amendment and fix-diff hashes in the owner question/decision. Explicitly state repairs are not re-reviewed and let the owner accept that limit, authorize a further lap, or stop. No extra lap is inferred. |

Only work-record tooling and documentation changed after lap 6. All nine P1 source
hashes still match `validation.json` and the 167 passing tests. The two vendor runtimes
outside Codex remain unchanged. No new runtime tests are needed for these record repairs;
serializer checks reproduce the retained packet and reconcile every component exactly.
