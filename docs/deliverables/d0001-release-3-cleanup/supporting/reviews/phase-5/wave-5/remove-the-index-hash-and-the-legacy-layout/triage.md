---
type: log
summary: Orchestrator triage of review lap 1 of the change that removes the index hash and the legacy layout - its one finding is minor, as the reviewer says, an assertion gap over the changed deliverable field, and is fixed now on the owner's standing answer, with a follow-up lap; nothing is deferred or accepted.
---

# Triage: phase 5, wave 5, the index hash and legacy layout removal, lap 1

One triage pass by the orchestrator, 2026-11-28, over the one open finding of `lap-1.md`. Its severity is the reviewer's and is not changed. The session read the lines the finding names before this pass.

- L1-1 (MINOR) stands as minor and is fixed now, not deferred, by the owner's standing answer at intake (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`). In the worktree at `25a34504`, `common/tests/test_amc_check.py:1199-1206` (`MarkCommand.test_writes_marker`) asserts the marker's `phase`, `slug`, `state` and `time` only, and `:1238-1251` (`test_take_show_release`) reads only `what` from `lock show`; neither asserts `deliverable`, which this change makes `context.id` for every project. Before revision: the phase branch at `958fef4a` has the same two tests unchanged (the change's diff does not touch them). Origin: existing limitation (an assertion gap; no runtime behaviour is wrong).

It goes to a fresh builder in the same worktree, with the before revision, the finding word for word and the reviewer's fix, then the gate (a recheck), and lap 2 reviews the fix, by the owner's word that every fix gets another lap while laps remain (1 of 5 used). Nothing is deferred or accepted, so `docs/KNOWN-ISSUES.md` gains nothing.

A fresh builder fixed L1-1 in 1516bf71 (`test_writes_marker` asserts the marker's `deliverable` is `d0001`, and `test_take_show_release` asserts the same of `lock show`), after the phase branch was merged over the change (`c106b411`, `c89f4644`); it showed each assertion failing with the writers made wrong and passing with the real ones. Gate round 2 found it settled. It has no known-issues line.

```amc-review-triage
{
  "actor": "orchestrator",
  "policy": {
    "path": "docs/supporting/review-policy.md"
  },
  "review": {
    "path": "docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-5/wave-5/remove-the-index-hash-and-the-legacy-layout/lap-1.md",
    "sha256": "cd59fae7de90237550bf26ec1d50b4cf69a41440e87ce495bb2bbd6994afac42"
  },
  "findings": [
    {
      "id": "L1-1",
      "severity": "MINOR",
      "disposition": "fixed",
      "origin": "existing limitation",
      "decision": "docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md",
      "fix_commit": "1516bf712e8e00a87febc1604bedd4d8c170a17e"
    }
  ]
}
```
