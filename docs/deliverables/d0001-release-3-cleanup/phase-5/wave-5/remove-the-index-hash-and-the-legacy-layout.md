---
type: brief
summary: Remove the index hash (`index_hash`, `pin`, `layout`, `indexed`) and the legacy single-folder layout from the common context, check and Claude host scripts; with no index a project has no deliverable yet.
phase: 5
wave: 5
model: opus
effort: high
depends_on: [wave-1/make-the-deliverable-start-one-commit, wave-1/move-the-test-fixtures-to-the-folder-per-deliverable-layout, wave-2/write-codex-handoff-1, wave-3/remove-the-host-takeover-and-the-lifecycle-class, wave-4/remove-the-index-guards]
files: [common/scripts/amc_context.py, common/scripts/amc_check.py, claude/scripts/amc_host.py, common/tests/test_deliverables.py, common/tests/test_amc_check.py, claude/tests/test_usage.py]
test: "T=~/Projects/amc-probes/remove-the-index-hash-and-the-legacy-layout && mkdir -p $T && { TMPDIR=$T python3 -m unittest discover -s common/tests && TMPDIR=$T python3 -m unittest discover -s claude/tests && TMPDIR=$T python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && PYTHONDONTWRITEBYTECODE=1 TMPDIR=$T python3 -m unittest discover -s codex/tests; }; s=$?; rm -rf $T; exit $s"
status: merged
---

# Remove the index hash and the legacy layout

## Task

Make every deliverable a folder-per-deliverable one with no index hash: delete `Context.layout`, `index_hash`, `pin`, `as_dict`'s `indexed`, the digest, the implicit legacy `d0001` and each `index_hash` branch. A project without `docs/deliverables.md` then has no deliverable yet. Describe code by name: waves 1, 3 and 4 already removed code from these files, so recheck every line number with `git grep -n`.

## Context

- Spec: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions`, "No compatibility with earlier releases" and "Deliverables code". Plan: `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md` → `## Approach` ("What goes", "No deliverable yet", "Checks") and `### Wave 5`, row 7.
- The test folder `~/Projects/amc-probes/remove-the-index-hash-and-the-legacy-layout` is outside the worktree; `test` removes it last and keeps its exit status. Write nothing under `/tmp`.
- `common/scripts/amc_context.py`:
  - `Context(id, title, slug)` only: `base` is `docs/deliverables/<id>-<slug>`, `branch(n)` is `amc/<id>/phase-<n>`, `run_root` is `amc-runs/<id>`; no `pin`. `as_dict()` returns exactly `id`, `title`, `slug`, `base`, `paths`, `run_root` (the form Codex handoff 1 names).
  - `index(source)` returns the parsed value (or `None` with no index), no digest; drop `import hashlib`.
  - `parse_index` reads `id`, `title`, `slug` per entry and ignores other keys, so this repo's index (with `layout`) stays readable. Keep its remaining checks as wave 4 left them; add none.
  - `contexts(source)` is `[]` with no index, and builds `Context(id, title, slug)` from each entry. `resolve(source, deliverable=None)` returns `None` when `contexts` is empty and no `deliverable` is named; a named unknown id still raises `ContextError('Unknown deliverable: …')`. `context_for_path` keeps raising "Path does not belong to a known deliverable" on an empty list.
  - The start (`start_deliverable` in `common/scripts/amc_check.py`) writes each new entry as `{"id", "title", "slug"}`, never `layout`.
- `common/scripts/amc_check.py`:
  - Each `index_hash` branch becomes unconditional: `review_admission` always returns `deliverable` (`src.context.id`); `cmd_review`'s inactive-deliverable check (if wave 4 left a line) is gone; `cmd_approve`'s two "must belong to the active deliverable" checks run for every project; `cmd_mark` records `data['deliverable'] = context.id` (not `pin`); `cmd_lock take` records `deliverable: context.id`; `cmd_stage` prints ` deliverable <id>` when a deliverable exists, nothing when none.
  - New `active_context(root)`: returns `deliverable_context(root)` or raises `CheckError('No deliverable yet: intake starts one')`. `cmd_approve`, `cmd_mark` and `review_admission` use it. `cmd_lock take` and `cmd_stage` record or print no deliverable when `deliverable_context(root)` is `None`.
  - `cmd_context` prints `null` (`json.dumps(None)`) with no deliverable. `cmd_decision` writes to `amc_context.PROJECT_DECISIONS` (the `--project` folder) when there is no deliverable. `_owner_answer`'s `decision_roots` loses the legacy `docs/supporting/decisions/`.
  - `review_location`'s regex takes only `docs/deliverables/<folder>/supporting/reviews` (drop the optional group). With no deliverable it fails first, as "Path does not belong to a known deliverable" or "Review output must stay in the shared subject ledger".
  - `project_status` with no deliverable: `deliverable` `None`, `deliverables` `[]`, `stage` `intake`, spec/risks/reviews/phases empty, no write and no `docs/deliverables.md`. `deliverable_states` returns `[]` with no index. `compact_status` takes `deliverable` as it is and adds no `handoff` when there is none. Fix the docstrings that say "legacy" (near `Source`/`review_admission` and the module head).
