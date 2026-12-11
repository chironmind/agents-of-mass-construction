---
type: log
summary: Pre-review gate of phase-2/brief/claude-lap-metadata: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok; `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok

All ten extra checks were applied. Checks 1, 2, 3, 5, 6 and 9 hold. Checks 4, 7 and 10 produced the notes below.

- **Check 1:** `wave`, title and `files` match the plan's `## Briefs` row.
- **Check 2:** no new name collides with `reviewer-wording` or `reviewer-settings`.
- **Check 3:** `depends_on: []` fits `## Waves`.
- **Check 5:** the pinned-tests list is complete.
  - The only tests naming `--role`, `BUDGET_ROLES` or `codex-meta` are `BudgetCommand`, `CodexMeta` and the `test_host_layer.py` `ReviewLap` and Layout tests, and the brief lists them.
  - `test_usage.py:276` is a `--role writer` transcript fixture, unaffected.
- **Check 6:** the fixture shape follows lookup 6, with made-up ids and models.
- **Check 9:** the `test` command has no `rm`.
- **Check 10:** both writer choices fit the plan's Design.
  - `--root` defaults to `.` as `usage` and `budget` do, and the plan's own command (`<check> claude-meta --agent <id> --out ...`) works without it.
  - The agent-id pattern `[0-9A-Za-z]{8,}` keeps path separators and glob characters out of the glob. It adds one validation the plan did not state, and the brief says so.
- **Check 4:** `claude.tests.test_usage` resolves as a namespace package because `claude/tests` has no `__init__.py`. That is not a defect, and I did not run it.
- **Check 4, fail-before:** it fails before the change. `ClaudeMeta` is missing and the new `BudgetCommand` test needs `reviewer`.
- **Check 8:** no wrapped-prose check is in the brief, so it does not apply.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/claude-lap-metadata.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/risks.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/reviewer-wording.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/reviewer-settings.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, common/CHARTER.md, claude/CHARTER.md

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/claude-lap-metadata.md:60 — `test_hidden_path_options_are_refused` passes without the task. Before the change `claude-meta` is an unknown subcommand, so argparse already raises `SystemExit`; the check-4 rule wants every test to fail before the change. Evidence: code path, `register` in `claude/scripts/amc_host.py:543`, where an unknown subcommand exits. The existing `CodexMeta` test has the same property, but it is not a sample to copy here. — Have the test first run the valid call `claude-meta --agent <id> --out <file> --root self.root` against a fixture transcript and assert exit 0 and an output file. Then assert `SystemExit` for the same call plus `--claude-projects`. The first assertion fails before the change.
G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/claude-lap-metadata.md:57-58 — The `test` leaves parts of the Task and Context unasserted (check 7), so a generic or minimal implementation passes it. Evidence: code path from the brief's own test list. The gaps:
  - `test_no_file_fails` checks only exit 1 and no output file, but the Context requires a `CheckError` that names the id.
  - `test_bad_agent_id_is_refused` does not assert that no output file is written.
  - "If several, use the last in sorted order" has no test. Two sessions holding the same `agent-<id>.jsonl` with different models would pin it.
  - `test_no_model_or_no_effort_fails` says the later-record case only for effort. For the missing-model case, the brief does not say a later assistant record carries a model, which is what proves it is never used.
  — Add these assertions: the missing-file output contains the id; the bad-id case writes no file; a two-session fixture where the sorted-last file's model is expected; the missing-model fixture has a later assistant record with a model and `effort`, and still fails.
G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/claude-lap-metadata.md:37 — The error text is ambiguous. It gives the literal `f"{file}: the transcript records no model or effort"` and also says to name which is missing, "like `:~535`". Trigger: a builder who copies the literal prints the same text whichever field is absent. Consequence: the test line 58, "output names what is missing", cannot tell the cases apart, because a single-field failure would still contain both words. The real `codex_lap_meta` builds `' or '.join(missing)`. Evidence: code path, `codex_lap_meta` at `claude/scripts/amc_host.py:513-531`. — Write the message as `f"{file}: the transcript records no {' or '.join(missing)}"`, and have the test assert `records no effort` for the missing-effort case and `records no model` for the missing-model case.
G1-4 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/claude-lap-metadata.md:30 — The line reference is wrong: `_json_lines` is cited as `:76` but is at `claude/scripts/amc_host.py:96` (`git grep -n`). Line 76 falls inside `_epoch`. Trigger: a builder following the line. Consequence: they read the wrong function. Evidence: code path. The other cited lines (`:45`, `:55-61`, `:117-118`, `:446-502`, `register` `:543-559`) match. — Change `:76` to `:96`.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker: `frontmatter` ok; `caps` ok; the `test` value decoded with `json.loads` and parsed with `bash -n -c`: ok
- Diff: `git diff 9d49df5 -- docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/claude-lap-metadata.md`; notes given: G1-1 to G1-4

read: git diff 9d49df5 for docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/claude-lap-metadata.md, plus a git grep of claude/scripts/amc_host.py for _json_lines.

The diff settles all four notes. I did not open codex_lap_meta or the other boundary files, so the claim "in that order, as codex_lap_meta does" is unchecked.

notes:
G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved
