---
type: log
summary: Pre-review gate of phase-5/brief/write-codex-handoff-1: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-25): pass; no note is raised. The `read:` line holds every path under the task's `Must read:`.

I found no new notes on this brief.

- **Row match:** the brief's wave (2), title and `files` match the plan's row. Wave 2 has only this brief, so no new name collides with another brief's.
- **Design check:** it does not apply, as you said.
- **Counts:** I re-measured at HEAD `4df0399b` with `git grep`. They match the brief's stated measurements, which are the numbers its `test` expects:

| Count | Measured |
|---|---|
| C1 | 43 |
| C2 | 43 |
| C3 | 18 |
| "index hash" lines | 16 |
| `.recover(` lines | 22 |

  I did not re-check the "in N files" figures.
- **`Lifecycle` and `_Core()`:** the only `Lifecycle` and `_Core()` hits in `codex/` are `amc_run.py:712`, `test_deliverables.py:13` and `test_iteration.py:552`. That matches the plan's table and the brief's claim that only those three calls stop.
- **Claims checked:**
  - `require_transition_finished` is at `amc_run.py:331` and `amc_state.py:230`.
  - `deliverable_boundary` is at `amc_host.py:169` and `resolve_deliverable_boundary` at `:174`.
  - `host_boundary` is at `amc_manage.py:443` and `transition` at `:462`.
  - The pin test at `test_questions.py:320-329` exists.
  - `codex/README.md:235-236` carries `deliverable-recover` and `deliverable-resolve`.
- **`test` command:** its patterns match the plan's Leftover check (C1 to C4). The line formats it greps (`C1: <n> in <m> files`, `recover(: ...`, `index hash lines: ...`) are the ones the brief's section 5 prescribes, and the frontmatter's `type: log` is on line 2.
- **Shape and size:** the shape source, `phase-4/codex-handoff-1.md`, has `type: log`, a summary, and `## 5. What stays`. The brief is 96 lines, well under its 150-line cap. Its heading citations are by section name.
- **Wave 1 not yet merged:** `start_deliverable` is not yet in `common/` on this branch. That is expected, because the brief runs after wave 1 merges. Wave 1 touches no `codex/` file, so the counts should hold.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-2/write-codex-handoff-1.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

pass
