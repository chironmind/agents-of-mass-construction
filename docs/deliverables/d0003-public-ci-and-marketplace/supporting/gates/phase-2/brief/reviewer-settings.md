---
type: log
summary: Pre-review gate of phase-2/brief/reviewer-settings: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok; `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/reviewer-settings.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/reviewer-wording.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/claude-lap-metadata.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, common/CHARTER.md, claude/CHARTER.md

Checks 1, 2, 3, 5, 7 and 8 pass. Check 4 passes: the `test` fails before the change and names its new methods. Check 6 fails: the error text is not asserted (G1-1). Check 9 passes with the same caveat.

- Check 1: `wave`, title and `files` match the plan's `## Briefs` row.
- Check 2: its new names (`Settings.test_*`, `ClaudeSettings`, `claude_reviewer`, `roles.reviewer`) overlap nothing in reviewer-wording or claude-lap-metadata.
- Check 3: `depends_on: []` matches `## Waves`.
- Check 4: The `test` fails before the change, because `test_settings.py` does not exist and the three new `Settings` methods are missing. The expected values come from the plan and the spec.
- Check 5: the pinning tests are listed, and my `git grep` found none missed.
- Check 9, `roles.reviewer` and `claude_reviewer` on the fixture host: Testing them by `amc.json` override proves what row 2 asks of that suite, which is that the validator accepts them and rejects bad values. Row 2 pins the default values in `claude/tests/test_settings.py` instead, so the choice fits the plan's design.
- Line ranges: the ranges I checked (`common/scripts/amc_check.py` 177-218, `claude/defaults.json` 12 lines with `scout` at line 10, `Settings` 1389-1437) match the code.

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/reviewer-settings.md:45 — The Context tells the builder to raise the exact error `amc.json: `claude_reviewer` must be one of ['fallback', 'always']`. `test_claude_reviewer_other_values_fail` is specified only as `fails` for four values. The `fails` helper asserts exit 1 and `FAIL`, so a builder who raised any other `CheckError`, or whose check broke elsewhere, would pass (code path: `Settings.fails` in `common/tests/test_amc_check.py:1390-1395`). Check 6 requires each error and its text to be asserted. Origin: new in this work. Change: have the test `assertIn` the quoted message in the output `fails` returns, for each of the four values. Optionally also assert the `roles.reviewer` bad-model message `roles.reviewer.model` and the extra-key message `roles.reviewer` must have exactly `model` and `effort`.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker: `frontmatter` ok; `caps` ok; the `test` value decoded with `json.loads` and parsed with `bash -n -c`: ok
- Diff: `git diff 1d12334 -- docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/reviewer-settings.md`; notes given: G1-1

The fix settles G1-1: the diff adds the `assertIn` assertions the note asked for.

- **`claude_reviewer` values:** `test_claude_reviewer_other_values_fail` now `assertIn`s the quoted message in the output `fails` returns, for each of `"sometimes"`, `"Always"`, `None` and `True`.
- **Bad reviewer model:** the `roles.reviewer` model message matches line 214 of `common/scripts/amc_check.py`. The list `['sonnet', 'opus', 'haiku', 'fable']` matches the fixture host's `models`.
- **Extra key:** the `roles.reviewer` "must have exactly `model` and `effort`" message matches line 212 of `common/scripts/amc_check.py`.
- **New diff lines:** I found nothing to note on them.

G1-1 [minor] resolved

pass
