---
type: log
summary: Pre-review gate of phase-3/closeout: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): no blocking note. The eight minor notes G1-1 to G1-8 go to a fresh writer and are fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. The `read:` line holds every path under the task's `Must read:`. Commands: `frontmatter`, `caps` and `issues --base main` ok.

Doubts settled:
1. The extra `## User decisions` heading is acceptable. It adds no contradiction with the template or charter, and the template has no other place for the user's answers. No note.
2. Settled by reading docs/supporting/codex-d0001-phase-3/. The draft's description of 1b16bd9f matches Codex's implementation lap 1 (`reviews/implementation/lap-1.md`: L1-1 BLOCKING at amc_run.py:216, L1-2 MINOR at amc-builder.md:44) and lap 2 (ready). But the draft gives no tags and leaves out the other findings in those records (see G1-2).
3. Settled. The 56 against 37 count is in the wave-4 gate record (round 1, S1 section), not only the approval brief. The 289 count is in the Codex handback, `checks.md` and the commit bodies of d4009f9a and 2a27e84c. The draft does not claim to have rerun either.
4. Settled. The wave-1 omission matches the b8f07c71 body and the decision record `20261124T100834Z-build-phase-3-wave-1-approved.md`.

Facts I confirmed against sources:
- diffstats and merge commits for every entry;
- lap and gate ids, commits and rounds;
- the Known issues section (docs/KNOWN-ISSUES.md has no phase diff; C22 and C23 dispositions match);
- Changes under RULE-16 (`git log ddf51a43..HEAD` over plan.md and spec.md is empty; brief files change only in the "merged" commits);
- no `## User decision` in any lap or gate record.

