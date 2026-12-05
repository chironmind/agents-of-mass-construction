---
type: log
summary: Pre-review gate of phase-1/wave-1/write-codex-handoff-1-and-add-the-readiness-names-it-gives-codex: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-1/wave-1/write-codex-handoff-1-and-add-the-readiness-names-it-gives-codex

Before round 1 (orchestrator, 2026-11-23): the first build (`444c3751`) passed the brief's `test` and four of the five checks; `python3 -m unittest discover -s common/tests` failed with one test, `StageCommand.test_prints_the_marker_and_validates`, as it did on the phase branch without the change (`supporting/issue-candidates.md`, C10 and C11). A failed command is not a round. The owner gave the repair to this brief (`supporting/decisions/20261123T040144Z-build-phase-1-failing-common-test.md`; the brief's change `5919e1f2`, rechecked in round 3 of `supporting/gates/phase-1/brief/write-codex-handoff-1-and-add-the-readiness-names-it-gives-codex.md`). The phase branch was merged into the worktree (`988bc21e`) and a fresh builder, sent back with the failed command's output, built the repair in `5c7a32cc`.

## Round 1 (full, incomplete)

- Checked: `5c7a32cc`
- Send-backs: 1 of 2, revision: draft
- Missing: `common/scripts/amc_check.py`, `common/tests/test_amc_check.py`
- Commands (orchestrator, in the worktree at `5c7a32cc`, all pass): the brief's `test`; `python3 -m unittest discover -s common/tests`; `python3 -m unittest discover -s claude/tests`; `python3 -m unittest discover -s tools`; `claude plugin validate claude` (passed with warnings); `python3 tools/backlog.py check` (61 entries, 0 errors); `diff` against `amc/d0001/phase-1` (ok).
- Disposition (orchestrator, 2026-11-23): incomplete, by the reply's own words. Its `read:` line names every path under `Must read:`, but its first paragraph says it read only the touched regions of `common/scripts/amc_check.py` (1767 lines) and `common/tests/test_amc_check.py` (1340 lines), because each exceeded its Read tool's size limit. A full round reads all of each file the change touches, so round 2 runs as `full` with a fresh checker, told to read both files whole in parts. The reply raises no note, so none is carried.

I found no new notes. I read only the touched regions of `common/scripts/amc_check.py` and `common/tests/test_amc_check.py`, not the whole of each. Both exceeded the Read size limit. The gate's `Must read:` check may flag that.

What I checked:
- **Policy names:** `POLICY_PATH` and `readiness_adoption(src)` forward to `readiness_policy` as the brief says. Four call sites now use `readiness_adoption`: `cmd_readiness`, `review_admission`, `_reviews` and `project_status`. The only `readiness_policy.policy` left in `common` is the one inside `readiness_adoption` (`amc_check.py:115`).
- **Readiness test:** it uses literal expected values, and it fails without the new names.
- **Stage test:** each `stage` call now passes `--root` to a temporary directory. That removes the dependency on this repository's deliverable index, so it matches the brief's task 3. Its expected outputs and refusal cases are unchanged, and `cmd_stage` is unchanged.
- **Handoff file:**
  - I re-ran every search it lists against the worktree. The "now" hits match: S6 `amc_run.py:813, 850`; S7 `test_iteration.py:601`; S11 `test_review_policy.py:268, 271, 272`; S12 `test_review_readiness.py:30, 32, 33, 34`; S35 `amc_policy_adoption.py:15, 38, 136` and `test_review_sessions.py:174`; S1 `codex/README.md:243`. The S3 lines (`test_deliverables.py:198`, `test_review_policy.py:167`, `test_review_sessions.py:168`) also check out.
  - The handoff matches the plan's S6, S7, S11, S12 and S35 rows and the brief's six-part content.
  - Its citations of the plan are by heading. Its Codex line numbers are the "now" values the brief asks for.

read: W/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-1/write-codex-handoff-1-and-add-the-readiness-names-it-gives-codex.md, W/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, W/docs/deliverables/d0001-release-3-cleanup/spec.md, W/docs/GLOSSARY.md, diff, W/common/scripts/amc_check.py, W/common/tests/test_amc_check.py, W/common/tests/test_readiness.py, W/docs/deliverables/d0001-release-3-cleanup/phase-1/codex-handoff-1.md

pass

## Round 2 (full, incomplete)

