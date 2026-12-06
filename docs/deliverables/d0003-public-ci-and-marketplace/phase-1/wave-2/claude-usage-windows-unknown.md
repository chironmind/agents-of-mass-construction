---
type: brief
summary: Remove the Claude status-line script and snapshot reading; the Claude edition's budget reports Claude's two usage windows as unknown and status shows only codex_weekly.
phase: 1
wave: 2
model: sonnet
effort: medium
depends_on: [wave-1/test-temp-folder-in-project]
files: [claude/scripts/amc_host.py, claude/scripts/amc_statusline.py, claude/tests/test_amc_statusline.py, claude/tests/test_usage.py, claude/defaults.json, common/tests/test_amc_check.py]
test: "T=\"$(python3 common/scripts/amc_check.py temp --root . --label brief-test)\" && (cd claude/tests && TMPDIR=\"$T\" python3 -m unittest test_usage.StatusUsage.test_status_usage_has_only_codex_weekly test_usage.UsageCommand.test_epoch_reads_numbers_and_iso_times test_usage.BudgetCommand.test_claude_windows_are_never_read test_usage.BudgetCommand.test_the_status_line_script_is_gone test_usage.BudgetCommand.test_dead_usage_keys_and_snapshot_age_are_gone) && TMPDIR=\"$T\" python3 -m unittest discover -s claude/tests -p test_usage.py && TMPDIR=\"$T\" python3 -m unittest discover -s common/tests -p test_amc_check.py && ! test -e claude/scripts/amc_statusline.py && ! test -e claude/tests/test_amc_statusline.py && ! grep -q AMC_CLAUDE_USAGE common/tests/test_amc_check.py && grep -q \"^def _epoch\" claude/scripts/amc_host.py"
status: approved
---

# claude-usage-windows-unknown

## Task

AMC no longer writes Claude Code's `statusLine` setting, so Claude's 5-hour and weekly windows are never read. Delete the status-line script and its test, drop the snapshot reading from `amc_host.py`, make `budget` for a Claude role report both Claude windows as unknown, and drop the keys nothing reads. Delete whatever your change leaves without a caller.

Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `## Decisions` → `### Run boundaries`. Plan: `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md` → `### Rows` item 1.

## Context

The `test` names each new test as a unittest target (a missing name fails the run). Run every test with `TMPDIR` set to the test temp folder (the `test` command does it; nothing under `/tmp`). In a brief's worktree pass `--root <worktree>` to `temp`. Read or run nothing outside the project but installed tools.

Delete: `claude/scripts/amc_statusline.py`, `claude/tests/test_amc_statusline.py`.

