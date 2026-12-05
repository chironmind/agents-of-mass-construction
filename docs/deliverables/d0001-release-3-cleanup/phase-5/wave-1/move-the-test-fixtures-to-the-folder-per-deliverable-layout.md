---
type: brief
summary: Move the fixtures of test_amc_check.py and test_usage.py to a one-entry deliverables index and docs/deliverables/d0001-<slug>/, so they stay valid when the legacy layout goes.
phase: 5
wave: 1
model: sonnet
effort: high
depends_on: []
files: [common/tests/test_amc_check.py, claude/tests/test_usage.py]
test: 'D=$HOME/Projects/amc-probes/move-the-test-fixtures-to-the-folder-per-deliverable-layout; mkdir -p $D && ( TMPDIR=$D python3 -m unittest discover -s common/tests && TMPDIR=$D python3 -m unittest discover -s claude/tests && TMPDIR=$D python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && git grep -n -E "docs/(spec\.md|risks\.md|phase-|design/|supporting/(intake|reviews|gates|decisions)/?)|amc/phase-|amc/brief/phase|amc-runs/phase" -- claude/tests/test_usage.py | grep -v -E "amc/brief/phase-1/c|[\"]amc/phase-1[\"]" | ( ! grep . ) ); rc=$?; rm -rf $D; exit $rc'
status: merged
---

# Move the test fixtures to the folder-per-deliverable layout

## Task

Rewrite the fixtures of the two test files so every path they write sits under one indexed deliverable, `docs/deliverables/d0001-<slug>/`, with `docs/deliverables.md` naming it. Fixtures only: no behavioural assertion changes, no code under `common/scripts` or `claude/scripts` changes. The tests must pass against the code as it is now (legacy layout still there) and keep passing when a later brief removes the legacy layout.

## Context

Line numbers are at `2d72a935`; recheck with `git grep -n` before editing.

- Why: later briefs remove the index hash and the legacy layout, so a project with no index has no deliverable. The tests today run in legacy layout (`docs/spec.md`, `docs/phase-N/`, `docs/supporting/{intake,reviews,decisions}/`). Under an index the code resolves `base = docs/deliverables/<id>-<slug>`, branch `amc/<id>/phase-<N>`, markers `.git/amc-runs/<id>/phase-<N>/<slug>.json` (`common/scripts/amc_check.py:1192` for the handoff path, `:1228` the guard that rejects a path outside the base).
- `docs/deliverables.md` is written as literal text (never via `render_index`), exactly:
  frontmatter `type: deliverables`, `summary: <any one line>`, then a fenced block `amc-deliverables` holding
  `{"version": 1, "active": "d0001", "entries": [{"id": "d0001", "title": "Fixture", "layout": "nested", "slug": "fixture"}]}`.
  Plus `D1/supporting/intake.md` (frontmatter `type: intake`, `summary: i`, `status: open`; `contexts` wants one per nested entry, `common/scripts/amc_context.py:143-145`). D1 = `docs/deliverables/d0001-fixture`. Use `test_usage.py:624-646`'s block format for the index.
- `"layout": "nested"` stays in this brief; a later brief drops it.

### `common/tests/test_amc_check.py`

