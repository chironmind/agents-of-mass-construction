---
type: log
summary: Orchestrator triage of review lap 1 of the change that removes the index guards - its one finding is blocking, as the reviewer says, a confirmed regression of the rule that a committed lap is never recorded twice, and is fixed now with a follow-up lap; nothing is deferred or accepted.
---

# Triage: phase 5, wave 4, the index guards removal, lap 1

One triage pass by the orchestrator, 2026-11-28, over the one open finding of `lap-1.md`. Its severity is the reviewer's and is not changed. The session read the lines the finding names before this pass.

- L1-1 (BLOCKING) stands as blocking. In the worktree at `20c99481`, `cmd_review` (`common/scripts/amc_check.py:652-659`) takes its deliverable from `--out` through `review_location`, then calls `review_admission(root, subject, args.lap)` (`:659`, defined at `:945`) without that deliverable. Before revision: the phase branch at `4f26b824`, where the guard at `:656` ("Cannot append a review to an inactive deliverable") refused any `--out` outside the active deliverable, so admission only ever checked the ledger it was writing to. The brief removes that guard on purpose (brief, `## Context`, line 32); the loss of the double-record check for an inactive deliverable's ledger is not asked for, and `stage-common.md` → "Review lap" still says a committed lap is never written a second time. Origin: confirmed regression (the reviewer reproduced it with in-memory doubles).

It goes to a fresh builder in the same worktree, with the before revision, the finding word for word and the reviewer's fix (admission checks the deliverable `--out` resolves to, without restoring the guard), then the gate (a recheck), and lap 2 reviews the fix (1 of 5 laps used). Nothing is deferred or accepted, so `docs/KNOWN-ISSUES.md` gains nothing.

```amc-review-triage
{
  "actor": "orchestrator",
  "policy": {
    "path": "docs/supporting/review-policy.md"
  },
  "review": {
    "path": "docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-5/wave-4/remove-the-index-guards/lap-1.md",
    "sha256": "9779d50837460dd0116c0856c6aba5807d4cacedadf9b8ac0fce8dcc87bb4429"
  },
  "findings": [
    {
      "id": "L1-1",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "confirmed regression"
    }
  ]
}
```
