---
type: log
summary: Codex handoff 1 for phase 5 (deliverables) - the shared deliverables calls, pins and legacy fixtures Codex stops in codex/ before waves 3 to 6 remove the Lifecycle class, host takeover, index guards, index hash and legacy layout from common, with its start condition, checkable end and what stays.
phase: 5
---

# Codex handoff 1

Base: `b982c8d9` (phase 5 after wave 1; wave 2 is this file only). D = `docs/deliverables/d0001-release-3-cleanup`,
P = `D/phase-5/plan.md`. Every count and line below was re-measured there with `git grep -n` over `codex/`.
Rows are P → `## Waves`: row 4 "Remove the host takeover and the Lifecycle class" (wave 3), row 6 "Remove the
index guards" (wave 4), row 7 "Remove the index hash and the legacy layout" (wave 5), row 8 the sweep (wave 6).

## 1. Start condition

Codex runs these before it writes; if one fails it does not start and says so (P → `## Approach` → "Codex in step").

- Waves 1 and 2 have merged to `amc/d0001/phase-5`:
  `grep -L '^status: merged' docs/deliverables/d0001-release-3-cleanup/phase-5/wave-1/*.md docs/deliverables/d0001-release-3-cleanup/phase-5/wave-2/*.md`
  prints nothing.
- No Claude brief is building: `git worktree list` shows only the main checkout; `git branch --list
  'amc/d0001/brief/*'` is empty.
- `git status --porcelain` is empty.
- Codex records `git rev-parse HEAD` as its start (`<start>` below).
- Codex writes only in `codex/` and its own `docs/supporting/<work>/` folders.

## 2. The one checkable end

All of, at Codex's commit on `amc/d0001/phase-5`:

- C1 and C3 (section 5) return nothing.
- C2 and C4 return only lines Codex's plan names.
- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests` passes.
- `git status --porcelain` is empty.
- `git diff --stat <start>..HEAD -- common claude tools` is empty.

Wave 3 (rows 4 and 5) starts only then (P → `## Waves` → "Wave 3").

## 3. What common is after wave 1, and what waves 3 to 6 remove

Now, at this base (`common/scripts/amc_check.py`, CHK; `common/scripts/amc_context.py`, CTX):

- `check.start_deliverable(root, title, slug, idea)` (CHK `:819`) is the start: one commit,
  `intake: start deliverable <id>`, of `docs/deliverables.md`, `docs/supporting/handoff.md` and the deliverable's
  `supporting/intake.md` and `supporting/handoff.md`; no start journal, recovery or legacy hand-over. It returns
  `as_dict()`; it refuses with `ContextError`. It still takes the run lock through `Lifecycle(_Core(), root).locked()`
  (CHK `:835`) and, only when the host has a `deliverable_boundary` hook, refuses on its pending items (CHK `:850-853`).
- `Lifecycle` (CTX `:167`) keeps only `locked`, `boundary`, `start` (which calls `start_deliverable`), `decision` and
  `resolve_boundary`. `deliverable-recover` is gone.

What waves 3 to 6 remove (P → `## Approach` → "What goes", "No deliverable yet"):

- Row 4: `class Lifecycle`; the start's hook call, so a start calls no host hook; `context --boundary` and
  `deliverable-resolve`. `_Core()` is then used only in `set_host` (CHK `:124`).
- Row 6: `validate_deliverable_history`, `require_current_context` and the other index guards.
- Row 7: a context has only `id`, `title`, `slug`; no `layout`, `index_hash`, `pin` or `indexed`. `as_dict()` gives
  `id`, `title`, `slug`, `base`, `paths`, `run_root`. One layout, `docs/deliverables/<id>-<slug>/` with an index; no
  legacy `d0001` at `docs/`. `review_admission` always has `deliverable` (today only when indexed, CHK `:1000-1001`).
  Without `docs/deliverables.md` there is no deliverable yet: `context` prints `null`, status gives `deliverable` null,
  `deliverables` [] and `stage` `intake`; `approve`, `mark` and `review-admit` refuse "No deliverable yet: intake starts one".

