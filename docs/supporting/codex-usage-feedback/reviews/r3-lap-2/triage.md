---
type: log
summary: R3 lap 2 confirms all three selected corrections; five remaining minor limitations are deferred under the adopted policy.
---

# R3 lap 2 triage — 2026-11-16

Claude returned **ready** at preparation source afb9e9f2 (product 9ff7fe2a),
independently resolving L1-1, L1-2 and L1-4. Its unchanged reply retains L1-3/L1-5
and adds L2-1/L2-2/L2-3 as MINOR. Codex, the orchestrator, retains those five as
policy-deferred limitations. No further product correction or review lap is required
for these findings. Their original IDs and severities are preserved below.

The newly disclosed onboarding/settings bootstrap limitations are real path/precondition
limitations with non-destructive workarounds. They are not defects introduced by the
three lap-1 corrections. The normal intake-first release workflow and initialized
project operations are unaffected by the reported triggers. The glossary mismatch
is recorded without claiming all glossary paths were updated. This triage does not
infer individual owner acceptance and can be reopened on changed evidence or scope.

All 562 tests and the portable package smoke remain bound to unchanged product
9ff7fe2a. R3 uses 2 of its original 5 laps. Component readiness does not declare
R4/R6, RC3, RI, current-source native qualification or final owner acceptance complete.

```amc-review-triage
{
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "review": {
    "path": "docs/supporting/codex-usage-feedback/reviews/r3-lap-2/review.md",
    "sha256": "d53d73913c24211feb63746e37458f01035aaf8ce78b8798555befae1cdc8e21"
  },
  "actor": "orchestrator",
  "findings": [
    {
      "id": "L1-3",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R3 L1-3: A misbound acceptance receipt can reuse another deliverable decision (carried at lap 2)",
      "location": "common/scripts/amc_readiness.py",
      "requirement": "RULE-5/RULE-16 approvals do not carry forward to a new deliverable",
      "trigger": "A manually authored settlements receipt references a prior deliverable decision with the same subject and finding ID.",
      "impact": "Validation can treat the wrong prior owner acceptance as applying to the current finding.",
      "evidence": "Source inspection confirms the subject/id/action payload at amc_readiness.effective and broad supporting-tree decision binding; no runtime exploit was claimed or run. Lap 2 explicitly retains the deferral without changed evidence.",
      "reason": "A defensive binding gap requiring an incorrectly authored receipt; ordinary decisions are scoped. Deferred under the adopted policy, not individually accepted by the owner.",
      "recovery": "Verify each acceptance link belongs to the same deliverable and the actual owner answer. Correct a misbound receipt before proceeding; reopen for owner scheduling or evidence of ordinary workflow impact."
    },
    {
      "id": "L1-5",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R3 L1-5: Recovery decisions need hand-authored records and do not bind answer to action (carried at lap 2)",
      "location": "common/scripts/amc_context.py",
      "requirement": "C1 exact owner-directed recovery and pending-intent withdrawal",
      "trigger": "An interrupted start or withdrawal is resolved using a hand-authored fenced decision record whose answer and JSON action disagree.",
      "impact": "The JSON action may execute despite contradictory answer text; the ordinary decision writer does not generate this recovery record.",
      "evidence": "Lifecycle.decision checks Asked/Answer presence and the fenced payload, while recover validates transaction/id/action. Existing recovery tests use hand-authored records; abandon archives saved bytes. Lap 2 explicitly retains the deferral without changed evidence.",
      "reason": "Exceptional recovery ergonomics and defensive validation; normal starts are unaffected and supported hand-authored recovery remains available. No individual owner acceptance is inferred.",
      "recovery": "Before recovery, check that the committed Asked/Answer text and fenced action match the actual owner decision. Stop on disagreement; reopen for owner scheduling or evidence of data loss or normal workflow blockage."
    },
    {
      "id": "L2-1",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R3 L2-1: Existing non-AMC files in reserved legacy directories can block adoption",
      "location": "common/scripts/amc_context.py",
      "requirement": "C1 preserves legacy records and refuses ambiguous incomplete legacy state",
      "trigger": "First intake on an existing repository with no intake/spec but with docs/design, docs/risks.md, docs/phase-N or supporting/reviews content.",
      "impact": "Start refuses before changing bytes; adoption needs owner-led reconciliation of those reserved paths.",
      "evidence": "Lifecycle.start lines308-312 checks path presence rather than record provenance; this is source-path evidence, not an executed onboarding probe.",
      "reason": "The conservative compatibility check prevents overwriting ambiguous prior records. This non-destructive legacy-name collision does not prevent normal new-project intake or successive deliveries; retain MINOR for the current release.",
      "recovery": "Keep the original files. Reconcile or relocate conflicting legacy-name content only with the owner, or use a separate clean project. Reopen when such adoption is scheduled or ordinary intake is affected."
    },
    {
      "id": "L2-2",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R3 L2-2: Settings-first needs an initial Git commit",
      "location": "common/scripts/amc_check.py",
      "requirement": "Settings decision recording and C1 committed-context validation",
      "trigger": "Run settings before the first commit in an unborn main branch.",
      "impact": "Recording a settings answer refuses with Cannot inspect deliverable index history. Intake-first initialization and settings in initialized repositories are unaffected.",
      "evidence": "validate_deliverable_history requires a successful git log HEAD; settings.md permits clean main without stating the initial-commit prerequisite. Reviewer provides code-path comparison with the old decision command; no runtime reproduction is claimed.",
      "reason": "A disclosed bootstrap compatibility limitation with an immediate prerequisite workaround, rather than a blocker for the agreed intake-first delivery workflow. It changes this edge-case behavior; it is not caused by the three lap-1 corrections.",
      "recovery": "Create the normal initial project commit, or complete intake initialization before settings. Reopen if settings-first on an unborn repository becomes a required release path or an initialized project is affected."
    },
    {
      "id": "L2-3",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R3 L2-3: Glossary entries still show some legacy deliverable paths",
      "location": "common/GLOSSARY.md",
      "requirement": "P3 distinction between project context and deliverable authority",
      "trigger": "A worker follows an old glossary path instead of the current scoped procedure or context output.",
      "impact": "Could confuse the project entry pointer with the active deliverable handoff or place other records outside the deliverable.",
      "evidence": "The glossary table retains legacy docs paths while its new context section, stage-common and context resolver specify scoped paths; no supported current procedure follows the stale path.",
      "reason": "Documentation precision issue; the executable resolver and actual stage procedures use the scoped paths. No demonstrated normal-workflow failure requires another correction lap.",
      "recovery": "Resolve deliverable-owned paths through context and follow the scoped stage procedures; the project handoff remains an entry pointer. Reopen for owner scheduling or evidence that a supported flow follows the stale definitions."
    }
  ]
}
```
