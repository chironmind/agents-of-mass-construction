---
type: brief
summary: Claude host script: drop usage by deliverable (B26) and the token report from status, keep only the three window meters; one `_epoch`, one Git call path, no unread `WINDOWS`.
phase: 6
wave: 1
model: sonnet
effort: high
depends_on: []
files: [claude/scripts/amc_host.py, claude/tests/test_usage.py]
test: "P=$HOME/Projects/amc-probes/take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status && mkdir -p $P && ( export TMPDIR=$P PYTHONDONTWRITEBYTECODE=1; python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && ! git grep -n -E '_session_deliverable|STAGE_MARK|deliverable d[0-9]' -- common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md | grep -v -E 'common/tests/test_deliverables.py:|claude/tests/test_usage.py:' && ! git grep -n -E '[^a-z_]tokens[^a-z_]|[Tt]oken use' -- claude/scripts/amc_host.py | grep -v 'Claude and Codex token use' && ! git grep -n -w WINDOWS -- claude/scripts/amc_host.py && ! git grep -n 'def _epoch' -- claude/scripts/amc_host.py; s=$?; rm -rf $P; exit $s )"
status: merged
---

# Take usage by deliverable and the token report out of the Claude host's status

## Task

In `claude/scripts/amc_host.py` (HOST) remove the split of usage by deliverable and make `usage_status` return only the
three window meters; in `claude/tests/test_usage.py` (TU) update and add the tests below. Rows 1 and 3 run in parallel
and share no file with this one; do not touch `common/`, the page or `codex/`.

## Context

