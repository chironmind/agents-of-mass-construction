---
type: log
summary: plan-phase-2-approval: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Approve the plan for phase 2, "charter" (`docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md`), with its two changes to the spec, or request changes?

**Readiness.** Codex's review used 3 of 5 laps; no extra lap was asked for. Lap 1 was "not ready" with two blocking findings. Both were fixed, and lap 2 reviewed the fix: "ready", nothing new. Your two answers at this stop were then written into the plan, its glossary row and the proposal, and lap 3 reviewed that change: "ready", no finding. The revision put to you is the one lap 3 read. Only lap records were committed after it, so every fix and every change made on your words was reviewed by Codex, not only passed by the checker. Effective readiness: ready. Nothing was deferred and nothing was accepted. The known issues list is unchanged.

**Reviewer's verdicts.**
- Lap 1: not ready, two blocking findings. Both were leftover searches that would fail after a correct change, on lines the brief may not edit:
  - The Touches-check brief's search would find the check's function name in the plan's own new glossary row.
  - The charter brief's demo search would find the plugin glossary's "demo project" row and the word "demonstrated" in the known issues list.
  - Fixed: the row names no function. The demo search now matches whole words and lets the "demo project" row stay until the glossary brief removes it. The writer also re-ran every leftover search and fixed one more of the same kind.
- Lap 2: ready. Both findings resolved, no new finding.
- Lap 3: ready, no finding. It read only the change that records your two answers.

**Checker notes.**
- The plan's gate ran seven rounds: seven minor notes, no blocking one, all fixed and rechecked.
- The spec-change proposal's gate ran two rounds, with no note.
- The risk report's gate ran two rounds: four minor notes, all fixed.
- None is open. Minor notes were fixed, not deferred, by your standing answer at intake.
- The checkers ran searches, not test suites. The plan writer ran the suites on a scratch copy, as the plan's simulations record.

**What you already decided in this stage, recorded word for word.**
- The backlog's Touches check: "Stop the check now (Recommended)". A small wave-1 brief removes that part of the check. Touches lines stay as written, unchecked, until the backlog-and-records phase deletes them.
- "One charter sitting": "Close when phase 2 merges". The entry's rule numbers stay as written; the backlog-and-records phase changes its status.

**The two changes to the spec, applied together when you approve.**
1. The spec, its decisions, "Rule ids".
   - Now: how the backlog check keeps passing while headings change is open for your decision at this stop.
   - Proposed: this phase brings the Touches part of the backlog-tool change forward. The check stops reading Touches from the first wave, and no later phase re-points them. The Touches lines stay, unchecked, their rule numbers meaning release 2's charter, until the backlog-and-records phase removes section tracking.
2. The spec, its decisions, "Entries the intake did not name", the "One charter sitting" entry.
   - Now: whether it closes when this phase merges is put to you at this stop.
   - Proposed: it closes once this phase merges, and like every finished entry it leaves the backlog in the backlog-and-records phase.

To refuse one of them, choose "No, keep planning" and say which.

**Risk mitigations applied to the plan (you may drop any).** The risk report has one medium answer, no high answer and three low ones.
- Size and time (medium).
  - Evidence: the two third-wave briefs that removed rule numbers covered 30 files (458 numbers) and 24 files (221 numbers), and the charter brief rewrites a 386-line charter.
  - Change: the first is split in two and the second in three, so the plan has 12 briefs. The checker agent, the Claude host file and the test that pins their strings sit in one brief. The charter's builder writes its rule-by-rule table into its report for the checker.
- Not applied (low answers): sandbox limits, shared resources and tool facts.
  - Sandbox limits: each brief names its temp folder.
  - Shared resources: say that each brief's temp folder is unique to it.
  - Tool facts: the maintainer rechecks the oldest tool fact first.

**Consequences to know; nothing is deferred.**
- One Codex test fails from the charter's merge until Codex's commit. The third wave starts only once Codex's suite passes again.
- Touches lines go unchecked and may go stale until the backlog-and-records phase. Four backlog commands still read them.
- You approve the charter's wording word for word at the stop after wave 2, with its full text on the progress page. A change you ask for there becomes a new brief, and that stop is asked again. That stop exists because `stops` still includes `wave`; `/amc:settings` changes it.
- The plan reaches `main` only at this phase's merge stop.