- Checked: `5c7a32cc`
- Send-backs: 1 of 2, revision: draft
- Missing: `common/tests/test_readiness.py`
- Commands: as round 1 ran them at `5c7a32cc`; the worktree's HEAD is unchanged, so they were not run again.
- Disposition (orchestrator, 2026-11-23): incomplete. This fresh checker was told to read the two large files whole in parts, and reports that it did (`common/scripts/amc_check.py` lines 1-1767, `common/tests/test_amc_check.py` lines 1-1340). Its `read:` line leaves out `common/tests/test_readiness.py` (529 lines): it read lines 1-120 and the diff. The session checked where the change sits in that file: one hunk, `@@ -61,0 +62,10 @@`. The reply raises no note. This is the second incomplete round in a row, so the owner is asked (a blocker). By the two replies together, every file the change touches was read whole by one of the two checkers at this commit: round 1 lists `test_readiness.py` as read and names only the other two as read in part.

read: W/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-1/write-codex-handoff-1-and-add-the-readiness-names-it-gives-codex.md, W/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, W/docs/deliverables/d0001-release-3-cleanup/spec.md, W/docs/GLOSSARY.md, diff, W/common/scripts/amc_check.py, W/common/tests/test_amc_check.py, W/docs/deliverables/d0001-release-3-cleanup/phase-1/codex-handoff-1.md (via the diff, the whole new file)

W is the worktree path from the task.

Not read in full: W/common/tests/test_readiness.py. I read lines 1-120 and the diff, which shows the change as a single test added at lines 62-70. I list it under `read:` only as covered by the diff, so the gate's check against `Must read:` will probably flag it as incomplete.

W/common/scripts/amc_check.py (lines 1-1767) and W/common/tests/test_amc_check.py (lines 1-1340) were read in full, in parts.

Findings from the full reads:
- The new `POLICY_PATH` and `readiness_adoption` sit at module level, and all four policy calls now use the forward. Only one `readiness_policy.policy` is left, at `amc_check.py:115`, inside `readiness_adoption`. `cmd_stage`, `main` and the `stage` parser are unchanged.
- The repaired `StageCommand` is now a `TempDir`. It passes `--root` as a fresh temp directory with no deliverable index, so `cmd_stage` prints no deliverable suffix. The expected outputs and refusal cases are unchanged.
- The readiness test uses literal expected values: the path, `{'policy': None, 'adopted': False}` before `adopt()`, and `adopted`, `policy`, `record['path']` and `record['sha256']` (computed from `old.POLICY_RECORD`) after it. `hashlib` is imported in that file.
- I re-ran the handoff's read-only searches at HEAD over `codex/`: S6, S7, S11, S12 searches 1 and 2, S35 and S1. Every "now" hit matches what the handoff file records. A wider search for other readers of the status `review_policy` key found none beyond `amc_run.py:813` and `850`.
- The handoff cites the plan by file path and section heading, not by line numbers into another document. Its terms match the project glossary.

pass

## User decision (2026-11-23)

After two incomplete rounds in a row (rounds 1 and 2). Decision record: `supporting/decisions/20261123T044710Z-build-phase-1-half-read-check.md`.

Question: The check of the Codex-handoff change found nothing, but neither checker read every changed file whole, so the gate stops for you. How should it finish?

Now: the change passes its own test and all five checks, the common suite included. Two checkers in a row passed it with no note. The first read the two large files (the check script and its tests) only around the edits. The second read those two whole, then read the third, `common/tests/test_readiness.py`, only to line 120 of 529; the one test this change adds there is at lines 62 to 71. By their own reports, every changed file was read whole by one of the two, at the same commit. After two incomplete rounds in a row, AMC asks you.

Suggested: the second checker reads the remaining 409 lines and gives its verdict again; or a third full check; or accept the two as they stand.

Recommended: the second checker finishes its reading. It is the cheapest way to end with one checker having read everything, and Codex's review of the change follows either way.
Options: Finish the reading (Recommended) — The second checker is continued, reads lines 121 to 529 of common/tests/test_readiness.py and gives its verdict again. Recorded as the next round of this gate. Then Codex's review. | Third full check — A fresh checker reads everything again, every file whole in parts. The most thorough, and costs another full read like the last one. | Accept as they stand — No more checking. The two rounds are recorded as accepted by you, and Codex's review of the change follows. | Stop — Save everything and stop the run. Both wave 1 changes stay committed in their worktrees; nothing merges. /amc:pbbm resumes at this question.
Answer: Finish the reading (Recommended)

Acted on (orchestrator): the checker of round 2 is continued, reads lines 121 to 529 of `common/tests/test_readiness.py` and gives its verdict again; its reply is round 3.

## Round 3 (full)

