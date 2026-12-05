---
type: log
summary: Pre-review gate of phase-3/plan: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): no blocking note. The two minor notes, G1-1 and G1-2, go to a fresh writer and are fixed now, none deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. The `read:` line holds every path under the task's `Must read:`.

I checked the plan against the repo at `1ed9fae8`. The structure holds: waves, files per brief and the table all fit. I found no blocking note and two minor notes. The extra checks (test pins, no session work, facts looked up) found nothing else.

What I checked:
- **Fixed ranges and counts.**
  - The line numbers in `stage-common.md`, `session.md`, `amc_check.py`, `test_amc_check.py` and `test_host_layer.py` match the plan.
  - S1 gives 530 lines in 33 files, and the 37 staying lines add up (10+6+8+2+4+1+2+2+2).
  - The Codex S3 counts are 8 lines in 5 files, with the other Codex searches matching too.
  - `f7e6c6cb` touched 39 files, and `f7e6c6cb^:<path>` exists for every model file I tried.
- **Test pins.**
  - Every test that pins what a row changes is in that row's files, or is a read-only pin that stays true: `ScopedProcedures` and the two `References` tests.
  - Test files appearing in two rows sit in different waves: `test_amc_check.py` in rows 4 and 8, `test_host_layer.py` in rows 3 and 8.
  - No other test pins the status keys row 8 removes (`unsettled`, `effective_verdict`, `gate_complete`), `review-admit`'s "No review policy" refusal outside `LapNeedsThePolicy`, or `readiness`. `test_readiness.py` reads no text a wave 1 or 2 row changes, and `test_deliverables.py:176` is covered by row 8.
- **Codex in step.**
  - Codex's texts cite only `stage-common.md` → "Approval" and → "Changes to approved documents" (regex scan of `codex/`), so waves 1 and 2 break no Codex section reference.
  - `amc_package.py` gathers `common/reference` by `rglob`, so deleting `readiness.md` is not a missing input.
- **Session work and user work.** I found no work assigned to the session beyond the spec's own "run the Codex suite before the merge question", and nothing left to the user that an agent could look up.

Notes:

1. `G1-1` is `[minor]` and sits at `claude/templates/progress.html:581`. Row 8 edits only `:234-245` of this file, but line 581 reads `"No known issues. Deferred limitations and accepted risks go in docs/KNOWN-ISSUES.md."`.
   - **Trigger:** the S1 search (`defer`, case-insensitive) matches this line. It is in none of the 37 stay-lines.
   - **Consequence:** row 8 runs S1 on its own files (this file included) and finds 38 lines, not 37. The brief gives no instruction for a hit inside its own files. The page also keeps telling users that "deferred limitations" go in the list.
   - **Evidence:** code path, `renderKnown` in `progress.html`, and the S1 output above. Origin: new in this plan.
   - **Fix:** add `progress.html:581` to row 8's edits (reword to the user's decision), or add it to the stay list and make S1 say 38.

2. `G1-2` is `[minor]` and sits at `common/templates/known-issues.md:8` (and `:3`, `:9-10`). Row 4 names only `:12-16` of this file.
   - **Trigger:** the template's own line 8 says `decision: <the provenance record's path>`. Row 1 and the "Fixed between rows" list say `decision: <path>`, the path being a decision record.
   - **Consequence:** the template keeps "provenance record", a deferral-machinery term, and disagrees with the rewritten `stage-common.md` → "Known issues". S1 cannot catch it because "provenance" is not in its pattern. Evidence: file read, `git diff f7e6c6cb^ HEAD` on this template, where `f7e6c6cb^` had "the decision record's path". Origin: new in this plan.
   - **Fix:** say in row 4 that the whole template (frontmatter summary, line 8 and lines 9-16) takes the model's wording with "decision record's path".

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/closeout.md, ~/Projects/amc/AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/claude/tests/test_host_layer.py, ~/Projects/amc/common/tests/test_common_layer.py; also searched with git grep and sed, and the `f7e6c6cb` and `f7e6c6cb^` revisions: common/CHARTER.md (`## Review`), common/reference/*, common/templates/*, common/scripts/amc_check.py, common/tests/*, claude/agents/*, claude/templates/*, claude/AGENTS.md, codex/ (read-only)

