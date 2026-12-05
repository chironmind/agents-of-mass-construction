---
type: log
summary: Pre-review gate of phase-2/plan: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): no blocking note. The four minor notes, G1-1 to G1-4, go to a fresh writer and are fixed now, none deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. The `read:` line holds every path under the task's `Must read:`.

Gate round 1, `full`, phase-2 plan (`charter`) of d0001. I found no blocking note. Four minor notes follow.

Extra checks:
- **1 (pinning tests, waves, shared files):** holds. `git grep` over `common/tests`, `claude/tests` and `tools` finds the two `CharterCitations` classes at the cited lines (`common/tests/test_amc_check.py:1410-1428`, `claude/tests/test_host_layer.py:273-301`). It also finds the `ADDENDUM` pin (`:187-192`, test `:224-227`), the checker string (`:183`), `section()` (`:199-202`) and the `## Scratch (RULE-22)` pin (`:256`). Only `test_host_layer.py:215` reads a glossary, for forbidden words. The three files in two rows are in different waves: `test_amc_check.py` (briefs 1 and 6, waves 1 and 3), `test_host_layer.py` (briefs 1, 5 and 7, waves 1, 2 and 3) and `session.md` (briefs 5 and 6, waves 2 and 3). No two briefs in one wave share a file. The 30 and 24 id-bearing files in `common/` and `claude/` match briefs 6 and 7 exactly. Id counts match: guides 22, 4 and 16; `BACKLOG.md` 65; `docs/GLOSSARY.md` 2; `docs/PROPOSALS.md` 1; `codex/` 295; `tools/test_backlog.py` 4 lines; `docs/KNOWN-ISSUES.md:108`. No file outside the table carries ids. The `-i demo` leftovers it lists match what the repo shows.
- **2 (no work for the session, nothing left to the user that an agent could look up):** holds. The Touches and B17 questions are the spec's own open items. The spec-change application follows `stage-common.md` → "Spec-change proposal".
- **3 (scope):** holds. The plan covers phase `charter` only, has `ui: no` and no User interface section, and runs 252 lines. I could not check the briefs' own length because they are not written yet.
- **4 (Touches decision):** the facts check out. I verified the 10 open-entry Touches lines (394, 557, 558, 606, 642, 677, 714, 715, 904, 1849), their 26 ids and B13's line 572. I also verified `_check_touches` at `backlog.py:412-441`, called at 380, with `sections_of` as its only helper. Of the figures I could not re-derive, only the not-done entry counts (50, 46, 291) are unverified. The plan states the owner's decision and recommends (b) without presuming it.
- **5 (approval of the charter wording):** fits the stages. Brief 5 merges to the phase branch only, and the `wave` stop after wave 2 asks for word-for-word approval with the text in the question. A change request becomes a new brief and a repeat of the stop. The plan covers the case where `wave` has left `stops`, and it invents no answer.
- **6 (glossary term):** alphabetical placement and form are right; see G1-3 for accuracy.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/closeout.md, ~/Projects/amc/AGENTS.md, ~/Projects/amc/claude/AGENTS.md, ~/Projects/amc-release/common/templates/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/charter.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (Q1, Q2, Q4, Q10, Q11, Q12, Q15-Q18, Q26, Q27), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/risks.md (## 6), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/phase-2-spec-change.md, ~/Projects/amc/common/reference/stage-common.md (470-510), diff (git diff -- docs/GLOSSARY.md), plus read-only greps and line reads of tools/backlog.py, tools/test_backlog.py, common/tests, claude/tests, codex/tests/test_host_layer.py, codex/scripts/amc_package.py, docs/BACKLOG.md, common/reference/session.md, settings.md, host-claude.md.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md:74 — The plan cites other documents by line numbers alone, against RULE-2. Examples: `common/CHARTER.md:231-249` (line 74); `settings.md:44, 46` and `stage-common.md:223` (line 76); `claude/AGENTS.md` 37, 77, 125, 209, `host-claude.md:354`, `stages/intake.md:51` and `docs/BACKLOG.md` 343 and 1085 (line 142); `AGENTS.md:16`, `claude/AGENTS.md:11` and `:98-100` (lines 162-163); `codex/README.md:33-39`, `host-codex.md` 546-551 and `visuals.md:88, 110` (lines 218-221). A builder or the Codex handoff writer must locate the text by line. If the file shifts, they can edit the wrong text. Evidence: code path (the plan text). Origin: new in this work; phase 1's gate raised the same kind of note. Change: cite each by section heading and quote the sentence. For example, `common/CHARTER.md` → "Where records live", the RULE-22 bullet. Line numbers may follow as a hint.
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md:155 (also :104 and the table's "Remove rule citations" briefs) — Brief 2 says to delete `sections_of` at `tools/backlog.py` "156-160". The function is at 158-162: lines 156-157 are blank, `def sections_of` is at 158 and its body is 159-162. Deleting 156-160 would leave the last two body lines orphaned, so the module would fail to parse. A builder following the numbers breaks `tools/backlog.py`; the `tools` suite would catch it before the gate passes. Evidence: code path (`grep -n sections_of tools/backlog.py` gives 158, 422, 425). Origin: new in this work. Change: say 158-162, or better, "the function `sections_of`".
G1-3 [minor] ~/Projects/amc/docs/GLOSSARY.md:36 — The "Touches check" row says the check requires each item to name an existing file and section. In `_check_touches` (`tools/backlog.py:412-441`) the requirement is narrower or wider in four ways. Items marked `unknown`, `none` or `new`, and `(new)` sections, are exempt. For a built or done entry, an item may exist at its first commit's parent instead of now. It also rejects a Touches with no item and a malformed Touches line. The row also ends with a decision status ("is the owner's answer at that phase's plan stop") that goes stale once the owner answers. A reader gets a wrong picture of what is dropped under (b), against RULE-14. Evidence: code path (`_check_touches`). Origin: new in this work. Change: define it as "the check in `tools/backlog.py check` that every Touches item of an entry names a file and section that exist now (or at the first commit's parent for a built or done entry), with `new`, `unknown` and `none` items exempt". Drop the sentence about the owner's answer, since the plan holds that.
G1-4 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md:74 — The "How checked" command `git grep -nE "wave-1/\|<brief>\.md\|deliverables\.md +"` reads literally. In ERE, `\|` is a literal pipe, so run as written it searches for the string `wave-1/|<brief>.md|deliverables.md +`, which no file contains. "No hit" would then prove nothing about whether the tree already lives in `common/reference` or `claude/reference`. The `\|` is probably the Markdown table-cell escape, but an agent reading the raw file copies it. I confirmed that the unescaped alternation also gives no hit today in `common/reference` and `claude/reference`, so the claim itself is true. Evidence: code path (git grep ERE semantics). Origin: new in this work. Change: write the pattern without the backslash, or give three separate searches, and say the table-cell escape is not part of the command.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): pass. G1-1 to G1-4 are reported resolved and no new note is raised; no note of this subject is open, deferred or accepted. The checker's aside on one line hint (`stage-common.md` "Risk check", 222 not 223) is not a note: the plan's line numbers are hints under quoted text. It is folded into the plan's next revision, and disclosed at the plan's approval if none comes.

