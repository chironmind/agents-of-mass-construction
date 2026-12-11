---
type: log
summary: Pre-review gate of phase-2/closeout: each round's checker notes, word for word.
---

## Round 1 (full, incomplete)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Missing: ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, docs/GLOSSARY.md (its reply says it did not open them, only checked their sizes); docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/reviewer-settings.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/claude-lap-metadata.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-2/reviewer-agent.md (size only), docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/reviewer-wording.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-3/review-lap-fallback.md (head only), docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md (most of it); docs/deliverables/d0003-public-ci-and-marketplace/supporting/reviews/phase-2/ and docs/deliverables/d0003-public-ci-and-marketplace/supporting/gates/phase-2/ (lines cut to 300-600 characters), docs/KNOWN-ISSUES.md and docs/PROPOSALS.md (tail only)

Notes on the phase 2 closeout. I found no blocker and three minor notes. The three checks you named (`frontmatter`, `caps`, `issues --base main`) each printed `ok` for me; the draft is 72 lines against the 200 cap.

What I checked and found sound:
- Each of the six briefs has an entry with all four fields.
- Every gate note id, round count and resolution the draft cites matches the gate records.
- Every lap count and verdict matches the review lap files: plan 2 of 5, brief set 2 of 5 (lap 1 "ready with edits", L1-1, resolved by lap 2), and each build brief 1 of 5 "ready".
- No `## User decision` section exists in any phase 2 lap file or gate record. The draft's "none" is right.
- The charter wording account matches commit 20a1e6c and its decision record, in question, answer, scope (RULE-2 and RULE-3/RULE-12 entries, the `ADDENDUM` constant, 61 tests) and "Codex did not review that commit".
- The maintainer note commit 6f9e916 adds only the `docs/supporting/amc-notes.md` line the draft describes.
- The plan approval (7d0e8b2) and the three wave approvals (035a003, 5c3a5b8, d327d00) match their commit bodies and decision records. Each answer is "Continue (Recommended)", and the 97% and 10 December facts match the wave 3 question.
- The `claude/CHARTER.md` and plan/risks history is accurately stated: no `plan.md` or `risks.md` change after 7d0e8b2.
- The Known issues section lists the single C6 line with its decision record. The user's answer "Leave it open (Recommended)" matches commit 82fd39b and the decision record. `docs/PROPOSALS.md` has no new line from this phase. Only C6 was raised in phase 2, and it is decided, so no candidate is undecided.
- Every build gate ended in pass: gate round 2 for claude-lap-metadata (round 1 incomplete, no notes), round 1 for the other four briefs. Every Codex lap 1 was ready, so no required regression is open.

G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md:9 — The opening line says "Every brief below passed its gate and Codex lap 1 ready with no findings". That is false for the Codex brief. Its brief-set lap 1 was "ready with edits" with finding L1-1 (supporting/reviews/phase-2/briefs/lap-1.md), and the draft's own codex-brief entry at line 50 says so. The line also contradicts "no brief had a lap finding" in the same sentence's scope, since L1-1 was a lap finding (fixed). Evidence: code path, the lap file and the draft's own line 50. Origin: new in this draft. Fix: reword line 9 to cover the five Claude briefs' build laps ("Codex lap 1 ready with no findings"), and state that the Codex brief's L1-1 was a brief-set finding that was fixed before lap 2.

G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md:62 — The draft lists the brief set approval (f1c704a, "approved after review lap 2") under "User approvals", but no input records the user's question or answer for it. Commit f1c704a has no body, it only flips six brief statuses, and the decisions folder has no briefs-phase-2 record. The other approvals in the same line (plan and the waves) are backed by commit bodies or decision records. The merge stage must report the terms of each approval from the commit bodies and records, and a link alone is no consent. Evidence: `git show f1c704a` (no body), and the supporting/decisions listing (no record). Origin: unknown whether the user was asked and the record was never written, or the answer was not recorded. Fix: either state in the draft that the briefs approval's question and answer are not recorded in any commit body or decision record, or cite the record if one exists.

