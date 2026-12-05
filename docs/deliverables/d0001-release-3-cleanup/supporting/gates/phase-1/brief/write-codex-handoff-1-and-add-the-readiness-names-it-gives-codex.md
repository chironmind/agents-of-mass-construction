---
type: log
summary: Pre-review gate of phase-1/brief/write-codex-handoff-1-and-add-the-readiness-names-it-gives-codex: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): one minor note, G1-1. It goes to a fresh writer and is fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. Checked first against the documents: the draft's `## Steps`, step 1, names the common suite, the claude suite and `python3 tools/backlog.py check` only, and the spec's `## Checks` says "Each runs on every brief and at each merge" of a list that also holds `python3 -m unittest discover -s tools` and `claude plugin validate claude`. No known-issues line is written.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-1/write-codex-handoff-1-and-add-the-readiness-names-it-gives-codex.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-1/remove-the-demo-tools.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

Extra checks:
1. The brief's `wave` (1), title and `files` match its row of the plan's `## Briefs` table.
2. The two briefs of wave 1 create nothing in common. This brief's `## New names` lists `POLICY_PATH`, `readiness_adoption`, one test and the handoff file. "Remove the demo tools" has `New names: none` and its tasks create nothing. The briefs share no file.

I checked the draft against the plan's rows, "Notes for the brief writers", "Codex handoff 1" and the spec's Constraints. The search commands, the call sites (531, 1153, 1184, 1424), the order rule and the S1, S6, S7, S11, S12 and S35 items all agree with the plan. I did not read code files, so the brief's code line numbers and fixture facts (`amc_check.py`, `test_readiness.py`) are unverified.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-1/write-codex-handoff-1-and-add-the-readiness-names-it-gives-codex.md:68 — Problem: Step 1 runs the common suite, the claude suite and `backlog.py check`, but not `python3 -m unittest discover -s tools` or `claude plugin validate claude`. The spec's `## Checks` says "Each runs on every brief", and its `checks` list names both. The sibling brief "Remove the demo tools" runs both. Trigger: the builder follows Step 1 as written. Consequence: a change to `common/scripts/amc_check.py` goes to review without two of the project's checks, so the gate's "the project's checks" condition is not met. Evidence: code path, from the spec's `checks` front-matter list and the draft's Step 1. Origin: new in this work. — Change: add `python3 -m unittest discover -s tools` and `claude plugin validate claude` to Step 1's list, with `TMPDIR` as before.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed G1-1 (the fixed draft was committed with the usage stop, `ef2fe37d`). The checker read the diff since round 1 and replies `pass` with no note: the gate passes. Nothing is deferred and no known-issues line is written.

pass

## Round 3 (recheck)

- Checked: `5919e1f2` (the change's own commit; this commit adds only this round)
- Send-backs: 0 of 2, revision: RULE-16 change approved by the user in the build stage (the brief also repairs the stage command's test)
- Disposition (orchestrator, 2026-11-23): pass, no note; no note of this subject is open, deferred or accepted. The change is the owner's answer of 2026-11-23 (`supporting/decisions/20261123T040144Z-build-phase-1-failing-common-test.md`): the brief gains the repair of `StageCommand.test_prints_the_marker_and_validates`, the file `common/tests/test_amc_check.py` and a second `test` command. The commands passed before the checker ran: `frontmatter` and `caps` (79 lines). The one point the checker left unconfirmed, that the `stage` parser takes `--root`, the session read in `common/scripts/amc_check.py` before this commit: `stage` gets the same `--root` (default `.`) as the other commands.

I checked the changed lines against the approved option, the failure, the source lines and the plan's change, and found no new notes.

- **Matches the owner's choice:** The brief gains one task and one file, `common/tests/test_amc_check.py`. It says the `stage` command stays unchanged, and the plan's row and its brief-2 bullet carry the same file and task.
- **Matches the evidence:** The brief's quoted failure and the `cmd_stage` lines 1590-1591 agree with the source. `cmd_stage` prints " deliverable <id>" when `deliverable_context(args.root)` has an `index_hash`. The `run` helper passes no `--root`, so `.` is used, which in this repository now has the deliverable index.
- **The builder can act:** The brief leaves open how `--root` is given and what `deliverable_context` returns for a root with no index. The builder must settle this by reading `amc_check.py`, and the task says not to change that file. The `stage` parser at line 1710 takes the same default `--root '.'` as the other parsers. I did not read the parser lines after 1710, so I did not confirm the `stage` parser itself defines `--root`. That is not a gap, because the brief assigns this to the builder.
- **The frontmatter `test` fails without the task and passes with it:** Its second command runs `-p test_amc_check.py -k StageCommand` from the repository root. Without the task it fails with the `deliverable d0001` output. With the task, `stage` runs against a root with no index and prints `stage intake`.
- **Nothing weakened:** The expected outputs and refusal cases stay as they are. The new "no new name" bullet is consistent with the rest of the brief.

read: diff, ~/Projects/amc/common/tests/test_amc_check.py, ~/Projects/amc/common/scripts/amc_check.py

pass