**For your word.** Still open from phase 1: the demo rough-idea file (`common/demo/rough-idea.md`). If you want it gone in this release, say so between stages and I give you the exact `/amc:spec` line.

**Two corrections to the brief below.**
- Its part 7 says the 10 Touches lines' 26 rule numbers "are renumbered". They are not changed: by your answer they keep release 2's meaning until the backlog-and-records phase removes them.
- Its part 9 says approving permits "starting wave 1". The next stage writes the 12 briefs, and Codex reviews the brief set. The build, starting with wave 1, follows it. There is no briefs stop, so the first stop after this one is the one after wave 1.

**The approval brief, word for word.**

Approval brief: d0001 phase 2 (`charter`) plan, branch `amc/d0001/phase-2` at 73233092, policy `release-readiness-v1`. Read-only; nothing written. Paths below are relative to `docs/deliverables/d0001-release-3-cleanup/` unless marked. "plan" = `phase-2/plan.md`.

1. GOALS AND NON-GOALS
- Goal (spec.md:118, `## Phases`): lean charter + Claude addendum numbered from 1, in the owner-approved wording; rule citations and the two citation tests removed; every other live rule id handled per `## Decisions` → "Rule ids"; `backlog.py check` passing; both plugin glossaries fixed to match.
- Lean charter: ~30 rules in 165-190 lines; names no demo tool, project or run (spec.md:190-201; plan:60-75).
- Non-goals: records under `docs/supporting/`, `docs/deliverables/` and `docs/deliverables.md` keep their ids (plan:38); `tools/test_backlog.py` and `docs/KNOWN-ISSUES.md` ids stay for phase `backlog-and-records` (plan:33-34); `codex/` and `.codex/config.toml` are Codex's, by handoff (plan:35, 221).

2. WORK APPROVED (12 briefs, 3 waves; plan:277-290)
- Wave 1, briefs 1-4 in parallel, no shared file (plan:226):
  1. Delete the two `CharterCitations` test classes.
  2. Remove `_check_touches`, its call and `sections_of` from `tools/backlog.py`, with their tests; add a passes-with-missing-section test.
  3. Remove ids and citation sentences from `AGENTS.md`, `CLAUDE.md`, `claude/AGENTS.md`; add RULE-25's "tried on other projects" to `AGENTS.md`.
  4. Write Codex handoff 1 (`phase-2/codex-handoff-1.md`).
- Wave 2, alone: 5. Builder drafts `common/CHARTER.md` and `claude/CHARTER.md`, adds the indexed tree to `session.md` → `## Setup`, re-pins `ADDENDUM`, writes its rule-by-rule table into its report (plan:229-230, 189-192).
- Codex handoff 1 (plan:232-264): Codex starts after briefs 1-5 merge and the owner approves the wording. It re-keys `codex/CHARTER.md`, fixes its glossary, drops its 295 ids and citation test, and removes the demo profile (`permissions.toml`, `HOST_FILES`, README and `host-codex.md` paragraphs).
- Wave 3, briefs 6-12 in parallel, after Codex's commit (plan:266-271): 6 common reference and PROPOSALS; 7 common schema, scripts, templates, tests; 8 checker, `host-claude.md` and `test_host_layer.py`; 9 other agents, skills, templates; 10 Claude scripts and tests; 11 both plugin glossaries; 12 `docs/BACKLOG.md`, `docs/GLOSSARY.md`, `docs/PROPOSALS.md`.
- Parallel: only within waves 1 and 3. Wave 2 and the Codex step are sequential.

3. DECISIONS
Owner's, at this stop:
- Stop the Touches check now (`supporting/decisions/20261123T202646Z-plan-phase-2-touches-check.md`). It permits brief 2 to remove the check. Touches lines stay unchecked, with release 2's rule meaning, until `backlog-and-records`. No phase re-points them. Plan:103-117.
- B17 closes when phase 2 merges (`supporting/decisions/20261123T202841Z-plan-phase-2-b17-one-charter-sitting.md`). Brief 12 leaves its 14 prose ids; no brief changes its status (plan:119-124).
- Standing: every minor finding is fixed now (`supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`).
Plan's own readings:
- Ids in pinned strings are handled by simulation-found pins (plan:15-22, 40-58).
- Wave 3 leftover checks run over each brief's own files, because worktrees lack siblings' edits (plan:156-160).
- Closeout writer lists the whole-tree `RULE-[0-9]+` search; 67 files at dbb69fd6, 62 covered by briefs (plan:161-167).
- The "demo project" glossary row stays until brief 11 and must be gone at closeout (plan:154).
Open for the owner after approval:
- The charter and addendum wording, approved word for word at the stop after wave 2 (`amc.json` `stops` is `[plan, wave, merge]`). Full text goes in the question or on the progress page. A requested change is a RULE-16 change: a new brief, and the stop is asked again (plan:89-101).
- Codex's `exclude_archives` is Codex's to judge (plan:248).
- The merge stop.

