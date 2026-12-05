---
type: plan
summary: Codex implementation of d0001 phase 1 handoff 1 on the phase branch before wave 2.
---

# Phase 1 Codex handoff 1

The owner requested the build on `amc/d0001/phase-1` from the [handoff](../../deliverables/d0001-release-3-cleanup/phase-1/codex-handoff-1.md). At `1bead4dc`, wave 1 is approved, both briefs have merged and the phase checkout is clean with a single worktree.

1. In the controller's stage loop, read adoption through `check.readiness_adoption(check.Source(root))` immediately after reading status, before the revision override, completion return, chain boundary and one-shot routing. Intake and done are exempt from the adoption gate. An absent or incomplete record on intake leaves `policy_branch` empty so the interview can finish it. A valid adopted record on intake binds the current branch, as the wave 1 controller already does. For other stages an invalid record raises, and an absent record goes through `adoption_check`. Stop pauses before routing. Following successful adoption, refresh status and read adoption again for the current checkout. Only a validated adoption binds the dispatched stage's branch. Retain the existing branch-switch policy check.
2. In the adoption module and continuity fixture, use `check.POLICY_PATH` and `check.readiness_adoption(source)`. Preserve the source revision when copying another branch's policy.
3. Give the historical-layout fixture its literal lap path. In the extra-lap test, verify the canonical second lap and sidecar as saved, retaining the limit and immutability assertions. In the deferred-finding test, use the four common fields plus `issue` and `location`. The reviewer's severity is already MINOR.
4. Remove the obsolete listing command from the Codex README. Retain the optional S3 fixture arguments because the wave 1 shared `cmd_review` still accesses all three.
5. Add two controller regressions to `codex/tests/test_review_readiness.py`. One dispatches intake with incomplete and adopted policy records and checks the branch in both cases. The other omits the policy field from status and checks that an adopted stage dispatches on the correct branch. Name both in the commit message. Run the complete Codex suite before and after with a fresh temporary directory under `~/Projects/amc-probes/` removed on exit. Run every search in handoff §3, including the triage-file evidence search. Record the results in the signed phase-branch commit and verify a clean tree.

Product edits are confined to `codex/`. The handoff ends at this commit. Claude owns the wave 2 restart.