All four open notes are resolved and I found no new note.

- G1-1 [minor] resolved. The cited line numbers in the diff now come with a section heading and a quoted sentence, and the line numbers are described as a hint (plan lines 13-14). I checked a wide sample against the files and they match:
  - `common/CHARTER.md` → "Where records live", the RULE-22 bullet "The layout shows the order of the work." and the text "New records resolve below fixed indexed roots:".
  - `session.md` → `## Setup` and "Asking the user".
  - `settings.md` → "The questions", `claude/AGENTS.md` → `## Layout`, `## Verified tool facts`, `## Conventions`, and `host-claude.md` → `## Project files`.
  - `intake.md` → `## The interview`, `readiness.md` → `## Classify and record`, `amc-checker.md` → `## Both`.
  - The BACKLOG Touches lines (394, 557, 558, 606, 642, 677, 714, 715, 904, 1849, 572) fall under B9, B13, B14, B15, B16, B17, B24 and B58.
  - The BACKLOG entries B8 (line 343) and B31 (line 1085) and their subsections.
  - Test class and function names: `ReviewLap.section`, `AgentReplies.test_the_checker_tags_each_note_under_the_one_policy`, `SmallItems.test_the_session_and_every_agent_keep_scratch_out_of_tmp`, `References.test_shared_named_actions_and_host_rules_are_defined`, and the `Check.*` and `SectionKeys.*` tests in `tools/test_backlog.py`, including the three cases at lines 178-180.
  - `.codex/config.toml`'s first comment, `KNOWN-ISSUES.md` line 108, `amc_check.py` line 436 (in `cmd_decision`), and the Codex lines in `amc_package.py`, `host-codex.md`, `README.md`, `visuals.md` and `test_evidence.py`.