4. SPEC-CHANGE PROPOSAL (`supporting/phase-2-spec-change.md`)
- Change 1: `spec.md` → `## Decisions` → "Rule ids". Current (lines 18-24): how `check` keeps passing is "open for the owner's decision at phase `charter`'s plan stop" (re-point per phase, or bring the Touches part into `charter`). Proposed (35-41): `charter` brings the Touches part forward, `check` no longer reads Touches from wave 1, no later phase re-points. Fields stay unchecked, ids meaning release 2's charter, until `backlog-and-records` removes section tracking.
- Change 2: `spec.md` → `## Decisions` → "Entries the intake did not name", B17. Current (51-54): whether it closes at merge "is put to the owner at phase `charter`'s plan stop". Proposed (62-66): the owner's answer is that it closes once `charter` merges, and like every finished entry it is removed from the backlog in `backlog-and-records` (intake Q25).
- Both applied on approval; the owner may refuse one in their own words (plan:126-129).

5. CHECKS
- Spec `checks` (spec.md:6): common, claude and tools `unittest discover`; `claude plugin validate claude`; `python3 tools/backlog.py check`. The Codex suite is outside `checks` but runs on the phase branch before merge (spec.md:135, 190-195).
- Briefs add (plan:131-167):
  - Leftover `git grep` searches per brief. Brief 1: `CharterCitations` etc. Brief 2: `_check_touches`, `sections_of`. Briefs 3, 6-12: `RULE-[0-9]+`. Brief 5: `-iwE 'demos?'`, `v1`, `legacy`, `never reused`. Brief 5's `session.md` move is checked by three `git grep` searches.
  - `TMPDIR` under `~/Projects/amc-probes/<dir>`, removed after (plan:212).
  - Baseline failure ignored: `StatusCommand.test_revision_tracks_head_independently_of_working_tree` (plan:21-22).
- Before the merge: the five spec checks; the Codex suite (`TMPDIR` under `~/Projects/amc-probes/`) and `backlog.py check` after Codex's commit and before wave 3 (plan:263-264); the closeout writer's whole-tree search; the closeout gate runs `amc_check.py ... issues --base main` (plan:220).

6. MITIGATIONS
- Applied (commit 98e8e9f7; `phase-2/risks.md` → `## 6. Size and time`, the one medium answer, 0 high):
  - Risk 6. Evidence: brief 6 had 30 files / 458 ids, brief 7 24 files, and brief 5 rewrites a 386-line charter. Change: the common brief is split in two and the claude brief in three (checker, host file and test together), giving 12 briefs; brief 5's builder writes the rule-by-rule table into its report for the checker (plan:189-190, 284-289).
  - Same commit fixed gate notes G3-1, G3-2, G4-1 (plan:132-167).