G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md:66 — The draft says "One line added (a008d90 …)". The KNOWN-ISSUES line was added in 82fd39b, the user's answer commit. a008d90 only reworded it ("small correction: the known issues line quotes its decision record"). The user answer is correctly attributed to 82fd39b in the same paragraph. Evidence: `git log -p main..amc/d0003/phase-2 -- docs/KNOWN-ISSUES.md`. Origin: new in this draft. Fix: say "added in 82fd39b, reworded in a008d90".

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md, ~/Projects/amc-release/common/templates/closeout.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/reviewer-wording.md (head only), docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/reviewer-settings.md (size only), docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/claude-lap-metadata.md (size only), docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-2/reviewer-agent.md (size only), docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-3/review-lap-fallback.md (head only), docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md (most of it), docs/deliverables/d0003-public-ci-and-marketplace/supporting/reviews/phase-2/ (every file, prompt and reply sections cut to 500 characters per line), docs/deliverables/d0003-public-ci-and-marketplace/supporting/gates/phase-2/ (every file, long lines cut to 300-600 characters), docs/deliverables/d0003-public-ci-and-marketplace/supporting/issue-candidates.md, docs/KNOWN-ISSUES.md (tail and the log -p diff), docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T072132Z-plan-phase-2-candidate-c6-claude-lap-on-progress-page.md, docs/PROPOSALS.md (tail), docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T090208Z-plan-phase-2-charter-wording.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T093141Z-plan-phase-2-approval.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T105551Z-build-phase-2-wave-1.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T113337Z-build-phase-2-wave-2.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T114304Z-build-phase-2-wave-3.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/gates/phase-2/ (all), ~/Projects/amc-release/common/reference/stages/briefs.md (grep and a short section), ~/Projects/amc-release/common/reference/stage-documents.md (the Approval section), git log main..amc/d0003/phase-2 output, git log -p on docs/KNOWN-ISSUES.md output, git show 20a1e6c, git show 6f9e916, git show --stat f1c704a. I did not open ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md or docs/GLOSSARY.md (I only checked their sizes), and I read the briefs and charters named above only in part.

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md:9 — The opening line says every brief had "Codex lap 1 ready with no findings", but the Codex brief's brief-set lap 1 was "ready with edits" (finding L1-1, fixed before lap 2) — reword line 9 to cover the five Claude briefs' build laps and name the Codex brief's L1-1 as the exception.
G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md:62 — The brief set approval (f1c704a) is listed as a user approval with no question or answer in any commit body or decision record — say the answer is not recorded, or cite the record if one exists.
G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md:66 — the known issues line was added in 82fd39b and only reworded in a008d90 — say "added in 82fd39b, reworded in a008d90".

## Round 2 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

Round 1's notes: all three are still open, because the draft is unchanged. Round 2 has three new minor notes.

Round 1's notes (settled):

G1-1 [minor] open. Line 9 of the draft still says "Every brief below passed its gate and Codex lap 1 ready with no findings". The Codex brief's brief-set lap 1 was "ready with edits" (the lap-1 file under supporting/reviews/phase-2/briefs/ and commit 89758d2). Its finding L1-1 was fixed in db0f8ca and resolved by lap 2. Fix: limit the sentence to the five Claude briefs' build laps and name L1-1 as the Codex brief's exception.

G1-2 [minor] open, and the problem is bigger than round 1 said.
- Line 62 lists "the brief set (f1c704a, approved after review lap 2)" under "User approvals". f1c704a has no body, and no decision record for a brief-set answer exists. Of the decisions whose names hold `phase-2`, only the C6, charter-wording, plan-approval and three build-wave records exist.
- amc.json has `stops: [plan, wave, merge]`, so `briefs` is not a stop in this project. `stage-documents.md` → "Approval" says only a stop asks the user, and the glossary entry "status" says a brief set is approved once the review passes when there is no stop.
- So the user was not asked and gave no approval, and the line misstates it.
- Fix: remove the brief set from "User approvals". Say instead that it was approved by f1c704a once review lap 2 passed, because `briefs` is not among the project's stops, so no user answer exists for it.

G1-3 [minor] open. Line 66 still says "One line added (a008d90 ...)". `git log -p` on docs/KNOWN-ISSUES.md shows the line was added in 82fd39b, the commit holding the user's answer. a008d90 only reworded it. Fix: say "added in 82fd39b, reworded in a008d90".

