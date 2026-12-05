---
type: log
summary: Orchestrator triage of the phase 1 brief set's review lap 1 - both findings are blocking, as the reviewer says, and both are being fixed; nothing is deferred or accepted.
---

# Triage: phase 1 briefs, lap 1

One triage pass by the orchestrator, 2026-11-23, over the two open findings of `lap-1.md`. Each severity is the reviewer's and is not changed. The session read the lines each finding names before this pass.

- L1-1 (BLOCKING) stands as blocking and is fixed. Read in the briefs' own frontmatter: the `test` of `phase-1/wave-3/remove-readiness-and-status-leftovers.md` ends `… && python3 tools/backlog.py check; rm -rf $d`, and the `test` of `phase-1/wave-4/merge-the-committed-checks-into-one.md` ends `… && python3 tools/backlog.py check; rm -rf ~/Projects/amc-probes/b6`, so each command's exit status is the clean-up's and a failed suite or backlog check would pass the build's gate. The other five briefs' `test` commands have no clean-up after the chain. Each of the two briefs goes to a fresh writer, then its gate.
- L1-2 (BLOCKING) stands as blocking and is fixed. Read in `phase-1/wave-2/remove-unused-host-code.md`: its S9 item adds `test_hidden_path_options_are_refused`, which passes `--claude-projects`, `--claude-usage` and `--codex-sessions` to assert each is refused, and its S15 item makes `claude/tests/test_takeover.py` assert the refusal text `Host lacks resolve_deliverable_boundary`; its leftover check searches those four names, its "Only these hits stay" list names neither test, and it says "Any other hit in this brief's files is removed". The plan's `### Leftover checks` row for brief 3 has the same omission, as the reviewer says. It is settled as the same omission was for brief 4 (`supporting/gates/phase-1/plan.md`, round 13): a small correction to the plan's row that keeps its meaning, by a fresh plan writer and rechecked in the plan's gate record, then the brief by a fresh writer, then its gate.

Each origin is the reviewer's own word, unknown. While laps remain the fixes are reviewed in the next lap (1 of 5 used). No finding of this subject is deferred or accepted, so `docs/KNOWN-ISSUES.md` gains nothing.

```amc-review-triage
{
  "actor": "orchestrator",
  "policy": {
    "path": "docs/supporting/review-policy.md"
  },
  "review": {
    "path": "docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-1/briefs/lap-1.md",
    "sha256": "feaac86d3a90899be79d6d23ea041fab74721ffb38baaeb5fb3d60d36094dfd1"
  },
  "findings": [
    {
      "id": "L1-1",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "unknown"
    },
    {
      "id": "L1-2",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "unknown"
    }
  ]
}
```