- Not applied (commit message: "as the procedure says"; each low answer's mitigation in one line):
  - 4 (Sandbox limits): each brief names `TMPDIR` and its removal; the handoff is a file (risks.md:36).
  - 7 (Shared resources): state that `<dir>` is unique per brief (risks.md:54). Plan:212 still says only `<dir>`.
  - 9 (Tool facts): the maintainer rechecks the worktree fact first, then the other two (risks.md:66); the waves do not wait for it.
- The scout's candidate on a long charter in one question is not a defect. The progress page carries it, per plan:94-97 and `issue-candidates.md` `## C16`. Nothing is deferred.

7. POLICY-DEFERRED LIMITATIONS AND ACCEPTED RISKS
- Policy-deferred: none. Gate rounds 1, 3 and 4 minors were fixed now (`gates/phase-2/plan.md`, lines 10, 60, 88), as were the risk-gate minors (`gates/phase-2/risks.md`, lines 10, 32).
- Accepted risks: none recorded.
- Consequences the plan discloses:
  - Codex's suite fails from brief 5's merge until Codex commits: `References.test_shared_named_actions_and_host_rules_are_defined` (plan:52-53, 97).
  - Touches lines go stale and unchecked. `overlaps`, `drift`, `commits` and `touched` still read them (plan:115-117). 10 lines (26 ids) are renumbered.
  - Release 2 still reads `docs/KNOWN-ISSUES.md` with its one id (plan:34).
  - Phase 1's closeout "Left as is" items (C14 and similar) were not accepted by the owner (`phase-1/closeout.md`, header paragraph); they are not new here.

8. REVIEW COVERAGE
- Codex lap 1 (`supporting/reviews/phase-2/plan/lap-1.md`, 82-105): not ready, 2 BLOCKING. L1-1: the glossary row names `_check_touches`, which brief 2's leftover check forbids and brief 2 cannot edit. L1-2: the demo search hits the "demo project" row and "demonstrated" words. Both were fixed at 663ab278 (gate round 6 pass); `triage.md` confirms both blocking, none deferred.
- Lap 2 (`lap-2.md`, 92-116): ready, no findings; both earlier findings RESOLVED. It reviewed 663ab278.
- Lap 3 (`lap-3.md`, 100-119): ready, no findings. It reviewed the diff since lap 2, up to 653a7918, i.e. the owner's two answers, the glossary row and the spec-change proposal. Laps used 3 of 5.
- Latest revision: Codex reviewed it (lap 3). Commits after it (c728817c, 73233092) are lap records only.
- Gates, plan: 7 rounds.
  - Round 1: 4 minors G1-1 to G1-4, fixed.
  - Round 2: pass.
  - Round 3: 2 minors, fixed.
  - Round 4: 1 minor, fixed.
  - Round 5: pass.
  - Round 6: pass, blocker fix.
  - Round 7: pass, owner's edits.
- Gates, spec-change: round 1 pass, round 2 pass. Gates, risks: round 1 had 4 minors, round 2 pass.
- Side notes in the gate dispositions: round 4's checker wrote `~/Projects/amc-probes/h.txt` and the session removed it (line 88); round 2's aside on the `stage-common.md` 222 line hint was folded into the revision (line 34).

9. WHAT APPROVING PERMITS, AND WHAT IT DOES NOT
- Permits: applying spec changes 1 and 2 to `spec.md`; starting wave 1 (briefs 1-4); brief 5's drafting; the glossary row **Touches check** (`docs/GLOSSARY.md`, added by this plan).
- Does not permit:
  - Approval of the charter wording; that is the stop after wave 2, and nothing later starts before it (plan:101).
  - Wave 3 or Codex's step before wave 2's stop.
  - Changing `main`; brief 5 merges only to the phase branch, and `main` changes only at the merge stop (plan:92-93).
  - Closing B17 now; that waits for the merge, and its removal for `backlog-and-records`.

Observations that would have gone to a file (not written):
- The plan's "Every brief" note (plan:212) does not say `<dir>` is unique per brief (risk 7, not applied by the procedure). Parallel wave-3 briefs could share a probes folder. This could go on the `docs/supporting/amc-notes.md` if wanted.

doubt: Whether the glossary row's last sentence ("by the owner's answer at that phase's plan stop") reads right once approved. The diff shows it at the latest revision, and the gate round 7 passed it; I did not check the row's description against `tools/backlog.py`.
doubt: spec.md `checks` is on line 6 and its `## Checks` list at lines 125-136; I did not verify that the "Codex suite" first-clause wording at spec.md:135 and 183-186 is the exact intended text.

candidate issue: none

(The two doubts, as the session checked them: the row's definition was checked against `_check_touches` in `tools/backlog.py` by gate rounds 1 and 2 (note G1-3 and its fix), and its last sentence by round 7; the spec's `checks` line is in its frontmatter, as quoted.)

**To read the whole documents.** `docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md` (290 lines, status draft) and `docs/deliverables/d0001-release-3-cleanup/supporting/phase-2-spec-change.md` (67 lines). Both are also on the progress page, https://claude.ai/artifact/DBHhpqsK1Egj6HxRxfN6ia.

**How to answer.**
- Approving applies the two changes to the spec, sets the plan to approved and commits it as `plan phase 2: approved by user`. The next command is `/amc:pbbm`, which writes the 12 briefs.
- To change anything, including dropping a mitigation or refusing a change, choose "No, keep planning" and type the change in your own words. It goes to a fresh writer, and this question is asked again.

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** Implement the following plan:
