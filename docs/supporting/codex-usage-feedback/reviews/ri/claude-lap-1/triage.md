---
type: log
summary: RI/Claude lap 1 is independently ready; four original MINOR integration findings are policy-deferred with exact evidence limits.
---

# RI/Claude lap 1 triage

Claude returned **ready** on product `17ccc3aab2843079b5e21b30562746b77a804284`, source record `d2b8de2ac0afe3820a97eb2c69b22917e87746b3`. All four raw findings remain MINOR and are deferred under the adopted release-readiness policy. None is fixed, individually owner-accepted or waived. They remain stable RI/Claude L1-1 through L1-4, linked to their affected components, rather than reopening those component budgets.

The findings are code-path/test-inventory assessments. No new failure reproduction, fault injection, manual journal repair, product change, test run or qualification occurred in triage. Existing validation records 148 common, 137 Claude and 282 Codex tests passing (567 total); that does not prove the missing nested pending-intent matrix. In particular L1-1 has no demonstrated safe manual journal repair: preserve the journal and stop new starts or transfers if normal recovery refuses.

This settles only the Claude provider's original RI lap 1/5. RI/Codex is independently pending. RC3, current-source native qualification (declined/unrun), R7 and owner acceptance remain separate. Frozen producer qualification is not product qualification.

```amc-review-triage
{
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "review": {
    "path": "docs/supporting/codex-usage-feedback/reviews/ri/claude-lap-1/review.md",
    "sha256": "8bad1d56a2bf66f96c63a509fe7982db9632890f9f7b6796cf908b9e639f0fb6"
  },
  "actor": "orchestrator",
  "findings": [
    {
      "id": "L1-1",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "location": "codex/scripts/amc_manage.py:295",
      "issue": "RI/Claude L1-1: An open start journal can be stranded by a later AMC-authored commit",
      "origin": "new functionality",
      "requirement": "C1 recoverable start transactions and refusal at unresolved deliverable boundaries; linked R3/R4.",
      "trigger": "After an interrupted start leaves an open journal and a clean tree, transition or pre-start controller routing writes another AMC commit before checking that journal.",
      "impact": "HEAD can advance beyond the journal expectation, after which both normal resume and abandon may refuse; the next deliverable remains blocked. Existing committed work is preserved.",
      "evidence": "Reviewer code-path inference, not executed. Narrow source inspection confirms transition boundary computes status without checking start_blockers; no fault injection or manual journal repair was performed.",
      "reason": "Interruption-dependent integration bookkeeping limitation, with no committed data-loss evidence. Keep the original MINOR classification under release-readiness-v1; unlike the earlier R4 controller-state case, a supported recovery or manual journal repair is not proven here.",
      "recovery": "Before transfer or a new intake, inspect status for an open start journal and settle it through its normal deliverable-recover flow before any new commit. If recovery refuses, preserve the journal, exact HEAD, working tree and supporting records; avoid further starts/transfers/AMC-authored commits and seek diagnosis. Do not hand-edit or delete the journal on this evidence. Reopen on ordinary-flow impact, data loss or owner scheduling."
    },
    {
      "id": "L1-2",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "location": "codex/scripts/amc_host.py:139",
      "issue": "RI/Claude L1-2: Codex unrecorded reviewer results are absent from the cross-host boundary",
      "origin": "new functionality",
      "requirement": "C1 saved review-result boundaries and stable canonical subject/lap identity across hosts; linked R4/R5.",
      "trigger": "A Codex-host review is validated but unrecorded, or a review session is pending/recovery-needed, while the controller is saved; then transfer hosts or start a new deliverable.",
      "impact": "A completed private result can be stranded outside its active deliverable, or the other host may admit a duplicate paid review for the same canonical subject and lap. No committed ledger corruption is demonstrated.",
      "evidence": "Reviewer code-path inference, untested. Narrow source inspection confirms _boundary_items checks controller, transition and run-marker state without enumerating review execution manifests or review-session entries.",
      "reason": "Preserved committed ledger and review evidence, with a narrow interrupted/unrecorded-result cost/recovery limitation; no release-blocking regression was established. Keep the raw MINOR classification and disclose the missing guard.",
      "recovery": "Before takeover or the next deliverable, inspect and record/import all completed Codex review results and settle pending review-session state while its deliverable is still active. Preserve existing results; do not dispatch a duplicate call merely because the boundary reports clear. If already stranded, retain evidence and stop for scoped diagnosis; automatic recovery in that state is not proven. Reopen on ordinary workflow impact, loss of committed evidence or owner scheduling."
    },
    {
      "id": "L1-3",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "location": "codex/scripts/amc_manage.py:268",
      "issue": "RI/Claude L1-3: Host transition drops the generated deliverable guidance sub-block",
      "origin": "incomplete earlier fix",
      "requirement": "C1 scoped project guidance and retained handoff pointers; interaction of R3 L1-4 correction with R4 transition guidance.",
      "trigger": "A host transition regenerates the marked AMC section of AGENTS.md in an indexed project containing an AMC:DELIVERABLE sub-block.",
      "impact": "Scoped intake/handoff links, the legacy snapshot link and project-companion note disappear from that generated block. Deliverable ID/spec/phase paths and the project handoff pointer remain; actual records are not deleted.",
      "evidence": "Reviewer source comparison, with no new transition execution. Narrow inspection confirms guidance replaces the entire AMC:START/AMC:END block rather than preserving its nested deliverable block.",
      "reason": "Guidance-only omission with retained records and alternative pointers. Keep the original MINOR classification; no evidence that the resolver or canonical handoff records are lost.",
      "recovery": "Resolve current paths with the context command and use docs/supporting/handoff.md to reach the scoped handoff; preserve any legacy handoff snapshot. Do not infer missing records from the shortened AGENTS.md block. A subsequent normal start is described as restoring the block, but no new runtime recovery check is claimed. Reopen on owner scheduling or a demonstrated supported-flow failure."
    },
    {
      "id": "L1-4",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "location": "claude/tests/test_takeover.py:291",
      "issue": "RI/Claude L1-4: Nested Codex pending intent lacks the full real-command takeover matrix",
      "origin": "existing limitation",
      "requirement": "P5/C1 real-command bidirectional nested takeover with pending intent, state retention and inactive-host settlement.",
      "trigger": "Assess nested Codex-owned pinned chain, wave gate, questions, recovery states, nested brief markers/worktrees or non-withdrawable review results through real subprocess boundary calls.",
      "impact": "Existing tests do not establish the whole required pending-intent matrix. No runtime failure is inferred, and mocked/direct hook cases are not substituted for real-command evidence.",
      "evidence": "Reviewer test inventory/code-path assessment, not a failed execution. Existing 567-test validation is reused; no added matrix case or model call was run for this triage.",
      "reason": "An explicit MINOR coverage gap under the adopted policy, with existing bidirectional clear transfers and selected pending-intent cases still evidenced. Deferral records the gap without a waiver, a claim of complete C1 qualification or individual owner acceptance.",
      "recovery": "Retain this matrix limit in integration/release records. Settle actual pending Codex intent on its owning host or by an exact committed scoped withdrawal where that kind permits withdrawal, preserve snapshots, and verify both boundaries before transfer; do not withdraw completed review results. When scheduled, add the proposed nested real-command pinned-chain and incomplete-wave-gate cases with unchanged snapshots, Codex withdrawal and corrected transfer in both directions. Reopen on demonstrated failure or owner scheduling."
    }
  ]
}
```