read: the draft is ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/closeout.md. Lap files and gate records were read in full only for their findings, outcome and disposition sections (the lap prompts were skipped).
read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/closeout.md, ~/Projects/amc-release/common/templates/closeout.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/risks.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-1.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-2.md, every brief under ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/, wave-2/, wave-3/ and wave-4/ (all 10), every lap file and triage.md under ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-3/ (plan, briefs, wave-1 to wave-4), every gate record under ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/gates/phase-3/ (brief/, wave-1 to wave-4, plan.md, risks.md), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/issue-candidates.md, ~/Projects/amc/docs/KNOWN-ISSUES.md, the decision records 20261122T175241Z-intake-minor-findings-fixed-now.md, 20261124T084959Z-plan-phase-3-approval.md, 20261124T100834Z-build-phase-3-wave-1-approved.md and the wave-2, wave-3 and wave-4 approval records under ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/, ~/Projects/amc/docs/supporting/codex-d0001-phase-3/ (plan.md, checks.md, handback.md, reviews/plan/lap-1..3.md, reviews/implementation/lap-1..2.md, handoff-2/ plan.md, checks.md, handback.md, reviews/plan/lap-1..3.md, reviews/implementation/lap-1.md), the output of `git log --format='%h %s%n%b' main..amc/d0001/phase-3`, `git log -p main..amc/d0001/phase-3 -- docs/KNOWN-ISSUES.md`, and `git show --shortstat` for the commits cited in the draft

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/closeout.md:39-46 and :77-80 — The stage-files and glossary entries leave out briefs lap 1 L1-2 (BLOCKING). In supporting/reviews/phase-3/briefs/lap-1.md, L1-2 names `remove-deferral-from-the-stage-files.md:10` first and the glossary brief as well. It says the declared test could pass with the task undone. Both briefs' `test` fields were changed to fix it: stage-files at gate round 3 (be87f7ec), and the glossary brief at gate rounds 2 and 3 (3926b3d0). The glossary entry mentions only L1-1 and an unnamed round-2 "blocking note", which is L1-2 kept open as an incomplete earlier fix. The stage-files entry lists only G1-1 to G1-3 from the brief gate. Evidence: code path (lap-1.md Open findings item 2; brief gate records round 3 of stage-files, rounds 2-3 of glossary). Origin: new in this closeout. — Add L1-2 (blocking, fixed, resolved at briefs lap 2) to both entries' "Findings that changed something", and name the glossary round-2 note as L1-2.
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/closeout.md:105-109 and :137-138 — The two Codex-change entries cite Codex's lap findings only from a commit body and give no tags. They say "Codex's records were not read here", but the records exist in docs/supporting/codex-d0001-phase-3/. They show change 1's plan lap 1 "not ready" (L1-1 BLOCKING, L1-2 to L1-5 MINOR) and plan lap 2 "ready with edits" (L2-1, L2-2 MINOR). Implementation lap 1 was "not ready": L1-1 BLOCKING (amc_run.py:216, the stage gate's pin check widened to every question and permission, including intake) and L1-2 MINOR (amc-builder.md:44). Lap 2 resolved both. Change 2's plan laps had L1-1, L1-2 and L2-1, all MINOR, and lap 3 was ready; its implementation lap 1 was ready with no finding. The closeout summary claims every finding fixed, yet a Codex BLOCKING finding about a required-behaviour regression appears in no tagged form. Evidence: code path (the lap files named). Origin: new in this closeout. — Cite docs/supporting/codex-d0001-phase-3/ and list each finding with its id, tag and the lap that resolved it, as the brief entries do.
G1-3 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/closeout.md:156-160 — "Before this phase" gives the plan's gate rounds and notes but leaves out the risk report's gate (supporting/gates/phase-3/risks.md): round 1 G1-1 [minor] at risks.md:109 (Codex's end condition had two alternatives), fixed, round 2 pass. The plan approval's own brief reported it. Evidence: gate record. Origin: new in this closeout. — Add one clause for the risk report's gate and its G1-1.
G1-4 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/closeout.md:3 — The frontmatter summary says "3 Codex commits". The history has 7 commits whose subject starts `d0001 phase 3:` (f488ce14, 1b16bd9f, 30acc1eb, d4009f9a in change 1; ac8d2a03, 8fba27f1, 2a27e84c in change 2). The body lists them correctly, so the summary contradicts it. Evidence: `git log main..amc/d0001/phase-3`. Origin: new in this closeout. — Say "7 Codex commits in two changes".
G1-5 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/closeout.md:171-174 — "It confirmed five choices ... none dropped" is stated as if the answer said it. The recorded answer is only "User has approved your plan" (decision record 20261124T084959Z-plan-phase-3-approval.md, plan mode's dialog, labels not delivered). The record does not state a confirmation of the choices or that no mitigation was dropped. Earlier closeouts (C20 candidate notes) settled that a closeout states only what the record shows. Evidence: the decision record. Origin: new in this closeout. — Reword to: the user approved the plan as put, which listed five choices and the mitigations (the answer does not mention them).
G1-6 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/closeout.md:176-177 — The closeout discloses that wave 1's approval question omitted the approval brief. For waves 2 and 3 the commit bodies (c6ebf8de, 9914b170) and the 10-line decision records hold only a short summary question, with no approval brief word for word. Wave 4's record holds one. The closeout says nothing about waves 2 and 3. Whether the procedure required it is unverified here, because stage-common is not in my inputs. Evidence: decision records 20261124T120103Z and 20261124T133752Z against 20261124T141809Z. Origin: unknown. — State, for waves 2 and 3, what the question carried and that no approval brief is recorded, or cite where it is.
G1-7 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/closeout.md:39, :41, :44, :55, :150 — These cite another markdown document by line number: `intake.md:55-60`, `spec.md:16-18`, `merge.md:47` (twice), `plan.md:16`, `amc-writer.md:47` and `claude/AGENTS.md:178`. This is the RULE-2 pattern of citing a document by lines instead of its section heading, and the lines will move. The wave-4 entry's `:178` (allowed `:180`) already shows the drift. Evidence: code path (the cited lines). Origin: new in this closeout. — Cite by section heading where one exists, for example `merge.md` → "Closeout", or name the quoted sentence and the commit instead of a line number.
G1-8 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/closeout.md:44 and :131 — The draft's convention (lines 9-11) says paths are under D, yet these two give the triage records as `reviews/phase-3/wave-1/.../triage.md` and `reviews/phase-3/wave-3/.../triage.md`. Under D they resolve to D/reviews/…, which does not exist. The real location is D/supporting/reviews/phase-3/…. The next agent following the stated convention would not find them. Evidence: ls of the supporting folder. Origin: new in this closeout. — Write them as `D/supporting/reviews/phase-3/wave-1/remove-deferral-from-the-stage-files/triage.md` and likewise for wave 3.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): no blocking note. G1-1 to G1-7 are reported resolved. G1-8 stays open as an incomplete earlier fix (same ID), and G2-1 is new; both minor, and both go to a fresh writer and are fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. Commands: `frontmatter`, `caps` and `issues --base main` ok.

read: git diff c24f8d9b -- closeout.md (the diff output was truncated, so I read the full revised closeout.md instead), D/supporting/decisions/20261124T120103Z-build-phase-3-wave-2-approved.md, plus ls of docs/supporting/codex-d0001-phase-3/ (reviews, handoff-2/reviews), the decisions folder, grep for `.md:<n>` cites, a backtick-parity check on the draft, git log count of `d0001 phase 3:` commits. I did not read stage-common.

Per note:
- G1-1 resolved. The stage-files entry (closeout.md:33-34) adds L1-2 (blocking, fixed, resolved at briefs lap 2, `test` changed at gate round 3, be87f7ec). The glossary entry (66-68) names the round-2 blocking note as L1-2's fix kept open.
- G1-2 resolved. Both Codex entries (92-99, 125-127) cite `docs/supporting/codex-d0001-phase-3/reviews/` and `.../handoff-2/reviews/`. Both paths exist. Each finding is listed with id, tag and resolving lap, including the BLOCKING `amc_run.py:216` regression.
- G1-3 resolved. Line 145 adds the risk report's gate: round 1 G1-1 [minor], fixed, round 2 pass.
- G1-4 resolved. The summary now says "7 Codex commits in two changes"; git log shows 7 `d0001 phase 3:` commits.
- G1-5 resolved. Lines 160-161 now say the user approved the plan as put and that the answer does not mention the choices or mitigations.
- G1-6 resolved. Waves 2 and 3 (164-167) say the question carried a short summary and that no approval brief is recorded. The wave-2 decision record matches (short summary question only).
- G1-7 resolved. The `intake.md`, `spec.md`, `merge.md`, `plan.md`, `amc-writer.md` and `claude/AGENTS.md` line cites are gone, replaced by section headings or sentences. One markdown line cite remains, which I raise as G2-1 below.
- G1-8 NOT RESOLVED. Line 38 now reads `D/supporting/reviews/phase-3/wave-1/.../triage.md`. Line 120 (wave-3 handoff-2 entry) still reads `reviews/phase-3/wave-3/write-codex-handoff-2/triage.md`, which does not resolve under D. Change it to `D/supporting/reviews/phase-3/wave-3/write-codex-handoff-2/triage.md`.

Rewrap check: no other text changed in meaning, and all backtick spans are balanced and unbroken.

notes:
G1-8 [minor] open — closeout.md:120 still gives the triage record as `reviews/phase-3/wave-3/write-codex-handoff-2/triage.md` (without `D/supporting/`). Under the draft's "paths are under D" convention this resolves to a folder that does not exist. Evidence: code path (line 120). It is an incomplete earlier fix (line 38 was fixed). Change it to `D/supporting/reviews/phase-3/wave-3/write-codex-handoff-2/triage.md`.
G2-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/closeout.md:145 — the added clause cites `risks.md:109`, a line number into another markdown document (RULE-2). The line will move. Evidence: code path (the line). Origin: new in the G1-3 fix. Change it to "(risks.md, the risk report's end-condition sentence)" or cite the gate record `D/supporting/gates/phase-3/risks.md` G1-1 without a line number.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): pass. G1-8 and G2-1 are reported resolved and no new note is raised; no note of this subject is open, deferred or accepted. Commands: `frontmatter`, `caps` and `issues --base main` ok.

read: diff (git diff e1745d36 for closeout.md), listing of supporting/reviews/phase-3/wave-3/write-codex-handoff-2/ and supporting/gates/phase-3/

G1-8 [minor] resolved. Line 120 now reads `D/supporting/reviews/phase-3/wave-3/write-codex-handoff-2/triage.md`, and that folder exists with triage.md in it.

G2-1 [minor] resolved. Line 145 no longer cites `risks.md:109`. It now reads "risks.md, the risk report's end-condition sentence", with no line number.

pass