New notes:

G2-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md:50 — The Codex brief's gate notes are mis-described.
- The draft calls G1-3 "the receipt/`policy_config` wording". The gate record (gates/phase-2/brief/codex-brief.md) says G1-3 was a test gap: the `test` asserted nothing about the key in the receipt, `policy_config`, a `validate_receipt` round trip, the records check, or the `review_budget_preflight` behaviour under `always`.
- G1-5's second part (the `test` omitted `RoutedReview` and `test_review_sessions`) is not mentioned.
- Fix: reword to "G1-3 (the test left receipt, `policy_config`, records-check and preflight behaviour unasserted)" and add G1-5's omitted test classes.

G2-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md:41 — "11 new `ReviewLapFallback` tests (mutation check: each asserted phrase removed once, each failing)" states the builder's claim as fact.
- The source is commit 60ae9bb's body: "every other phrase ... was removed the same way and each failed".
- The wave-3 gate record (gates/phase-2/wave-3/review-lap-fallback.md) says "I could not verify that".
- The "11" comes only from the wave-3 approval question.
- Fix: say "mutation check as the builder reports it in 60ae9bb (the gate could not verify it)", and say where the 11 comes from.

G2-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md:66 — "Left open when the owner wants fallback laps visible on the page" reads as a condition under which the issue is left open. The KNOWN-ISSUES line gives it as the revisit condition. Fix: "Revisit when the owner wants fallback laps visible on the progress page."

Checked and sound:
- Frontmatter, caps and `issues --base main` all print ok. The first frontmatter run failed only on a wrong working folder, and the rerun from the project root printed ok.
- The draft is 72 lines against the cap of 200.
- Each of the six briefs has all four fields.
- Gate note ids, rounds and resolutions match the gate records.
- Lap counts and verdicts match the lap files: plan 2 of 5, brief set 2 of 5, and 1 of 5 for each build brief.
- No `## User decision` section exists in any lap file or gate record.
- C6 is the only candidate raised in the phase. It is decided: answer "Leave it open (Recommended)", recorded in 82fd39b and in the decision record.
- The KNOWN-ISSUES line matches the decision record and the user's actual answer.
- docs/PROPOSALS.md has no line from this phase.
- The charter-wording answer (20a1e6c) and the plan approval (7d0e8b2) match their commit bodies and decision records.
- The three wave approvals (035a003, 5c3a5b8, d327d00) match their commit bodies and decision records, including the 97% and 10 December facts.
- Every build gate ended in pass, and every Codex lap 1 was ready, so no required regression is open.
- No change to the plan or risk report after 7d0e8b2.
- The diff touches nothing under the Codex edition's folder.
- The charter and both glossaries show no contradiction with the draft.