- G1-2 [minor] resolved. The plan now says `sections_of` at 158-162 and names the function. In `tools/backlog.py` the function is at lines 158-162, and its only callers are lines 422 and 425, inside `_check_touches`. The plan's "which only it calls" is accurate.
- G1-3 [minor] resolved. The "Touches check" row in `docs/GLOSSARY.md` now matches `_check_touches` in `tools/backlog.py`: items now or at the first commit's parent for a built or done entry, `new`, `unknown` and `none` exempt, `(new)` sections exempt, a Touches with no item rejected, and a malformed Touches line rejected. The stale owner-answer sentence is gone.
- G1-4 [minor] resolved. The check is now three separate searches: `git grep -n "wave-1/"`, `git grep -nF "<brief>.md"` and `git grep -nE "deliverables\.md +"`. The plan says there is no alternation, so no table-cell escape. I ran all three over `common/reference` and `claude/reference` and each gave no hit.
- The `codex/README.md` widening is accurate. Lines 33-37 are the "For demos, `demo/permissions.toml` is an opt-in project profile …" paragraph. Lines 38-42 are the "Before loading the deny profile or running `init` under it, …" paragraph, which ends "…clean-tree requirement.". Lines 546-551 of `host-codex.md` are the `exclude_archives` paragraph under `## Project files`, which starts at line 530.

One cosmetic drift, not a note: the `stage-common.md` "Risk check" sentence "Run it after a spec's or a plan's draft passes the pre-review gate" is on line 222, not 223. Line 223 holds the `spec-and-plans` values, and the plan gives line numbers only as hints.

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations
- Disposition (orchestrator, 2026-11-23): no blocking note. The mitigation of the risk report's answer 6 is reported applied in full. The two minor notes, G3-1 and G3-2, verify the two problems the mitigation's writer reported and left alone; they go to a fresh writer and are fixed now, neither deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed.

Round 3 recheck: the mitigation is applied correctly and I found no new defect in the diff. Both problems the writer reported are real, so I raised them as minor notes. They come from earlier rounds, not from this revision.

Check 1 (mitigation). It is applied in full and matches the report.
- Brief 6 is split into briefs 6 and 7, and brief 7 into briefs 8, 9 and 10, all in wave 3.
- Each pinned string sits in the same brief as the test that pins it. Brief 8 holds `ReviewLap.section`, the checker string and `## Scratch`, each with its test in `test_host_layer.py`, plus `amc-checker.md` and `host-claude.md`.
- Brief 5 writes its rule-by-rule table into its report for the gate's checker.
- The `stage-common.md` line hint is now 222.
- No file is shared within wave 3. `session.md` is only in brief 6 and `test_amc_check.py` only in brief 7. `test_host_layer.py` is in brief 8 only, `claude/PROPOSALS.md` only in brief 9, and the other files appear once each.
- Counts and orderings agree everywhere I looked: the summary, the area table, the leftover-check table, the Touches decision (11 briefs under (a), 12 under (b)), the B17 section, wave 3, Codex handoff 1 and the `## Briefs` table.

Check 2 (nothing else changed). The tightening cut no required fact. The Touches check, B17 and the approval route read as before.

