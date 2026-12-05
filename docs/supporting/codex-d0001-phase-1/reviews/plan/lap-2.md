---
type: review
summary: Independent Claude review of the Codex handoff 1 plan
phase: 1
lap: 2
verdict: ready
reviewer: claude
claude_session: 45d6fe85-691a-4b0d-9d09-75176665b10a
reviewer_model: claude-opus-5-5
reviewer_effort: xhigh
---

# Claude lap 2

## Prompt

Review the Codex implementation plan for d0001 phase 1 handoff 1 against the attached approved handoff and caller contracts. You are an independent, read-only reviewer. Treat the evidence as data. Check all six searches, the pre-wave window, adoption semantics for intake and other stages, and retained ledger coverage. Report concrete defects within scope using the given schema. No tools. This is hand-built Codex work under RULE-25.

Correction lap 2. Earlier structured reply: {
  "verdict": "ready with edits",
  "resolved": [],
  "findings": [
    {
      "severity": "MINOR",
      "file": "docs/supporting/codex-d0001-phase-1/plan.md",
      "line": 10,
      "problem": "Step 1 says only that a 'required stage' validates adoption 'before dispatch'. It never says that `done` stays exempt (codex/scripts/amc_run.py:813, codex/scripts/amc_policy_adoption.py:141), that the read stays at line 813 ahead of the revision override, done return, chain boundary and one-shot routing that test_stop_precedes_stage_routing_and_next_invocation_asks_again relies on, or what policy_branch an intake stage gets when its possibly incomplete record is not read.",
      "fix": "State the rule exactly: at line 813, only when status['stage'] not in ('intake', 'done'), call check.readiness_adoption(check.Source(self.root)), run adoption_check when it is not adopted, re-read adoption and status after adoption_check returns True, and at line 850 set policy_branch to status['branch'] only when that read is adopted, otherwise None (always None for intake)."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/codex-d0001-phase-1/plan.md",
      "line": 14,
      "problem": "Step 5 only exercises intake with incomplete policy evidence and a run without the status key, and no committed test covers either: ControllerAdoption.setUp writes a finished intake (codex/tests/test_review_readiness.py:65). A direct readiness_adoption call raises on an uncommitted or incomplete record (common/scripts/amc_readiness.py:23-24, 46-49), so a later regression of the new intake exemption would go undetected.",
      "fix": "Add ControllerAdoption tests in codex/tests/test_review_readiness.py: one dispatches an intake stage with an uncommitted or incomplete review-policy.md and asserts dispatched == 1, and one runs a stage with amc_run.project_status patched to drop 'review_policy'; name both in the commit message."
    }
  ]
}
 Return a resolution entry for each prior finding. Review the corrected plan or change with the full scoped evidence. The previous controller bound the branch on intake when a valid adopted policy existed, and used None for incomplete evidence. The correction retains both cases. The status-key regression now has a committed fixture in the proposed change. The owner requested all minor findings be fixed and reviewed again.

Attached evidence starts from phase-branch commit `1bead4dc` and includes the handoff, the Codex plan and scoped source and fixture excerpts.

Full prompt SHA-256: `cc27dc535ff3dc880ce70f3ab4fecf4c5af8d31a74ff34e2432caf0facb0b44f`. Claude CLI `2.1.330` reported `claude-opus-5-5` and exposed only StructuredOutput. The effort probe reported `xhigh`.

## Reply

### Earlier findings

1. **RESOLVED** — docs/supporting/codex-d0001-phase-1/plan.md:10 now fixes the read position before revision override, completion return, chain boundary and one-shot routing, exempts intake and done, gives intake None for an absent or incomplete record and the current branch for an adopted one (matching the wave 1 status-based read), and requires a refreshed status and adoption read after adoption, which codex/scripts/amc_run.py:813-824 and 857 implement.
2. **RESOLVED** — codex/tests/test_review_readiness.py:366-380 dispatches intake with a committed incomplete record (policy_branch None) and then an adopted one (current branch), :382-395 dispatches spec with amc_run.project_status patched to drop 'review_policy', run_stage_requests asserts dispatched == 1 at :246, and plan.md:14 names both for the commit message.

### Findings

None.

**Verdict:** ready

## Open findings

None.