- Checked: `5c7a32cc`
- Send-backs: 1 of 2, revision: draft
- Commands: as round 1 ran them at `5c7a32cc`; the worktree's HEAD is unchanged, so they were not run again.
- Disposition (orchestrator, 2026-11-23): pass, no note; no note of this subject is open, deferred or accepted. By the owner's answer above this is round 2's checker, continued: it read lines 121 to 529 of `common/tests/test_readiness.py` and gave its verdict again, and its `read:` line now names every path under `Must read:`. With round 2's reply this is one checker's full reading of the change at `5c7a32cc`.

The newly read lines (121 to 529 of W/common/tests/test_readiness.py) change nothing in what I found. The file is now read in full: lines 1-120 and the diff earlier, lines 121-529 now. W is the worktree path from the task.

- The change adds one test to this file (lines 62-70) and touches nothing in lines 121 to 529. No existing test there is weakened, skipped or removed.
- Those lines hold the tests that already cover the four call sites now routed through `readiness_adoption`: `cmd_readiness` (line 411), `review_admission`, and status's `review_policy` key (lines 476, 517, 527). They still assert the same results, and the gate ran them and they pass.
- Nothing in lines 121-529 checks the new names. The new test at lines 62-70 is the only check on `POLICY_PATH` and `readiness_adoption`, and it would fail without the task because those names would not exist.
- The terms in those lines match the project glossary.
- The handoff searches I re-ran in round 2 are unaffected.

read: W/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-1/write-codex-handoff-1-and-add-the-readiness-names-it-gives-codex.md, W/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, W/docs/deliverables/d0001-release-3-cleanup/spec.md, W/docs/GLOSSARY.md, diff, W/common/scripts/amc_check.py, W/common/tests/test_amc_check.py, W/common/tests/test_readiness.py, W/docs/deliverables/d0001-release-3-cleanup/phase-1/codex-handoff-1.md

pass

## Round 4 (recheck)

- Checked: `6c2c09ea`
- Send-backs: 0 of 2, revision: fix of candidate C13 (the owner's standing answer that minor findings are fixed now)
- Commands (orchestrator, in the worktree at `6c2c09ea`, all pass): the brief's `test` (33 tests and 1 test; 61 entries, 0 errors); `python3 -m unittest discover -s common/tests` (154 tests); `python3 -m unittest discover -s claude/tests` (67 tests); `python3 -m unittest discover -s tools` (33 tests); `claude plugin validate claude` (passed with warnings); `python3 tools/backlog.py check` (61 entries, 0 errors); `diff` against `amc/d0001/phase-1` (ok).
- Why a fourth round after the merge: the change merged into the phase branch in wave 1, after round 3 and lap 1, and the owner approved that wave. C13 (`supporting/issue-candidates.md`) was reported at the wave 2 stop by the approval brief's writer and confirmed by the orchestrator, who classed it minor. The brief's worktree was made again from the phase branch at `e6c1d3e7`, and a fresh builder fixed C13 there in `6c2c09ea` (two wave labels in `codex-handoff-1.md` → `## 2. What waves 2 to 5 remove`).
- The open note given to the checker, word for word: C13 [minor] — candidate issue: the handoff labels waves 3 and 4 for briefs 4 and 5; a reader of the handoff takes the wrong wave; code path; existing limitation; none needed — `docs/deliverables/d0001-release-3-cleanup/phase-1/codex-handoff-1.md` → `## 2` — Codex's change is done and unaffected — worth fixing only if the handoff is reused.
- The diff given: `git diff e6c1d3e7..HEAD` over the brief's four files, with the plan's `## Waves` and `## Briefs` as the evidence to check the labels against. `e6c1d3e7` is the worktree's revision before the fix, not round 3's `5c7a32cc`: since then the brief merged, and the fourth brief's merged change touches two of this brief's files.

C13 [minor] resolved. The diff changes only two lines of codex-handoff-1.md, in "## 2. What waves 2 to 5 remove": "Brief 4 (wave 3)" is now "Brief 4 (wave 2)" and "Brief 5 (wave 4)" is now "Brief 5 (wave 3)". plan.md's "## Waves" puts brief 4 in wave 2 and brief 5 in wave 3, and its "## Briefs" table agrees. The diff leaves common/scripts/amc_check.py and the two test files unchanged. I raised no new note.

Path: ~/Projects/amc/.git/amc-worktrees/d0001/phase-1-write-codex-handoff-1-and-add-the-readiness-names-it-gives-codex/docs/deliverables/d0001-release-3-cleanup/phase-1/codex-handoff-1.md

pass
