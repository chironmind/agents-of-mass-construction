---
type: log
summary: Orchestrator records three nonblocking author concerns without another fix or review.
---

# Author report triage

A1–A3 are deferred under the adopted policy, not individual owner acceptances. No demonstrated regression or release blocker was reported. Existing L1-6/L1-8 observations retain those IDs. Status field names and module packaging are integration dependencies, verified with the final suites/package check. The live-artifact visual check was not performed; its limit stays in the author report and validation record, without a claim of visual acceptance. Optional fix-evidence report lines do not change the required shared report shape.

```amc-issue-triage
{
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "source": {
    "path": "docs/supporting/claude-review-readiness/changes.md",
    "sha256": "3bb095ec1dc507d10bad9e4c64cc3c56e0efa68fc2af6f9462b5582aa88d6c0f"
  },
  "actor": "orchestrator",
  "findings": [
    {
      "id": "A1",
      "original_severity": "UNCLASSIFIED",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "A1: Checker task relies on general policy-passing instruction",
      "location": "common/reference/stage-common.md",
      "requirement": "Consistent adopted-policy behavior with preserved legacy records",
      "trigger": "An orchestrator that follows only the narrow task list and overlooks the general worker-policy instruction may omit the selected policy.",
      "impact": "Checker falls back to stricter legacy tagging, potentially causing avoidable blocking notes or send-backs; no silent deferral is demonstrated.",
      "evidence": "Author inventory and source-code/instruction reading; no native project failure reproduced.",
      "reason": "Shared setup/readiness already requires passing the policy to every worker; this local repetition gap is nonblocking.",
      "recovery": "Follow the existing general instruction to pass the selected policy; not separately exercised in a full native project run.",
      "quote": "1. **The checker's policy comes from its task.** `session.md` Setup step 4 and\n   `readiness.md` say to give workers the selected policy, but the checker task list in\n   `stage-common.md` \u2192 \"Pre-review gate\" step 2 does not name it. If it is not passed, an\n   adopted project's checker uses the legacy rule. That is stricter: more blocking tags\n   and send-backs, but never a silent deferral. A shared fix would be to name the policy\n   in step 2."
    },
    {
      "id": "A2",
      "original_severity": "UNCLASSIFIED",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "A2: Legacy fixes also receive the new regression-evidence guidance",
      "location": "claude/agents/amc-builder.md",
      "requirement": "Consistent adopted-policy behavior with preserved legacy records",
      "trigger": "A legacy project executes a fix after upgrading this edition.",
      "impact": "Reproducer or code-path evidence adds work, including to legacy minor fixes; prior review dispositions do not change.",
      "evidence": "Author inventory and source-code/instruction reading; no native project failure reproduced.",
      "reason": "Additional evidence protects behavior; added effort does not prevent the agreed deliverable and is disclosed.",
      "recovery": "Use justified code-path evidence when execution is unavailable; do not fabricate test results.",
      "quote": "- **Some new rules also apply to legacy projects.** The builder's reproducer, the\n  regression rule and the checker's new note type cover legacy fixes too, minor ones\n  included. This protects working behaviour but adds work: a minor fix needs a reproducer\n  or a named code path. It changes no recorded disposition."
    },
    {
      "id": "A3",
      "original_severity": "UNCLASSIFIED",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "existing limitation",
      "issue": "A3: Previously generated project instructions retain accepted-limitations wording",
      "location": "claude/templates/project-agents.md",
      "requirement": "Consistent adopted-policy behavior with preserved legacy records",
      "trigger": "A project created before this update retains its existing AMC AGENTS section.",
      "impact": "Old wording may confuse users about policy-deferred issues; current shared procedures and agent instructions define actual behavior.",
      "evidence": "Author inventory and source-code/instruction reading; no native project failure reproduced.",
      "reason": "No demonstrated execution failure; updating existing project text is owner-scheduled work.",
      "recovery": "Consult the recorded adoption and current shared procedures; no automated rewrite is claimed.",
      "quote": "- **Old wording persists in existing projects.** Setup leaves an existing `AGENTS.md` AMC\n  section untouched, so projects set up earlier keep \"accepted limitations\" until edited.\n  The procedures and agents carry the actual semantics."
    }
  ]
}
```
