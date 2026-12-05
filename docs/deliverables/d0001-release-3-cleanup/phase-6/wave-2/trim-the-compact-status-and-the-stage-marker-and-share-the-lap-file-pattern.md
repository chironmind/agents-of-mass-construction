---
type: brief
summary: Trim the compact status to deliverable {id, title} and deliverables {id, title, complete}, skip the usage hook for compact status, make stage name no deliverable, and put the Claude host's lap reader on the shared LAP_FILE pattern.
phase: 6
wave: 2
model: sonnet
effort: high
depends_on: [wave-1/merge-the-duplicated-readers-in-the-common-checks, wave-1/take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status]
files: [common/scripts/amc_check.py, common/tests/test_amc_check.py, common/tests/test_deliverables.py, claude/scripts/amc_host.py, claude/tests/test_usage.py]
test: "P=$HOME/Projects/amc-probes/trim-the-compact-status-and-the-stage-marker-and-share-the-lap-file-pattern; mkdir -p $P && export TMPDIR=$P && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests && ! git grep -n -E '[(].scope.,[)]|next_deliverable.[)] if k in status|deliverable [{]context[.]id[}]|lap-[(].d[+][)]' -- common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md; s=$?; rm -rf $P; exit $s"
status: merged
---

# Trim the compact status and the stage marker, and share the lap-file pattern

## Task

In the common checks, trim `status --compact`, give `project_status` a `usage` switch that compact turns off, and make `stage` name no deliverable. In the Claude host, read lap files with the shared `LAP_FILE`.

## Context

CHK = `common/scripts/amc_check.py`, HOST = `claude/scripts/amc_host.py`, TC = `common/tests/test_amc_check.py`, TD = `common/tests/test_deliverables.py`, TU = `claude/tests/test_usage.py`. You start after wave 1 merged: line numbers below are from before it, in CHK, HOST, TC, TD and TU, so find each part by name. Rows 1 and 2 changed CHK, TC, TD, HOST and TU; read the file as it is now, keep their edits, and rebuild no line of theirs.