Line numbers are at `33b02e1d` (this phase's base); recheck each with `git grep -n` before editing, as they move.
Every function keeps its name and signature unless said; no guard, fallback or recovery path is added. Delete code this
change leaves without a caller, with its imports, constants and comments.

- **Why.** The token report is about 5.4 s of the 6.0 s `status` takes with the Claude host (`usage_status` runs
  `usage_report` on every status). The `usage` command stays and runs only on request. The split by deliverable goes.
  The progress page (row 3) draws its meters from `usage.windows`, which `usage_status` keeps.
- **Goes (B26), HOST:**
  - `STAGE_MARK` and its two comment lines (`:131-133`); `_session_deliverable` (`:160-186`).
  - In `read_claude_messages` (`:231-272`): `moves`, `scope`, `deliverable`, `placed`, `counted`, `asked`, `before`, `calls`,
    the `answered` block, the subagent `elif not placed ...` branch, and the `deliverable` key of each message. What stays:
    `_session_stage` (`:136-157`) moving `stage` for a main transcript, dedupe by message id, the four token counts. Docstring:
    messages are dicts of time, stage, role, model and the token counts.
  - `usage_report` (`:379-418`): groups by `(stage, role, model)`, no `deliverable` key in a row or a lap entry; laps sorted
    by `(subject, lap)`; `format_usage` (`:420-448`): no `scoped`/`lead` id column, no deliverable in a lap line.
  - `_lap_sessions` (`:350-369`): still reads every deliverable's ledger (`core.amc_context.contexts(core.Source(root))`)
    and gives `{codex session id: (subject, lap)}`, no third item. Its own `lap-(\d+)\.md` stays (row 4 moves it).
  - `cmd_budget` (`:532-589`): the log record has no `deliverable`, and the call `core.deliverable_context(root)`
    (`:570`) goes. Old ledger lines keep their `deliverable` key; `_read_log` ignores it. The gate's behaviour (reads
    only the status-line snapshot, its own ledger and Codex's latest limit) is unchanged.
- **`usage_status(root, paths=None)`** (`:592-602`) returns `{"windows": {...}}` only: the windows as now through
  `read_windows`, whose Codex weekly reading (`latest_codex_weekly`, `:495`) stays; no `usage_report` call and no Claude
  transcript read. `usage` (the command, `cmd_usage` `:456-461`) keeps its full
  report. Module docstring: `usage_status(root)` is "the three usage windows for `status`" (`:18`); `:10` stays.
- **`_epoch`** (`:77-91`) goes. In its place HOST loads LINE's `_epoch` (`claude/scripts/amc_statusline.py:30-44`) by path
  with `importlib.util` (add `import importlib.util`), bound to the name `_epoch`, which its callers (`_weekly_limit`,
  `read_windows`, `_estimate`) keep using. LINE stays standalone and unchanged (it imports nothing from AMC). Check LINE
  has no import-time side effect before loading it.
- **`_main_root_time`** (`:372-376`) calls `core._git_run(root, ["log", "main", "--max-parents=0", "--format=%ct"])`
  (`# noqa: F821`) in place of `subprocess.run`; it returns the same value. Remove `import subprocess` if nothing else uses it
  (`:373` is the only use).
- **`WINDOWS`** (`:47`) goes: it is never read (`git grep -n -w WINDOWS -- common claude codex tools`: only HOST and the
  page's own JavaScript constant, `claude/templates/progress.html`, which stays for row 3).
- **Tests, TU.** Expected values are written here, not read off the code:
  - `StatusUsage` (`:69-77`): `usage == {"windows": {"claude_five_hour": None, "claude_weekly": None, "codex_weekly": None}}`
    (replaces the `tokens` and `codex` assertions); `status["next"] == "/amc:intake"` stays.
  - `DeliverableAttribution` (`:518-611`) goes. Move its helpers `CHECK`, `call`, `result`, `usage` into `UsageCommand`
    (`:152-`) if the new tests below need them; a test that exists only for removed code goes with it.
  - New (a): with `amc.read_claude_messages`, `amc.read_codex_sessions` and `amc.usage_report` patched to raise
    `AssertionError`, `core.project_status(dir)` (as in `StatusUsage`) gives those windows.
  - New (b): a stage call whose result prints `stage build deliverable d0002 phase 1` (the old marker text, from the
    removed test's fixture `:538-570`) gives, from `usage_report`, rows whose key sets are exactly `calls`, `stage`, `role`,
    `model`, `input`, `cache_write`, `cache_read`, `output` and `total`, with stage `build phase 1`; `usage`'s text header
    starts `f"{'stage':<16}{'role':<10}{'model':<24}"`. This test's result line is the one line that names the marker.
  - New (c): the fixture of `:588-610`, rebuilt under `UsageCommand` (two deliverable ledgers, laps `spec/lap-1.md` with
    `codex_session` T1 in d0001 and T2 in d0002, both committed, Codex sessions T1 and T2): `amc._lap_sessions(self.root)`
    gives `{"T1": ("spec", 1), "T2": ("spec", 1)}`; `usage --json`'s `codex.laps` entries have no `deliverable` key and
    give `[("spec", 1, "T1"), ("spec", 1, "T2")]` as `(subject, lap, session)`; budget's last log line has no `deliverable`.
  - New (d): `amc._epoch(1794000000) == 1794000000.0`, `amc._epoch("2026-11-02T15:00:00+00:00") == 1793631600.0`,
    `amc._epoch(True) is None`, `amc._epoch("soon") is None`, and `"def _epoch"` is not in HOST's text.
- **Last step, the leftover check** (after the suites; all searches are in `test`): `git grep -n -E
  '_session_deliverable|STAGE_MARK|deliverable d[0-9]' -- common claude tools AGENTS.md CLAUDE.md docs/templates
  docs/GLOSSARY.md` returns only `common/tests/test_deliverables.py:192` (the start's commit subject) and TU's new line
  (b)'s result text; `git grep -n -E '[^a-z_]tokens[^a-z_]|[Tt]oken use' -- claude/scripts/amc_host.py` only the `:10`
  docstring ("Claude and Codex token use"); `WINDOWS` and `def _epoch` none in HOST. Page hits of the same names
  (`.tokens`, `r.deliverable`, `l.deliverable`, `renderClaude`) belong to row 3. A hit anywhere else: do not fix it; list it in
  `unsettled:`. HOST's `lap-(\d+)` at `_lap_sessions` stays until row 4.
- **Codex unaffected.** Codex calls none of HOST's names (`codex/scripts/amc_host.py:56` defines its own `usage_status`;
  `git grep -n -E 'STAGE_MARK|_lap_sessions' -- codex`: none); running its suite is not part of this brief.

## Tests that pin this behaviour

- `claude/tests/test_usage.py` (in `files`): `StatusUsage` (the `usage` block of `status`), `UsageCommand`
  (`test_attribution_dedup_window_and_codex`, `:166`, `usage` rows and laps), `DeliverableAttribution` (the marker, the
  absent index, laps and the usage log by deliverable), `BudgetCommand` (the ledger record).
- Read and kept passing, not changed: `common/tests/test_amc_check.py:726` (no hook, `usage` is `None`),
  `claude/tests/test_amc_statusline.py` (LINE unchanged), the page tests in `claude/tests/test_host_layer.py` (row 3).

## New names

none (tests, in TU: `UsageCommand`'s new tests above; the name `_epoch` stays in HOST, now bound to LINE's function)
