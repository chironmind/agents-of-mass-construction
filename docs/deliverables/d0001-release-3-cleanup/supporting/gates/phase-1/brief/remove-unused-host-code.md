---
type: log
summary: Pre-review gate of phase-1/brief/remove-unused-host-code: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): three minor notes, G1-1 to G1-3. All three go to a fresh writer and are fixed now, none deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. The session has not checked them against the code; the writer reads the lines each names and, where its evidence says a note is wrong, leaves the brief and reports that evidence for the session to decide. No known-issues line is written.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/remove-unused-host-code.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/close-the-review-bypass-and-drop-unused-options.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

Extra check 1 passes: the brief's wave (2), title and `files` match its row of the plan's table. Extra check 2 passes: both briefs have `## New names` of none, and brief 4 touches only `common/`, so the two share no new name.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/remove-unused-host-code.md:56 — The "Tests that pin this behaviour" entry for `test_host_layer.py:236` calls it an "`AGENTS.md` → 'Host-specific files' scan". The test is in class `ReviewLap`, whose `section()` reads `HOST` (`claude/reference/host-claude.md`), and `claude/AGENTS.md` has no such section. `## Host-specific files (RULE-20)` is at `host-claude.md:368`. Trigger: the builder follows line 56 and edits only `claude/AGENTS.md`. Consequence: `test_host_layer.py:236` fails until `host-claude.md:375` is also reworded. Line 43 does list that edit, so this is a contradiction, not a block (code path: `test_host_layer.py:198-201, 235`). Line 43 also cites `host-claude.md:375` by line number alone, which RULE-2 reads as needing the section heading. Origin: new in this work. Change: line 56 to "`host-claude.md` → `## Host-specific files`", and line 43 to "`host-claude.md` → `## Host-specific files`" in place of ":375".
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/remove-unused-host-code.md:35-37 — The brief rewrites `_usage_paths` but does not say to change its docstring. The docstring at `claude/scripts/amc_host.py:64` reads "Tests point these at temp dirs (options, or AMC_* variables)." After S9 there are no options, and no leftover search matches that wording. Trigger: the builder follows the brief literally. Consequence: a stale comment describes removed options. Evidence: code path, `amc_host.py:63-65`. Origin: new in this work. Change: add "reword `_usage_paths`'s docstring to name only the `AMC_*` variables".
G1-3 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/remove-unused-host-code.md:33-37, 52-57 — No test fails if the hidden options stay. S9's test changes only move the callers to `AMC_*` variables, so they pass with or without the removal. S8 is pinned by the `meta` assertion at `test_usage.py:486`, and S15 by `test_takeover.py:182-184`. Trigger: a builder skips the `register` change. Consequence: only the leftover `git grep` catches it, not the suite. Evidence: code path, `register` at `amc_host.py:702-716`, with the tests' `run()` going through `core.main`. Origin: new in this work. Change: add a test in `test_usage.py` that `run("usage", "--root", …, "--claude-projects", x)` and `run("codex-meta", …, "--codex-sessions", x)` fail with `SystemExit`. Alternatively state in "Tests that pin this behaviour" that the leftover check is the only pin for S9.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed G1-1 to G1-3; for G1-3 the session selected the note's first change, the new test, over its alternative. The checker finds all three resolved and raises no new note: the gate passes. Nothing is deferred and no known-issues line is written.

Recheck of round 1 (r=2) on ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/remove-unused-host-code.md: all three open notes are settled by the diff. I read only the diff output and opened no files.

- G1-1: fixed. The `test_host_layer.py:236` entry now names `ReviewLap` and says `section()` reads `host-claude.md` → `## Host-specific files`, not `claude/AGENTS.md`. The line-43 citation is now the section heading instead of `host-claude.md:375`.
- G1-2: fixed. S9 now says to reword the `_usage_paths` docstring (64) to name only the `AMC_*` variables.
- G1-3: fixed. The brief now requires `test_hidden_path_options_are_refused` in `CodexMeta`. It asserts `SystemExit` for `usage --claude-projects`, `budget --claude-usage` and `codex-meta --codex-sessions`. The test is also listed under "Tests that pin this behaviour" and "New names".

I raised no new note on the changed lines.

read: diff

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed finding L1-2 of review lap 1 of the brief set (`supporting/reviews/phase-1/briefs/lap-1.md`): only `## Leftover check` changed. Its list of hits that stay now holds the lines of the two tests that pin S9 and S15, as the plan's corrected row for brief 3 does (`supporting/gates/phase-1/plan.md`, rounds 14 and 15), and its sentence on what is removed names those hits and no longer the lines that stay. The checker finds L1-2 resolved and raises no note: the gate passes. Nothing is deferred and no known-issues line is written.

Recheck of L1-2 on remove-unused-host-code.md: resolved. The leftover allowlist now keeps the three option names only in the lines of `test_hidden_path_options_are_refused` in test_usage.py (S9's pin, which the brief has the builder write). It also keeps `resolve_deliverable_boundary` only in the line of `test_an_unfinished_brief_refuses_in_either_direction` in test_takeover.py that asserts the "Host lacks resolve_deliverable_boundary" refusal (S15's pin, at test_takeover.py:182-184). A builder can therefore keep the required refusal assertions and still pass the leftover check as written.

The searched names and the "Only these hits stay" list match plan.md's brief-3 row in `### Leftover checks`: its five original items plus the two new test-line items. The B20 conditional line was already there and is not in the diff. The reworded "Any other hit in this brief's files is removed (...)" sentence names the same hits the plan says are "Found now in brief 3's files, so removed": the `amc_host.py` docstring (22-23), test_usage.py:516, and "the two deliverable boundary hooks" at claude/AGENTS.md:35, claude/reference/host-claude.md:375 and test_host_layer.py:236. It no longer removes the lines that stay. No new notes on the changed lines.

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md (Leftover checks row for brief 3), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/remove-unused-host-code.md (S9, S15, tests, leftover check)

pass
