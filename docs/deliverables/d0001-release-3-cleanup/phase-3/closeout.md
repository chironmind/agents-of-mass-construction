---
type: closeout
summary: Phase 3 (minors-fixed) removed the deferral machinery from common, the Claude edition and (by Codex, in step) the Codex edition, and wrote release 3's review and lap rules back; 10 briefs and 7 Codex commits in two changes, every finding fixed, no known issue added, no RULE-16 change, no extra lap.
phase: 3
---

# Phase 3 closeout

D = `docs/deliverables/d0001-release-3-cleanup`. Paths are under D unless they start with `common/`, `claude/`, `codex/` or `docs/`. Commits are on `amc/d0001/phase-3`. Gate
records: `D/supporting/gates/phase-3/`; laps: `D/supporting/reviews/phase-3/`; decision records: `D/supporting/decisions/`. No lap file or gate record has a `## User decision`
section: no finding or note was accepted, left unfixed, or got an extra lap or attempt. Every minor finding and note was fixed under the user's standing answer at intake
(`D/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`, "Fixed, by your standing word (Recommended)"); nothing was policy-deferred and no risk was
explicitly accepted by the owner. This holds for every entry below unless it says otherwise.

## D/phase-3/wave-1/restore-the-review-rule-in-stage-common.md

- **Built:** `common/reference/stage-common.md` rewritten (704b2fb8, +124/-100): preamble and triage gone, "Review lap" steps 4-8 restored, the lap-3 scope sentence replaced
  by the lap rule's scope, "Approval" and "Known issues" redone, "Send-back" step 1 and "Risk check" step 7 now hand on open minor notes. Merged 5e6e6fc9.
