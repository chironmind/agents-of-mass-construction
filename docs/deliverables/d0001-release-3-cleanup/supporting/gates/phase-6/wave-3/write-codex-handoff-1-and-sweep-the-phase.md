---
type: log
summary: Pre-review gate of phase-6/wave-3/write-codex-handoff-1-and-sweep-the-phase: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: 566118a3
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator), at `566118a3` in the worktree: the brief's `test` as written passed, exit 0 (common 137 tests, claude 56, tools 32, `claude plugin validate claude`, `backlog.py check`, the handoff's section checks and counts, and the leftover sweep S1 to S5); `amc_check.py diff` returned ok. The spec's five checks ran only inside the brief's `test`, which sets `TMPDIR` under `~/Projects/amc-probes/`; they were not run a second time outside it.
- Disposition (orchestrator, 2026-11-29): complete, pass. The `read:` line names every path under `Must read:`. No note, so nothing to fix and no send-back. The change goes to review lap 1.

read: docs/deliverables/d0001-release-3-cleanup/phase-6/wave-3/write-codex-handoff-1-and-sweep-the-phase.md, docs/deliverables/d0001-release-3-cleanup/phase-5/codex-handoff-1.md, docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md, docs/GLOSSARY.md, diff, docs/deliverables/d0001-release-3-cleanup/phase-6/codex-handoff-1.md

I measured the file's claims against the worktree tree with read-only commands and found no defects.

- Base commit: `fce0cf19` is the parent of `566118a3`, so it is the base the file should name.
- Counts: the table lines are 16, the `project_status(` calls are 21 (4, 6, 6, 4 and 1 across the five files), and the none-pattern lines are 0. All three match.
- Common line numbers: the lines in `common/scripts/amc_check.py` match: `_git_run` 137, `_git` 348, `_issue_parts` 457, `issue_provenance` 469, `APPENDIX` 584, `read_open_findings` 587, `_git_ok` 788, `RUN_LOCK` 827, `_take_run_lock` 830, `start_deliverable` 860, `LAP_FILE` 929 (used at 937 and 991), `review_location` 936, `review_admission` 1022, `_reviews` 1049, `_known_issues` 1194, `project_status` 1218, `compact_status` 1259 and `cmd_stage` 1398. The `_take_run_lock` signature and its `FileExistsError` behaviour match the file. So do the `{"time","what"}` record, the `ContextError(str(error))` re-raise in `start_deliverable`, the `usage=not args.compact` call in `cmd_status`, and the `stage <name>[ phase <N>]` print.
- Codex lines: the lines in `codex/` match. That covers the table calls and the `project_status` call lines in `amc_run.py` and `test_runtime.py`. It also covers the lock writes at `amc_run.py` 467 and 510, the lock references at 332 and 876, `amc_manage.py` 142-145, `amc_usage.py` `summary` 317-326 and `coverage` 329-333, and `amc_usage.py` 70, 75 and 241. The text anchors (`SKILL.md` 18, `host-codex.md` 378 under "Progress page", `project-agents.md` 15 under "Built with AMC", `README.md` 129 and 196 under "Records and checks" and "Repeated deliverables") and `amc_state.py:173` also match.
- Section 9 "Differences from the plan": each difference holds against the plan's table.

pass
