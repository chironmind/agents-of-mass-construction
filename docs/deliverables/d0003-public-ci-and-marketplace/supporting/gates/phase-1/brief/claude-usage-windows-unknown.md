---
type: log
summary: Pre-review gate of phase-1/brief/claude-usage-windows-unknown: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/claude-usage-windows-unknown.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/progress-page-codex-meter.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/run-boundary-procedures.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/plugin-glossary-terms.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md

I also read the code the brief names, to check its line ranges and claims. These were `claude/scripts/amc_host.py`, `claude/scripts/amc_statusline.py`, `claude/tests/test_usage.py`, `claude/defaults.json`, `common/tests/test_amc_check.py` and `common/scripts/amc_check.py`.

Checks 1, 2, 3, 5, 7 and 8 raise nothing. The wave, title and `files` match the plan's `## Briefs` row. No other wave-2 brief creates anything this one creates. `depends_on` matches `## Waves`. The pin list matches `git grep`, and the `test` contains no `rm`. Line ranges in `amc_host.py` and `test_usage.py` match the code.

Checks 4 and 6 give the two notes below.

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/claude-usage-windows-unknown.md:46 — The brief says three retained Claude tests "keep their intent" but gives no expected value, and the old values cannot hold. Trigger: after the change a Claude role prints `unknown: claude_five_hour (not read); claude_weekly (not read)`, never `ok`. `test_ok_and_each_call_appends_a_record` asserts `"ok"` at :401, and `readings["claude_five_hour"]["pct"] == 50` at :406. `test_a_writer_pair_of_four_points_no_longer_refuses_26` asserts `"ok"` at :464, and its Claude pair never reaches `_estimate` now. Consequence: the builder has to invent the new assertions, so a weak or vacuous rewrite can pass `test`. Evidence: code path, `cmd_budget` with `checked` empty for a Claude kind. Origin: new in this work. Change: state each rewritten test's expected output and ledger assertions. For the first, give the unknown line and a record with `admitted` true and no `claude_*` key in `readings`. For the writer-pair test, say either to assert the unknown line and a ledger record, or to drop it with the Claude `_estimate` path it covered, since the retained `_estimate` test already covers that code.

G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/claude-usage-windows-unknown.md:10 — The `test` asserts no part of the `claude/defaults.json` change or the removal of `SNAPSHOT_MAX_AGE` and `claude_usage` from `_usage_paths`. Trigger: a builder who leaves `claude_five_hour_max`, `claude_weekly_max` and `default_spawn_pct` in `claude/defaults.json`, or keeps `SNAPSHOT_MAX_AGE`, still passes `test`. The closed key list in `amc_check.py` accepts either way. Consequence: the Task's "drop the keys nothing reads" and "delete whatever has no caller" are unproved. Only the leftover check would catch them, and it is not part of `test`. Evidence: code path, `amc_check.py:202-203` only rejects unknown keys. Origin: new in this work. Change: add a test to `claude/tests/test_usage.py` and list it in `## New names`. It would assert that `claude/defaults.json`'s `usage` object has exactly the keys `codex_weekly_max`, `default_lap_pct` and `save_reserve_pct`, and that `amc_host.py` has no `SNAPSHOT_MAX_AGE`. It would fail before the change.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: lap 1 fix
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the decoded `test` parses with `bash -n -c` and holds no `rm`; the writers' stray check passed

One new note, and it holds G1-1 open: the brief's blanket `readings` of `{}` for Claude-role calls is wrong when a Codex session exists.

- `cmd_budget` (claude/scripts/amc_host.py:504-508) records every window `read_windows` returns, whether or not it is in `checked`.
- After this change `read_windows` returns `codex_weekly` whenever a Codex session has data.
- In `test_ok_and_each_call_appends_a_record` (claude/tests/test_usage.py:395-410) the `--role writer --count 2` step runs after `self.codex_session("T1", ..., weekly=(10, 1794000000))`.
- So `log[1]["readings"]` there is `{"codex_weekly": {...}}`, not `{}`. The existing `assertIn("codex_weekly", log[1]["readings"])` is correct and should stay.
- A builder following the brief word for word would assert `{}` in that test and fail it.
- Origin: introduced by the fix, an incomplete earlier fix of G1-1. Evidence: code path.
- Change: in the brief's Claude-role expectations, say that `readings` holds only the windows read (so `{}` when no Codex session exists, as in `test_no_data_is_unknown` and `test_claude_windows_are_never_read`). Then say that in `test_ok_and_each_call_appends_a_record` the writer record has `codex_weekly` in `readings` and no `claude_*` key.

Orchestrator's points, checked:
- Dropping the `test_a_writer_pair_of_four_points_no_longer_refuses_26` test is fine. A Claude pair no longer reaches `_estimate`, and the retained `_estimate` test covers it.
- The test targets resolve:
  - `StatusUsage` is at :69.
  - `UsageCommand` runs :170-392, so the `_epoch` test at :385 sits in it.
  - `BudgetCommand` is at :393.
- `amc_check.py temp` prints an absolute path (`Path(args.root).resolve()`), so `TMPDIR` stays valid after `cd claude/tests`. `TMPDIR` is set on all three unittest runs.
- `test_dead_usage_keys_and_snapshot_age_are_gone` asserts only plan row 1: the `usage` keys and no `SNAPSHOT_MAX_AGE`. It adds nothing beyond that.

G1-2 and L1-2 are resolved:
- G1-2: the new `test_dead_usage_keys_and_snapshot_age_are_gone` is named in `## Tests that pin this behaviour` and in the `test` command.
- L1-2: the brief's leftover check now lets row 1's own `claude/tests/test_usage.py` keep `AMC_CLAUDE_USAGE`, `amc-usage.json` and `amc_statusline.py`, and the plan's `### Lines that stay` has the matching sentence. I checked only these two files; row 2's `claude/tests/test_host_layer.py` exception is another brief's, and I did not read that brief or claude-usage-windows-text.md.

read: diff

notes:
G1-1 [minor] open — docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/claude-usage-windows-unknown.md:46 — The old assertions (`"ok"`, `claude_five_hour` pct 50, the writer-pair test) are now fixed. The new blanket "`readings` equal to `{}`" for a Claude-role record is wrong in `test_ok_and_each_call_appends_a_record`, where a Codex session exists, so `readings` holds `codex_weekly`. Evidence: code path (`cmd_budget` records every window `read_windows` returns). Origin: incomplete earlier fix. Change: as stated above.
G1-2 [minor] resolved
L1-2 [blocking] resolved

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: lap 2 fix
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the decoded `test` parses with `bash -n -c` and holds no `rm`; the writers' stray check passed

The diff settles G1-1. It changed two sentences in the brief's `BudgetCommand` bullet.

- **Claude-role expectations:** `readings` now holds only the windows read. It is `{}` when no Codex session exists, as in `test_no_data_is_unknown` and `test_claude_windows_are_never_read`. It holds `codex_weekly` when a Codex session exists, and never a `claude_*` key.
- **`test_ok_and_each_call_appends_a_record`:** the `log[1]` record's `readings` has `codex_weekly` (a Codex session exists) and no `claude_*` key.

That matches what the code does. `claude/tests/test_usage.py` line 407 already asserts `codex_weekly` in `log[1]["readings"]`, and line 406 is the old `claude_five_hour` pct 50 assertion the brief replaces.

I found no new note on the changed lines.

G1-1 [minor] resolved

pass
