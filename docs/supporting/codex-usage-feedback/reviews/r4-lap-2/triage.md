---
type: log
summary: R4 lap2 independently resolves the normal-chain blocker and shared visual correction; four limitations remain policy-deferred.
---

# R4 lap 2 closeout triage

Claude returned ready on product17ccc3aa and independently resolved L1-2 and L1-5. Its raw record retains L1-1 as BLOCKING while explicitly recognizing the attributed MINOR deferral; that history is preserved. The adopted readiness evaluator, rather than an altered raw severity, determines the effective component gate. L1-3/L1-4 remain deferred and new L2-1 is also MINOR. No further repair or review lap is required for this subject.

The legacy unpinned edge is an incomplete coverage of the earlier symptom, not evidence that the repair broke a working pinned flow. Both repaired normal forms, unfinished-origin refusal, unknown-origin refusal and preservation of prior records pass. All567 tests and the96-file package check pass at this candidate. No individual owner acceptance, current-source native qualification, RC3/RI completion, installation or release is inferred.

```amc-review-triage
{
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "review": {
    "path": "docs/supporting/codex-usage-feedback/reviews/r4-lap-2/review.md",
    "sha256": "3dcd3138e2ba5ce31dbdcbb0dbc47f91ad1f35d5e4e3d4c15c5adca0e496ee52"
  },
  "actor": "orchestrator",
  "findings": [
    {
      "id": "L1-1",
      "original_severity": "BLOCKING",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R4 L1-1: Interrupted post-commit intake can require private controller-state reconciliation (carried at lap2)",
      "location": "codex/scripts/amc_run.py",
      "requirement": "C1 recoverable starts; distinguish durable start recovery from controller bookkeeping.",
      "trigger": "Interrupt controller-driven intake after Lifecycle.start commits but before the new controller pin is saved.",
      "impact": "Normal controller retry refuses its stale running state. Committed delivery files remain intact; automatic recovery is incomplete.",
      "evidence": "Offline fault injection reproduced the post-commit refusal. Backed-up state-only reconciliation restored a no-native pause with every committed file byte-identical. The open-journal case recovered through normal recovery; partial-write windows were not tested. Lap2 retains this deferral without changed release impact.",
      "reason": "Downgraded to a defensive MINOR under the adopted owner policy: interruption-only bookkeeping gap with preserved durable data and a verified bounded manual recovery. No ordinary uninterrupted flow is blocked. This is not a claim that the defect is fixed or individually accepted.",
      "recovery": "Stop workers/controllers; verify no pending question, revision, active lock or open start journal. Back up the exact private amc-controller.json, reconcile only its state from running to saved, then resume and check the new pin. If any prerequisite fails, preserve evidence and stop for diagnosis. Reopen on ordinary-flow impact, data loss or owner scheduling."
    },
    {
      "id": "L1-3",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R4 L1-3: Stop or question withdrawal can leave stale controller state (carried at lap2)",
      "location": "codex/scripts/amc_run.py",
      "requirement": "Paused decisions should permit a saved handoff and transfer.",
      "trigger": "Stop a routing question or withdraw the last pending question before host transfer.",
      "impact": "A spurious recovery prompt or transfer refusal can remain until an additional controller pause saves the state.",
      "evidence": "Source inspection agrees with the reported running/pending state paths; no new independent runtime reproduction claimed. Lap2 retains this deferral without changed release impact.",
      "reason": "Recoverable bookkeeping/ergonomic limitation with no loss of decisions or product work; defer rather than expanding the current normal-chain repair.",
      "recovery": "Complete a no-work controller pause before transfer and verify boundary status. Reopen on owner scheduling or an unrecoverable supported-flow failure."
    },
    {
      "id": "L1-4",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R4 L1-4: Inactive-host boundary diagnostics omit the withdrawal route (carried at lap2)",
      "location": "codex/scripts/amc_host.py",
      "requirement": "C1 exact withdrawal for an inactive source/target host.",
      "trigger": "Claude is active and an inactive Codex pending revision blocks transition.",
      "impact": "The suggested Codex resume command refuses while inactive, although the shared withdrawal command works.",
      "evidence": "The reported command omits deliverable-resolve; unchanged Claude takeover tests exercise successful Codex withdrawal. Lap2 retains this deferral without changed release impact.",
      "reason": "Diagnostic limitation; the required operation exists and is tested. No implementation in this repair.",
      "recovery": "Use the common amc_check.py with --host pointing to the Codex plugin and deliverable-resolve --root PROJECT --decision COMMITTED_PROJECT_DECISION. Bind the decision to exact pending IDs; do not activate the inactive host merely to clear it."
    },
    {
      "id": "L2-1",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "incomplete earlier fix",
      "issue": "R4 L2-1: An unpinned pre-P4 legacy chain may still block a skill-driven next start",
      "location": "codex/scripts/amc_host.py",
      "requirement": "C1 legacy compatibility and repeated-deliverable boundaries.",
      "trigger": "Upgrade from pre-P4 saved controller state with no origin pin, finish only through individual skills, then start the next deliverable without running the current controller first.",
      "impact": "After indexing, the old unpinned chain remains conservatively pending and can require an explicit withdrawal. Committed work is preserved.",
      "evidence": "Reviewer code-path inference; this particular indexed-unpinned branch was not executed. The corrected pinned cases are proven by both normal-flow regressions. A current controller run before starting supplies a pin; deliverable-resolve can withdraw the old execution-chain item.",
      "reason": "Residual legacy migration limitation, not a newly introduced failure of the repaired normal pinned workflow. The original code had the same later-deliverable symptom; no destructive consequence or ordinary new-install failure is shown. Defer under the adopted policy.",
      "recovery": "Run the current controller before a skill-driven next start so it records the origin; if already blocked, preserve old records and use an exact committed deliverable-resolve withdrawal. Reopen on owner scheduling or evidence of ordinary pinned-flow failure."
    }
  ]
}
```