- `claude/scripts/amc_host.py`: `_lap_sessions` keys each ledger by `c.id`, with no `c.index_hash` test and no legacy ledger in its `except`; keep the `try`/`except (CheckError, ValueError)` and make the fallback an empty list (an unreadable index must not break usage; this adds no guard). Its docstring loses "None in a project without an index". `cmd_budget` records `deliverable` when `core.deliverable_context(root)` is not `None`, else omits it.
- Not changed here (rows 5 and 8): `claude/templates/progress.html` reads `dv.indexed` until row 8 rewrites it; no test pins that, so the panel stays hidden in between.
- Tests, with expected values written out:
  - `common/tests/test_amc_check.py`, `claude/tests/test_usage.py`: `"layout": "nested"` (and `"legacy"`) leaves each fixture entry (row 2's helper, `DeliverableAttribution`).
  - `common/tests/test_deliverables.py`: drop `layout` from entries and any `.layout`, `.pin`, `.index_hash` or `legacy` use left after waves 1, 4 and 6 (`git grep -n -E "layout|pin|index_hash|legacy"`); fix its docstring's "legacy records".
  - New (a): in a fresh git repository `context` prints `null`; status has `deliverable` `None`, `deliverables` `[]`, `stage` `intake`; `git status --porcelain` is unchanged by both and `docs/deliverables.md` does not exist; `decision` prints a path matching `^docs/supporting/project-decisions/\d{8}T\d{6}Z-x\.md$`; `mark 1 a building` and `review-admit --subject spec --lap 1` exit 1 with "No deliverable yet".
  - New (b): after a start of `First`/`first`, `set(deliverable_context(root).as_dict()) == {'id','title','slug','base','paths','run_root'}` and the index's entry is `{"id": "d0001", "title": "First", "slug": "first"}`.
  - New (c): with committed approved `docs/spec.md` and `docs/phase-1/closeout.md` and no index, status `deliverable` is `None`; a start of `Next`/`next` gives `d0001` at `docs/deliverables/d0001-next`; `docs/spec.md` is unchanged.
  - `claude/tests/test_usage.py` keeps asserting `cmd_budget`'s record names `deliverable` `d0002` and that laps are keyed by `d0002`.
- Codex: its handoff 1 already stopped its calls to these names. If a Codex test fails, do not edit `codex/`; list it by name in `unsettled:` (spec → `## Constraints`: a blocker for the owner).
- Last step, after the suites: over this brief's own files, `git grep -n -i -E 'index_hash|index hash|\.pin\b|\.layout\b|'layout'|"layout"|\blegacy\b|unindexed|dv\.indexed|'indexed'|Lifecycle|_Core\(\)'` returns only `module.core = _Core()` in `amc_check.py` (`set_host`) and the new tests above that name a removed thing to show it gone; `git grep -n -E 'docs/(spec\.md|risks\.md|phase-|design/|supporting/(intake|reviews|gates|decisions)/?)|amc/phase-|amc-runs/phase'` over the same files returns only the legacy-shaped inputs of new test (c). Any hit in a file outside `files` goes in `unsettled:`.
- Add no guard, recovery path or fallback beyond these.

## Tests that pin this behaviour

- `common/tests/test_amc_check.py`: `GitRepo` and its subclasses (`ReviewCommand`, `ApproveCommand`, `MarkCommand`, `LockCommand`, `StageCommand`, `StatusCommand`) pin the index-hash branches and the `deliverable` fields; `test_a_removed_command_and_option_are_refused` wants `context` to print an `id` (needs an index in its fixture, row 2's helper).
- `common/tests/test_deliverables.py`: nested-layout, approval, continuation-guidance, handoff and stale-branch tests pin `layout`, `pin`, `index_hash` and the start's entry shape.
- `claude/tests/test_usage.py`: `UsageCommand` (`cmd_budget`'s `deliverable`) and `DeliverableAttribution` (`_lap_sessions` with a legacy entry).
- `claude/tests/test_host_layer.py:111, 123, 134, 190` and `common/tests/test_common_layer.py:67` name `index_hash`, "legacy" or `.indexed` in texts; row 8 changes them, and they must pass here unchanged (this brief edits no text).
- `codex/tests`: read-only; the suite must pass.

## New names

- `active_context(root)` in `common/scripts/amc_check.py`: returns the active `Context` or raises `CheckError('No deliverable yet: intake starts one')`; used by `approve`, `mark` and `review_admission`.
