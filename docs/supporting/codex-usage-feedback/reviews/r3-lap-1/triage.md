---
type: log
summary: R3 lap 1 orchestrator triage selects two blockers and one confirmed guidance regression for local correction; two defensive findings are deferred.
---

# R3 lap 1 triage — 2026-11-16

Codex is the implementing orchestrator. Claude Opus 5.5/xhigh independently reviewed
committed source dad1c6b0 (product 8cab887d) in session
67e182ce-e130-4513-83da-86b59c83c7ae. The raw verdict remains **not ready**;
its reply, metadata, prompt and original finding labels are unchanged.

L1-1 and L1-2 are required fixes. Inspection of both actual edition templates
resolves L1-4's uncertainty: replacing the whole section deletes working required
continuation guidance. Codex therefore upgrades its effective severity to BLOCKING.
These three corrections are local implementations under P3, validated separately;
they have **not yet been independently re-reviewed**. R3 remains pending rather
than claiming a ready gate. One of five R3 laps is consumed; no budget is reset.

L1-3 and L1-5 are policy-deferred defensive limitations, listed in
`docs/KNOWN-ISSUES.md`. No owner acceptance of either issue is inferred. Findings
are reopened for changed evidence or owner scheduling, not to eliminate every minor
concern. The new tests reproduce the three selected problems before correction;
`validation.md` and `validation.json` bind the final check results.

```amc-review-triage
{
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "review": {
    "path": "docs/supporting/codex-usage-feedback/reviews/r3-lap-1/review.md",
    "sha256": "7ff0774c8684fecdd99a361524d39c366ac63513955d09c2061c451c79ffc02e"
  },
  "actor": "orchestrator",
  "findings": [
    {
      "id": "L1-1",
      "original_severity": "BLOCKING",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "new functionality",
      "issue": "R3 L1-1: Nested spec approval rejects its project-wide companions",
      "location": "common/scripts/amc_check.py",
      "requirement": "P3/C1 shared project context and normal spec approval",
      "trigger": "Run the documented spec approval with the active nested spec and project glossary/proposals/known issues.",
      "impact": "Approval fails before committing and the next stage cannot start.",
      "evidence": "The new nested approval regression test fails against 6107992f with Approval paths must belong to the active deliverable; all 24 focused tests pass after correction.",
      "reason": "This blocks the ordinary workflow, not a speculative defensive case.",
      "recovery": "The correction permits only the three fixed non-status-bearing companions; foreign deliverable documents and status-bearing companions still refuse. Local checks do not replace independent follow-up."
    },
    {
      "id": "L1-2",
      "original_severity": "BLOCKING",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "incomplete earlier fix",
      "issue": "R3 L1-2: Plan review references the legacy spec-change proposal path",
      "location": "common/reference/stages/plan.md",
      "requirement": "P3/H2 deliverable-scoped approved-document review",
      "trigger": "A nested plan changes its spec, especially after a legacy deliverable used the same phase number.",
      "impact": "The gate/review instructions can omit the active proposal or supply an older deliverable record.",
      "evidence": "ScopedProcedures fails against the two old plan.md paths, while stage-common.md already uses the scoped path; the regression check passes after both references are corrected.",
      "reason": "An incomplete H2 correction loses required review coverage during normal planning.",
      "recovery": "Both plan references now match stage-common and the checker. Local checks do not replace independent follow-up."
    },
    {
      "id": "L1-3",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R3 L1-3: A misbound acceptance receipt can reuse another deliverable decision",
      "location": "common/scripts/amc_readiness.py",
      "requirement": "RULE-5/RULE-16 approvals do not carry forward to a new deliverable",
      "trigger": "A manually authored settlements receipt references a prior deliverable decision with the same subject and finding ID.",
      "impact": "Validation can treat the wrong prior owner acceptance as applying to the current finding.",
      "evidence": "Source inspection confirms the subject/id/action payload at amc_readiness.effective and broad supporting-tree decision binding; no runtime exploit was claimed or run.",
      "reason": "A defensive binding gap requiring an incorrectly authored receipt; ordinary decisions are scoped. Deferred under the adopted policy, not individually accepted by the owner.",
      "recovery": "Verify each acceptance link belongs to the same deliverable and the actual owner answer. Correct a misbound receipt before proceeding; reopen for owner scheduling or evidence of ordinary workflow impact."
    },
    {
      "id": "L1-4",
      "original_severity": "MINOR",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "confirmed regression",
      "issue": "R3 L1-4: Starting a deliverable erases host continuation guidance",
      "location": "common/scripts/amc_context.py",
      "requirement": "RULE-35 continuation instructions and C1 safe marked-guidance refresh",
      "trigger": "Normal first or subsequent intake starts after project setup writes an edition template into AGENTS.md.",
      "impact": "Whole-section replacement removes the concrete status and continuation commands from both editions.",
      "evidence": "Read both actual project-agents.md templates, resolving the reviewer uncertainty. New tests fail against 6107992f and pass with both templates preserved through two deliverables.",
      "reason": "The reviewer lacked the templates. Actual source confirms lost working required guidance on every normal start, so the orchestrator upgrades this finding without changing the raw review.",
      "recovery": "Refresh only a separately marked active-deliverable block. Preserve host instructions and all surrounding bytes, including CRLF. Local checks do not replace independent follow-up."
    },
    {
      "id": "L1-5",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R3 L1-5: Recovery decisions need hand-authored records and do not bind answer to action",
      "location": "common/scripts/amc_context.py",
      "requirement": "C1 exact owner-directed recovery and pending-intent withdrawal",
      "trigger": "An interrupted start or withdrawal is resolved using a hand-authored fenced decision record whose answer and JSON action disagree.",
      "impact": "The JSON action may execute despite contradictory answer text; the ordinary decision writer does not generate this recovery record.",
      "evidence": "Lifecycle.decision checks Asked/Answer presence and the fenced payload, while recover validates transaction/id/action. Existing recovery tests use hand-authored records; abandon archives saved bytes.",
      "reason": "Exceptional recovery ergonomics and defensive validation; normal starts are unaffected and supported hand-authored recovery remains available. No individual owner acceptance is inferred.",
      "recovery": "Before recovery, check that the committed Asked/Answer text and fenced action match the actual owner decision. Stop on disagreement; reopen for owner scheduling or evidence of data loss or normal workflow blockage."
    }
  ]
}
```
