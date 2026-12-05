---
type: closeout
summary: Phase 2 (charter) built 12 briefs in 3 waves plus Codex's handoff change - lean charter approved word for word, rule ids and citation tests removed, Touches check stopped; nothing policy-deferred or added to the known issues list; one checker note (wave 2 G1-1) accepted by the user as it is.
phase: 2
---

# Phase 2 closeout

D = `docs/deliverables/d0001-release-3-cleanup`. Records: gates `D/supporting/gates/phase-2/`, laps and triage `D/supporting/reviews/phase-2/`, decisions `D/supporting/decisions/`, candidates `D/supporting/issue-candidates.md`. Policy `release-readiness-v1` (`docs/supporting/review-policy.md`). "Recheck <hash>" is the commit of the gate round that found the fix resolved. Every minor finding or note below was fixed now by the user's standing word (`20261122T175241Z-intake-minor-findings-fixed-now.md`: "Fixed, by your standing word (Recommended)"), except wave 2's gate G1-1, kept unfixed by the user's own answer (see that entry).

## phase-2/wave-1/remove-the-rule-citation-tests.md

- **Built:** deleted `CharterCitations` whole from `common/tests/test_amc_check.py` and `claude/tests/test_host_layer.py`, plus the then-unused `import re` in the common file (c8c54403).
- **Why:** the lean charter numbers rules from 1 and no text cites ids; the spec removes both classes.
- **Findings that changed something:** brief gate G1-1 (minor, `import re` is unused after the delete), recheck 2a75a7c1. Brief-set lap 1 L1-4 (blocking, the `test` returned the suites' status before the leftover search), fixed 3194fbba. Build: gate round 1 pass, lap 1 ready, no finding.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## phase-2/wave-1/stop-the-backlog-check-reading-touches.md

- **Built:** removed `_check_touches`, its call and `sections_of` from `tools/backlog.py`, and their tests; added a test that an entry naming a missing section or file passes `check` (1698a87c). Touches stay parsed for `overlaps`, `drift`, `commits`, `touched`.
- **Why:** the user's plan-stop answer "Stop the check now (Recommended)" (`20261123T202646Z-plan-phase-2-touches-check.md`): the renumbering breaks 10 Touches lines and later phases rename more sections.
- **Findings that changed something:** brief gate G1-1 (minor, leftover search unscoped, hits in records) and G1-2 (minor, `test` returned `rm`'s status), recheck 0cdffb39. The orchestrator found L3-2's escaped-quote defect in this `test` too, fixed ec85ca8b. Build: gate pass, lap 1 ready. The new test fails on the code before the wave (session probe, wave 1 approval record).
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none. Consequence of the user's decision (not a deferral): Touches lines go unchecked and may go stale; `overlaps`, `drift`, `commits`, `touched` still read them, until backlog-and-records.

## phase-2/wave-1/remove-rule-citations-from-the-guides.md

- **Built:** removed every rule id, `(RULE-…)` heading list and the "every rule cites its charter rule" promise from `AGENTS.md`, `CLAUDE.md`, `claude/AGENTS.md`; added "Each release is tried on other projects." to `AGENTS.md` → "How changes are made" (7710b0f4).
- **Why:** the lean charter renumbers rules, so ids in guides would go stale.
- **Findings that changed something:** brief gate G1-1 (minor, a "never write RULE" line against two Touches-key bullets), recheck 1cdb7fe3. Lap 1 L1-1 (blocking, `test` lost the suites' status), fixed da8eff03. C17 (builder, the `test` exits 1 before and after: `-t .` makes unittest refuse the two folders): RULE-16 small correction 4666ba71. Build: gate round 1 incomplete (49e4ad7e, guides read only by diff and grep), round 2 pass; lap 1 ready.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## phase-2/wave-1/write-codex-handoff-1.md

- **Built:** `phase-2/codex-handoff-1.md` (type log): start and wave-3 conditions, validation, expected failure, what Codex changes, six searches with now and allowed-after counts (77ed4305).
- **Why:** `codex/` and `.codex/` are Codex's area; the spec's sequential-handoff rule.
- **Findings that changed something:** brief gate G1-1 (minor, `exclude_archives` sites understated), recheck 531515fd. Lap 1 L1-2, L1-3 (blocking: "passes before and after" against the expected failure; `test` ran in the main checkout), fixed c212f3b8. Lap 2 L2-1 and lap 3 L3-1 (blocking, one defect: `test` too weak), fixed c7dc17c2 then e260f169. Lap 4 L4-1 (minor, `exclude_archives` allowed count 15, not 19), fixed 535ce40a, not re-reviewed (a `fixed` row). Build: gate pass, lap 1 ready.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## phase-2/wave-2/write-the-lean-charter-and-its-claude-addendum.md

- **Built:** `common/CHARTER.md` (190 lines, 31 rules from 1) and `claude/CHARTER.md` (40 lines); the indexed records tree moved into `common/reference/session.md` → `## Setup`; `ADDENDUM` and its test re-pinned (38fee6b5). The builder's rule-by-rule table was traced by the gate's round 2.
- **Why:** the spec's "Lean charter" decision: about 30 rules, no demo logic, minors always fixed, one layout, window meters without token use.
- **Findings that changed something:** brief gate G1-1 (blocking, the third move search could never pass), fixed by RULE-16 small correction 2ad41b56 and the brief, recheck 21c2536d; lap 1 L1-5 (blocking, `test` status), fixed bda51b0f. Build gate: round 1 incomplete (9d336b8a, builder's table relied on); round 2 G1-1 minor (moved tree keeps `legacy-d0001-handoff.md`, `review-policy.md`, `start-recovery/`, "legacy d0001 stays above"): the user answered "Keep the tree (Recommended)" (`D/supporting/decisions/20261124T002049Z-build-phase-2-g1-1-keep-the-tree.md`; the gate record's `## User decision`; cf961fa6, "accepted by user"): the checker note is accepted as it is, left unfixed. Lap 1 L1-1 (blocking, RULE-12 required "the brief's test" of every fix, which a spec or plan fix lacks), fixed 475a7c51; round 3 recheck pass; lap 2 ready, L1-1 resolved. Codex suite: 1 expected failure (299 tests) from this merge until Codex's commit.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** G1-1 (minor), accepted by the user, kept and unfixed; classed as owner-accepted, not as a policy deferral (no deferral under `release-readiness-v1` was made), and the records show no known-issues line for it. The `common/reference/session.md` → `## Setup` tree keeps `legacy-d0001-handoff.md`, `review-policy.md`, `start-recovery/` and "legacy d0001 stays above" because today's code still uses three of them. Consequence: those four tree lines stay until the later phases that remove that code remove each with its line; that brief's leftover check catches it.

## phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md

- **Built:** ids and `(RULE-…)` lists out of 11 `common/reference` texts and `common/PROPOSALS.md`, mentions put into words (ca45034c, fix 13a8a90d; merged e56e4168).
- **Why:** same as the guides; no test pins them.
- **Findings that changed something:** brief gate G1-1 (blocking, `test` status read finished work as failed) and G1-2 (minor, PROPOSALS has 3 ids on 2 lines), recheck ab8961a8; lap 1 L1-6 (blocking, tools suite outside the result; the failing-test excuse was wrong), fixed 2ad9fab5. Build gate round 1 incomplete (c35ed0a0) with G1-G3 minor (joined tree line, lower-case sentence start, doubled "change", plus a trailing "question" found in round 2), fixed 13a8a90d, recheck round 3; lap 1 ready. Decisions inside the work, in the wave 3 approval brief: three commit-message formats renamed (`RULE-16 correction:` to `small correction:`, `RULE-16 change approved by user:` to `change approved by user:`; text only); "Each step names the charter rule it serves." dropped (its writer doubted it was in an approved document).
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## phase-2/wave-3/remove-rule-citations-from-commons-scripts-templates-and-tests.md

- **Built:** ids out of the review schema, `amc_check.py`, `amc_context.py`, `amc_review_policy.py`, 12 templates, the fixture host and `test_amc_check.py` (8c8889b7, fix 9ec5ac24).
- **Why:** same; `cmd_decision`'s record summary no longer cites ids.
- **Findings that changed something:** brief gate G1-1 (minor, summary said fourteen templates) and G1-2 (minor, `test` status), recheck 243d3c6f. Build gate G1-1 (minor, `test_amc_check.py` docstring still named the removed citation test; brief 1 left it), fixed 9ec5ac24, recheck pass; lap 1 ready.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md

- **Built:** ids out of `claude/agents/amc-checker.md`, `claude/reference/host-claude.md` and `claude/tests/test_host_layer.py`; the pinned "Tag each note, under `release-readiness-v1`:" bullet and `ReviewLap.section` moved with their test; `ADDENDUM` and the old-wording `assertNotIn` kept (011c3ee9).
- **Why:** these three are pinned together; one brief keeps the suite green.
- **Findings that changed something:** brief gate G1-1 (minor, `test` status), recheck 9819acb2; the escaped-quote defect (L3-2's), fixed b552e464. Build gate round 1 incomplete (90e555cb), round 2 pass; lap 1 ready.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## phase-2/wave-3/remove-rule-citations-from-claudes-other-agents-skills-and-templates.md

- **Built:** ids out of 4 agents, 8 skills, `claude/PROPOSALS.md`, `progress.html` and 2 project templates (5d1b580d).
- **Why:** same; pinned strings intact.
- **Findings that changed something:** brief gate G1-1 (minor, `test` status), recheck d835f3ed. Build gate round 1 incomplete (f7808e3d), round 2 pass; lap 1 ready.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## phase-2/wave-3/remove-rule-citations-from-claudes-scripts-and-their-tests.md

- **Built:** ids out of comments, docstrings and help in `amc_host.py`, `amc_statusline.py` and 3 tests; no behaviour change (8043606b).
- **Why:** same.
- **Findings that changed something:** brief gate round 1 incomplete; round 2 G2-1 (minor, the brief mapped old ids to wrong subjects), recheck d57337ac. Build: gate pass, lap 1 ready.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## phase-2/wave-3/fix-the-plugin-glossaries-to-match-the-lean-charter.md

- **Built:** ids and the "demo project" row out of both plugin glossaries; deferral, reviewer, legacy-path, token-use and deliverable-context rows reworded to the charter; no term renamed (bb687c3c, fix f111c306).
- **Why:** rows contradicting the approved charter mislead agents.
- **Findings that changed something:** build gate G1-1 (minor, the "readiness policy" row said more than the charter), fixed f111c306, recheck pass; lap 1 ready. C18 (builder: `review_fallback` in `common/defaults.json` and the legacy layout in `session.md` remain): scheduled work, see Known issues. Its `unsettled:` ("effective readiness" kept in the outcome row) went to the gate, which found no conflict. Wave 3 approval brief doubt: the row says the charter's rule overrides the policy while procedures still describe deferral; left, since the spec's `minors-fixed` phase removes deferral machinery.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## phase-2/wave-3/remove-rule-ids-from-the-backlog.md

- **Built:** ids in open entries' prose and B30's title into words; ids out of `docs/GLOSSARY.md`'s summary and "Codex handoff" row and `docs/PROPOSALS.md`'s summary; Touches lines, done or closed entries and B17's prose unchanged (4151b511).
- **Why:** open entries must read right once rules are renumbered; B17 closes at this merge (user decision), its status change is backlog-and-records'.
- **Findings that changed something:** brief gate round 1 incomplete; G1-1 (minor, counts 33/5/14 not 28), recheck 5c710fb9. Lap 2 L2-2 (blocking, `test` did not fail on leftover ids), fixed 545bb29e; lap 3 L3-2 (blocking, escaped quote), fixed 555fd985. Build: gate pass, lap 1 ready.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## phase-2/codex-handoff-1.md (Codex's change)

- **Built:** the handoff asked Codex to re-key `codex/CHARTER.md` and `codex/GLOSSARY.md`, drop its citations and citation test (or keep it for its addendum), remove the demo profile, and judge `exclude_archives`. Codex committed d845adfd and 5f75bf6d (the only commits under `codex/`; 455c4eec returns the change). Per their messages: the citation test stays, now checking only Codex's addendum against the common charter; `exclude_archives` kept default-off (the run-6 index refresh incident); searches 51 to 1 files, 296 to 16 ids (all in `codex/CHARTER.md`, 16 valid keys on 14 lines), 14 to 14, 19 to 9 demo lines, 19 to 15, 2 to 0; Codex suite 299 OK; backlog 61 entries, 0 errors.
- **Why:** Codex's ids named release 2's rules; the demo logic goes.
- **Findings that changed something:** Claude's implementation lap 1 raised two minor findings on d845adfd (archive inventory guidance); fixed 5f75bf6d; lap 2 ready, both resolved (455c4eec). Codex's messages also say its plan lap 5 left one minor finding, fixed and checked locally, "not re-reviewed as a plan lap"; Codex's records are not in this closeout's inputs.
- **Policy-deferred findings and consequences:** none shown.
- **Risks explicitly accepted by the owner:** none.

## Before this phase

Phase 1 only; not applicable. Plan-stage facts are in "Plan and brief-set stages".

## Plan and brief-set stages

- Plan: gate 8 rounds (7 minors G1-1 to G1-4, G3-1, G3-2, G4-1, all fixed; round 8 passed the brief-stage correction 2ad41b56). Spec-change proposal: 2 rounds, no note. Risk report: 1 medium (size and time), 3 low, 0 high; round 1 had 4 minors, fixed. Applied (98e8e9f7): split into 12 briefs, the charter builder reports its rule-by-rule table. Not applied (low): sandbox limits, shared resources, tool facts. C16 (the long charter may not fit one question) was no defect; the progress page carries it.
- Plan review, 3 of 5 laps: lap 1 not ready (L1-1, L1-2, blocking, leftover searches failing after a correct change), fixed 663ab278; lap 2 ready; lap 3 ready, read the user's two answers.
- Brief-set review, 4 of 5 laps: lap 1 ready with edits (L1-1 to L1-6), lap 2 not ready (L2-1, L2-2), lap 3 not ready (L3-1, L3-2), lap 4 ready (L4-1 minor). All blocking findings fixed and re-read; L4-1 not re-reviewed. Triage: `D/supporting/reviews/phase-2/{plan,briefs}/triage.md`; all findings fixed, none deferred or accepted.
- Wave laps: 1 of 5 per change except the charter (2 of 5); each effective readiness ready.

## User decisions and approvals

- Standing (intake): minor findings fixed now (answer above).
- Touches: "Stop the check now (Recommended)". B17: "Close when phase 2 merges" (`20261123T202841Z-plan-phase-2-b17-one-charter-sitting.md`); its 14 prose ids stay; no brief changes its status.
- Plan approved (ab81aad0, `20261123T205435Z-plan-phase-2-approval.md`): answer "Implement the following plan:" (plan mode's dialog; labels not delivered). It applied two spec changes (Touches check forward; B17 closes), recorded no request to drop a risk mitigation, permitted the 12 briefs and wave 1, and not the charter wording, wave 3 or `main`. The brief's two corrections: Touches ids are not renumbered; no briefs stop. Briefs: "approved after review" (acb632ee; no body; no briefs stop: the settings' `stops` are `plan`, `wave`, `merge`; session approval after the review, no question and no user answer).
- Wave 1 (44d9f4ab): "Continue (Recommended)": wave 2 next. G1-1 tree: "Keep the tree (Recommended)" (`20261124T002049Z-build-phase-2-g1-1-keep-the-tree.md`).
- Wave 2 (6ee4894d): "Approve both files": `common/CHARTER.md` and `claude/CHARTER.md` word for word, with five builder drafting choices put to them (hook promise dropped; vendor-records sentence dropped, `AGENTS.md` still says it; two commit/change sentences dropped; addendum progress "at the points the procedures name"; addendum "never contradicts"). No wording change asked, so no new brief.
- Wave 3 waits for Codex: "Stop (Recommended)" (841e3471, `20261124T020525Z-build-phase-2-wait-for-codex-handoff.md`): Codex's plan file left untouched; the user answers Codex in its session.
- Wave 3 (1a0923fe): "Continue (Recommended)": build ends; the merge stage follows.
- No lap file or gate record holds a `## User decision` other than the wave-2 gate's (G1-1).

## Changes under RULE-16

- Small corrections (no change approved by the user; none asked): d0b3612c (plan stage, "RULE-16 correction: add Touches check to docs/GLOSSARY.md"; one line added to `docs/GLOSSARY.md`); 2ad41b56 (plan row: the tree's third move search becomes `^  spec\.md$`, answers brief-stage G1-1); 4666ba71 (guides brief `test` without ` -t .`, C17; fails without the change, passes with it).
- Not a RULE-16 change: wave 3 renamed the stage texts' commit formats (see the commons reference brief).

## Known issues

- Added by this phase: none (`git log -p main..amc/d0001/phase-2 -- docs/KNOWN-ISSUES.md` is empty). Nothing policy-deferred; the one owner-accepted note (wave 2 G1-1) has no line. Of the existing lines, three name places this phase rewrote; the inputs show none resolved or still live, so each may be stale or still live, left to phase `backlog-and-records` (the spec and `D/phase-2/plan.md` leave the list to it): "R3 L2-3" (glossary legacy paths; brief 11 reworded them); L1-3 "Older charter summary wording still implies individual acceptance" (`KNOWN-ISSUES.md:12`, `common/CHARTER.md`, which brief 5 replaced wholesale, 38fee6b5; `git grep -n -i 'accept\|summar' -- common/CHARTER.md` shows no wording of that kind); Implementation L1-8 "Blocker terminology can be read as requiring a user question" (`KNOWN-ISSUES.md:25`, `common/GLOSSARY.md`, which brief 11 edited; its "blocker" row is unchanged, "... so it asks the user").
- C16: not a defect, no change, no line. C17: confirmed, fixed 4666ba71, no line. C18: already scheduled (spec phase `reviewer-and-deliverables` removes `review_fallback` and the legacy layout), no fix, no line, not accepted by the user. C19: AMC problem, in `docs/supporting/amc-notes.md` (6a82aac5), no line. Wave 1 approval's three "Not candidates" doubts: each checked and settled. C20 (`D/supporting/issue-candidates.md` → `## C20`, e31de61e; the closeout template's headings and the glossary rows still cite rule ids): not a defect of this branch (the template given was the running plugin's, release 2's; this branch's holds none), no fix, no known-issues line. Its six "Not candidates" doubts were checked: one confirms the "R3 L2-3" statement above, one settles the briefs-approval answer (session approval, no user answer; see User decisions).
- AMC notes added: bdd6c2a8, 1dcaa09a, 6a82aac5 (placeholder hand-backs; incomplete checker reads); dbb69fd6 (plan gate round 4: a plan whose last wave runs in parallel has no brief that sees the whole tree after it merges).
- Plan checks, run at 88239a55: files with `RULE-[0-9]+` outside `codex/` and the records: both charters, `claude/tests/test_host_layer.py` (2), `docs/BACKLOG.md` (Touches, closed entries, B17's prose), `docs/KNOWN-ISSUES.md` (1), `tools/test_backlog.py`; all stay by the plan. Whole-word demo hits are the plan's list; "demo project" row gone from both plugin glossaries; guides, `CharterCitations`, `_check_touches`, `sections_of` return nothing. Codex's side: its commit message above.
- Checks: wave 3 approval record gives, at e56e4168, the five checks passing (156, 64, 32 tests; plugin validation passed with warnings; 61 backlog entries, 0 errors) and Codex 299 OK. The inputs show no check result after it (later commits 94680e4c, 1a0923fe, 88239a55). No unresolved release blocker shown.

## Extra review laps

None: no lap beyond the limit of 5 (plan 3, brief set 4, changes 1 or 2) and none asked by the user.
