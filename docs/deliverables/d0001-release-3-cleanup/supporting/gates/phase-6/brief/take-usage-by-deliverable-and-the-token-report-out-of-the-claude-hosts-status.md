---
type: log
summary: Pre-review gate of phase-6/brief/take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): no blocking note. G1-1 is minor, as the checker tagged it, and is fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. It goes to a fresh writer as send-back 1. No severity is changed. Orchestrator evidence: `claude/scripts/amc_host.py:495`, inside `read_windows` (`:464`), calls `latest_codex_weekly(paths["codex_sessions"])`, and the draft's line 45 says "no transcript or Codex-session read". The `read:` line holds every path under the task's `Must read:`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-1/take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-1/merge-the-duplicated-readers-in-the-common-checks.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-1/show-only-the-window-meters-on-the-progress-page.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

Extra checks:
1. The `wave`, title and `files` match row 2 of the plan's `## Briefs` table.
2. The wave-1 briefs create no shared name. Row 1 creates `_issue_parts`, `_list_items`, `_lap_parts`, `LAP_FILE`, `_lap_paths`, `_take_run_lock`, `RUN_LOCK`, `LABEL`, `_stamp`, `DATE` and `_prefix` in CHK. This brief creates none, and the page brief creates none. The three briefs also share no file.
3. No design folder exists, so there was nothing to check.

Searches. I ran the brief's S1 search, the `tokens`/`token use` search over HOST, `-w WINDOWS` and `def _epoch` at HEAD, and compared them with the plan's S1 and S2 forms. I found no line that one form finds and the other misses. Each hit is a line the brief removes, or one of the lines it says stay (`amc_host.py:10`, `test_deliverables.py:192`, TU's new line).

Brief decisions checked against the code:
- `core._git_run` returns a `CompletedProcess` and raises nothing, so `_main_root_time` keeps the same value.
- LINE has no import-time side effect, because its `main` is behind a `__main__` guard.
- LINE's `_epoch` gives the same results as HOST's. `1793631600.0` is the right epoch for the expected `RESET` value.
- Test (a) would fail without the task. `project_status` catches the hook's `Exception` and sets `usage` to `None`, so the windows assertion fails before the change.

notes:
G1-1 [minor] claude/scripts/amc_host.py:592 (brief `## Context`, the `usage_status` bullet) — The brief says `usage_status` has "no `usage_report` call, no transcript or Codex-session read", and also that it returns "the windows as now". The windows come from `read_windows`, and `read_windows` calls `latest_codex_weekly(paths["codex_sessions"])` (HOST `:495`). That function reads up to 20 Codex session files through `_read_codex`. Trigger: a builder reads the sentence literally. Consequence: the builder either cannot satisfy both statements or removes the `codex_weekly` meter. The brief's test (a) only patches `read_codex_sessions`, so it does not catch the removal, and the gate's own contract (the status-line snapshot, its ledger and Codex's latest limit) needs that read. Evidence: code path `usage_status` → `read_windows` → `latest_codex_weekly`. Origin: new in this work. The plan says only "reads no transcript". Change: reword to "no `usage_report` call and no Claude transcript read; the Codex weekly reading (`latest_codex_weekly`) stays".

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): pass; G1-1 is resolved and no new note is raised. The fix writer's own report, kept here: the brief's test (a) would still pass on a build that removes `latest_codex_weekly`, because its fixture has no Codex sessions and the plan gives the expected windows as all `None`; the writer left the test's text as it was, since the note's fix does not need it and the plan gives no fixture for it. The checker's recheck raised nothing on it.

The reworded sentence matches the code, so G1-1 is resolved. `usage_status` calls `read_windows`, which calls `latest_codex_weekly(paths["codex_sessions"])`. The `usage_report` call is the only other read in `usage_status`, and the brief removes it. The diff also adds the `:495` citation for `latest_codex_weekly`, but `read_windows` starts at `:464`, so the `:495` call sits inside it. I found no new note on the changed lines.

pass