**1. `compact_status(status, root)`** (CHK, near `:1201-1217`; B10's approved design). Its result:
- `deliverable` is `{"id", "title"}` or `None` (today it is `status["deliverable"]`, the whole `context.as_dict()` with its paths). `deliverables` is one `{"id", "title", "complete"}` per entry of `status["deliverables"]` (today whole entries).
- `handoff`, when the file exists, is `status["deliverable"]["paths"]["handoff"]`; call no `deliverable_context` in it. Keep the `(Path(root) / path).is_file()` test. `compact_status` keeps its signature.
- Every other key stays as is: `project`, `generated_at`, `branch`, `stage`, `next`, `active_phase`, `spec`, `next_deliverable`, `current_wave`, `briefs_merged`, `briefs_total`, `known_issues`, `awaiting`.
- Tidy-ups: the `("scope",)` line goes (`status` has no `scope` key). The `if k in status` guards go: `project_status` always sets `deliverable`, `deliverables` and `next_deliverable` (CHK `:1185, 1188`).
- The full status stays whole: the progress page and audits read it.
- The `--compact` help (CHK `:1439`) reads: "the current stage, wave, deliverable ids and titles, and handoff path only".
- Size, for your check, with an active wave, 3,147 to 1,468 bytes in a replay; not a test.

**2. `cmd_stage`** (CHK `:1339-1352`) prints `stage <name>` plus ` phase <N>` when the stage needs one, and names no deliverable: drop `deliverable_context` and `deliverable {context.id}`. Only HOST's `STAGE_MARK` read that part, and row 2 removed it.

**3. Compact without the usage hook** (B10's item 3). `project_status(root, activity="", usage=True)`: with `usage` false, do not call the `usage_status` hook (CHK `:1193-1197`) and set `usage` to `None`, as with no hook. `cmd_status` (CHK `:1220-1224`) passes `usage=not args.compact`. Codex calls `project_status(root)` alone and its default keeps `usage`; do not rename or reorder the existing parameters.

**4. HOST `_lap_sessions`** (`:351-369` before wave 1; find it by name). Replace its own `re.fullmatch(r"lap-(\d+)\.md", path.name)` with `re.fullmatch(core.LAP_FILE, path.name)  # noqa: F821` (`core` is the live view of CHK; row 1 added `LAP_FILE`, `lap-([1-9][0-9]*)\.md`; `re.fullmatch` takes a string or compiled pattern); take the lap from its group 1. The `base.rglob("lap-*.md")` listing stays. Lap files `lap-0.md` and `lap-01.md` no longer count.

**Tests** (values written out). Re-find each by name:
- TC `test_compact_status_is_the_current_work_only` (`:711-723`): before an index, `s["deliverable"] is None` and `s["deliverables"] == []`; after `write_index(self)` and the handoff, `s["deliverable"] == {"id": "d0001", "title": "Fixture"}`, `s["deliverables"] == [{"id": "d0001", "title": "Fixture", "complete": False}]` and `s["handoff"] == f"{D1}/supporting/handoff.md"`.
- TD `test_review_status_and_compact_handoff_follow_selected_deliverable` (`:136-147`) gains: the compact form's `deliverable == {"id": "d0002", "title": "Second"}` and `deliverables == [{"id": "d0001", "title": "First", "complete": True}, {"id": "d0002", "title": "Second", "complete": False}]`, while `current["deliverable"]["paths"]["handoff"] == b.paths["handoff"]` (the full form whole). Its existing `compact_status(...)['handoff']` assertion passes unchanged.
- TC `StageCommand` (`:1182-1194`) gains: after `write_index(self)`, `run("stage", "build", "--phase", "2", "--root", self.dir) == (0, "stage build phase 2\n")` (the module's `run` lambda is shadowed in that test; call `globals()["run"]` as it does).
- TC `HostHooks` (`:1130-1180`; B10's T4): its host script text gains `USAGE = []` and `def usage_status(root): USAGE.append(str(root)); return {"windows": {}}`. A new test: `status --root <dir> --compact` leaves `amc.HOST_MODULE.USAGE == []`; then `status --root <dir>` prints `usage == {"windows": {}}` with `len(amc.HOST_MODULE.USAGE) == 1`.
- TU, beside row 2's rebuilt lap test under `UsageCommand` (find it by its two ledgers `T1` and `T2`, `spec/lap-1.md`): in that fixture the d0002 ledger gains `spec/lap-0.md` and `spec/lap-01.md`, with `codex_session` `T5` and `T6`. Then `amc._lap_sessions(self.root) == {"T1": ("spec", 1), "T2": ("spec", 1)}`. Row 2 left `_lap_sessions` returning `(subject, lap)`; if it does not, say so in `unsettled:`.
- Pass unchanged, and keep passing: TC no-hook test (`usage` `None`) and TC `next` assertion in `HostHooks`.

**Checks.** `test` runs the spec's five checks and the Codex suite with `TMPDIR` under `~/Projects/amc-probes/` (outside the worktree; the folder is removed last, keeping the exit status). It ends with the leftover check: the `git grep` finds none of the removed names in `common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md` (its `.` stands for a quote or backslash). Your new tests must not match it. A hit outside your files goes in `unsettled:`. Add no guard, recovery path or fallback. Do not change `codex/`.

## Tests that pin this behaviour

- `common/tests/test_amc_check.py`: `test_compact_status_is_the_current_work_only` (compact keys), the no-hook usage test (`usage` `None`), `HostHooks` (compact `next`, host calls), `StageCommand` (the marker text).
- `common/tests/test_deliverables.py`: `test_review_status_and_compact_handoff_follow_selected_deliverable` (compact `handoff`, full form).
- `claude/tests/test_usage.py`: `UsageCommand` lap tests (laps from lap files by `_lap_sessions`, through `usage --json`, ledger lap names). No test names `_lap_sessions`.
- Read, unchanged: `claude/tests/test_host_layer.py` (the page reads the full status), `claude/tests/test_amc_statusline.py`; Codex tests in `codex/tests` call `project_status(root)` and `status --compact` and must still pass.

## New names

- `project_status`'s keyword `usage=True` (CHK): false skips the `usage_status` hook and gives `usage` `None`.
- TC `HostHooks` test hooks `USAGE` and `usage_status` (in the fixture host's script text) and one new test of compact status calling no usage hook.
- A TU test of `_lap_sessions` ignoring `lap-0.md` and `lap-01.md`, and a TC `StageCommand` assertion.
