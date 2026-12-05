---
type: log
summary: One orchestrator triage of the RC2 author report; six nonblocking observations deferred, with native qualification and independent review still required.
---

# RC2 author report triage

RC2-A1–RC2-A6 are policy-deferred observations, not individual owner acceptances.
No further implementation change or review is requested for them. Their disposition
must be reassessed if native qualification demonstrates an actual required-behavior
failure; this record does not waive that gate or claim release readiness.

Other reported choices are recorded here without inventing defects: stopping when
usage plus reserve reaches the maximum preserves the configured reserve; absence of
a receipt after failed qualification leaves the route unqualified; microsecond
attempt IDs provide creation order; the optional usage-selector argument naturally
extends the unchanged audit reader to verified isolated threads. The explicit helper
constants and review_thread organization still pass the adopted source selector.

The module exceeds its individual planning estimate, while the complete transport
inventory remains below its aggregate allowance. The actual packet, not an isolated
estimate, controls admission under A4; no size limit or evidence selection is changed.
The differing production prompt/preface is explicitly unqualified until N1-N7 pass.

The author's baseline-tree sentence describes the pre-code entry at 61e29f7d,
before the separately signed addendum and working implementation. Its final file
hashes and test logs identify this candidate; that sentence is not a claim that the
implemented Claude tree still equals the old baseline.

```amc-issue-triage
{
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "source": {
    "path": "docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/product-authoring/continuation-1/result.md",
    "sha256": "89ed46de29ad0034307a4f35ba1d8bf725dfbba4614f2885129b10cb301e158d"
  },
  "actor": "orchestrator",
  "findings": [
    {
      "id": "RC2-A1",
      "original_severity": "UNCLASSIFIED",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "unknown",
      "issue": "RC2-A1: Unexplained intermittent prelaunch refusal",
      "location": "claude/scripts/amc_codex_review.py",
      "requirement": "Approved RC2 behavior, honest validation and preserved independent review under release-readiness-v1",
      "trigger": "A reviewer-directory check may refuse a valid attempt; the cause of the test occurrence is unknown.",
      "impact": "Work stops before a native launch and may need investigation or retry; no accepted invalid review or lost product data was reported.",
      "evidence": "One earlier fake-server test run; no recurrence in six later runs, including the final passing suite.",
      "reason": "No reproducible failure remains at this candidate. Keep the isolation check intact; native qualification is still a required gate.",
      "recovery": "Retain the detailed directory/Git diagnostic and investigate if it recurs; do not bypass isolation.",
      "quote": "What happened: in one full module run of the first turn, three dispatches were refused before launch with \"reviewer directory is not empty or lies inside a Git checkout\"."
    },
    {
      "id": "RC2-A2",
      "original_severity": "UNCLASSIFIED",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "RC2-A2: Qualification binding includes unrelated protocol schema",
      "location": "claude/scripts/amc_codex_review.py",
      "requirement": "Approved RC2 behavior, honest validation and preserved independent review under release-readiness-v1",
      "trigger": "A protocol schema area unused by this adapter changes.",
      "impact": "The binding may require qualification again although the used interface is unchanged.",
      "evidence": "Author report and binding design; no failed current qualification or missing required behavior demonstrated.",
      "reason": "This is stricter invalidation, not unsafe acceptance or a demonstrated release failure.",
      "recovery": "Run the existing qualification at the changed binding; narrowing the hash is owner-scheduled work.",
      "quote": "The binding hashes the whole generated protocol schema."
    },
    {
      "id": "RC2-A3",
      "original_severity": "UNCLASSIFIED",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "RC2-A3: Late native identity drift reports generic failure",
      "location": "claude/scripts/amc_codex_review.py",
      "requirement": "Approved RC2 behavior, honest validation and preserved independent review under release-readiness-v1",
      "trigger": "Native userAgent or feature entries drift after the prelaunch binding check.",
      "impact": "Dispatch fails closed, but the result line may not directly guide the operator to requalification.",
      "evidence": "Author report; the drift scenario has not been observed at the current native binding.",
      "reason": "No invalid verdict is accepted. A future native failure at the supported binding would be reassessed on its actual evidence.",
      "recovery": "Keep the failed attempt and inspect its identity/feature diagnostic; establish a newly qualified binding before accepting a lap.",
      "quote": "A userAgent or feature-entry change found after launch prints `FAIL`, not `unqualified:`."
    },
    {
      "id": "RC2-A4",
      "original_severity": "UNCLASSIFIED",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "RC2-A4: Recording test retains a dead no-op block",
      "location": "claude/tests/test_codex_review.py",
      "requirement": "Approved RC2 behavior, honest validation and preserved independent review under release-readiness-v1",
      "trigger": "A maintainer reads or changes that test.",
      "impact": "The redundant block can confuse maintenance but has no runtime effect.",
      "evidence": "Author report; final 100-test Claude suite passes.",
      "reason": "Test cleanup does not prevent the approved implementation from proceeding to qualification.",
      "recovery": "Remove only when the owner schedules cleanup; no change is needed for this delivery.",
      "quote": "A dead no-op block remains in one recording test."
    },
    {
      "id": "RC2-A5",
      "original_severity": "UNCLASSIFIED",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "RC2-A5: Preflight projection lacks a direct test assertion",
      "location": "claude/tests/test_codex_review.py",
      "requirement": "Approved RC2 behavior, honest validation and preserved independent review under release-readiness-v1",
      "trigger": "A future admission change omits the preflight from its projection.",
      "impact": "This particular unit test would not directly identify that omission; other admission checks and the native qualification gate remain.",
      "evidence": "Author report of assertion coverage, not a demonstrated incorrect current projection.",
      "reason": "A missing direct assertion is nonblocking here; N1-N7 must still demonstrate the actual counters and admission before review settlement.",
      "recovery": "Use the required native counter evidence; schedule a focused regression assertion if the owner chooses or a concrete defect appears.",
      "quote": "Test 6 does not assert directly that the preflight request counts in the projection."
    },
    {
      "id": "RC2-A6",
      "original_severity": "UNCLASSIFIED",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "RC2-A6: Requested tests-first construction order was not followed",
      "location": "docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/product-authoring/continuation-1/result.md",
      "requirement": "Approved RC2 behavior, honest validation and preserved independent review under release-readiness-v1",
      "trigger": "Assessing how this implementation was constructed.",
      "impact": "There is no pre-implementation red-test record; later passing tests do not establish that the requested order occurred.",
      "evidence": "Native tool order and the candid author record; final 483 tests pass and qualification/review remain pending.",
      "reason": "This is a recorded process deviation, not evidence of a current required-behavior regression. Recreating a fake historical sequence would not improve the product.",
      "recovery": "Preserve the actual order and complete native qualification and independent review; apply tests-first ordering to subsequent scheduled work.",
      "quote": "The plan says to write the tests first. They were not."
    }
  ]
}
```