notes:
G1-1 [minor] claude/templates/progress.html:581 — S1 matches the user-facing string "Deferred limitations and accepted risks go in docs/KNOWN-ISSUES.md." (code path: `renderKnown`). Row 8 edits only `:234-245` and S1 expects 37 stay-lines, so row 8's leftover check finds 38 with no instruction for the extra hit. New in this plan. — Add `:581` to row 8's edits (reword to the user's decision), or add it to the stay list and make S1 say 38.
G1-2 [minor] common/templates/known-issues.md:8 — the template's line 8 says `decision: <the provenance record's path>` while row 1 and "Fixed between rows" say `decision: <path>`, a decision record. Row 4 names only `:12-16`, so the template keeps "provenance record" and disagrees with the rewritten `stage-common.md` → "Known issues". S1 cannot catch it. Evidence: file read and `git diff f7e6c6cb^ HEAD` on this template. New in this plan. — Name the whole template (summary line, line 8, lines 9-16) in row 4 as taking the model's wording with "decision record's path".

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): pass. G1-1 and G1-2 are reported resolved and no new note is raised; no note of this subject is open, deferred or accepted. The writer's addition in row 4 ("the user's decision" in place of the model's "explicit deferral") was put to this round and found consistent.

pass

G1-1 [minor] resolved. Row 8's progress.html entry (plan lines 282-284) now also rewrites renderKnown's empty-list text at :581. I read that line in claude/templates/progress.html and it is the string S1 matched. S1's stay count of 37 stays correct, since :581 is neither on the stay list nor left unhandled. progress.html is already in row 8's file list (plan line 297). Grep over claude/tests found no test pinning the string, which matches the plan's "No test pins it."

G1-2 [minor] resolved. Row 4 (plan lines 183-185) now names the whole common/templates/known-issues.md (summary line, :8, :9-16). The wording is the model's, with `decision: <the decision record's path>`. That matches the model's line 8 in `git show f7e6c6cb^:common/templates/known-issues.md`.

The writer's addition ("the user's decision" in place of "explicit deferral") is consistent. In S1's scope (common), known-issues.md:12-13 currently matches "deferred" and "Policy deferral", and the template is not on the stay list. So the rewritten lines must contain no `defer` or `polic`, and "the user's decision" meets that. The wording also matches plan line 22 ("only by the user's recorded decision"). The model's own "explicit deferral" would have added a hit that S1's 37 does not allow for. Dropping the model's "(RULE-36)" from the summary line matches the plan's "no rule id". I did not read the spec's text on this wording, so I could not check the addition against it directly.

The diff introduces no new problem: no line numbers, counts or test pins changed, and S1's 37 is unchanged.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md (diff plus lines 100-114, 244-256 and 290-300), ~/Projects/amc/common/templates/known-issues.md, ~/Projects/amc/claude/templates/progress.html (:579-583), git show f7e6c6cb^:common/templates/known-issues.md, diff

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations
- Disposition (orchestrator, 2026-11-24): pass. No note was open and none is raised; no note of this subject is open, deferred or accepted.

Round 3 recheck of phase-3/plan: every check holds. I found no new note.

1. Mitigations applied.
   - Row 8 is now split into rows 8 and 9. The plan reports this in its summary line (9 briefs, 4 waves) and in the Briefs table.
   - Row 1 names the model's line ranges. They match a heading grep of `f7e6c6cb^:common/reference/stage-common.md`: steps 4 to 8 start at 293, 303, 307, 315 and 333, and "Known issues" is `:604-639`.
   - Row 7's handoff carries the single checkable end, and wave 3's start condition cites it.
   - S2's `codex/` part is narrowed to the `check.`/`amc_core.` pattern.
   - Each builder gets its own `TMPDIR` folder.
   - The deviation is justified. `claude/tests/test_host_layer.py:177` reads `amc_check.ORIGINS`, and `ORIGINS` is defined at `common/scripts/amc_check.py:458`, inside the block row 8 removes. Row 9 therefore has to follow row 8.

2. Tightening. The rewrapped passages keep the same content. I checked Approach "What stays", "Codex in step", the Row 3 and Row 4 bullets, the Row 8 bullet list and the Row 7 bullets. The "validation" bullet was merged into the end-condition bullet, and the "start and end conditions" bullet was reworded to match.

3. Plan rules.
   - Test files in two rows sit in different waves. `test_host_layer.py` is in rows 3 (wave 1), 8 (wave 3) and 9 (wave 4). `test_amc_check.py` is in rows 4 (wave 1) and 8 (wave 3).
   - No two briefs in one wave share a file.
   - The table has one row per brief, 9 in all.
   - `test_host_layer.py:130-138` and `:245-252` read `progress.html` but assert none of the removed names, so "keep passing" holds. A grep for `progress.html` over the test directories shows no other test pins the page.

4. Numbers.
   - S2's `codex/` grep returns exactly 8 lines, the same 8 as S3, and none is a `from amc_core import` line.
   - `codex/scripts/amc_core.py` has `check` at `:7-18` and `__getattr__` at `:22-23`.
   - `POLICY = check.POLICY_PATH` at `codex/scripts/amc_policy_adoption.py:15` is hit through `POLICY_PATH`, which is S3's hit. A bare `POLICY` is not a hit.
   - The risk report's concern about `progress.html:239` (`deferred_findings`) is now handled. Row 9 owns that file, and row 8's checks cover only its own files.

5. Session work. The plan assigns no new work to the session. "The session runs the Codex suite before the merge question" was already in the plan before this revision.

read: docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, docs/deliverables/d0001-release-3-cleanup/phase-3/risks.md (lines 60-115), diff, claude/tests/test_host_layer.py (lines 125-140, 243-254, and the `ORIGINS` grep), codex/scripts/amc_core.py (lines 1-30), common/scripts/amc_check.py (lines 455-460), claude/templates/progress.html (grep only), the pre-readiness stage-common.md model via git show f7e6c6cb^ (heading grep), and codex/ (S2 and S3 greps)

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: inputs correction (orchestrator's hand-in)
- Disposition (orchestrator, 2026-11-24): pass. No note was open and none is raised; no note of this subject is open, deferred or accepted. This revision has three writer passes since round 3, none prompted by a note: the first draft's writer was kept out of the supporting folder, so it lacked the exploration reports the spec's Decisions → "Inputs" makes inputs to each plan; a writer reconciled the plan with them; a second completed row 7's list of Codex texts, which the first raised; a third added Codex handoff 2 (row 9) so the fixtures handoff 1 must keep are removed within this phase, as the spec's Constraints (lines 58-80) allow. The re-wrap of twelve blocks to about 116 columns was put to this round and found readable, with no split called for.

All five checks pass, and I found no new note. I ran the greps myself; the non-obvious results are below.

**1. Soundness against the spec and the reports**
- **Handoff order:** the two-handoff order meets the spec's Constraints (lines 58-80). Each handoff starts only after the waves before it, its own row included, have merged. Claude work resumes only once that handoff is committed.
- **Inputs bullet:** it cites report sections that exist, all four of them: `core-check-scripts.md` §2, §3, §6 and `procedures-and-texts.md` §4. `charter.md` → `## 6. Glossary (V unless marked)` also exists.
- **Row 1 step 6:** the "release-risk sentence" drop traces to `procedures-and-texts.md` → `## 3. Slop`.
- **Report claims spot-checked at HEAD:**
  - Rows 2, 3, 5 and 6 cover the "Step 7 complete?" table row of `procedures-and-texts.md` §4: Setup 4, Loop 4 and 7, Asking, Progress page, the re-check line in the stage files, merge's "Merge" check, the spec's Inputs policy line and `amc-issue-triage`.
  - `amc_check.py:1393-1395` is the adoption refusal.
  - `test_iteration.py:607-610` holds the "No review policy" pin followed by `self.adopt()`.
  - `test_runtime.py:45-50`, `amc_review_session.py:584-587` and `test_deliverables.py:20` are as described.
  - `AGENTS.md:117` and `:258-259`, `CLAUDE.md:32`, `host-claude.md:57, 110`, `claude/AGENTS.md:78, 180` and `docs/GLOSSARY.md` are the stays S1 lists.
  - `claude/AGENTS.md:81-86` is the text row 5 rewrites.
  - `progress.html:234-245` and `:581` are what row 10 edits.
- **Codex calls into the script:** every Codex use of the script's removed behaviour (`check.*` names, the status `readiness` key at `amc_review_session.py:548-551`, `amc_run.py`'s adoption tool) is in handoff 1's go list. Codex does not read `unsettled` or `effective_verdict` outside that list.
- **Test dependencies:** `test_deliverables.py:176` imports `test_readiness.Records`, and `test_readiness.py` itself imports `test_amc_check`. Row 8 removes both together. `test_common_layer.py:67` reads `readiness.md`. Row 4 (wave 1) drops that test before row 6 (wave 2) deletes the file.

**2. Handoff order and the counts**
- **S1:** 530 lines in 33 files, matching the plan.
- **S3:** 8 lines in 5 files, matching.
- **S4:** 39 lines in 11 files, matching.
- **S4 after handoff 1:** I counted the lines that survive once `amc_policy_adoption.py`, `test_review_readiness.py` and the agents are gone. The result is 16 lines in 8 files: `amc_review_session.py`, `test_deliverables.py`, `test_iteration.py`, `test_review_budget.py`, `test_review_policy.py`, `test_review_sessions.py`, `test_runtime.py` and `test_shared_runtime.py`.
- **S2 over `codex/`:** 8 lines, matching.
- **S2 over the tree:** the hits fall in `amc_check.py`, `test_readiness.py`, `readiness.md`, the row-8 test edits, `progress.html` and `test_host_layer.py:177`. Each is in a row's files.
- **Suites:** before row 8, review-admit still refuses without an adoption record, so the fixtures must stay. After handoff 1 Codex's tests no longer pin the refusal. After row 8 the fixtures are dead, and handoff 2 removes them. The Codex suite therefore has a passing state at each stage.
- **Handoff 2's tally:** "9 calls in 7 files" counts `test_deliverables.py:20` among the calls and also lists it separately. The tally is consistent.

**3. Plan rules**
- **Tests per row:** the tests that pin a row's behaviour are in that row's files. `test_host_layer.py` is in rows 3, 8 and 10, in waves 1, 3 and 4. `test_amc_check.py` is in rows 4 and 8, in waves 1 and 3.
- **Shared files within a wave:** none. Rows 8 and 9 share none.
- **Table:** it has 10 rows with kebab-case-able titles. Nothing is assigned to the session beyond the Codex-suite run the spec requires. Nothing is left to the user.
- **Brief size:** I did not measure it. The plan's own size note makes row 8 the largest.

**4. Re-wrap**
- The plan is still 300 lines but now 26,328 characters, up from 23,460 at round 3. Phase 2's approved plan has 26,861 characters in 290 lines, so the density is comparable.
- Only 9 lines exceed 116 columns, and the highest is about 116. I found no column rule in `AGENTS.md`, the plan stage file or `docs/templates`.
- The wrapped S1 and S2 command code spans cross line breaks, but each stays within one list item and is readable. I found no line that is hard to read and no place where a split is needed. I raise no note.
- The plan sits exactly at its 300-line cap, so any later growth would force a split.

**5. Content drops**
- The word-diff shows only rewordings, additions for handoff 2 and S4, and the `codex/` path prefixes removed from citations. The deleted wave-2 start-condition text is now in "Codex in step". The old row-7 lists were replaced by a fuller one. Nothing is lost.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md (lines 40-139), diff, the section headings and the relied-on sections of ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/core-check-scripts.md and ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/procedures-and-texts.md, the section headings of ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/charter.md and ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/backlog-and-known-issues.md, repo greps and line reads

pass

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-24): no blocking note; L1-1 is reported resolved. The minor note G5-1 goes to a fresh writer and is fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed.