What stays: `deliverable_context(root, ref, deliverable)` (CHK `:760`); `_Core` for `set_host`; `safe_path`,
`Context.base/paths/phase/branch/run_root`, `contexts`, `resolve`, `context_for_path`, `parse_index`, `render_index`,
`decision --project`, `deliverable_complete`; the intake's `rough_idea_hash` (`codex/scripts/amc_run.py:717` reads it).

## 4. Calls to stop

| Codex call now (`git grep -n` over `codex/`) | Removed by |
|---|---|
| `check.amc_context.Lifecycle(check._Core(), …).start(…)`: `codex/scripts/amc_run.py:712`; `codex/tests/test_deliverables.py:13` (`self.life`, used by `start` `:16` and `boundary` `:135`); `codex/tests/test_iteration.py:552`. Call `check.start_deliverable(root, title, slug, idea)` instead | row 4 |
| Codex's `deliverable_boundary` (`codex/scripts/amc_host.py:169`), read by `amc_run.py:663` and the shared start; pin `codex/tests/test_deliverables.py:137` ('pending intent'); `resolve_deliverable_boundary` (`amc_host.py:174`) | row 4 |
| `context --boundary`: `codex/scripts/amc_manage.py:448` (`host_boundary` `:443`, used by `transition` `:511`); `codex/tests/test_deliverables.py:217` | row 4 |
| `require_current_context`: `codex/scripts/amc_assets.py:21, 43`; `amc_review.py:663`; `amc_run.py:221, 660, 773`; `amc_sites.py:241`; `codex/tests/test_deliverables.py:165`, pin `:174` ('Deliverable context changed') | row 6 |
| a context's `.index_hash`, `.pin`, `.layout`: `codex/scripts/amc_assets.py:54`; `amc_host.py:142`; `amc_manage.py:176, 244, 339`; `amc_questions.py:140`; `amc_review_records.py:53`; `amc_review_session.py:433`; `amc_run.py:296, 662, 664, 666, 668, 713`; `amc_state.py:246, 249, 267`; `codex/tests/test_deliverables.py:49, 55, 56, 80, 91, 95, 138, 165, 166, 197, 209, 212, 246, 340`; `codex/tests/test_iteration.py:554` | row 7 |
| a context's `layout` or `index_hash` by key, outside C1 to C4: `codex/scripts/amc_host.py:147` (`getattr(ctx, key)` for `'layout'`), `:178`; `amc_run.py:113`; `amc_questions.py:142, 152` (scope `index_hash`) | row 7 |
| a deliverable without an index (the legacy `d0001`): C4's lines, fixtures in 10 test files (section 7) | row 7 |

`_Core()` stays in common for `set_host`; only its three `Lifecycle` calls above stop. Claude's
`claude/tests/test_takeover.py`, which ran Codex's `amc_manage.py transition`, was deleted in wave 1.

## 5. Counts

At `b982c8d9`, with `git grep -n` (lines) and `git grep -l` (files) over `codex` unless stated:

- C1: 43 in 12 files — `-E` `Lifecycle|_Core\(\)|require_current_context|'--boundary'|\.index_hash\b|\.pin\b|\.layout\b`
- C2: 43 in 7 files — `-E` `deliverable_boundary|resolve_deliverable_boundary|host_boundary|def transition|manage\.transition|'transition'`
- C3: 18 in 17 files — `-i -E` `index hash|deliverable-recover|deliverable-resolve`
- C4: 106 in 13 files — `-E` over `codex/scripts codex/tests`: `docs/(spec\.md|risks\.md|phase-|design/|supporting/(intake|reviews|gates|decisions)/?)|amc/phase-|amc/brief/phase|amc-runs/phase|"amc-runs" / f"phase`
- recover(: 22 in 5 files — `-E` `\.recover\(`
- index hash lines: 16 — `git grep -n -i 'index hash' -- codex`

C3's lines: the 16 "index hash" lines are `codex/GLOSSARY.md:17`; four agents (`codex/agents/amc-builder.md:63`,
`amc-checker.md:76`, `amc-scout.md:30`, `amc-writer.md:53`); ten skills (`codex/skills/{briefs,build,intake,merge,
plan,settings}/SKILL.md:28`, `pbbm/SKILL.md:41`, `spec/SKILL.md:33`, `status/SKILL.md:34`, `visuals/SKILL.md:37`);
`codex/templates/handoff.md:8`. The other two are `codex/README.md:235-236` (`deliverable-recover`,
`deliverable-resolve`); the paragraph `codex/README.md:233-238` also names `context [--boundary]`, journals and an
interrupted start, which no pattern finds.

