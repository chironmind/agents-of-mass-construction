---
type: log
summary: Orchestrator triage of the phase 5 brief set's reviews - lap 1's one blocking finding, on the final sweep's exemption of new test lines, goes to a fresh writer of the wave-6 brief; lap 2 reviews the fix.
---

# Triage: phase 5 brief set

## Lap 1

One triage pass by the orchestrator, 2026-11-25, over the one open finding of `lap-1.md`. Its severity is the reviewer's and is not changed.

- L1-1 (BLOCKING) stays blocking. The session read the wave-6 brief's `test` (line 10): it sets `NEW=$(printf "assertNotIn(\nhasattr(\nSystemExit")` and `only(){ n=$1; shift; ! git grep -n "$@" | grep -v -F "$n" | grep -q .; }`, so a hit of S1 to S5 or C1 in a new test is let through only when that line holds one of those three strings. The session also read the wave-1 brief `make-the-deliverable-start-one-commit.md`, lines 74-88, the new tests row 1 requires: (a) asserts `.git/amc-deliverable-starts` does not exist, (c) that `docs/supporting/legacy-d0001-handoff.md` does not exist, and (d) calls `run('deliverable-recover', …)` under `SystemExit`. Code path: an `assertFalse(….exists())` line naming `amc-deliverable-starts` or `legacy-d0001-handoff`, or a `run('deliverable-recover', …)` line apart from its `assertRaises(SystemExit)` line, holds none of the three strings, so the sweep reports a correct row 1 test as a leftover and the last brief's `test` fails; that brief cannot edit `common/tests/test_deliverables.py`. Origin: new functionality (this brief).

L1-1 goes to a fresh writer of `remove-the-deliverables-leftovers-from-the-claude-texts-and-sweep-the-phase`, with the before revision (the lap's commit b10c29ae), the reviewer's evidence and fix, and the row 1 and row 7 new-test lists as affected-boundary evidence. Then that brief's gate (a recheck), and lap 2 reviews the fix, by the owner's word that every fix gets another lap while laps remain. No finding of this subject is deferred or accepted, so `docs/KNOWN-ISSUES.md` gains nothing. L1-1 was fixed by a fresh writer in f9bfd31c (gate round 3 of `remove-the-deliverables-leftovers-from-the-claude-texts-and-sweep-the-phase`, which found it resolved); it stays a `blocking` row until lap 2 reviews the fix.

```amc-review-triage
{
  "actor": "orchestrator",
  "policy": {
    "path": "docs/supporting/review-policy.md"
  },
  "review": {
    "path": "docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-5/briefs/lap-1.md",
    "sha256": "0591919c8b685edd82bc173046459b1cb4db25055107c1d71c72924792d376f0"
  },
  "findings": [
    {
      "id": "L1-1",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "new functionality"
    }
  ]
}
```
