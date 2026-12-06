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
