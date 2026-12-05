---
type: log
summary: Codex handoff 1 for phase 6 (scripts) - what rows 1 and 4 changed inside the common names Codex calls (known-issue decision, lap-file pattern, one run-lock writer, git errors, compact status without the usage hook), Codex's matching parts, its start condition and checkable end.
phase: 6
---

# Codex handoff 1

Base: `fce0cf19` (`git rev-parse HEAD` at this writing, phase 6 after waves 1 and 2; wave 3 is this file only).
D = `docs/deliverables/d0001-release-3-cleanup`, P = `D/phase-6/plan.md`. Every count and line below was re-measured
there with `git grep -n -E` over `codex/` (and `sed -n` and `grep -n` over `common/`). Rows are P → `## Waves`: row 1
"Merge the duplicated readers in the common checks" (wave 1), row 4 "Trim the compact status and the stage marker" (wave 2).
CHK = `common/scripts/amc_check.py`.

## 1. Start condition

Codex runs these before it writes; if one fails it does not start and says so (P → `## Approach` → "Codex in step").

- Waves 1 to 3 have merged to `amc/d0001/phase-6`:
  `grep -L '^status: merged' docs/deliverables/d0001-release-3-cleanup/phase-6/wave-{1,2,3}/*.md` prints nothing.
- No Claude brief is building: `git worktree list` shows only the main checkout; `git branch --list
  'amc/d0001/brief/*'` is empty (a branch under `amc/d0001/brief/` is a brief in progress).
- `git status --porcelain` is empty.
- Codex records `git rev-parse HEAD` as its start (`<start>` below).
- Codex writes only in `codex/` and its own `docs/supporting/<work>/` folders.

## 2. The one checkable end

All of, at Codex's commit on `amc/d0001/phase-6`:

- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests` passes (`TMPDIR` under
  `~/Projects/amc-probes/<dir>`, removed after).
- `git status --porcelain` is empty.
- `git diff --stat <start>..HEAD -- common claude tools` is empty.

No Claude brief follows: the phase merges once Codex's change is committed and every suite passes.

## 3. What common is after waves 1 and 2

This phase removes nothing Codex calls. Each name below is kept, with its signature, return shape and messages
(CHK line numbers measured now):

- `check.issue_provenance(root, base="main")` (`:469`): `(name, problems)` as before; `check.review_admission`
  (`:1022`), `check.start_deliverable(root, title, slug, idea)` (`:860`, refusal texts kept), `check.review_location`
  (`:936`), `core.read_open_findings` (`:587`), `core.APPENDIX` (`:584`), `check._reviews(src, prefix)` (`:1049`,
  `{subject: {laps, verdict}}`), `check._git_run` (`:137`), `check._git` (`:348`), `check._git_ok` (`:788`).

What changed inside them or beside them:

- `known_issues` items gain `decision` (the path, backticks stripped; `""` in the fallback form for a line that is not
  six parts). `when` ends at the fifth part, without " — decision: <path>" (`_issue_parts` `:457`, `_known_issues`
  `:1194`; a line needs six parts, date first, the last starting `decision: `). `issue_provenance` is unchanged.
- `_reviews` counts only `lap-([1-9][0-9]*)\.md`, the one `LAP_FILE` (`:929`, used by `review_location` `:937` and the lap
  paths `:991`): `lap-0.md` and `lap-01.md` no longer count as laps.
- The run lock `<common dir>/amc-run.lock` (`RUN_LOCK` `:827`) is written by one `_take_run_lock(root, what, context=None,
  unlink_on_error=False)` (`:830`) as `{"time", "what"[, "deliverable"]}`. The start's record was `{"what", "pid"}`.
  `lock take` (`cmd_lock`) and the start both call it. A held lock raises `FileExistsError`.
- `start_deliverable` calls `_git` (not `_git_run`) for its branch, status and Git-operation checks; a `CheckError`
  from it is raised as `ContextError` with the text `git <args>: <stderr>`.
- Compact `status` (`compact_status` `:1259`): `deliverable` is `{id, title}` or `None`; `deliverables` rows are
  `{id, title, complete}`; every other key is kept; the full status (progress page, audits) is unchanged. `status
  --compact` calls no `usage_status` hook, so its `usage` is `None`. `project_status(root, activity="", usage=True)`
  (`:1218`) gains the keyword `usage`; the default `usage=True` keeps `usage` from the host's own hook, so Codex's
  calls, which pass `root` alone, are unchanged (all 21).
- `stage` prints `stage <name>[ phase <N>]` and names no deliverable (`cmd_stage` `:1398`).

## 4. Calls to stop

no call to stop: no row removes or renames a name Codex calls. The table lists Codex's calls with what rows 1 and 4
changed inside each (item 3 of section 3); each keeps its signature, return shape and messages.

| Codex call (`git grep -n -E` over `codex/`) | Changed inside by |
|---|---|
| `check.issue_provenance(root)`: `codex/tests/test_iteration.py:242-262` | none (the `decision` field is on `known_issues` items, not on its result) |
| `core.read_open_findings`, `core.APPENDIX`: `codex/scripts/amc_review_records.py:27, 28, 36` (wrapper read by `amc_review.py:336, 346`, `amc_review_session.py:401, 415`) | none |
| `core.review_location`: `codex/scripts/amc_review.py:197, 241, 371`, `codex/scripts/amc_review_records.py:49`; `codex/tests/test_review_policy.py:242, 246` | row 1: one `LAP_FILE`; `lap-0.md` and `lap-01.md` no longer match |
| `check.review_admission`: `codex/scripts/amc_review.py:679`, `codex/scripts/amc_review_session.py:243, 597`; `codex/tests/test_review_sessions.py:176, 205` | row 1: the same lap pattern |
| `check._reviews`: `codex/scripts/amc_sites.py:113` | row 1: counts only `lap-([1-9][0-9]*)\.md` |
| `check.start_deliverable`: `codex/scripts/amc_review_session.py:584`, `codex/scripts/amc_run.py:751`; `codex/tests/test_deliverables.py:20, 240`, `codex/tests/test_runtime.py:48` | row 1: its run-lock record is `{"time", "what"}` and its git failures are `ContextError("git <args>: <stderr>")` |
| `check._git_run`, `_git`, `_git_ok`: `codex/tests/test_iteration.py:43-44`; `codex/tests/test_shared_runtime.py:69, 71` | none |
| `check.project_status(root)`: `codex/scripts/amc_run.py:709, 817, 884, 922`; `codex/tests/test_runtime.py:334` (`['usage']`); 16 more in `codex/tests/test_deliverables.py`, `test_iteration.py`, `test_pbbm.py` (21 in all) | row 4: gains `usage=True`; the default keeps `usage` |
| `core.cmd_status(args)`: `codex/scripts/amc_host.py:84` (Codex's `status`) | row 4: `--compact` passes `usage=False`, so no `usage_status` hook call |
| texts naming compact keys: `codex/skills/status/SKILL.md` → "AMC status" (`:18`); `codex/reference/host-codex.md` → "Progress page" (`:378`); `codex/templates/project-agents.md` → "Built with AMC" (`:15`); `codex/README.md` → "Records and checks" (`:129`), "Repeated deliverables" (`:196`) | row 4: `deliverable` `{id, title}`, `deliverables` rows `{id, title, complete}`, `usage` `None` |

These lines are the measure of this base (`git grep -n -E 'start_deliverable|review_admission|review_location' --
codex`), re-read call by call after waves 1 and 2 merged. Differences from the plan's table are in section 9.

## 5. Counts

At `fce0cf19`, `git grep -n -E` over `codex/`:

- table lines: 16 — `start_deliverable|review_admission|review_location`
- project_status calls: 21 — `project_status\(`, all with `root` alone (`amc_run.py` 4; `test_deliverables.py` 6;
  `test_iteration.py` 6; `test_pbbm.py` 4; `test_runtime.py` 1)
- none-pattern lines: 0 — `check> stage|STAGE_MARK|_lap_sessions|LAP_FILE|lap-\(\\d`. Codex calls no `cmd_stage`, reads
  no `STAGE_MARK`, uses no lap-file pattern (`amc_run.py:295` builds its own stage label), so row 4's additions need
  nothing from it.

The plan gives no other counts.

## 6. What Codex drops

Codex's matching parts, for its own plan to judge (spec → `## Decisions`, "Token report on demand", "Codex in step"):

- Its status usage block: `codex/scripts/amc_host.py:56-58` (`usage_status`) → `amc_usage.summary`
  (`codex/scripts/amc_usage.py:317-326`; `coverage` `:329-333`), the token totals on each status. Common's compact
  status no longer calls the hook; the full status still does.
- Its split by deliverable: `amc_usage.py:70, 75, 241` (`'deliverable':deliverable_id(root)` on registrations and
  sessions; `amc_state.py:173` `deliverable_id`).
- Its own repeated readers and run-lock writes: `codex/scripts/amc_manage.py:142-145` (the settings migration writes the
  lock as plain text), `codex/scripts/amc_run.py:467, 510` (the lock as `{"what", "pid"}`); `amc_run.py:332` and `:876` also
  name the lock's file; the shared writer is `_take_run_lock` (item 3).
- Its compact readers (section 4's texts).

## 7. Pins and fixtures

- The Codex tests that pin them: `codex/tests/test_runtime.py:329-335` (`test_status_uses_cached_bounded_summary`,
  the status usage block, `project_status(self.root)['usage']`), `codex/tests/test_iteration.py:242-262` (the known
  issues' provenance), and the pins in section 4's table.
- Legacy fixtures: none other named in the plan.

## 8. What Codex hands back in `unsettled:`

- By name, each Codex test it changed, and each that fails against `common` as waves 1 and 2 leave it.
- A count or line that differs from this file's.
- A part Codex cannot finish.
- A failure needing a change in `common/`, `claude/` or `tools/` is a blocker for the owner, who chooses a fix brief or
  Codex's adaptation from a handoff (spec → `## Constraints`); the plan has no wave for a fix brief after Codex.

## 9. Order

Codex starts when waves 1 to 3 have merged; no Claude brief follows its change. It tests against common as waves 1 and 2
leave it; nothing in this phase removes a name it calls.

Differences from the plan: the plan lists `codex/scripts/amc_review_session.py:584` under `review_admission`; it is
`start_deliverable` (`:597` and `:243` are `review_admission`). The plan's table omits `codex/tests/test_deliverables.py:240`
(`patch.object(check, 'start_deliverable', ...)`) and `codex/tests/test_review_sessions.py:205`
(`patch.object(check, 'review_admission', ...)`). The plan gives `amc_usage.py:318-326` for the summary; measured now
`:317-326` (`coverage` `:329-333`). The plan's `project_status` row names 5 lines; all 21 calls are listed in section 5 by file.
