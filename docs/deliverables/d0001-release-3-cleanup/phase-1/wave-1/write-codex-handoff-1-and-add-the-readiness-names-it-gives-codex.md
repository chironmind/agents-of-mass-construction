---
type: brief
summary: Add `POLICY_PATH` and `readiness_adoption(src)` to amc_check.py with a test, write Codex handoff 1 (what Codex changes before wave 2, with each search and its result), and repair the stage command's test so it does not read this repository.
phase: 1
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [docs/deliverables/d0001-release-3-cleanup/phase-1/codex-handoff-1.md, common/scripts/amc_check.py, common/tests/test_readiness.py, common/tests/test_amc_check.py]
test: "mkdir -p $HOME/Projects/amc-probes/d0001-p1-b2 && TMPDIR=$HOME/Projects/amc-probes/d0001-p1-b2 python3 -m unittest discover -s common/tests -p 'test_readiness.py' && TMPDIR=$HOME/Projects/amc-probes/d0001-p1-b2 python3 -m unittest discover -s common/tests -p 'test_amc_check.py' -k StageCommand && python3 tools/backlog.py check"
status: merged
---

# Write Codex handoff 1 and add the readiness names it gives Codex

## Task

Three things, no code removed. (1) In `common/scripts/amc_check.py` add `POLICY_PATH` and `readiness_adoption(src)`, forwards to `amc_readiness`, and make the module's own policy calls use `readiness_adoption`; add a test of both names. (2) Write `docs/deliverables/d0001-release-3-cleanup/phase-1/codex-handoff-1.md` (frontmatter `type: log`, one-line `summary`), the note Codex reads before it changes `codex/` for this phase. (3) Repair `StageCommand.test_prints_the_marker_and_validates` in `common/tests/test_amc_check.py` so it no longer reads the repository the suite runs from, and passes when `python3 -m unittest discover -s common/tests` runs from this repository's root. `common/scripts/amc_check.py`'s `stage` command does not change.

## Context

