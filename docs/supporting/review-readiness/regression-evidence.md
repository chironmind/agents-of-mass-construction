---
type: investigation
summary: Corrects the claim that review fixes broke working code; distinguishes incomplete fixes, new mechanisms and stale planning references.
---

# What the six reviews actually establish

This is a bounded read-only comparison of the saved findings and named source paths,
not a new independent review or an exhaustive regression certification.

At this investigation's starting commit `068e1016`, `git diff ef7094d7..HEAD -- common
codex claude` is empty. The six sizing-amendment rounds added work records and work-only
helpers under `docs/supporting/`; they did not change AMC's product source trees. This
does not prove every helper was correct or that no runtime side effect is possible.

| Evidence | Supported conclusion |
|---|---|
| [Round 1 reply](../claude-reviewer-continuity/reviews/rc2-sizing-plan-lap-1/reply.json) | Defects in the initial proposed design/inventory. Not evidence of a fix breaking existing code. |
| [Round 2 recording helper](../claude-reviewer-continuity/sizing-amendment/lap-2/rc2_code_split.py), `record`/`gate`; L2-1 and later L3-1/L3-2 | Successive binding checks still failed to establish the original promised source/evidence guarantee. Incomplete fixes, not demonstrated regressions of a previously working guarantee. |
| [Round 2 estimator](../claude-reviewer-continuity/sizing-amendment/lap-2/measure_lap2.py), `forecast`; [round 3 estimator](../claude-reviewer-continuity/sizing-amendment/lap-3/measure_lap3.py), later-lap `parts`; L3-3/L3-4 | Both versions use the incomplete later-lap construction and reuse first-lap overhead. Later detection alone does not mean the intervening fix introduced the fault. |
| [Round 4 reply](../claude-reviewer-continuity/reviews/rc2-sizing-plan-lap-4/reply.json), L4-1/L4-2 | Newly proposed history/transport-verification mechanisms did not meet their stated contracts. Real defects in new work, without evidence of a previously correct equivalent path. |
| Same reply, L4-3; [round 5 reply](../claude-reviewer-continuity/reviews/rc2-sizing-plan-lap-5/reply.json), L5-6 | Genuine revision inconsistencies: the split/version changed but operative prompts/commands still named the old one. Do not dismiss these as cosmetic; they would misdirect review or run the wrong gate. |
| [Round 5 dispatcher](../claude-reviewer-continuity/sizing-amendment/lap-5/rc2_code_dispatch.py), `verify_dispatch`/`record`; L5-1 through L5-4 | Added verification remained incomplete/inconsistent: canonical reply was checked but a caller-supplied reply was recorded; identity, payload and mechanism checks were missing. These are substantive defects, not proof that a formerly correct acceptance path regressed. |
| Same dispatcher requires `attempt.state == validated`; [real producer](../claude-reviewer-continuity/sizing-amendment/review_sizing_lap5.py) records before marking validated; L5-5 | A real integration incompatibility in the new path. Synthetic success tests bypassed the relevant order. Requires tests of the actual producer sequence, not dismissal as hypothetical hardening. |
| [Round 6 controller](../claude-reviewer-continuity/sizing-amendment/lap-6/rc2_code_review.py), `dispatch` before first `save`; L6-1 | A gap in newly implemented interruption recovery: saved admission without attempt cannot resume. The report does not establish loss of source files, saved user work, or a regression from a previously working version of this new recovery path. |

Correction to the earlier retrospective: "fixes introduced more defects" was too broad
and could suggest observed breakage of existing product behaviour. The supported account
is that revisions introduced additional work machinery, left some fixes incomplete, and
introduced some inconsistencies in their own instructions/integration. No demonstrated
regression of previously working AMC product behaviour was identified in this bounded
audit. Do not turn that absence of evidence into a guarantee of no regressions.

The latest correction is already [locally checked](../claude-reviewer-continuity/sizing-amendment/lap-7/authoring/handoff-validation.json):
24 tests passed, including interruption/recovery, unchanged admission, stale/tampered
admission rejection and one native send; generation was reproducible. It was not
independently re-reviewed, per the owner's stop. Do not revert it just to create an open
known issue, and do not label it reviewed or globally regression-free.

Future findings should explicitly distinguish **confirmed regression**, **incomplete
earlier fix**, **existing limitation**, **new functionality** and **unknown origin**.
A claimed regression needs a before revision and the changed behaviour, with test or
code-path evidence. The release impact and disposition remain separate questions.
