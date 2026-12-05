---
type: log
summary: R4 triage fixes normal settled-chain blockage, defers interruption and diagnostic limitations, and reuses the R6-owned visual correction.
---

# R4 lap 1 triage

Claude returned not ready on product9ff7fe2a. Codex reproduced L1-2 in normal guided use and authorizes its narrow correction under the approved P4 scope. L1-1 requires an injected interruption; the investigated post-commit case preserves every committed file and has a verified backed-up private-state recovery. It is downgraded to MINOR and deferred under the adopted policy. The raw BLOCKING severity remains unchanged in the review. Partial-file-write interruption windows remain untested; no blanket recovery claim or individual owner acceptance is inferred.

L1-3/L1-4 remain deferred. L1-5 is the same concrete visual-path failure already fixed under R6 L1-2 at068d66b7; R4 carries that delta rather than opening another repair. Investigation facts are in investigation.json. The next complete review estimate is committed at1a2e99fc. Native qualification remains unrun; no final integration or release gate is claimed.

```amc-review-triage
{
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "review": {
    "path": "docs/supporting/codex-usage-feedback/reviews/r4-lap-1/review.md",
    "sha256": "c0860ee1730e62a5886ad9e81d347a31e2bcaad124350f1c0decc616cff33c1a"
  },
  "actor": "orchestrator",
  "findings": [
    {
      "id": "L1-1",
      "original_severity": "BLOCKING",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R4 L1-1: Interrupted post-commit intake can require private controller-state reconciliation",
      "location": "codex/scripts/amc_run.py",
      "requirement": "C1 recoverable starts; distinguish durable start recovery from controller bookkeeping.",
      "trigger": "Interrupt controller-driven intake after Lifecycle.start commits but before the new controller pin is saved.",
      "impact": "Normal controller retry refuses its stale running state. Committed delivery files remain intact; automatic recovery is incomplete.",
      "evidence": "Offline fault injection reproduced the post-commit refusal. Backed-up state-only reconciliation restored a no-native pause with every committed file byte-identical. The open-journal case recovered through normal recovery; partial-write windows were not tested.",
      "reason": "Downgraded to a defensive MINOR under the adopted owner policy: interruption-only bookkeeping gap with preserved durable data and a verified bounded manual recovery. No ordinary uninterrupted flow is blocked. This is not a claim that the defect is fixed or individually accepted.",
      "recovery": "Stop workers/controllers; verify no pending question, revision, active lock or open start journal. Back up the exact private amc-controller.json, reconcile only its state from running to saved, then resume and check the new pin. If any prerequisite fails, preserve evidence and stop for diagnosis. Reopen on ordinary-flow impact, data loss or owner scheduling."
    },
    {
      "id": "L1-2",
      "original_severity": "BLOCKING",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "new functionality",
      "issue": "R4 L1-2: A settled prior execution chain blocks the next deliverable",
      "location": "codex/scripts/amc_host.py",
      "requirement": "C1 completed work is not pending and repeated deliverable starts preserve old authority without blocking the new one.",
      "trigger": "Complete a guided chain or its pinned phase, finish the old deliverable, then start the next deliverable through the normal helper.",
      "impact": "The start succeeds but the old chain is checked against new HEAD and blocks its first controller run.",
      "evidence": "Offline ordinary-flow probes reproduced both explicit complete:true and unmarked-old-closeout cases. New context has no old phase closeout; the same previously clear chain becomes execution-chain.",
      "reason": "Confirmed release blocker in the main requested repeated-deliverable flow. Correct only completion-marker handling and immutable origin resolution, retaining unknown/unfinished-origin refusal.",
      "recovery": "Fix amc_host.py and prove both normal forms plus unfinished/unknown-origin negative cases; use the existing independent follow-up allowance."
    },
    {
      "id": "L1-3",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R4 L1-3: Stop or question withdrawal can leave stale controller state",
      "location": "codex/scripts/amc_run.py",
      "requirement": "Paused decisions should permit a saved handoff and transfer.",
      "trigger": "Stop a routing question or withdraw the last pending question before host transfer.",
      "impact": "A spurious recovery prompt or transfer refusal can remain until an additional controller pause saves the state.",
      "evidence": "Source inspection agrees with the reported running/pending state paths; no new independent runtime reproduction claimed.",
      "reason": "Recoverable bookkeeping/ergonomic limitation with no loss of decisions or product work; defer rather than expanding the current normal-chain repair.",
      "recovery": "Complete a no-work controller pause before transfer and verify boundary status. Reopen on owner scheduling or an unrecoverable supported-flow failure."
    },
    {
      "id": "L1-4",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R4 L1-4: Inactive-host boundary diagnostics omit the withdrawal route",
      "location": "codex/scripts/amc_host.py",
      "requirement": "C1 exact withdrawal for an inactive source/target host.",
      "trigger": "Claude is active and an inactive Codex pending revision blocks transition.",
      "impact": "The suggested Codex resume command refuses while inactive, although the shared withdrawal command works.",
      "evidence": "The reported command omits deliverable-resolve; unchanged Claude takeover tests exercise successful Codex withdrawal.",
      "reason": "Diagnostic limitation; the required operation exists and is tested. No implementation in this repair.",
      "recovery": "Use the common amc_check.py with --host pointing to the Codex plugin and deliverable-resolve --root PROJECT --decision COMMITTED_PROJECT_DECISION. Bind the decision to exact pending IDs; do not activate the inactive host merely to clear it."
    },
    {
      "id": "L1-5",
      "original_severity": "MINOR",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "confirmed regression",
      "issue": "R4 L1-5: Nested visual-record guidance disagrees with actual file scope",
      "location": "codex/reference/visuals.md",
      "requirement": "RULE-9 visual brief declarations must cover actual nested visual outputs.",
      "trigger": "Follow the old project-wide record prefix in a nested visual brief.",
      "impact": "The real diff gate refuses the output path.",
      "evidence": "This is the same issue as R6 L1-2. Its regression failed before the correction and passed at068d66b7; all564 tests pass.",
      "reason": "R6 already owns and implemented the one correction. Preserve the raw R4 MINOR label while recognizing the confirmed required-workflow failure; no duplicate fix is needed.",
      "recovery": "Carry the existing R6-owned source delta into R4 lap2 so this overlapping finding can be independently resolved. R6 follow-up separately retains its own original ID."
    }
  ]
}
```
