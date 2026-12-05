---
type: log
summary: Owner adoption of release-readiness triage for AMC maintenance; earlier raw reviews remain unchanged.
---

# Review policy adoption

**Asked:** I recommend implementing this policy first, then returning to the paused AMC work.
1. Review the policy plan once, using the new triage rules. I’ve added explicit orchestrator responsibility to the proposal.
2. Implement it consistently across shared rules, checks, templates and both editions. Codex handles shared/Codex changes; Claude handles its edition.
3. Run the regression checks and all three test suites, then one implementation review. I triage the feedback: release blockers and regressions get fixed; other findings are recorded for later.
4. Return to the saved AMC checkpoint, retaining the completed work and its evidence.
That proposes two review calls for this new policy change—one for its plan and one for its implementation. The stopped sizing-amendment review stays stopped. Any additional round would require a concrete decision from you.
Decision needed: do you approve this implementation sequence, including those two reviews under the new triage policy?
I’m asking because AGENTS.md requires a reviewed, maintainer-approved plan for plugin changes, and your instruction stopping further reviews remains in force until you authorize this specific work.

**Answer:** Approved

The approved policy and implementation sequence are bound in [approval.json](review-readiness/approval.json). This is the recorded adoption for AMC itself. Existing review histories, review-stop instructions and lap budgets retain their meaning. Only attributed triage against the adopted policy changes effective readiness. No individual minor-issue acceptance is inferred.

```amc-review-policy
{
  "policy": "release-readiness-v1"
}
```