Check 3 (writer's two problems).
- Problem 1 (`ADDENDUM`) is true. `claude/tests/test_host_layer.py` line 187 has `ADDENDUM = "- **RULE-3, RULE-12 The reviewer** …"` and line 227 has `assertNotIn("**RULE-3 The reviewer** …")`. Brief 5 re-pins `ADDENDUM` to the new addendum, which is keyed by lean ids, so a `RULE-n` stays in brief 8's file. The plan says "`ADDENDUM` stays brief 5's" (line 207) while the leftover table (line 151) still expects none in brief 8's files. The old brief 7 row had the same conflict.
- Problem 2 (whole-tree check) is true. The general check (plan lines 170-172) runs `git grep` over the whole tree and treats any hit outside the brief's files as a blocker in its report. `build.md` step 1 creates each brief's worktree from the phase branch, so it does not contain the sibling briefs' unmerged edits. Each wave-3 builder would therefore see its siblings' ids. Builders report such hits and do not edit them (`build.md` step 3 report lines, `unsettled:`), so the stage is not blocked. Seven parallel briefs make the noise larger than before the split.

read: docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, diff, claude/tests/test_host_layer.py, ~/Projects/amc-release/common/reference/stages/build.md

notes:
G3-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md:151 — Trigger: brief 8's leftover check runs `RULE-[0-9]+` over its files and expects none. Consequence: `claude/tests/test_host_layer.py` keeps `RULE-n` in `ADDENDUM` (the new addendum is keyed by lean ids, line 187) and in `assertNotIn("**RULE-3 The reviewer** …")` (line 227). The builder must either break the pin or report a false hit. Evidence: code path, `test_host_layer.py` lines 187 and 227 against plan lines 151 and 207. Origin: the old brief 7 row had it too; this revision carried it over, so it is an existing limitation. I kept it minor because the builder can see the intent and the suites pin the ids. — Give row 8 its own "what stays": the ids in `ADDENDUM` and the kept `assertNotIn` string.
G3-2 [minor] docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md:170 — Trigger: each wave-3 builder runs the leftover check as `git grep -n` over the whole tree in its own worktree, which `build.md` step 1 creates from the phase branch without the sibling briefs' unmerged edits. Consequence: every hit in a sibling's files is reported as a blocker, which is up to 6 false blockers per brief and 7 parallel briefs. Evidence: code path, plan lines 170-172 and 151 against `build.md` steps 1 and 3. Origin: an existing limitation, now more likely after the split. — Say that for briefs 6 to 12 the check runs over the brief's own files (as row 151 reads), and that hits elsewhere in wave 3 are not blockers.

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: risk mitigations
- Disposition (orchestrator, 2026-11-23): no blocking note. G3-1 and G3-2 are reported resolved. One new minor note, G4-1: it goes to a fresh writer and is fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. The checker wrote one scratch file outside the repo by mistake (`~/Projects/amc-probes/h.txt`, its list of 67 file names); the session looked at it and removed it. The fix writer's line in `docs/supporting/amc-notes.md` (a plan whose last wave runs in parallel has no brief that sees the whole tree after it merges) is committed with this round.

Recheck of round 4. G3-1 and G3-2 are resolved. The closeout route does not breach RULE-13, but I raise one minor note because it is weak.

Evidence I used:
- The diff.
- merge.md → "Closeout" and "Approval".
- `git grep -lE 'RULE-[0-9]+' 26a5ab7e` against the `## Briefs` table (plan lines 283-300).

**G3-1.** Resolved. Row 8 of the leftover-check table now has its own "what stays". It names `ADDENDUM` (brief 5's re-pin, with its lean ids) and the `assertNotIn` string "**RULE-3 The reviewer** is Codex, run read-only". That matches the contested lines in `test_host_layer.py`.

**G3-2.** Resolved. Briefs 6 to 12 now run the check over their own files, in a worktree that lacks their siblings' edits. A hit in a wave-3 sibling's files is no longer a blocker. Briefs 1 to 5 keep the live-areas search.

**Coverage claim.** The writer's claim holds. At 26a5ab7e, every live non-Codex, non-record file holding `RULE-[0-9]+` is in some brief's file list. The only exception is `docs/KNOWN-ISSUES.md`, which stays. The other file not in the table is `.codex/config.toml`, Codex's area. The plan does not state this.

**Closeout route.**
- **RULE-13:** no breach. The work goes to the closeout writer and its checker, not to the session. The session only asks the merge question, which `merge.md` → "Approval" assigns to it.
- **Whether the search would run:** this is weak.
  - `merge.md` → "Closeout" lists the writer's inputs and what to tell it, and neither includes a leftover search.
  - The checker's "same commands" are the writer's git commands plus `<check> issues --base main`.
  - So the search runs only if the writer takes it from the plan, and the checker has no instruction to run or verify it.
  - A hit found at closeout also has no fix path. "Checks on the phase branch" is triggered only by a failing `checks` command, not by a closeout finding. The only route left is an owner question.

G4-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md:170-173 — Trigger: the whole-live-areas `RULE-[0-9]+` search is assigned to the closeout writer, and the plan is the only thing that tells it to run it. `merge.md` → "Closeout" does not list it, and the checker's commands are the writer's. Consequence: the search can be skipped silently, and a hit it finds has no fix path before the merge question. Evidence: code path, `merge.md` "Closeout" and "Checks on the phase branch". The file-coverage check I ran at 26a5ab7e supports the fix below. Origin: new in this fix. — State the coverage fact in the plan: every live file holding an id at 26a5ab7e is in a brief's file list, `docs/KNOWN-ISSUES.md` stays, and Codex's files are Codex's. Then each brief's own-files check already covers the tree, and the closeout search can be a confirmation the writer lists among its commands rather than the only safeguard.

Side effect to disclose: one of my commands wrote a scratch file at `~/Projects/amc-probes/h.txt` (67 lines, a list of file names). I did this by mistake and it breaks the inspect-only rule. It is outside the repo and can be deleted.

notes:
G3-1 [minor] resolved
G3-2 [minor] resolved
G4-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md:170-173 — the closeout search is not required by `merge.md` and has no fix path — state the coverage fact in the plan (every live id-holding file is in a brief's list except `docs/KNOWN-ISSUES.md`, which stays) and have the closeout writer list the search among its commands

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, revision: risk mitigations
- Disposition (orchestrator, 2026-11-23): pass. G4-1 is reported resolved and no new note is raised; no note of this subject is open, deferred or accepted. The fix's writer reported writing one list file to `/dev/shm` and one to `.git/`, both deleted at once; the session found neither left and `~/Projects/amc-probes/` intact.

read: docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc-release/common/reference/stages/merge.md, diff

The G4-1 coverage fact holds. At HEAD dbb69fd6, `git grep -lE 'RULE-[0-9]+'` less `codex/` and the records lists 67 files.
- 62 of them are in `## Briefs`: the three guides (brief 3) plus 12 files in brief 6, 18 in brief 7, 3 in brief 8, 16 in brief 9, 5 in brief 10, 2 in brief 11 and 3 in brief 12.
- The other five are the two charter files, `tools/test_backlog.py`, `docs/KNOWN-ISSUES.md` and `.codex/config.toml`. The plan places each of them, and they match its table above.

The closeout search is worded as a confirmation only and assigns nothing to the session. `merge.md` → "Closeout" lists the plan among the writer's inputs, says the checker's commands are the writer's, and says the writer "runs these itself". So "reads this plan", "lists them among its commands" and "its checker's too" claim no step `merge.md` lacks. Naming hits is the plan's own addition to the writer's instructions and is not attributed to `merge.md`.

The rewording of `## Approach`, "Brief 12" and `### Wave 3` cut no required fact.

G4-1 [minor] resolved

pass

## Round 6 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-23): pass. The two blocking review findings the fix addresses, L1-1 and L1-2, are reported resolved, and no new note is raised; no note of this subject is open, deferred or accepted. The checker's aside on `-w` (an identifier such as `demo_x` would not match; none is in the tree today) is not a note. Brief 4, the Codex handoff, removes nothing, so it has no leftover row, as phase 1's handoff brief had none.

I re-ran brief 2's and brief 5's searches as the plan now writes them, on the working tree with output piped and records excluded. Both findings are settled.

- **L1-1 [blocking] resolved.**
  - Brief 2's search over the live areas now hits only `tools/backlog.py` and `tools/test_backlog.py`, brief 2's own files.
  - `docs/GLOSSARY.md` has no hit now. The reworded "Touches check" row (line 36) names no function.
  - The row is true under both options. Under (b) the check goes in phase `charter`. Under (a) it goes with section tracking in `backlog-and-records`. Both are covered by "in phase `charter` or with section tracking, as the owner decides at phase `charter`'s plan stop".
  - `docs/BACKLOG.md` has no hit either.
- **L1-2 [blocking] resolved.**
  - Brief 5's `-iwE 'demos?'` over the live areas hits only the lines the plan lists as staying. These are the `claude/AGENTS.md` lines 37, 77, 125 and 209, `claude/reference/host-claude.md` line 354, `common/reference/stages/intake.md` line 51, `docs/BACKLOG.md` lines 343 and 1085, and the two `docs/GLOSSARY.md` rows.
  - The `common/GLOSSARY.md` "demo project" row (line 21) is now allowed until brief 11, and the plan requires it gone at closeout.
  - The `common/CHARTER.md` hits fall inside brief 5's own files.
  - The remaining hits are in `codex/` and are covered by "Codex's lines until handoff 1". They are `codex/README.md`, `codex/demo/permissions.toml`, `codex/reference/host-codex.md`, `codex/reference/visuals.md`, `codex/scripts/amc_package.py` and `codex/tests/test_evidence.py`. This includes "For demos," at `codex/README.md` line 33.
  - The old non-word-aware hits are now only "demonstrat…" words (`common/CHARTER.md` 103, `common/GLOSSARY.md` 24, `readiness.md` 52, `docs/KNOWN-ISSUES.md`). Those are not demo logic.
- **Word-aware search coverage.** `-w` treats `_` as a word character, so an identifier like `demo_x` would slip past. The tree has no such identifier today: a search for `demo` that excludes whole-word matches finds only "demonstrat…" words. `demo-restart` and `amc-demo` still match.
- **Leftover-checks scope rule.** "Over their row's scope, else the live areas" is consistent with the rows. Brief 3 is scoped to the guides, and 6 to 12 to their own files. The exception "unless its row keeps it or it is in a wave-3 sibling's files" matches the rows. The "demos?" wording drops the "demonstrat…" bullets, and no required fact was cut. Brief 4 has no row; that predates this fix.

pass

## Round 7 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits
- Disposition (orchestrator, 2026-11-23): pass. The revision records the owner's two answers at this stop (`supporting/decisions/20261123T202646Z-plan-phase-2-touches-check.md`, `supporting/decisions/20261123T202841Z-plan-phase-2-b17-one-charter-sitting.md`) in the plan and the plan's own glossary row; no note is open, deferred or accepted.

Round 7 recheck: no new notes (no G7-n) and none open.

- Touches check: the "Touches decision" section now gives one instruction, matching the owner's answer. Brief 2 removes `_check_touches`, its call and `sections_of`, with their tests, and Touches lines stay unchecked until phase `backlog-and-records`. The facts the answer rests on are kept: 50 entries, 10 lines, 26 ids, and `overlaps`, `drift`, `commits` and `touched` still reading Touches lines. Option (a)'s re-pointing, its handoff-1 line for B13 and its "12 brief 5" dependency are gone. Brief 2 is intact in the notes, the waves and the briefs table. The 12-brief count and the waves are unchanged.
- B17: the section now says B17 closes at this phase's merge, and that brief 12 leaves its 14 prose ids and its 12 Touches ids. The "stays open" branch is gone. The leftover row 12 and the brief 12 note match ("it closes"; "Touches stay as written"). No line treats either decision as open. Both match the decision records word for word.
- Glossary: the "Touches check" row's new last sentence ("Removed in release 3, in phase `charter`, brief 2, by the owner's answer at that phase's plan stop") is accurate and names no function. I re-ran `git grep` over `docs/GLOSSARY.md` for brief 2's four names (`_check_touches`, `sections_of`, `"Touches" has no item`, `touch file`). It returned no hits, which matches the plan's "none".
- Nothing else changed in meaning: the summary line and the spec-change paragraph were reworded to match the answers. The leftover table, the closing table, the wave rows and the wave 3 dependency line differ only where an answer required.

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261123T202646Z-plan-phase-2-touches-check.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261123T202841Z-plan-phase-2-b17-one-charter-sitting.md

pass

## Round 8 (recheck)

- Checked: `2ad41b56` (the correction's own commit; this commit adds only this round)
- Send-backs: 0 of 2, revision: RULE-16 small correction made in the briefs stage (the row for RULE-22's indexed tree in `## Approach`)
- Disposition (orchestrator, 2026-11-23): pass, no note; no note of this subject is open, deferred or accepted. The correction answers blocking note G1-1 of `supporting/gates/phase-2/brief/write-the-lean-charter-and-its-claude-addendum.md`, round 1, which found the same search in the brief and in this row.

The change resolves the problem and raises no new note.

- **Passes after a correct move:** The new check is `git grep -nE "^  spec\.md$"` over `common/reference` and `claude/reference`. The only hit in the evidence search is the legacy tree's own line, `common/CHARTER.md:205`, which is outside both searched folders. The indexed tree's line is `      spec.md, risks.md, design/`, which does not match, so a correct move adds no hit. That is the line G1-1 said broke the old `deliverables\.md +` check.
- **Keeps the row's meaning:** Together with the `wave-1/` and `<brief>.md` searches, it still catches a copy of the legacy tree. It uses a legacy-only line that is exact, so copied text would match it.

read: diff, common/CHARTER.md (lines 195-262), git grep evidence

pass