L1-1 is resolved. I raised one new minor note, on row 3.

**1. L1-1 resolved.**
- The new S1 clause allows only "row 8's new class `MachineryGone`; no other line" (plan.md:103). Row 8 puts all four required new tests in that one class (plan.md:268).
- Those tests are the `review-admit` run with no `review-policy.md`, the release-2 adoption-record fixture, the `readiness` exit-2 check and the triage-shaped `issues` line. Their matching lines (`review-policy`, `adoption`, `readiness`, `triage`) therefore fall inside the allowed class.
- Production code and texts get no new allowance. The stay list stays at 37 lines and the other 493 lines still must go.
- S2 and S4 are unaffected. S2 covers `common claude tools AGENTS.md CLAUDE.md`, and a fixture string such as `amc-review-policy` is not an S2 name. S4 covers `codex/` only.
- One small ambiguity: the line `class MachineryGone(GitRepo)` does not itself match the S1 regex. A builder will read "the class" as its body, so I raised no note.

**2. Counts.** The diff changed only lines 103 and 268. The 530 lines in 33 files and the 37 stay lines each appear once (plan.md:97) and are unchanged, so they stay consistent. The new class is an addition on top of the stay lines and is not counted in the 37.

**3. Other rows.**
- Row 3 has the same kind of defect (note G5-1 below).
- Rows 1, 2, 4, 5, 6, 9 and 10 add no test whose lines match S1.
  - Row 4 removes `OnePolicy`. Its other `test_amc_check.py` lines are left unchanged.
  - In row 8, the `test_host_layer.py:166-177` edit writes out the five origins. `amc_check.py:458` shows the origin words (`confirmed regression`, `unknown` and so on) do not match S1.
  - In row 8, `test_deliverables.py:175-186` is removed. Row 8's other `test_amc_check.py` removals (`LapNeedsThePolicy`, `POLICY_RECORD`, `adopt`) only take away S1 lines.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md (diff, lines 85-300), ~/Projects/amc/claude/tests/test_host_layer.py (lines 160-185 and grep), ~/Projects/amc/common/tests/test_amc_check.py (grep), ~/Projects/amc/common/scripts/amc_check.py (grep of `ORIGINS`), ~/Projects/amc/common/tests/test_common_layer.py (grep), ~/Projects/amc/common/tests/test_deliverables.py (grep)