- Add a module helper (e.g. `write_index(test)`) that writes the two files above through `self.write`; `GitRepo.setUp` (`:303-312`) calls it before its base commit, so every `GitRepo` subclass has the index.
- Every path the S5 search finds moves under D1 (`git grep -n -E "docs/(spec\.md|risks\.md|phase-|design/|supporting/(intake|reviews|gates|decisions)/?)|amc/phase-|amc/brief/phase|amc-runs/phase|\"amc-runs\" / f\"phase" -- common/tests/test_amc_check.py`, 74 lines in `:117-1358`): `docs/spec.md` → `D1/spec.md`, `docs/phase-1/...` → `D1/phase-1/...`, `docs/supporting/reviews/...` and `/decisions/...` and `/intake.md` → `D1/supporting/...`, `docs/risks.md` → `D1/risks.md`, `docs/design/` → `D1/design/`, branch `amc/phase-1` → `amc/d0001/phase-1`, marker `.git/amc-runs/phase-N` → `.git/amc-runs/d0001/phase-N` (`:1181`). Change every expected value that spells such a path (e.g. `:1028`'s regex becomes `^docs/deliverables/d0001-fixture/supporting/decisions/\d{8}T\d{6}Z-fixture\.md$`; `:1343`, `:1353` FAIL lines). Prose that only mentions a path in a prompt string (`"Review docs/spec.md.\n"`, `:352, 534, 782...`) moves with its expected-text twins so test and expectation agree; where the code reads the path (the lap's `file` field, `:324, 326`), move it too.
- `ApproveCommand` (`:934-1007`): paths S5 misses, which the guard at CHK `:1228` rejects outside D1, move under D1: `plan.md`, `draft.md`, `done.md`, `rev.md`, `missing.md`, `glossary.md`, `log.md`, `gone.md`, `a.md`, `b.md`, `c.md` (`:954-1007`; the list at `:983` too). `body.txt` stays.
- Admission JSON at `:819, 844, 886` gains `"deliverable": "d0001"` (CHK `:947` reads it under an index).
- `StatusCommand` (`:594-775`; a `TempDir`, no index): the walk, open-intake and compact tests call the helper before their first record (`:631, 684, 704`); earlier steps in those tests keep no index. The compact test's handoff and its expected path (`:704-706`, not S5's) become `D1/supporting/handoff.md` (CHK `:1192`).
- Stay as they are: every behavioural assertion, and the names `amc`, `FIXTURE`, `SPEC`, `run` that `common/tests/test_deliverables.py` imports from this file.

### `claude/tests/test_usage.py`

- `UsageCommand` (`:153`+): its `setUp` (or the test) writes the helper's two files as literal text in `self.root`; the lap at `:166-167` goes to `D1/supporting/reviews/phase-1/wave-1/x/lap-2.md`. Expected values unchanged. `UsageFixture` and `GitRepo` here (`:55-86`) are separate classes from the common file's; do not import across suites.
- `DeliverableAttribution` (`:624-646`): the legacy entry becomes `{"id": "d0001", "title": "First", "layout": "nested", "slug": "first"}`; the lap that was at `docs/supporting/reviews/spec/lap-1.md` (`:630`) moves under `docs/deliverables/d0001-first/supporting/reviews/spec/lap-1.md`; add `docs/deliverables/d0001-first/supporting/intake.md` (same text as the d0002 one). Expected `laps` stay `[("d0001","spec",1,"T1"),("d0002","spec",1,"T2")]`.
- The `Boundary` lines (branches `amc/brief/phase-1/c`, `amc/phase-1`; three lines, matched by content in the `test`, not by line number) stay: a later brief deletes `Boundary`.

### Done when

- S5 over both files finds only the `Boundary` lines in `test_usage.py`.
- Replay (builder's check, not in `test`): copy both files to a folder under `docs/supporting/temp/<name>/`, set `GIT_CEILING_DIRECTORIES` there, and run the unmodified copies at HEAD's code; before this brief 29 of 98 tests (26 of `GitRepo`'s 46) and 2 of 27 fail with the index alone. After it: 0. Remove that folder.
- Leftover check: the `test` ends with S5 over `test_usage.py`; run the same over `common/tests/test_amc_check.py` by hand: it returns nothing.
- Run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests` (read-only for `codex/`) at the end; it must pass: no Codex test imports these files.
- `TMPDIR` for every suite is `~/Projects/amc-probes/move-the-test-fixtures-to-the-folder-per-deliverable-layout/`, outside the worktree and `/tmp`; the `test` removes it last, keeping the exit status.

## Tests that pin this behaviour

- `common/tests/test_amc_check.py`: its own fixtures; `:546-556` wants `context` to print an `id` (still true under an index).
- `claude/tests/test_usage.py`: its own fixtures (`UsageCommand`, `DeliverableAttribution`).
- `common/tests/test_deliverables.py` imports `amc`, `FIXTURE`, `SPEC`, `run` from `test_amc_check.py`; it is row 1's file, not changed here. Its `:209` writes `docs/spec.md` for a legacy test row 1 deletes.

## New names

- A module helper in `common/tests/test_amc_check.py` that writes `docs/deliverables.md` and `D1/supporting/intake.md` into a test's temp repo (name the builder's choice).
- The same two writes inline or as a method in `claude/tests/test_usage.py` (builder's choice; no cross-suite import).