I also opened supporting/gates/phase-2/closeout.md (round 1's record), which is not on the Must read list, to see round 1's notes in context.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md, ~/Projects/amc-release/common/templates/closeout.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/reviewer-wording.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/reviewer-settings.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/claude-lap-metadata.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-2/reviewer-agent.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-3/review-lap-fallback.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/reviews/phase-2/ (all 9 files: briefs/lap-1.md, briefs/lap-2.md, plan/lap-1.md, plan/lap-2.md, and the five wave lap-1.md files), docs/deliverables/d0003-public-ci-and-marketplace/supporting/gates/phase-2/ (plan.md, risks.md, brief/ six files, wave-1/ three files, wave-2/reviewer-agent.md, wave-3/review-lap-fallback.md; closeout.md also opened), docs/deliverables/d0003-public-ci-and-marketplace/supporting/issue-candidates.md, docs/KNOWN-ISSUES.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T072132Z-plan-phase-2-candidate-c6-claude-lap-on-progress-page.md, docs/PROPOSALS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, docs/GLOSSARY.md, git log --format='%h %s%n%b' main..amc/d0003/phase-2 (output), git log -p main..amc/d0003/phase-2 -- docs/KNOWN-ISSUES.md (output); also the decision records for charter wording, plan approval and wave 3 (opened in part), amc.json, ~/Projects/amc-release/common/reference/stage-documents.md and ~/Projects/amc-release/common/reference/stages/briefs.md (grep and short sections), git show --stat for f1c704a and 6f9e916.

notes:
G1-1 [minor] open — line 9 still says every brief had Codex lap 1 ready with no findings; the Codex brief's brief-set lap 1 was "ready with edits" (L1-1, fixed db0f8ca, resolved by lap 2) — limit it to the five Claude briefs' build laps and name L1-1 as the exception
G1-2 [minor] open — line 62 lists the brief set (f1c704a) as a user approval, but f1c704a has no body, no decision record exists, and `briefs` is not a stop in amc.json (`stops`: plan, wave, merge), so the set was approved once review passed and the user gave no answer — remove it from "User approvals" and state that
G1-3 [minor] open — line 66 says the known issues line was added in a008d90; it was added in 82fd39b and reworded in a008d90 — say "added in 82fd39b, reworded in a008d90"
G2-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md:50 — the Codex brief's gate notes G1-3 ("receipt/`policy_config` wording") and G1-4 are mis-described (G1-3 was unasserted receipt, `policy_config`, records-check and preflight behaviour in the test) and G1-5's second part (`RoutedReview` and `test_review_sessions` missing from the `test`) is omitted — reword per gates/phase-2/brief/codex-brief.md
G2-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md:41 — the mutation check is stated as fact, but it is the builder's claim in 60ae9bb, which the wave-3 gate record says it could not verify, and "11 tests" comes only from the wave-3 approval question — attribute both to their source
G2-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md:66 — "Left open when the owner wants fallback laps visible" misstates the revisit condition as a condition for being left open — write "Revisit when the owner wants fallback laps visible on the progress page"

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of the gate's notes

All six notes are resolved. I found no new notes on the changed lines.

- G1-1 [minor] resolved. The opening line now limits "no findings" to the five Claude briefs' build gate and Codex lap 1. It names the Codex brief's lap 1 as "ready with edits", with L1-1 fixed in db0f8ca and resolved by lap 2. The closeout has five Claude brief sections plus codex-brief. The lap-1 file's verdict is "ready with edits". db0f8ca changed the Codex brief and its gate record.
- G1-2 [minor] resolved. The brief set is gone from the approvals list. The line now says it has no user approval, because `briefs` is not among the `stops` in amc.json, and that f1c704a approved it once lap 2 passed. This matches the glossary's rule for a brief set with no stop.
- G1-3 [minor] resolved. The line now reads "added in 82fd39b, reworded in a008d90". `git log` on docs/KNOWN-ISSUES.md lists both commits, with 82fd39b the one that added the line.
- G2-1 [minor] resolved.
  - G1-3 is now described as a test gap: the test left receipt, `policy_config`, records-check and preflight behaviour unasserted. That matches the gate record.
  - G1-4 is now "a `role` the receipt does not hold".
  - G1-5 now names the omitted `RoutedReview` and `test_review_sessions`. It also keeps the two unsettled `always` cases as Codex's choice, which is the gate record's part (a).
- G2-2 [minor] resolved. The line now says the 11 comes from the wave-3 approval question. It gives the mutation check "as the builder reports it in 60ae9bb" and says the gate could not verify it. The 60ae9bb body and the wave-3 gate record both support this, and the approval question contains "11 new tests".
- G2-3 [minor] resolved. The line now reads "Revisit when the owner wants fallback laps visible on the progress page", matching the KNOWN-ISSUES wording.

The new wording is consistent with its sources. I did not run the three check commands. The task said they print ok for the session.

pass

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md (diff, plus a heading list), docs/deliverables/d0003-public-ci-and-marketplace/supporting/gates/phase-2/brief/codex-brief.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/gates/phase-2/wave-3/review-lap-fallback.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/reviews/phase-2/briefs/lap-1.md (grep only), docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T114304Z-build-phase-2-wave-3.md (grep only), docs/KNOWN-ISSUES.md (grep only), amc.json (grep only), git show of 60ae9bb, 82fd39b, a008d90, db0f8ca and 89758d2 (subject, body or stat only), git log of docs/KNOWN-ISSUES.md