- **Why:** release 3's review rule (every finding fixed, a lap for every fix) had to be back in the shared stage text first.
- **Findings that changed something:** at the briefs stage: lap 1 L1-1 (blocking: the `test` returned the cleanup's exit status, not the checks') and L1-2 (blocking: `test`
  did not fail when the task was undone), both fixed and resolved at briefs lap 2 (see "Before this phase"); gate G1-1 (Send-back step 1 sent only blocking notes) and G1-2
  (Risk check step 7 "release criteria"), fixed in the brief (gate record `brief/restore-the-review-rule-in-stage-common.md`). Build: gate round 1 pass, Codex lap 1 ready, no
  finding (1 of 5).
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none. Open doubt, not a finding: nobody compared steps 4-8 with the pre-readiness text after the build (the lap and gate read
  the brief and charter; risks.md question 6, medium, mitigated by naming the model's line ranges in the brief).

## D/phase-3/wave-1/remove-deferral-from-the-stage-files.md

- **Built:** policy, adoption-check, triage and deferral wording removed from `common/reference/stages/{intake,spec,plan,briefs,merge}.md` and `common/reference/settings.md`
  (f4de7522); `merge.md`'s closeout fields reworded to the charter's. Merged 20222bd1 after fixes 50e5b1cb and 7048a09a.
- **Why:** stage files told agents to read the adopted policy and defer minors (plan → "What goes").
- **Findings that changed something:** briefs lap 1 L1-2 (blocking: `test` could pass with the task undone; `test` changed at brief gate round 3, be87f7ec), fixed, resolved
  at briefs lap 2. Brief gate G1-1/G1-2/G1-3 (wrong line ranges in `intake.md` and `spec.md`, and a `test` that hid the suites' exit status), fixed. Build gate: round 1
  incomplete (checker read the plan and spec in part, ad9ad35c); round 2 G1-1 (`merge.md` → "Closeout" lost "required checks still pass") and G2-1 (`plan.md`'s "selected
  blocker fix"), fixed in 50e5b1cb, round 3 pass (f58084a9). Codex lap 1 (7c47c57c) L1-1 BLOCKING: the fix for G1-1 said "no required regression is left open" with no
  exception, which would stop a closeout the user had told to leave a regression open (`merge.md` → "Closeout"); triage record
  `D/supporting/reviews/phase-3/wave-1/remove-deferral-from-the-stage-files/triage.md` (blocking, fixed); fixed in 7048a09a to "no required regression stays open without the
  user's recorded decision", gate round 4 pass, lap 2 (356384ed) ready and L1-1 resolved. 2 of 5 laps.
- **Policy-deferred findings and consequences:** none. **Risks explicitly accepted by the owner:** none.

## D/phase-3/wave-1/remove-deferral-from-the-agents-and-the-build-stage.md

- **Built:** builder, checker and writer agents, `stages/build.md` and `claude/templates/project-agents.md` stripped of policy, triage and effective-readiness wording; the
  checker tags notes blocking or minor; the host test is renamed `test_the_checker_tags_each_note_by_severity` (97ad614d, +38/-50). Merged 3b3543c5.
- **Why:** the agents' instructions still let a note be deferred or graded by a policy.
- **Findings that changed something:** brief gate G1-1 (the sentence "The orchestrator triages it" in `amc-writer.md` was not in the edit list but the leftover check forced
  it out), fixed in the brief. Build: gate round 1 pass, Codex lap 1 ready, no finding (1 of 5).
- **Policy-deferred findings and consequences:** none. **Risks explicitly accepted by the owner:** none.

## D/phase-3/wave-1/remove-deferral-from-the-templates.md

- **Built:** the three review templates, `closeout.md` and `known-issues.md` carry release 3's severity, lap-3 scope, closeout fields and decision-record wording;
  `OnePolicy` in `common/tests/test_common_layer.py` replaced by `TemplatesFollowReviewRules`, which keeps the "Under legacy" pin (9c904204). Merged 7432d39c.
- **Why:** the templates fed deferral wording to every review and closeout.
- **Findings that changed something:** brief gate G1-1 (the leftover grep also hits `test_amc_check.py:296-318, 860-899, 963`, row 8's lines) and G1-2 (deleting `OnePolicy`
  dropped the "Under legacy" pin), fixed; briefs lap 1 L1-3 (minor: the class name `TemplatesHoldNoDeferral` matched S1) fixed in b67d6624, resolved at briefs lap 2. Build:
  gate round 1 pass, Codex lap 1 ready, no finding (1 of 5).
- **Policy-deferred findings and consequences:** none. **Risks explicitly accepted by the owner:** none.

## D/phase-3/wave-1/remove-deferral-from-the-glossary-and-the-claude-guide.md

- **Built:** `common/GLOSSARY.md` rows "readiness policy" and "triage" deleted, "outcome" and "candidate issue" reworded; the review-feedback bullet of `claude/AGENTS.md`
  follows the charter (b73b3865). Merged e2944702.
- **Why:** the glossary and guide defined and taught the removed terms.
- **Findings that changed something:** briefs lap 1 L1-1 (shared with stage-common) and L1-2 (blocking: `test` could pass with the task undone), both fixed, resolved at
  briefs lap 2; `test` changed at brief gate rounds 2 and 3 (3926b3d0). The round-2 blocking note (an assertion a correct build could not meet) is L1-2's fix kept open, fixed,
  passed in round 3. Build: gate round 1 incomplete (checker read the plan and spec in part, d694d503), round 2 full read, pass (42c3360c); Codex lap 1 ready, no finding (1 of
  5).
- **Policy-deferred findings and consequences:** none. **Risks explicitly accepted by the owner:** none.

## D/phase-3/wave-2/remove-the-adoption-check-and-readiness-md.md

- **Built:** `common/reference/session.md` `## Adoption check` removed, the loop's eight steps kept; `common/reference/readiness.md` deleted (a7527f97, +7/-231). Merged
  bb6b0a84.
- **Why:** the session text asked every run to adopt a review policy and `readiness.md` defined deferral.
- **Findings that changed something:** briefs lap 1 L1-2 (blocking: `test` could pass with the task undone) fixed, resolved at lap 2. Build: gate round 1 pass, Codex lap 1
  ready, no finding (1 of 5).
- **Policy-deferred findings and consequences:** none. **Risks explicitly accepted by the owner:** none.

## D/phase-3/wave-2/write-codex-handoff-1.md

- **Built:** `D/phase-3/codex-handoff-1.md` (5af077b5, 108 lines): what Codex removes in `codex/` before the script goes, one checkable end (S3 empty, S4 only the 16 kept
  fixture lines in 8 files, Codex suite passing at Codex's commit). Merged f4b0856b.
- **Why:** the spec's sequential-handoff rule; row 8's removal would break Codex's calls to `check.readiness_adoption`, `review_readiness`, `POLICY_PATH` and `_review_hash`.
- **Findings that changed something:** brief gate G1-1 (a sentence said wave 1 builds in parallel with this brief), fixed. Build: gate round 1 pass (the checker re-ran the
  handoff's searches, counts matched); Codex lap 1 ready, no finding (1 of 5).
- **Policy-deferred findings and consequences:** none. **Risks explicitly accepted by the owner:** none.

## Codex's change 1 (Codex's own work in step, from handoff 1; not a brief)

- Commits by Codex: f488ce14 (19 files, +236/-778: `amc_policy_adoption.py` and `test_review_readiness.py` deleted, adoption prompts and effective review status retired),
  1b16bd9f (fix of implementation lap 1), 30acc1eb (plan record), d4009f9a (hand-back). Commit bodies: 288 tests passed, S3 none, S4 exactly 16 lines in 8 files; 289 passed at
  1b16bd9f.
- Claude's laps, `docs/supporting/codex-d0001-phase-3/reviews/`. Plan: lap 1 not ready, L1-1 BLOCKING (saved policy question left resume stuck), L1-2 to L1-5 MINOR (no test
  fails if adoption is still checked; checker's tags undefined; searches too narrow; review step short of RULE-11/12), resolved at lap 2; lap 2 ready with edits, L2-1
  (`amc_run.py:680` stage-end instruction) and L2-2 (send-back and gate steps) MINOR, resolved at lap 3, ready. Implementation: lap 1 not ready, L1-1 BLOCKING
  (`amc_run.py:216`: the pin check widened to every question and permission, intake included, a regression) and L1-2 MINOR (`amc-builder.md:44`), fixed in 1b16bd9f, resolved
  at lap 2, ready. All fixed.

## D/phase-3/wave-3/remove-the-readiness-code-from-the-check-script.md

- **Built:** `common/scripts/amc_check.py` lost the readiness code, the adoption check and the triage branch; `test_readiness.py` deleted and the tests pinning them removed;
  `common/tests/test_amc_check.py` gained the class `MachineryGone` (4 tests); `status` keeps per review only the lap count and last verdict (74397dd3, 5 files, +47/-965).
  Merged ab586d96/c93ad8c6.
- **Why:** the script was the last code that read the policy and graded findings (plan `## Briefs`, row 8).
- **Findings that changed something:** brief gate G1-1 (S1 allowance did not cover `MachineryGone`'s own required terms), fixed. Build: gate round 1 pass (96f0dce7), Codex
  lap 1 ready, no finding (1 of 5); Codex suite passed (brief `test`).
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none. The size risk (risks.md question 6, medium) was handled by splitting this brief from the progress-page brief.

## D/phase-3/wave-3/write-codex-handoff-2.md

- **Built:** `D/phase-3/codex-handoff-2.md` (bd200774, 79 lines at merge): Codex removes the fixture adoption records now that `review-admit` needs none. Merged
  b8a50cd8/70a67d32.
- **Why:** handoff 1 kept 16 fixture lines in 8 files only until row 8 landed.
- **Findings that changed something:** brief gate G1-1 (BLOCKING: the `test` used `$P` unquoted with a space, so both greps failed; reproduced by the checker), fixed. Build:
  gate round 1 G1-1 minor (the handoff sent Codex to the plan for S3 and the S2 names), fixed in ce6e98eb (11d8bb49); Codex lap 1 (0c5ce079) L1-1 minor (S2 put a word boundary
  after `_readiness_`, so prefixed identifiers did not match), fixed now in 8eb65718 (`_readiness_[[:alnum:]_]*`), triage
  `D/supporting/reviews/phase-3/wave-3/write-codex-handoff-2/triage.md`; gate round 3 pass, lap 2 (b7c7f761) ready, L1-1 resolved (2 of 5 laps).
- **Policy-deferred findings and consequences:** none. **Risks explicitly accepted by the owner:** none.

## Codex's change 2 (Codex's own work in step, from handoff 2; not a brief)

- Commits by Codex: ac8d2a03 (plan record), 8fba27f1 (8 files, +0/-19: fixture helper, its nine calls, the continuity probe write), 2a27e84c (hand-back): Codex suite 289
  passed, S2/S3/S4 empty (commit bodies). Claude's laps, `docs/supporting/codex-d0001-phase-3/handoff-2/reviews/`: plan lap 1 ready with edits, L1-1 and L1-2 MINOR, resolved
  at lap 2; lap 2 ready with edits, L2-1 MINOR, resolved at lap 3, ready; implementation lap 1 ready, no finding. All fixed.

## D/phase-3/wave-4/update-the-progress-page-and-sweep-the-phase.md

- **Built:** `claude/templates/progress.html` shows a review's raw verdict only (`verdictText` returns `r.verdict || "?"`) and its empty known-issues text says an issue the
  user decided to leave open goes in `docs/KNOWN-ISSUES.md`; new test `test_the_progress_page_shows_the_raw_verdict_only` in `claude/tests/test_host_layer.py` (20d96d67, 2
  files, +11/-13). Merged d4071edc/2fcae1d9. The phase's four leftover searches over the whole tree ran: S2, S3, S4 clean; S1 returned 56 lines against the 37 planned plus
  allowed additions (gate record `wave-4/update-the-progress-page-and-sweep-the-phase.md`).
- **Why:** row 8 removed `effective_verdict`, `deferred_findings`, `accepted_findings` and `unsettled` from `status`, which the page read.
- **Findings that changed something:** briefs lap 2 L2-1 (minor: S1's allowed list omitted row 4's `assertNotIn` lines), fixed in 0ce58f4f, resolved at briefs lap 3. Build:
  gate round 1 pass, Codex lap 1 ready, no finding (1 of 5). Two S1 hits were unlisted: `claude/AGENTS.md`'s `deferred_tools_record` line (the allowed line, moved 2 lines by
  wave 1's b73b3865) and `common/scripts/amc_check.py:452` (an older `issue_provenance` docstring about the user's own decisions, from 71813b83); the checker judged neither a
  leftover, so no edit.
- **Policy-deferred findings and consequences:** none. **Risks explicitly accepted by the owner:** none.

## Before this phase

Not applicable (phase 1 only). For this phase: the risk check (`D/phase-3/risks.md`; medium on questions 6 size and 7 shared resources) and its mitigations, applied in
b40c6f09 before approval, none dropped. The risk report's gate: round 1 G1-1 [minor] (risks.md, the risk report's end-condition sentence; Codex's end condition had two alternatives), fixed, round 2 pass. The
plan's review took 3 of 5 laps (9db05fda lap 1 "ready with edits": L1-1 blocking, S1 contradicted row 8's required tests, fixed in 633c23c9; lap 2 bc657f11 ready: L2-1 minor,
the kept lap-3 scope sentence, fixed in 3d36919d; lap 3 11210fb4 ready, no finding). Plan gate: 7 rounds, notes G1-1, G1-2, G5-1 fixed. Briefs: 3 of 5 laps (lap 1 d8694e2f not
ready, L1-1/L1-2 blocking, L1-3 minor; lap 2 2e906802 ready, L2-1 minor; lap 3 24b40177 ready, no finding), all fixed.

## Changes under RULE-16

None. `git log ddf51a43..amc/d0001/phase-3 -- D/phase-3/plan.md D/spec.md` is empty. After "briefs phase 3: approved after review" (1e554076) the only change to each brief
file is its merge commit flipping `status: approved` to `merged` (checked on 2fcae1d9). The two handoffs were edited before their briefs merged (ce6e98eb, 8eb65718), as
findings, not as changes to an approved document.

## User decisions

User answers (each recorded word for word in a decision record or a commit body):
- Plan approval, asked in plan mode's dialog; answer "User has approved your plan" (ddf51a43; record 6b3154b1,
  `D/supporting/decisions/20261124T084959Z-plan-phase-3-approval.md`). The user approved the plan as put, which listed five choices ("triage" leaves every text; `status` drops
  `unsettled`; `AGENTS.md` lines kept; reviewer-fallback code kept; two Codex handoffs) and the mitigations; the answer does not mention them.
- Wave 1 approval, answer "Continue (Recommended)" (b8f07c71; record `20261124T100834Z-build-phase-3-wave-1-approved.md`). The question omitted the approval brief; the
  commit body records that omission as the session's and holds the brief word for word.
- Wave 2 approval, "Continue, Codex next" (c6ebf8de; record `...120103Z-build-phase-3-wave-2-approved.md`). The question carried a short summary (both changes passed, Codex
  handoff 1 next) and no approval brief; none is recorded for wave 2.
- Wave 3 approval, "Continue, Codex next" (9914b170; record `...133752Z-build-phase-3-wave-3-approved.md`). The question carried a short summary (check-script change,
  handoff 2, the two fixed notes) and no approval brief; none is recorded for wave 3.
- Wave 4 approval, "Continue (Recommended)" (fb5df648; record `...141809Z-build-phase-3-wave-4-approved.md`): nothing deferred or accepted.

The intake standing answer (above) covers every minor finding. Not user answers: "briefs phase 3: approved after review" (1e554076), every gate pass, triage record and
"merged" commit are session acts. Two gate rounds were incomplete (wave-1 stage-files and glossary, round 1): the session reran them without asking. No extra lap or attempt
was asked for; no finding or note was accepted or left unfixed.

## Known issues

- Lines added to `docs/KNOWN-ISSUES.md`: none (`git log -p main..amc/d0001/phase-3 -- docs/KNOWN-ISSUES.md` is empty); nothing was policy-deferred and the user accepted no
  issue.
- Candidates triaged in the phase (`D/supporting/issue-candidates.md`, commit 8478be53), both from the builder of the stage-common brief:
  - `## C22`: other files still cite triage, the adopted policy and extra-lap deferral until the other briefs land. Disposition: scheduled work in this phase (`readiness.md`
    is wave 2's, `claude/AGENTS.md` and the templates wave 1's); no known-issues line. The wave-4 sweep found none left.
  - `## C23`: the closeout might not list an extra lap. Disposition: checked, not an issue; `common/templates/closeout.md` has `## Extra review laps` and
    `common/reference/stages/merge.md` reports it; no known-issues line.
- No standing (not deferred or accepted): the plan's S1 allowed list missed two lines (above); the orchestrator did not add the wave-4 proposal (fix the list or reword the
  docstring at `common/scripts/amc_check.py:452`) to `docs/BACKLOG.md` (fb5df648 body).
- Release blockers and failing required checks: none known; the Codex suite on the phase branch runs next.

## Extra review laps

None. Most laps on one subject: 3 of 5 (plan, briefs); changes at most 2 of 5.

