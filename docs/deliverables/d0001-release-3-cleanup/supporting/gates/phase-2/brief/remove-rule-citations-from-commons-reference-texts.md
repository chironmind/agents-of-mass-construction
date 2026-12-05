---
type: log
summary: Pre-review gate of phase-2/brief/remove-rule-citations-from-commons-reference-texts: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): one blocking note, G1-1, kept blocking (the brief's `test` reads finished work as failed), and one minor, G1-2, fixed now by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. Both go to one fresh writer (send-back 1 of 2). Checked first: the draft's `test` (line 10) ends `; git grep -nE 'RULE-[0-9]+' -- common/reference common/PROPOSALS.md` with no `!`; `git grep -n 'RULE-[0-9]' common/PROPOSALS.md` shows ids on lines 3 and 10, three in all. No known-issues line is written.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-scripts-templates-and-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-other-agents-skills-and-templates.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-scripts-and-their-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/fix-the-plugin-glossaries-to-match-the-lean-charter.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

Extra checks: (1) The brief's `wave`, title and `files` match its row in the plan's `## Briefs` table. (2) It creates nothing: `## New names` is `none`, and no other wave-3 brief creates anything it does. I found no collision.

Counts, the 36 hits outside a `(RULE-…)` list, and the facts about `tools/backlog.py`, the `headings` helper and the `readiness.md` legacy test all check out against the project source.

notes:
G1-1 [blocking] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md:10 — The `test` command ends in a bare `git grep -nE 'RULE-[0-9]+' -- common/reference common/PROPOSALS.md` after `;`, so its exit status is the grep's. When the work is done and no hit is left, grep exits 1, so the gate's test reads as failed on correct work. While any hit remains it exits 0, so unfinished work reads as passing. The `;` before `rm -rf` also drops the suites' exit codes, so a failing suite does not show in the status. Evidence: code path (shell semantics of the `test` string). Origin: new in this work. Compare brief 7's `! git grep …` and brief 10's `rc=$?` form. The build and gate stage cannot get a meaningful pass from this test. — Change the `test` to keep each suite's status and invert the grep, as brief 10 does: set `rc=0`, run the suites with `|| rc=1`, run `rm -rf ~/Projects/amc-probes/b6`, then `[ $rc -eq 0 ] && ! git grep -nE 'RULE-[0-9]+' -- common/reference common/PROPOSALS.md`. Brief 6 ignores the baseline failure of `StatusCommand.test_revision_tracks_head_independently_of_working_tree` in the tools suite, so run that suite so that failure does not set `rc`, or leave tools out of `rc`.

G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md:23 — The Context says `common/PROPOSALS.md` has 2 ids, "its summary", and line 30 only says to write the summary without "(RULE-24)". `common/PROPOSALS.md` has 2 lines with ids, but 3 ids. One is in the summary on line 3. The other two are on line 10: "(RULE-24). RULE-24's sentence naming this file changes at the…". That is an inline mention and is not in the summary. The `grep -v` filter hides it, because its "(RULE-24)" matches the list pattern, and line 10 is not in the 36-line count. Consequence: the Task's "every id" and the leftover check still cover it. A builder who follows lines 23 and 30 literally could miss it until the check fails. Evidence: code path (`git grep -n RULE common/PROPOSALS.md`). Origin: new in this work. — Say "3 ids on 2 lines: the summary (line 3) and line 10", and add a line 30 instruction to reword line 10 as brief 9 does for `claude/PROPOSALS.md`: "the charter's sentence naming this file".

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed the open notes. The checker finds each resolved and raises no new note: the gate passes. Nothing is deferred and no known-issues line is written.

read: diff, common/PROPOSALS.md lines 1-12

G1-1 is resolved. The new `test` keeps each suite's status in `rc` through `|| rc=1`, and it runs the tools suite outside `rc` with its output hidden. It ends with `[ $rc -eq 0 ] && ! git grep …`, so the status is 0 only when the suites pass and no hit is left.

G1-2 is resolved. The Context now says "3 ids on 2 lines: the summary (line 3) and line 10". It also tells the builder to reword line 10 to "the charter's sentence naming this file". `common/PROPOSALS.md` lines 1-12 confirm those lines.

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed L1-6 of review lap 1 (`supporting/reviews/phase-2/briefs/lap-1.md`, triage in `triage.md` beside it) and proved the new `test` shape with stand-ins for each step. The checker finds it resolved and raises no new note: the gate passes. Review coverage: not re-reviewed until lap 2. No known-issues line is written.

read: diff

L1-6 [blocking] resolved. The diff settles it: the tools-suite command now ends `|| rc=1` instead of `>/dev/null 2>&1`, so its output is shown and its failure counts toward rc. The line that told the builder to ignore its failures is gone. The named test, `test_revision_tracks_head_independently_of_working_tree`, is in `common/tests/test_amc_check.py:591`, a suite that was already inside rc. It needs a git checkout, and the builder's worktree is one, so it is not an excused failure.

pass
