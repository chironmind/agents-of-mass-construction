---
type: log
summary: Pre-review gate of phase-8/brief/sweep-the-known-issues-list: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-30): no blocking note. G1-1 and G1-2 are minor, as the checker tagged them, and are fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. They go to a fresh writer as send-back 1. No severity is changed. How each is fixed: G1-1, the first change the checker gives, the `test` compares the two words of a pair directly, because the handoff brief (wave 3) tells Codex a line and its carried copy get the same word and that no script decides a pair whose words differ; G1-2, the two citations name what they point to and say the line numbers are the phase's base. The checker was given the wave 3 handoff brief as an input, since this brief reads the handback that one defines. The `read:` line holds every Must-read path. Commands before the checker: `frontmatter` ok, `caps` ok; the `test` value decodes with `json.loads` and parses with `bash -n -c`. The writer's candidate issue is C44, settled (`supporting/issue-candidates.md`).

read: ~/Projects/amc/docs/supporting/temp/briefs-task-20261130T105939Z-1/checker-common.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-4/sweep-the-known-issues-list.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-4/require-lap-metadata-when-writing-a-lap-file.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-3/write-codex-handoff-1.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/docs/KNOWN-ISSUES.md (grep only)

I settled the four checks as follows.

- (1) The lines: the lists agree with `docs/KNOWN-ISSUES.md` at HEAD, which equals `main`'s file.
  - The 40 are 10-25 (16), 28-40 even (7), 52, 70, 74-84 even (6), 96-108 even (7), 112 and 118. They split as 28 stale, 1 fixed, 10 by O5 and 1 by O7, which matches the plan.
  - The four kept are 26, 110, 114 and 116.
  - The 20 are 8, 42-50 even, 54-68 even, 72 and 86-94 even. With the 40 and the four, that makes 64.
  - The six pairs match the handoff's section 5.
  - The file has 118 lines and 64 entries. Today's S2 count is 5; after waves 1 and 2 it is the 2 the brief expects, so `depends_on` covers it.
- (2) The handback: the path, the line form, the at-most-three split and the order of the 20 match the handoff brief. The ids are checked against `main`'s file with a regex that fits the handoff's id rule. A missing or malformed handback goes to `unsettled:`. The one divergence is note G1-1.
- (3) Fails before the build: today the handback path does not exist, so the Python check exits 1. Given a handback, it would still fail on today's file, because 64 `- ` lines cannot equal the expected 24 at most.
- (4) The plan's "Test:" line: nothing is left out or added.
  - `C==E` covers each remaining line byte for byte against `main`, none of the 40 remaining, the count, and the four kept.
  - Release 2's `issues --base main` uses the plan's exact command.
  - S2 is last, and the probe folder is not removed.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-4/sweep-the-known-issues-list.md:10 — Trigger: Codex gives a pair, such as 42/54, `fixed` for one line and `gone` for the other. Consequence: the test's pair check compares only `unfixed` against not-`unfixed`, so it passes and removes both lines. The Task text (line 46) and the handoff (section 7: if the two words differ, no script decides and the test fails) say a differing pair is not decided and neither line is removed. A builder who follows the text fails the test's `C==E`; a builder who follows the test breaks the text. Evidence: code path, the pair `all(...)` in the test against Context lines 46-47 and 54-56. Origin: new in this work. Change: either compare the two words directly in the test (`W[a]==W[b]`), or say in the Task and Context that a `fixed`/`gone` pair counts as agreeing, since both words remove the lines.
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-4/sweep-the-known-issues-list.md:65 and :69 — The Context cites `tools/backlog.py:27, 372` and `common/tests/test_amc_check.py:778, 933, 1062-1081` by line number. Both are correct at today's HEAD. Wave 1 removes `tools/backlog.py:40-187` and more, so line 372 will be elsewhere at build time. The other wave-4 brief removes `if meta:` lines in `common/scripts/amc_check.py`, and the test cites may shift the same way. Consequence: a builder who looks these up finds the wrong lines; nothing breaks. Evidence: code path, the plan's wave 1 row 1 and the other wave-4 brief's Task. Origin: new in this work. Change: cite by name (`KNOWN_ISSUES`; the `Known gap` check in `check`) and say the lines are at the phase's base.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-30): G1-1 and G1-2 are resolved and the checker raises no new note; its reply ends `pass`. One point of the orchestrator's own stays open, O2-1, minor, on a line this fix changed: the corrected citation calls the cited lines of `common/tests/test_amc_check.py` "the tests of the `Known gap` check in `check`". The checker read that as a loose label. Checked at HEAD: `Known gap` is the backlog tool's check (`tools/backlog.py:372`), and the cited test lines are fixtures of `amc_check.py`'s own tests that write a `docs/KNOWN-ISSUES.md` of their own, so the label names the wrong thing. It is fixed now, like every note (the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`): a fresh writer, send-back 2 of 2, then round 3. Commands before the checker: `frontmatter` ok, `caps` ok (81 of 150 lines); the `test` value decodes with `json.loads` and parses with `bash -n -c`, and its pair check now reads `all(W[a]==W[b] …)`. Diff: `git diff 9bf80972 -- <the brief>`.

Recheck r=2 on phase-8/brief/sweep-the-known-issues-list: both open notes are resolved, and the changed lines raise no new note.

- G1-1: The `test` now checks each pair with `W[a]==W[b]`, so a `fixed`/`gone` pair fails it. The Task text now says the two words "must be the same word" and names `fixed` against `gone` as a case where the builder does not choose. That matches the wave 3 handoff, which says a pair is one finding with the same word and that when the words differ "no script decides". The test, the Task text and the handoff now agree.
- G1-2: The `tools/backlog.py` citation now names the `KNOWN_ISSUES` constant (line 27) and the code that uses it, and gives its line numbers as those at the phase's base. At HEAD, line 372 is the `p == 'Known gap'` check and line 373 uses `KNOWN_ISSUES`, so both names exist in the file. The test-file citation is also marked as lines at the phase's base. Lines 778, 933 and 1062-1081 are fixtures that write `docs/KNOWN-ISSUES.md`, so the cited lines exist at HEAD. The test file has no literal `Known gap` string, so that name is only a description. It is a loose label and not a defect, since the lines are still given.

G1-1 [minor] resolved
G1-2 [minor] resolved

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, revision: draft
- Disposition (orchestrator, 2026-11-30): pass; the orchestrator's point O2-1 is resolved and no new note is raised. Commands before the checker: `frontmatter` ok, `caps` ok (81 of 150 lines); the `test` value, unchanged by this fix, decodes with `json.loads` and parses with `bash -n -c`. Diff: `git diff 35471bd4 -- <the brief>`, one line.

O2-1 [minor] resolved

The diff replaces the wrong `Known gap` label with the real names. Each name exists in `~/Projects/amc/common/tests/test_amc_check.py`:
- `StatusCommand.test_known_issues` is at line 775, and the cited line 778 falls inside it.
- `MachineryGone.test_a_triage_shaped_record_is_not_a_decision_record` is at line 928, and the cited line 933 falls inside it.
- `DecisionsAndKnownIssues.test_new_known_issue_requires_committed_matching_decision` is at line 1060, and `test_known_issue_prose_and_alternate_lists_cannot_bypass_the_check` is at line 1076, so the cited range 1062-1081 covers both.

The sentence's point is unchanged, and I found no new note on the changed line.

pass