C4 by file: `codex/scripts/amc_review.py` 2, `amc_review_session.py` 3, `amc_state.py` 4 (`:169-171, 178`);
`codex/tests/test_iteration.py` 14, `test_pbbm.py` 13, `test_questions.py` 8, `test_review_budget.py` 2,
`test_review_migration.py` 2, `test_review_policy.py` 4, `test_review_sessions.py` 8, `test_runtime.py` 24,
`test_shared_runtime.py` 18, `test_sites.py` 4.

## 6. What Codex drops

- Its side of the host takeover: its hooks `deliverable_boundary` and `resolve_deliverable_boundary`
  (`codex/scripts/amc_host.py:169-194`) and the transition item they report (`:153-160`, `amc-transition.json`);
  `amc_manage.py`'s `host_boundary` (`:443-460`) and `transition` (`:462`, parser `:602`); the `deliverable_boundary`
  read in `Controller.pin_context` (`amc_run.py:663`).
- In `Controller.recover` (`codex/scripts/amc_run.py:330-403`), only the host transition's
  `require_transition_finished` (`:331`) and its reader of `amc-transition.json`, `amc_state.py:230-237`. `codex/scripts`
  has no start journal. `amc_manage.py:142, 419, 465` also call `require_transition_finished`; Codex's plan judges them.
- What stays: run recovery (checkpoint, expired questions, workers, stale lock, dirty work), its call at
  `amc_run.py:753` and saved-answer replay. recover(: 22 in 5 files (section 5); pin
  `codex/tests/test_questions.py:320-329` (`test_answer_survives_crash_after_record_publication`).

Codex's plan judges the rest (P: "as its plan judges").

## 7. Pins and fixtures

- Pins of a stopped call: `codex/tests/test_deliverables.py:13` (`Lifecycle`), `:129` and `:137` (`deliverable_boundary`
  and 'pending intent', test `:131`), `:165` and `:174` ('Deliverable context changed', test `:157`), `:214-247` (the
  transition tests, `host_boundary` `:217, 233, 242`); `codex/tests/test_iteration.py:552-554`; `codex/tests/test_runtime.py`
  `transition` lines (C2: `:97-175, 398`); `codex/tests/test_review_migration.py`'s `'transition'` operation (C2).
- The legacy `d0001` (a deliverable with no index, records at `docs/`): the C4 lines in `codex/tests`, in 10 files
  (section 5's list less the three scripts). Codex moves them to one layout: `docs/deliverables/<id>-<slug>/` with an
  index (`docs/deliverables.md`), branches `amc/<id>/phase-<N>`, markers under `amc-runs/<id>/`.

## 8. What Codex hands back in `unsettled:`

- A count or line that differs from this file's.
- A part Codex cannot finish.
- Each Codex call it keeps that reads an entry's `layout` key or a missing index (a C4 line it keeps).

## 9. Order

Row 4 deletes `Lifecycle` and the boundary; rows 6 and 7 delete the guards, the hash and the legacy layout. Codex
tests against common as wave 2 leaves it (wave 1's code). If rows 6 or 7 later fail its suite, the spec's
Constraints apply: a blocker; the owner chooses a fix brief or a Codex handoff 2. Wave 1 already deleted
`claude/tests/test_takeover.py`, which ran Codex's `transition`.

Differences from the plan: none in the counts or P's table lines; C3's 18 counts `codex/README.md:235-236`, and
`:234`'s `context [--boundary]` is in no pattern; `amc_host.py:147, 178`, `amc_run.py:113` and `amc_questions.py:142,
152` read `layout` or `index_hash` by key outside C1 to C4; `amc_manage.py:142, 419, 465` also call
`require_transition_finished`; at this base the start still calls a host's `deliverable_boundary` (row 4 removes it).