`claude/scripts/amc_host.py`:
- Docstring :18 `usage_status(root)  the three usage windows` becomes the one window (Codex's weekly).
- :47 `SNAPSHOT_MAX_AGE`: delete.
- :57-64 `_usage_paths`: drop the `claude_usage` entry and `AMC_CLAUDE_USAGE` (docstring :58-59 too).
- :76-81 the `importlib.util` load of `amc_statusline.py`: delete, and the `importlib.util` import if unused. `_epoch` moves into amc_host.py as a plain function with the same behaviour: epoch seconds from a number or numeric string or ISO 8601 string, `None` for a bool or anything unreadable (the body is `claude/scripts/amc_statusline.py:30-44`; read it before deleting the file). Callers stay: :222-223, :456, :458.
- :398-428 `read_windows`: drop the snapshot branch; it returns only `codex_weekly` (the Codex branch :429-435 is unchanged); docstring says so.
- :482-485 `cmd_budget`: drop the Claude maxima and `default_spawn_pct`; `default` is `usage["default_lap_pct"]` for both kinds, and `maxima` holds only `codex_weekly`.
- `budget --role R --count N` (Claude kind): `checked` has no readable window. It prints exactly `unknown: claude_five_hour (not read); claude_weekly (not read)`, exits 0 and appends its ledger record as now (`admitted` true, `count` N, `readings` holding only what was read, here none). `budget --codex-laps N` is unchanged in output and ledger (its unknown text `codex_weekly (<why>)`, `fits`, `stop:` lines). Remove code that only the old Claude path used.
- `usage_status` (:525-530) returns `{"windows": {"codex_weekly": <reading or None>}}` through `read_windows`.

`claude/defaults.json:5-6`: remove `claude_five_hour_max`, `claude_weekly_max` and `default_spawn_pct` from `usage`. Keep `codex_weekly_max`, `default_lap_pct`, `save_reserve_pct`. Do not touch `common/scripts/amc_check.py:202-203` (the closed key list stays: the Codex edition shares it).

`common/tests/test_amc_check.py:82`: remove the `AMC_CLAUDE_USAGE` line of `setUp`'s env patch (mind the comma on :81). Leave :1387 and :1401 (they test the shared key list).

`claude/tests/test_usage.py` rewrite (expected values below are worked by hand from this brief, not from running the code):
- :39 and :112 drop `AMC_CLAUDE_USAGE`; remove `self.snap` (:104) and the `snapshot` helper (:134-138) once no test uses them.
- :74-75 and :84-85, :166-167: the `status` usage block is `{"windows": {"codex_weekly": None}}`, and with a Codex session (:161-167) `usage["windows"]` equals `{"codex_weekly": {"pct": 37, "resets_at": "2100-01-01T00:00:00+00:00"}}`.
- :385-390 `test_epoch_is_the_status_lines`: keep the four `_epoch` assertions (1794000000 -> 1794000000.0; the ISO string -> 1793631600.0; True -> None; "soon" -> None), rename it `test_epoch_reads_numbers_and_iso_times` (in `UsageCommand`), delete the `assertNotIn("def _epoch" …)` line.
- :393-548 `BudgetCommand`: tests about the Claude snapshot go: `test_stop_over_the_max`, `test_the_largest_batch_that_fits_starts`, `test_the_window_that_admits_fewest_holds_the_batch`, `test_expired_snapshot_is_unknown`, `test_stale_snapshot_is_unknown`, `test_each_window_ages_on_its_own_observed_time`. Re-express what still holds on Codex's window: the part that fits (`fits k of n`) and `stop:` for `--codex-laps` with `codex_session(..., weekly=(pct, reset))`, max 95, reserve 3, default lap 1 (e.g. weekly 92: 92 + 1 + 3 = 96 >= 95, stop; weekly 90: 90 + 1 + 3 = 94 < 95, ok). Claude-role expectations (worked from this brief): a `budget --role R --count N` call exits 0 and prints exactly `unknown: claude_five_hour (not read); claude_weekly (not read)`; it appends one record with `kind` "claude", `role` R, `count` N, `admitted` true and `readings` holding only the windows read: `{}` when no Codex session exists (as in `test_no_data_is_unknown` and `test_claude_windows_are_never_read`), `codex_weekly` when one does, and never a `claude_*` key. `test_ok_and_each_call_appends_a_record`: keep the `--codex-laps` steps (unknown with no data, then `ok` after the Codex session); its `--role writer --count 2` step asserts the unknown line above and the record above (`log[1]`), whose `readings` has `codex_weekly` (a Codex session exists) and no `claude_*` key, not `ok` and not `claude_five_hour` pct 50. `test_no_data_is_unknown` (:513-517): asserts that line for `--role scout --count 1` and one ledger record. `test_a_lap_pair_over_five_hours_is_not_measured` (:466-486): drop the `self.snapshot()` call, keep the rest. `test_a_writer_pair_of_four_points_no_longer_refuses_26` (:456-464): delete it; a Claude pair no longer reaches `_estimate`, which the retained `_estimate` tests cover. `test_estimate_is_a_ratio_of_sums_and_ignores_resets` (:524-548) tests `_estimate` with a window name as a plain string: it may stay as is.

## Tests that pin this behaviour

- `claude/tests/test_usage.py` :39, :74-85, :112, :166-167, :385-390, :393-548: the snapshot env key, the three-window status block, `_epoch`, the Claude budget results. Rewritten as above.
- `claude/tests/test_amc_statusline.py`: the script's tests. Deleted.
- `common/tests/test_amc_check.py:82`: the dead `AMC_CLAUDE_USAGE` env key. Removed.
- Also searched, no other pin (`git grep` of `amc_statusline`, `AMC_CLAUDE_USAGE`, `claude_usage`, `read_windows`, `usage_status`, `status-line` over `claude/tests common/tests tools codex`): `codex/tests/test_review_policy.py:155` only stubs a gate string and is Codex's.

## New names

New tests in `claude/tests/test_usage.py`, each failing before this change:
- `StatusUsage.test_status_usage_has_only_codex_weekly`: status's `usage` block has exactly the key `codex_weekly` under `windows`.
- `BudgetCommand.test_claude_windows_are_never_read`: write `AMC_CLAUDE_USAGE`'s old path (`HOME/.claude/amc-usage.json` under a temp `HOME`, and a file named by `AMC_CLAUDE_USAGE`) holding 99% for both windows; `budget --role writer --count 1` exits 0 and prints exactly `unknown: claude_five_hour (not read); claude_weekly (not read)`, the ledger gains one record with `admitted` true and no `claude_*` key in `readings`.
- `BudgetCommand.test_the_status_line_script_is_gone`: `claude/scripts/amc_statusline.py` does not exist.
- `BudgetCommand.test_dead_usage_keys_and_snapshot_age_are_gone`: asserts only plan row 1: `claude/defaults.json`'s `usage` keys are exactly `codex_weekly_max`, `default_lap_pct`, `save_reserve_pct`, and the text of `claude/scripts/amc_host.py` has no `SNAPSHOT_MAX_AGE`. Fails before.
- `UsageCommand.test_epoch_reads_numbers_and_iso_times`: the renamed `_epoch` test (Context).
- `_epoch` in `claude/scripts/amc_host.py`: moved from the deleted script, same behaviour.
- Test rewrites above may add Codex-window versions of the deleted Claude tests (names free).

## Leftover check

Run `docs/GLOSSARY.md` → "leftover check" over `common claude codex tools docs AGENTS.md CLAUDE.md`. It may return only `### Lines that stay` of the plan (`docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md`): hits of `amc_statusline`, `amc-usage.json`, `AMC_CLAUDE_USAGE`, `SNAPSHOT_MAX_AGE`, `statusLine` in files the later brief claude-usage-windows-text changes; of `claude_five_hour_max`, `claude_weekly_max`, `default_spawn_pct` in `claude/reference/host-claude.md`, the shared key list (`common/scripts/amc_check.py:202-203`, `common/tests/fixture_host/defaults.json:5-6`, `common/tests/test_amc_check.py:1387`, `:1401`) and Codex's usage gate (`codex/defaults.json:22-25`, `codex/scripts/amc_usage.py:334-340`); `claude/AGENTS.md` → "Verified tool facts", `docs/BACKLOG.md` dated facts, `docs/deliverables/` records, `claude/CHARTER.md` RULE-30. A row's own tests asserting a removed name is gone keep that name: `AMC_CLAUDE_USAGE`, `amc-usage.json`, `amc_statusline.py` in row 1's `claude/tests/test_usage.py` (the Claude meter labels in row 2's `claude/tests/test_host_layer.py` are another brief's). Anything else: fix it if it is in `files`, otherwise report it. Then the spec's `checks`.
