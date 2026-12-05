---
type: log
summary: Orchestrator maps the existing approved blocker-fix scope and exhausted review allowance to the two concrete implementation findings.
---

# Existing authority for the two local corrections

This is an attributed application of [the existing owner approval](../approval.md), not a new owner answer or individual risk acceptance. The approved sequence explicitly selects release blockers and regressions for correction and authorizes one plan review plus one implementation review. Both calls have completed. The orchestrator derives the narrow file scope and binds the two findings here; the owner was not asked to approve these later-generated hashes. Required checks remain mandatory. The fixes will be reported as locally checked and not independently re-reviewed, with no extra round.

**Asked:** I recommend implementing this policy first, then returning to the paused AMC work.
1. Review the policy plan once, using the new triage rules. I’ve added explicit orchestrator responsibility to the proposal.
2. Implement it consistently across shared rules, checks, templates and both editions. Codex handles shared/Codex changes; Claude handles its edition.
3. Run the regression checks and all three test suites, then one implementation review. I triage the feedback: release blockers and regressions get fixed; other findings are recorded for later.
4. Return to the saved AMC checkpoint, retaining the completed work and its evidence.
That proposes two review calls for this new policy change—one for its plan and one for its implementation. The stopped sizing-amendment review stays stopped. Any additional round would require a concrete decision from you.
Decision needed: do you approve this implementation sequence, including those two reviews under the new triage policy?
I’m asking because AGENTS.md requires a reviewed, maintainer-approved plan for plugin changes, and your instruction stopping further reviews remains in force until you authorize this specific work.
**Answer:** Approved

```amc-resolution-work
{
  "source": {
    "path": "docs/supporting/review-readiness/reviews/readiness-implementation-lap-1/review.md",
    "sha256": "e9a1c69b9361dc2edabdd0752d6c2c97bf3c36c4bde8496a82fa1673557f9f93"
  },
  "ids": [
    "L1-1",
    "L1-2"
  ],
  "action": "apply-fix",
  "base": "f7e6c6cb4b8a6b83939c186c5077bc3aab76d3e0",
  "subject": "readiness-implementation",
  "kind": "work",
  "files": [
    "common/scripts/amc_check.py",
    "common/scripts/amc_readiness.py",
    "common/tests/test_readiness.py",
    "common/reference/readiness.md",
    "common/reference/stage-common.md"
  ],
  "commands": [
    "python3 -m unittest discover -s common/tests",
    "python3 -m unittest discover -s claude/tests",
    "python3 -m unittest discover -s codex/tests"
  ],
  "review": "allowance-exhausted"
}
```