Source of every fact below: `docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md` → `### What each item removes`, `### S22 and S35`, `### Notes for the brief writers` ("Brief 2" bullets), `## Waves` → `### Codex handoff 1`. Read them first; copy the search commands from the table rows word for word. Spec: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Constraints` (sequential-handoff rule, "Shared code Codex calls"). `codex/` is read-only for you.

### Code (`amc_check.py`)
- Line 66 is `import amc_readiness as readiness_policy`; it stays until brief 7. `_Core` is at 100.
- Add near the other module constants and functions (not inside a class):
  - `POLICY_PATH = readiness_policy.POLICY_PATH` (value `'docs/supporting/review-policy.md'`, `amc_readiness.py:7`);
  - `def readiness_adoption(src):` returning `readiness_policy.policy(_Core(), src)` (`amc_readiness.py:41-51`: `{'policy': None, 'adopted': False}` with no record, else policy, `adopted`, `record` path and sha256).
- Replace the module's own `readiness_policy.policy(_Core(), …)` calls, at `amc_check.py:531` (`cmd_readiness`), `1153` (`review_admission`), `1184` and `1424` (status's `review_policy` key), with `readiness_adoption(…)`. Behaviour is unchanged; line numbers are at 33a2c68c and hold at HEAD, so confirm with `grep -n "readiness_policy.policy" common/scripts/amc_check.py` (none left but the one inside `readiness_adoption`).
- Other `readiness_policy.` uses (`known_issue`, `effective`, `triage`, `POLICY`) stay for brief 7.

### Test (`common/tests/test_readiness.py`)
- Add one test to class `Readiness` (`test_readiness.py:61`, a `Records` + `old.GitRepo` class: `self.adopt()` at 21-23 commits the policy record; `amc` is `old.amc`). Expected values are literals, not read from the code under test:
  - `amc.POLICY_PATH == 'docs/supporting/review-policy.md'`;
  - before `adopt()`: `amc.readiness_adoption(amc.Source(self.dir)) == {'policy': None, 'adopted': False}`;
  - after `adopt()`: `adopted` is `True`, `policy` is `'release-readiness-v1'`, `record['path']` is the literal path, and `record['sha256']` is the sha256 of `old.POLICY_RECORD` encoded.
- No existing test changes.

### Stage test (`common/tests/test_amc_check.py`)
- Failure now, with the whole common suite run from this repository's root (1 of 151): `StageCommand.test_prints_the_marker_and_validates`, line 1117: `assertEqual(run("stage", "intake"), (0, "stage intake\n"))` gets `(0, 'stage intake deliverable d0001\n')`.
- Cause: `cmd_stage` (`common/scripts/amc_check.py:1580-1593`) prints ` deliverable <id>` when `deliverable_context(args.root)` has an `index_hash` (line 1590-1591). The test calls `stage` with no `--root` through the `run` helper (`test_amc_check.py:56-60`, which passes only `--host FIXTURE`), so `args.root` is the repository the suite runs from. This repository got `docs/deliverables.md` (its deliverable index) on 2026-11-22; the test has failed here since.
- Change the test `StageCommand.test_prints_the_marker_and_validates` (`test_amc_check.py:1115-1124`) only, so every `stage` call in it reads a root with no deliverable index (not this repository). The expected outputs in it (`stage intake`, `stage spec`, `stage build phase 2`) and its refusal cases stay as they are. Do not change `cmd_stage`, `run` for other tests, or any other test.
- Left open by the inputs, for you to settle by reading `amc_check.py`: how `--root` is given on the command line and what `deliverable_context` does for a root without the index. Do not change `amc_check.py` for it.

### Handoff file: what it holds
Plain, terse, for the Codex agent. It cites the plan by path and section heading, never line numbers into another document. The plan's own `codex/` line numbers are "now" values: re-run each search at HEAD and write what it returns.
1. **Purpose and order.** Codex's change for this phase, made on `amc/d0001/phase-1` after briefs 1 and 2 merge, with no brief building and `git status` clean. Wave 2 starts only when the change is committed, `git status` is clean and the Codex suite passes there (`TMPDIR` in a new folder under `~/Projects/amc-probes/`, removed after; `AGENTS.md` → `## Commands`). The commit message gives each search below and its result. The plan's `### Codex handoff 1` explains why one handoff is enough; summarise in two lines.
2. **What waves 2 to 5 remove** (so Codex sees why): the plan's rows for briefs 3 to 7 and "S22 and S35", Codex facts included.
3. **What Codex changes before wave 2**, each with its search, its "now" hits and its allowed result after:
   - S6: read the policy through `check.readiness_adoption`, not the status `review_policy` key (`codex/scripts/amc_run.py` 813, 850); search `` git grep -n "[[(][\"']review_policy[\"']" -- codex ``; after: nothing.
   - S7: `REVIEW_ROOT` read at `codex/tests/test_iteration.py:601`; search `git grep -nw REVIEW_ROOT -- codex`; after: nothing.
   - S11: the saved-sidecar part of `codex/tests/test_review_policy.py` (268-278, "An historical sidecar can still carry the old scope fields"); the plan's S11 search (copy it with its two `:!` exclusions); after: nothing but lines of a Codex test asserting such a sidecar is refused, each named in the commit message.
   - S12: the older-field triage row at `codex/tests/test_review_readiness.py:30-34` becomes a small row (fields in the plan's S12 row); the plan's two S12 searches; after: nothing but lines of a Codex test asserting such a row is refused, each named in the commit message.
   - S35: `check.readiness_policy.policy(check._Core(), …)` becomes `check.readiness_adoption(…)` and `check.readiness_policy.POLICY_PATH` becomes `check.POLICY_PATH` (`codex/scripts/amc_policy_adoption.py:15, 38, 136`; `codex/tests/test_review_sessions.py:174`); search `git grep -nw readiness_policy -- codex`; after: nothing. Both names exist from brief 2; `check._Core` stays.
   - S1: Codex's matching removal: the `deliverables` subcommand in `codex/README.md` → `## Repeated deliverables (implementation awaiting Claude integration)`; search `` git grep -nF '`deliverables`' -- codex `` (now `codex/README.md:243`); after: nothing; its result goes in the commit message (no brief runs it first).
   - S3, optional: the three review attributes Codex's tests set to `None` (`codex/tests/test_deliverables.py:198`, `test_review_policy.py:167`, `test_review_sessions.py:168`) may go if Codex wants.
4. **What needs no Codex change, as checked:** S1-S4 (apart from S1's README line), S7's `ref` and `allowed_parent`, S8-S10, S13, S15, S22 and the rest of S35. Codex keeps calling `check.review_readiness` (`codex/scripts/amc_review_session.py:547`), `check.issue_provenance` (`codex/tests/test_iteration.py:242-262`), `check._review_hash` (`test_review_readiness.py:37`), `check.project_status` (`codex/scripts/amc_run.py:12`), `Lifecycle(check._Core(), …)` and `resolve_boundary` through `decision` (`codex/tests/test_deliverables.py:13, 124`).
5. **Second reading.** Briefs 4, 5 and 7 re-run their items' searches (4: S11; 5: S6, S7, S12; 7: S35) before changing anything, read-only on `codex/`; a hit the rows do not allow stops the brief with a blocker. So a miss costs a stop; say so.
6. **Boundaries.** Codex edits only `codex/` and its own record folders; the Codex suite passes before and after; no Claude brief is building while it works.

## Tests that pin this behaviour

The readiness task: none. It changes no behaviour: `cmd_readiness`, `review_admission` and status's `review_policy` key give the same results through the forward, and `common/tests/test_readiness.py` (e.g. 466, 507, 517), `test_amc_check.py` and `claude/tests/test_host_layer.py:169-177` already cover them and pass unchanged. `git grep -n "readiness_policy\|amc_readiness" -- common/tests claude/tests tools` finds only `test_host_layer.py:169, 177`, reading `ORIGINS`.

The stage-test task: `common/tests/test_amc_check.py` → `StageCommand.test_prints_the_marker_and_validates`, run by the second command of `test` (`-p 'test_amc_check.py' -k StageCommand`) from the repository's root. It fails there before the task (`deliverable d0001` in the output) and passes after, whatever the repository's own deliverable index holds.

## New names

- `POLICY_PATH` (`common/scripts/amc_check.py`): the review-policy record's path, forwarded from `amc_readiness`.
- `readiness_adoption(src)` (`common/scripts/amc_check.py`): the project's adopted-policy result for a `Source`, forwarded to `amc_readiness.policy`.
- A test in `common/tests/test_readiness.py` (`Readiness`) of both names, with a name such as `test_readiness_adoption_and_policy_path_forward_the_policy_record`.
- `docs/deliverables/d0001-release-3-cleanup/phase-1/codex-handoff-1.md`: Codex handoff 1.
- No new name for the stage test: `StageCommand.test_prints_the_marker_and_validates` is repaired, not renamed.

## Steps

1. Add the two names and the four call replacements; add the test; repair the stage test; run the `test` command; then the whole common suite once (`python3 -m unittest discover -s common/tests`), the claude suite, `python3 -m unittest discover -s tools`, `claude plugin validate claude` and `python3 tools/backlog.py check`, all with `TMPDIR` as in `test`. Remove the probe folder after.
2. Write the handoff file; for every search in it, run it at HEAD and check the "now" hits match what you wrote.
3. Leftover check: this brief removes nothing, so none (plan → `### Leftover checks`: "Brief 2 removes nothing"). Last, confirm `git grep -n "readiness_policy.policy" -- common` shows only the line inside `readiness_adoption`.