notes:
L1-1 [blocking] resolved
G5-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md:165 — Row 3 says to "re-pin `test_the_checker_tags_each_note_under_the_one_policy` (`:179-183`)" and does not say to rename it.
- **Problem:** The method name contains "polic". It matches S1 at `claude/tests/test_host_layer.py:179`, and S1 does not list it (S1's `test_host_layer.py` lines are not on the stay list). `test_host_layer.py` is one of row 3's files, so a builder who keeps the name fails its leftover check, which is the same kind of defect as L1-1.
- **Evidence:** code path. `git grep` over `claude/tests/test_host_layer.py` matches lines 149, 150, 179 and 182. Row 3 rewrites 149-150 and 182 but not the name on 179.
- **Origin:** new in this work.
- **Tag:** I tagged it minor and not blocking. The name is the only match, a builder can see it, and the fix is a one-word rename. The plan does not say to rename, and the old name "under_the_one_policy" is the wrong name once the policy is gone. The `[blocking]` bar is not met.
- **What to change:** Row 3 should say to rename the test to a name matching no S1 term, for example `test_the_checker_tags_each_note_by_severity`. It should also say the reworded `AgentReplies` docstring and the new tag-line assertions contain no S1 term, other than the `assertNotIn("release-readiness-v1", …)`.

## Round 6 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-24): pass. G5-1 is reported resolved, L1-1 stays resolved, and no new note is raised; no note of this subject is open, deferred or accepted.

G5-1 [minor] resolved. Plan lines 169-172 now say to rename the test to `test_the_checker_tags_each_note_by_severity`. They also say the new name, docstring and assertions hold no S1 term except the `assertNotIn`.

Evidence:
- I ran S1's pattern `readiness|review-policy|triage|polic|defer|adoption` (case-insensitive) on the new name. It has no match.
- S1 on `claude/tests/test_host_layer.py` still matches lines 149, 150, 179 and 182. Row 3 rewrites all four: 149-150 by the docstring reword, 179 by the rename, and 182 by the re-pin to the new tag line.
- `git grep -n test_the_checker_tags_each_note_under_the_one_policy` matches only `claude/tests/test_host_layer.py:179` outside records. The other hits are in phase-2 plan and wave files and in gate records. None of them are code or live text.

L1-1 stays resolved. S1 at lines 102-103 still allows `assertNotIn` lines and row 8's new class `MachineryGone`, and line 268 of the plan still defines that class. The diff did not touch either place.

Row 4's `OnePolicy` bullet (line 181) is one line now, with the same words as the two lines before. The diff changes nothing else. The plan is still 300 lines.

I found no new problem.

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md (lines 94-104, plus grep hits at 169-172, 268), ~/Projects/amc/claude/tests/test_host_layer.py (grep only)

pass

## Round 7 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 2's minor finding
- Disposition (orchestrator, 2026-11-24): pass. L2-1 is reported resolved and no new note is raised; no note of this subject is open, deferred or accepted.

L2-1 resolved.

Evidence:
- `common/reference/stage-common.md:257-258` has the sentence "From lap 3, keep the unresolved-blocker/fix scope with necessary affected-boundary evidence." `git grep -n "unresolved-blocker" -- common claude tools codex` finds only that one line.
- Plan row 1 (plan.md:139-142) now says that sentence becomes the lap rule's scope. From lap 3, a lap reads only the earlier findings and the fix's diff, with the affected-boundary evidence it needs. The rest of the paragraph stays, so the continuation mechanics are kept.
- plan.md:57 (Approach, "What stays") now keeps that first paragraph "but its lap-3 scope sentence (row 1)". The old contradiction is gone.
- The replacement agrees with the spec's lap rule (spec.md:163: "From the third lap, a lap reads only the earlier findings and the fix's diff"). It also agrees with row 4 (plan.md:175), where the templates' lap-3 paragraph is "every open finding plus the fix's diff".
- The word-diff shows no content dropped at lines 81-84, which are re-wrapped only. The plan is still 300 lines. The diff adds no S1 terms, since the new text names "unresolved-blocker" only as quoted text to replace. The GLOSSARY diff is empty.

Minor observation, not a note: plan.md:139 shows the sentence as "From lap 3, keep the unresolved-blocker/fix scope …", which matches the real text at `stage-common.md:257-258`.

read: diff, ~/Projects/amc/common/reference/stage-common.md (lines 250-265), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md (grep and excerpts only), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md (grep only)

pass
