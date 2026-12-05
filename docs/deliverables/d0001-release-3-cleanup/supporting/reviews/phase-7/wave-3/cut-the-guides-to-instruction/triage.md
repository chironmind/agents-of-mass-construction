---
type: log
summary: Orchestrator triage of review lap 1 of the change that cuts the guides to instruction - its one finding is minor, as the reviewer says, a new Layout row that holds the brief's instruction in place of what the status line script does, and is fixed now on the owner's standing answer, with a follow-up lap; nothing is deferred or accepted.
---

# Triage: phase 7, wave 3, the guides cut, lap 1

One triage pass by the orchestrator, 2026-11-29, over the one open finding of `lap-1.md`. Its severity is the reviewer's and is not changed. The session read the line the finding names before this pass.

- L1-1 (MINOR) stands as minor and is fixed now, not deferred, by the owner's standing answer at intake (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`). In the worktree at `4637a3f5`, `claude/AGENTS.md:36` reads "| `claude/scripts/amc_statusline.py` | The status line script; read it to say what it does |". Its second half is the brief's instruction to its builder (the brief's Context, on the `## Layout` rows: "`claude/scripts/amc_statusline.py` (the status line script; read it to say what it does)"), copied into the row in place of what the script does. The brief's `test` asks only that the row is there, so it passed, and the gate's checker raised no note. Origin: new functionality: the row is new in this change.

It goes to a fresh builder in the same worktree, with the before revision, the finding word for word and the reviewer's fix, then the gate (a recheck), and lap 2 reviews the fix, by the owner's word that every fix gets another lap while laps remain (1 of 5 used). Nothing is deferred or accepted, so `docs/KNOWN-ISSUES.md` gains nothing.

A fresh builder fixed L1-1 in e953f78d, after the phase branch was merged over the change (`a36e9b7d`): the row now reads "The status line command: prints one line (5h, week and context percentages) and saves the rate limits to `~/.claude/amc-usage.json`, which the usage gate reads; `--install` adds it to `~/.claude/settings.json` when no status line is set". It showed the copied instruction found once before the edit and not after. Gate round 2 found it settled, its checker having read `claude/scripts/amc_statusline.py` whole to check the row against it. It has no known-issues line.

```amc-review-triage
{
  "actor": "orchestrator",
  "policy": {
    "path": "docs/supporting/review-policy.md"
  },
  "review": {
    "path": "docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-7/wave-3/cut-the-guides-to-instruction/lap-1.md",
    "sha256": "aa80fa2ae5c5aa6a3677eea41f3b2bc12fa7ba4a8c3ae6f49cb16c80aabf484d"
  },
  "findings": [
    {
      "id": "L1-1",
      "severity": "MINOR",
      "disposition": "fixed",
      "origin": "new functionality",
      "decision": "docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md",
      "fix_commit": "e953f78df4e552c1f654aafbfa7b20dc2d72ba6f"
    }
  ]
}
```
