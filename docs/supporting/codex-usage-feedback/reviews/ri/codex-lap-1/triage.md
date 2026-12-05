---
type: log
summary: RI/Codex raw not-ready retained; bounded investigation supports one attributed BLOCKING-to-MINOR deferral and one MINOR coverage deferral.
---

# RI/Codex lap 1 triage

The raw verdict remains **not ready**, with L1-1 BLOCKING and L1-2 MINOR. The parent orchestrator reviewed the bounded offline evidence and selected effective MINOR/deferred for L1-1; L1-2 remains MINOR/deferred. No finding is fixed, reviewer-resolved, individually owner-accepted or waived. Original lap 1/5 is preserved.

A validated-unrecorded review is a normal standalone return state, not necessarily an interruption. The boundary omission and duplicate admission opportunity are confirmed. The experiment also establishes material limits: a dirty public execution record first blocks takeover; an incomplete deliverable refuses the next start before the boundary; transfer back to Codex succeeds; stranding was demonstrated only after an already-complete synthetic deliverable with an extra/post-completion result starts its successor. No ordinary required-review completion campaign, actual paid duplicate call or valid native import was fabricated. After a real successor starts, no blanket repair route is claimed. See investigation.json for exact commands, retained failed CLI attempt, source hashes and limits.

Existing current-candidate validation is reused: 148 common, 137 Claude and 282 Codex tests (567 total). The bounded investigation uses synthetic projects and direct saved manifests plus real command boundaries; it is not a full suite or current-source native qualification. Its synthetic Git commits occur only outside the AMC checkout. Both findings duplicate independently reported RI/Claude limitations, which retain their original IDs/provider ownership.

```amc-review-triage
{
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "review": {
    "path": "docs/supporting/codex-usage-feedback/reviews/ri/codex-lap-1/review.md",
    "sha256": "203e3b31c0662b5bf562ea6c205589c8bc1d3b7ec9de72b690cf0649506c4371"
  },
  "actor": "orchestrator",
  "findings": [
    {
      "id": "L1-1",
      "original_severity": "BLOCKING",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "RI/Codex L1-1: Unrecorded Codex review results are absent from the cross-host boundary",
      "location": "codex/scripts/amc_host.py:139",
      "requirement": "C1 saved review-result boundary across start and takeover; duplicates RI/Claude L1-2, linked R4/P5.",
      "trigger": "A normal standalone Codex-host review returns a validated result before its separate canonical recording; its public execution checkpoint is saved, then takeover or an already-complete deliverable starts its successor. No interruption is required for the validated-unrecorded state.",
      "impact": "The other host can admit the same canonical subject/lap, exposing duplicate cost; an extra/post-completion result can become unrecordable in its old deliverable after a new start. Results and committed history remain preserved.",
      "evidence": "investigation.json: actual Codex boundary is clear while same-host admission refuses; dirty-tree guard first blocks takeover, clean saved execution permits it; Claude admission/inspection misses the Codex result; return to Codex succeeds. Incomplete deliverable refuses next start before boundary. Post-completion fixture starts d0002 and actual shared historical-recording guard refuses d0001. No native review, actual duplicate cost or valid-native import was executed.",
      "reason": "Parent orchestrator downgrades the raw blocker under release-readiness-v1. The missing guard and cost/progress exposure are confirmed, but no ordinary required-workflow failure or committed loss is established: unfinished delivery prevents next start, transfer back before a successor retains the original recording route, and stranding was shown only for extra/post-completion review. This is not dismissed as interruption-only, and no blanket recovery after a real new start is claimed.",
      "recovery": "Before transfer/new intake, inspect and canonically record/import completed Codex results while their deliverable is active; do not pay for a replacement merely because another hook reports clear. If transferred, return to Codex and preserve the original result before starting a successor. If the successor already exists, preserve result, index, journal and committed history and stop for scoped diagnosis; no automatic recovery/reset is proven. Reopen on ordinary required-workflow failure, lost committed evidence or owner scheduling."
    },
    {
      "id": "L1-2",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "existing limitation",
      "issue": "RI/Codex L1-2: Nested Codex pending intent lacks the real-command takeover matrix",
      "location": "claude/tests/test_takeover.py",
      "requirement": "P5/C1 real-command nested source/inactive-target refusal, unchanged snapshots, scoped withdrawal and successful takeover; duplicates RI/Claude L1-4.",
      "trigger": "Assess Codex-owned pending intent in nested projects through real subprocess boundaries rather than mocked-clear hooks or direct host calls.",
      "impact": "The complete nested Codex pending-state refusal/settlement matrix remains unproven; no additional runtime failure is inferred from this coverage gap.",
      "evidence": "Independent Codex and Claude reviewers agree on the test-inventory gap. Existing 567-test validation is reused; this bounded investigation did not add/run matrix tests.",
      "reason": "Raw MINOR retained as an explicit integration coverage limitation under the adopted policy. Deferral is neither a C1 matrix waiver nor owner-specific acceptance.",
      "recovery": "Keep the precise missing matrix in final engineering/acceptance records. Settle real pending intent on its owning host or through exact committed scoped withdrawal only where permitted, verify both boundaries and preserve results; never withdraw a completed review. When scheduled, add nested Codex source/inactive-target cases with refusal snapshots, Codex withdrawal and successful takeover. Reopen on observed workflow failure or owner scheduling."
    }
  ]
}
```
