---
type: log
summary: Orchestrator triage of review lap 1 of the change that moves the test fixtures to the folder-per-deliverable layout - its one finding is minor, as the reviewer says, a confirmed loss of test coverage, and is fixed now on the owner's standing answer, with a follow-up lap; nothing is deferred or accepted.
---

# Triage: phase 5, wave 1, the test fixtures move, lap 1

One triage pass by the orchestrator, 2026-11-28, over the one open finding of `lap-1.md`. Its severity is the reviewer's and is not changed. The session read the lines the finding names before this pass.

- L1-1 (MINOR) stands as minor and is fixed now, not deferred, by the owner's standing answer at intake (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`); as a confirmed regression it could not be deferred in any case (`readiness.md` → "Classify and record"). Before revision: the phase branch at `4ad9c3b3`, `common/tests/test_amc_check.py:252-260`, allows `docs/design/` and rejects `docs/designs/c.md`, a sibling that shares the prefix text `docs/design`. In the worktree at `c15ba4a0`, `:265-273` allow `docs/deliverables/d0001-fixture/design/` and still reject `docs/designs/c.md`, which no longer shares that prefix, so a matcher that compared only the prefix text would pass. Origin: confirmed regression (of test coverage; no runtime behaviour changes).

It goes to a fresh builder in the same worktree, with the before revision, the finding word for word and the reviewer's fix, then the gate (a recheck), and lap 2 reviews the fix, by the owner's word that every fix gets another lap while laps remain (1 of 5 used). Nothing is deferred or accepted, so `docs/KNOWN-ISSUES.md` gains nothing.

A fresh builder fixed L1-1 in 5edb95f7 (the rejected sibling is now `docs/deliverables/d0001-fixture/designs/c.md`, beside the allowed `design/`), after the phase branch was merged over the change (`c1206330`); gate round 3 found it settled. It has no known-issues line.

```amc-review-triage
{
  "actor": "orchestrator",
  "policy": {
    "path": "docs/supporting/review-policy.md"
  },
  "review": {
    "path": "docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-5/wave-1/move-the-test-fixtures-to-the-folder-per-deliverable-layout/lap-1.md",
    "sha256": "661932ca98a53e047f510022d18b9a0df068ea16d74af67f5ad8970688cde645"
  },
  "findings": [
    {
      "id": "L1-1",
      "severity": "MINOR",
      "disposition": "fixed",
      "origin": "confirmed regression",
      "decision": "docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md",
      "fix_commit": "5edb95f797397182a826c7ef865b41996042cf32"
    }
  ]
}
```
