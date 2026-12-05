---
type: closeout
summary: Phase 8 (backlog-and-records) delivered the backlog tool cut to check and list, the backlog without finished entries and tracking fields plus B65 to B70, the guides repointed, 3 record-code files out (Codex removed its 222), the known issues list cut from 64 entries to 4, render_lap requiring lap metadata, and the release condition reworded for removed entries; 10 briefs in 5 waves, every finding fixed, no known issue added, Codex's matching change committed (plan and implementation each reviewed in 3 laps, ready).
phase: 8
---

# Phase 8 closeout

Records: D = `docs/deliverables/d0001-release-3-cleanup`; plan `D/phase-8/plan.md`; reviews `D/supporting/reviews/phase-8/`, gates `D/supporting/gates/phase-8/`, decisions `D/supporting/decisions/`, candidates `D/supporting/issue-candidates.md`. Review policy `release-readiness-v1`. Standing word, every finding (minor included) fixed now: `D/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. Branch `amc/d0001/phase-8`. "KI n" is line n of `main`'s `docs/KNOWN-ISSUES.md` at `ba08956c` (the phase base, `git merge-base main amc/d0001/phase-8`; read with `git show ba08956c:docs/KNOWN-ISSUES.md`): the file is 14 lines now, so those numbers do not resolve in the current tree. This is the merge stage's second draft: the first (`57b712b3`) was written at nine briefs and never gated; the owner's two merge-stage answers added the tenth (wave 5).

Phase result: no finding or checker note is left under the policy and none is accepted by the owner. Each was fixed and rechecked. The one point first settled by an orchestrator's choice (point-the-guides, G1-3, the release condition "no deliverable is part-way: each backlog entry going in is `done`") was put to the owner at the merge stage and fixed by wave 5. Gate rounds counted from the gate records (`D/supporting/gates/phase-8/`) and `git log`: plan 13 (8 before approval, 5 for RULE-16 changes), risk report 3, brief set 21 (17 before approval, 3 for RULE-16 changes, 1 for the wave 5 brief), each change 1 or 2 (14 in all). Review laps (`reviews/phase-8/`): plan 3 of 5, brief set 1, the backlog tool cut 2, the other nine changes 1 each (15 in all). Codex's change: plan 3 laps, implementation 3 laps.

Facts to know:
- Results the records hold, not rerun for this draft: at the wave 5 stop (merged branch, `31fadec9`, decision `20261130T173016Z-build-phase-8-wave-5-approved.md`) the spec's five checks pass (common 137, Claude 57, tools 11 tests; `claude plugin validate claude` with warnings; backlog check 44 entries, 0 errors), the wave 5 brief's `test` passes whole, and its leftover search finds nothing outside `docs/`; at the wave 4 stop (`7f5b61ff`, `20261130T163406Z-build-phase-8-wave-4-approved.md`) the Codex suite passed 315 tests. I ran `python3 tools/backlog.py check` on the branch for this draft: "44 entries, 0 errors". The session's rerun after this closeout settles the rest (`D/spec.md` → `## Constraints`); this closeout states no result for it.
- `require-lap-metadata`'s own `test` exits 1 in the main checkout at its last step only: a plain file search finds the removed wording in `codex/.package/`, a git-ignored copy of the plugin built 2026-11-16; `git grep` of the same pattern finds nothing (wave 4 stop, commit `58255121`). Told to the owner at that stop, who answered "Continue (Recommended)"; the copy is Codex's and was left for the owner or Codex.
- `docs/KNOWN-ISSUES.md` lines naming B37 and B38 (the two kept ones, KI 114 and 116 of `main`) now name entries the backlog no longer holds; the plan expected it (S2 keeps them, `plan.md` → "Leftover check").

## docs/deliverables/d0001-release-3-cleanup/phase-8/wave-1/cut-the-backlog-tool-to-check-and-list.md

- **Built:** `170da3e4`, fixed by `2f2eee06`, merged `f6ce0e8c`/`2b87eb3b`. `tools/backlog.py` 667 to 234 lines and `tools/test_backlog.py` 419 to 180 (`wc -l` on `main` and now): only `check` and `list [--all]` stay; `show`, `overlaps`, `commits`, `drift`, `touched`, the section keys, the Approved at and Commits checks and `Touches` are gone; `check` still prints "64 entries, 0 errors" on the then backlog (now 44).
- **Why:** plan row 1 (spec → `## Decisions` "Backlog tool").
- **Findings that changed something:** brief gate round 1 (`3b1bc4b6`) and build gate round 1 (`dbaa49f8`): pass, no note. Review lap 1 (Codex), L1-1 MINOR, confirmed regression: the cut removed `if __name__ == '__main__': unittest.main()`, so running the test file ran nothing; triage `878bff8b` fixed now (standing word), `2f2eee06` restores the two lines after the phase branch was merged over the change (`ff343cdc`); gate round 2 pass (`5326e14a`); lap 2 (the owner's word that each fix gets another lap while laps remain) ready, L1-1 resolved (`f7e57807`).
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-8/wave-1/delete-the-record-code-outside-codexs-folders.md

- **Built:** `d7979238` (3 `.py` files in `docs/supporting/v1.2-build/run1-usage/` deleted, 104 lines) and `90ae9aca` (README +2 lines: a blank line and "The three scripts were removed in release 3; git history holds them."), merged `baf7c7f8`/`de887a8b`. `git ls-files 'docs/supporting/*.py'` went 225 to 222, all in Codex's five folders.
- **Why:** plan row 2; the owner's answer "Split by who wrote them (Recommended)" (O3): Claude removes the 3, Codex the 79 in `claude-reviewer-continuity/` and `review-readiness/`.
- **Findings that changed something:** brief gate round 1 pass (`1fe59029`). Build gate round 1 (`f62b2e86`), G1-1 minor: the README still listed the 3 scripts with how to run each; the fix changes the approved plan and brief, so the owner was asked: "Add the line (Recommended)" (RULE-16 change `cb8804d8`; brief gate round 2 G2-1 minor, a fresh builder's tree has no path for `git rm`, fixed, round 3 pass `73f1f088`); fix `90ae9aca`; gate round 2 pass (`367a9990`). Lap 1 (Codex, reviewed `90ae9aca`): ready, no finding.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none. Told, not accepted: the split rests on commit history (Claude's co-author line, which other folders a commit touched), not proof of who wrote the two folders given to Codex (plan approval brief).

## docs/deliverables/d0001-release-3-cleanup/phase-8/wave-1/point-the-guides-at-the-cut-backlog-tool.md

- **Built:** `e3771487`, merged `6ddb0cec`/`c5161959`; `AGENTS.md`, `CLAUDE.md`, `docs/GLOSSARY.md`, +14/-50. No `show`, `overlaps`, `drift`, `commits` command and no overlap rule; the intake step copies an entry's text into a file; Statuses say a done or closed entry is removed (git history is its record, intake Q25); "each blocker it found" is "each blocking finding" in `AGENTS.md`; `docs/GLOSSARY.md` "compact status" cites "(d0001 intake Q14)".
- **Why:** plan row 3 and the "Told" list of the plan stop; KI 25 (the "blocker" wording).
- **Findings that changed something:** brief gate round 1 (`30c647b1`): G1-1 blocking (the `test`'s leftover filter could never pass: the kept "drift between the editions" sentence spans two lines), G1-2 minor (wrong line numbers), G1-3 minor (the release condition "each backlog entry going in is `done`" is unclear once done entries are removed); fixed in one send-back, round 2 pass (`a79f5f6f`). G1-3 was first settled by the checker's second option, not by rewording: the brief keeps that line as a kept line with its reason; the owner was told in chat and no answer was recorded. The closeout's first writer raised it again (C45); the owner's merge-stage answers reworded the line in wave 5 (below). The merged brief still names that line as kept and is not edited (wave 5 brief → Context). Build gate and lap 1: pass, no finding.
- **Policy-deferred findings and consequences:** none. G1-3's consequence (no `done` entry in the file for a maintainer to check) is gone with wave 5.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-8/wave-1/say-blocking-finding-where-a-review-laps-findings-are-meant.md

- **Built:** `07dd7323`, merged `65d788f5`/`9b91f456`; one phrase in `claude/templates/project-agents.md` "Built with AMC": "each blocker it found" to "each blocking finding".
- **Why:** plan row 9; KI 25 ("blocker" read as one question per blocking finding). "Blocker" keeps the glossary's sense (a problem the orchestrator asks the user about); the charter and glossary keep "the blockers left" at the lap limit.
- **Findings that changed something:** none (brief gate `c98040d5`, build gate `1669d029`, lap 1: pass, no finding).
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-8/wave-2/remove-finished-entries-and-the-tracking-fields-from-the-backlog.md

- **Built:** `4a21fa48`, fixed by `30980916`, merged `7b081b43`/`6e007dd4`; `docs/BACKLOG.md` 2043 lines/64 entries to 38 entries (26 finished entries out, B28 among them, plus `Approved at`, `Commits`, `### Touches`, B11's "Shared with" item; B58 and B60 reworded); the two templates and `docs/PROPOSALS.md:10` brought in line (+7/-1191 over 4 files). The opening lines say "A done or closed entry is removed; git history keeps it. A number with no entry in this file names a removed one."
- **Why:** plan row 4; the owner's answer "Close it (Recommended)" on B28 (O1).
- **Findings that changed something:** brief gate round 1 (`0c16450b`) G1-1 minor (the `test` did not end with the full S1/S2 leftover searches), fixed, round 2 pass (`a7feb633`). Build gate round 1 (`df26a88f`) G1-1 minor: 30 kept lines still name five removed entries (20 "read for B18" lines, 10 naming B8, B9, B17, B29); the owner chose "One sentence up top (Recommended)" (RULE-16 change `f8cda998`; brief gate round 3 pass `a179f726`); fix `30980916`; gate round 2 pass (`91f11ba1`). Lap 1 (Codex): ready, no finding.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-8/wave-3/add-the-new-backlog-entries-and-rewrite-the-re-checked-ones.md

- **Built:** `7d3f3c70`, merged `2d98deb8`/`8c9295a3`; `docs/BACKLOG.md` +121/-3: B65 to B70 (four practices, G7's check that every `## User decision` links a record, the progress page's station name), all open, Later; the "Now:" lines of B44, B48, B53 rewritten, all three open. `backlog.py check`: "44 entries, 0 errors".
- **Why:** plan row 5; the owner's answers "Rewrite, keep all three (Recommended)" (O2) and "A Later backlog entry (Recommended)" (O7).
- **Findings that changed something:** brief gate round 1 (`6541982a`) G1-1 minor: B44's text said the known-issues template "names" a record's issue; only `stage-common.md` → "Known issues" says that. Fixed in the brief (round 2 pass `822eb9c1`) and, in the approved plan, by the RULE-16 correction `8bfb0a62` (not a user change: told to the owner in chat; plan gate round 10 pass `751f5c74`). Build gate and lap 1: pass, no finding.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-8/wave-3/write-codex-handoff-1.md

- **Built:** `fb1038a5`, fixed by `853defe4`, merged `60e25843`/`1a3d9676`; `D/phase-8/codex-handoff-1.md` (158 lines, Base `65a71717`): start condition, the one checkable end, what waves 1 to 3 changed, Codex's three parts, the 20 known-issues lines by line, id and record, counts, the handback form.
- **Why:** plan row 6 (Codex in step, one handoff after waves 1 to 3).
- **Findings that changed something:** brief gate round 1 (`583959ff`) G1-1 to G1-3 minor (the backlog-search count unchecked, copy-and-original pairs not named, the evidence field's separator), round 2 G2-1 minor (separator written as " |"), fixed in 2 send-backs, round 3 pass (`9d5e3c3e`). The handback's place was added by the owner's answer (RULE-16 `fc9155cb`). Build gate round 1 (`d67c6d8c`) G1-1 minor: "every line number is the plan's" was inexact (`:555`/`:561` against the plan's `:556, 562`); fixed by `853defe4`; round 2 pass (`d3d6f224`). Lap 1: ready, no finding.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-8/wave-4/sweep-the-known-issues-list.md

- **Built:** `b5211ed8`, merged `6c4710ff`/`82a33e52`; `docs/KNOWN-ISSUES.md` 118 lines/64 entries to 14 lines/4 entries, summary line rewritten (+1/-105). Which lines went and why: "Known issues".
- **Why:** plan row 7; the owner's answers O4 to O7; Codex's handback.
- **Findings that changed something:** brief gate round 1 (`9bf80972`) G1-1 minor (the pair check let a `fixed`/`gone` pair pass, against the handoff's rule), G1-2 minor (line numbers cited that wave 1 moves), then the orchestrator's own point O2-1 (a wrong label), fixed in 2 send-backs, round 3 pass (`b4aa5bbe`). Build gate round 1 (`70ad27a1`) and lap 1: pass, no finding. Lap 1 (Codex) did not open the handback; the gate's checker read it whole and the brief's `test` computes the kept lines from it.
- **Policy-deferred findings and consequences:** none. Release 2's `issues --base main` passes (the brief's `test`); every kept line is byte for byte `main`'s.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-8/wave-4/require-lap-metadata-when-writing-a-lap-file.md

- **Built:** `2f5ec56a`, merged `88af0f4d`/`7f5b61ff`; `common/scripts/amc_check.py` `render_lap(…, open_findings, meta, reviewed=None)` with `meta` required and the reviewer lines unconditional; `common/tests/test_amc_check.py:815` passes `ReviewCommand.META` (2 files, +6/-7). `git grep -n 'def render_lap' -- common` shows the new signature.
- **Why:** plan row 8; candidate C37, which the owner sent to this phase ("Last phase takes it (Recommended)", phase 7 plan gate).
- **Findings that changed something:** brief gate round 1 (`c64d566c`) G1-1 minor ("four calls" listed three call sites), fixed, round 2 pass (`fa0c99c5`). Build gate round 1 (`67a27340`): pass, no note; the `test` ran the Codex suite (315 tests) and an `ast` walk of every `render_lap(` call. Lap 1 (Codex): ready, no finding; it did not search `codex/` for callers, which the gate's checker and the `test` did.
- **Policy-deferred findings and consequences:** none. See "Facts to know" for the `codex/.package/` search.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-8/wave-5/reword-the-release-condition-on-backlog-entries.md

- **Built:** `36af6e5f`, merged `2fde918c`/`31fadec9`; one line of `AGENTS.md` (the release condition in "Branches and releases", 1 in, 1 out): "no deliverable is part-way: each backlog entry going in is `done`" is now "no deliverable is part-way: no entry going in is `planned`, `approved` or `built`". Nothing else changed: `done` stays a status and "A done or closed entry is removed from the file" stays. `git grep -n 'each backlog entry going in is' -- . ':!docs'` finds nothing; no file in Codex's folders held the wording.
- **Why:** added at the merge stage by the owner's two answers (RULE-16, below), for checker note G1-3 of the guides brief and candidate C45: a removed finished entry never shows `done`, so the old condition could not be met by an entry in the file. The owner's wording names `built` as well, to keep today's meaning that an entry awaiting review or adaptation stays out of a release.
- **Findings that changed something:** none. Brief gate round 1 (`93d2ec66`), build gate round 1 (`12331cc6`), lap 1 (Codex, `3972ec79`, reviewed `36af6e5f`): pass or ready, no note and no finding; outcome `f86e4fa7`, 1 of 5 laps used.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## Before this phase

Not phase 1.

## Changes under RULE-16

Plan and brief changes after the plan's approval (`324b3b4a`); each was gated (plan gate rounds 9 to 13) and started no review lap:
- `fc9155cb` (briefs stage, user's change): the handoff tells Codex to commit its handback as `docs/supporting/codex-d0001-phase-8/handback.md`, one line per known-issues line (plan row 6; Codex writes there too). Answer "Same place as before (Recommended)" (`20261130T111353Z-briefs-phase-8-codex-handback-place.md`); plan gate round 9 pass (`0f4dd25b`).
- `8bfb0a62` (briefs stage, correction, not the user's): B44's fact about the known-issues template, 2 lines of the plan (gate note G1-1 of the add-entries brief); plan gate round 10 pass (`751f5c74`); told to the owner in chat.
- `cb8804d8` (build stage, user's change): row 2 and its brief gain the README line. Answer "Add the line (Recommended)" (`20261130T124126Z-build-phase-8-readme-line-for-the-deleted-scripts.md`); plan 296 of 300 lines, brief by a fresh writer; plan gate round 11 pass (`8b35c381`), brief gate rounds 2 and 3 (`73f1f088`).
- `f8cda998` (build stage, user's change): row 4 and its brief gain the opening sentence for removed entry numbers. Answer "One sentence up top (Recommended)" (`20261130T141342Z-build-phase-8-one-sentence-for-removed-entry-numbers.md`); plan 298 lines; plan gate round 12 pass (`8a77d431`), brief gate round 3 (`a179f726`).
- `80fe4c98` (merge stage, user's change; brief `fabd16e6`): a new last row in the `## Briefs` table, wave 5 (plan gate round 13: no numbered row 10), the plan's summary "10 briefs over 5 waves", plan 299 of 300 lines (no `### Wave 5` section: the row's facts are in the brief and the records). Two answers: "Reword in this run (Recommended)" (`20261130T165348Z-merge-phase-8-reword-the-release-condition.md`; rejected: keep the line, reword by hand after merge, stop), then, after the orchestrator corrected its own example wording (it left out `built`), "Name built too (Recommended)" (`20261130T165936Z-merge-phase-8-release-condition-wording.md`; rejected: the checker's wording as is, keep the line after all), which replaces the first answer's wording. Plan gate round 13 pass (`01fc3097`); brief gate round 1 pass (`93d2ec66`).
- Corrections to approved documents by wave builders: none.

## User decisions and approvals

Word for word in the records. The `## User decision` sections are three: `D/supporting/gates/phase-8/plan.md` (seven answers) and one each in the wave gates of the delete and remove briefs.
- Plan stop, 2026-11-30, after plan lap 2 (decision records `20261130T102224Z` to `20261130T103705Z`, `plan-phase-8-*`): (1) B28, the old review's tidy list: "Close it (Recommended)"; (2) B44, B48, B53: "Rewrite, keep all three (Recommended)"; (3) who deletes the 82 record-code files in three folders: "Split by who wrote them (Recommended)" (the orchestrator's option, offered after checking commit history); (4) Codex's 20 minor lines: "Codex fixes them in step (Recommended)"; (5) the ten lines on what kept records say: "Remove them (Recommended)"; (6) the owner's four lines: "Keep them as they are (Recommended)"; (7) the station name: "A Later backlog entry (Recommended)". Rejected options are in each record.
- Plan approved, `324b3b4a` (`20261130T105638Z-plan-phase-8-approval.md`): question "Approve the plan for phase 8 (backlog-and-records), the last phase of release 3, or request changes?"; plan mode's dialog, answer "Implement the following plan:" (labels do not reach the session). The brief said: plan laps 3 of 5, nothing open; risk check no high or medium (five low), two optional edits not applied (the direct `git rm` form; a sentence that the Codex suite is judged by exit status); the orchestrator's call that a Codex controller line (KI 72) is not stale; the risk report left as written.
- Briefs stage: the handback's place, "Same place as before (Recommended)" (rejected: the commit message; stop), see RULE-16. Usage gate stop, `9c63dd72`: Claude's 5-hour window at 89% (needs 2.01235% plus 3% reserve, max 90%), nine drafts and five through their gate; the stage went on after the window reset (11:50 UTC) with no user answer. Briefs approved `9aaea3bc`: after review (lap 1 ready, no finding), with no user question.
- Build stage: README line "Add the line (Recommended)" (rejected: leave it, listed as accepted); wave 1 approved `3b729b44` (`20261130T130401Z`) "Continue (Recommended)"; opening sentence "One sentence up top (Recommended)" (rejected: reword all 30 lines; leave them, listed as accepted); wave 2 approved `65a71717` (`20261130T142711Z-build-phase-8-wave-2-approved.md`) "Continue (Recommended)"; wave 3 approved `b54b355c` (`20261130T144533Z`) "Continue (Recommended)", the run then ended for Codex's part; wave 4 approved `58255121` (`20261130T163406Z`) "Continue (Recommended)" (rejected: Stop), the question telling of the `codex/.package/` copy.
- Merge stage, wave 5: the two answers above (reword in this run; name `built` too), the first on candidate C45 (`D/supporting/issue-candidates.md` → `## C45`). Wave 5 approved `250d828d` (`20261130T173016Z-build-phase-8-wave-5-approved.md`): "Continue (Recommended)" (rejected: Stop), the question telling that the checker had no note and Codex's lap returned ready with no finding.
- No extra lap or attempt, no finding left unfixed and no checker note accepted by the user is in the inputs. The orchestrator's earlier choice on G1-3 (keep the release condition as it was, told in chat, no answer) is replaced by the owner's answers.

## Known issues

- Added: none (`git log -p main..amc/d0001/phase-8 -- docs/KNOWN-ISSUES.md`: one commit, `b5211ed8`, +1 line, the summary; no entry line added). No adopted-policy deferral and no individual acceptance in this phase.
- Removed, 60 of `main`'s 64 entries (118 lines to 14), by group:
  - 28 stale: KI 12, 14, 15, 18-24, 28-40 (even), 52, 70, 74-84 (even), 106, 108, 118. The plan's writer judged each against its own text and searches at HEAD (the table in `plan.md` → "Approach" → "Known issues"; behaviours were not re-run); plan gate rounds 1 to 8 and Codex's plan laps 1 to 3 checked it, and moved KI 50, 68 (lap 1 L1-1) and 72 (candidate C43) out of this group. Removed by `b5211ed8`.
  - 1 fixed: KI 25 ("blocker" wording), by `07dd7323` and `e3771487`.
  - 10 by the owner: the lines on what a kept record says, KI 10, 11, 13, 16, 17 (release 2's review-readiness `proposal.md` and `charter-amendment.diff`) and KI 96 to 104 even (R7 L1-1 to L1-5, Codex's frozen `final-handoff.md`; `plan.md` → "Approach" → "Known issues", O5), answer "Remove them (Recommended)" (`20261130T103252Z-plan-phase-8-record-wording-lines-removed.md`).
  - 1 by the owner: KI 112, "A Later backlog entry (Recommended)" (`20261130T103705Z-plan-phase-8-station-name-later-backlog-entry.md`); B70 added by `7d3f3c70`.
  - 20 Codex's (the lines named one by one in `docs/supporting/codex-d0001-phase-8/handback.md` → "Dispositions for the wave 4 known-issues brief" and the handoff's table), by the owner's answer "Codex fixes them in step (Recommended)" (`20261130T102928Z-plan-phase-8-codex-minor-findings-fixed-in-step.md`): the handback reports 19 `fixed` and 1 `gone` (KI 94), none `unfixed`; each with its carried copy went.
  - 28 + 1 + 10 + 1 + 20 = 60, equal to the lines `git diff` shows removed (counted by comparing `main`'s file with the branch's).
- Stay, 4, byte for byte: KI 26 (phone), 110 (progress-page prompt), 114 (B37) and 116 (B38), the owner's own, by "Keep them as they are (Recommended)" (`20261130T103403Z-plan-phase-8-own-four-lines-kept.md`); their records: `docs/supporting/claude-usage-feedback/interview.md`, `docs/supporting/away-from-desk/plan.md`, `docs/supporting/backlog/plan.md` (twice). Practical consequence: unchanged from before; their behaviours were read, not re-tested.
- No unresolved release blocker and no failing required check is in the inputs; see "Facts to know".
- Candidates triaged in this phase:
  - C37 (`render_lap`'s `meta=None` path): fixed by the wave 4 brief (`2f5ec56a`) after Codex's tests passed metadata.
  - C42 (a Claude-edition run on a project Codex is running might admit a lap twice; code path, unverified): not a known issue; one line to `docs/supporting/amc-notes.md` (record `## C42`); KI 76 and 82 were judged stale and removed.
  - C43 (a Codex controller unsettled before a first intake blocks the next start): moved KI 72 into Codex's 20; the handback reports it `fixed`.
  - C44 (the new summary's `: `): became no issue; both frontmatter readers print `ok` on it.
  - C45 (the release condition read "each backlog entry going in is `done`" though a done entry is removed; code path, new functionality): not a known issue; the owner's answers (RULE-16 above) put the fix in wave 5, built and merged (`36af6e5f`), so it is resolved.
  - C46 (the closeout writer's report that the `codex/.package/` stale-copy search failure is unchanged; no new limitation): not a known issue, no fix brief; the cause is held in `docs/supporting/amc-notes.md`, the owner was told at the wave 4 stop, and the fact is under "Facts to know" (record `## C46`).

## Codex's matching change

From Codex's records (`docs/supporting/codex-d0001-phase-8/`: `plan.md`, `handback.md`, `reviews/plan/lap-{1,2,3}.md`, `reviews/implementation/lap-{1,2,3}.md`) and `git show --stat`; not run again for this draft. Handoff `D/phase-8/codex-handoff-1.md`, Base `65a71717`; Codex started at `b54b355c` (waves 1 to 3 merged, start checks passed). It asked for: (a) one `git rm` of the 222 record `.py` files in Codex's five folders; (b) every `render_lap(` call in `codex/tests` passes metadata; (c) the 20 known-issues lines each fixed, gone or unfixed in a handback of 20 lines, `unsettled:` for the rest.
- **Commits** (`git log b54b355c..b672ff89`): `42ab24b5` (236 files: 222 `.py` deleted, 10 files in `codex/` changed, its plan and plan laps added); `41644728` (9 files, +150/-46, implementation lap 1's fixes and that lap); `b894c9f7` (4 files, +56/-9, lap 2's fix and that lap); `b672ff89` (handback and lap 3). Over the 4 commits: 240 files, +980/-55798, nothing outside `codex/` and `docs/supporting/`; `git diff --stat b54b355c..b672ff89 -- common claude tools` is empty; `git ls-files 'docs/supporting/*.py'` prints nothing.
- **Handed back** (`handback.md`, 54 lines): 20 lines, 19 `fixed` (usage report RC3-LOCAL-2; Sites export R6; controller R4 L1-1, L1-3, L2-1; review continuation RC integration L1-4, L2-1 to L2-2) and 1 `gone` (KI 94); at `42ab24b5` 315 Codex tests passed (174.931 s), at `41644728` 315 (144.322 s), at `b894c9f7` 315 (162.800 s); the 222 deletions equal the start tree's Python paths (55,693 lines); its three no-metadata calls are gone and render calls went from 5 to 3.
- **Codex's own review laps** (reviewer Claude, `claude-opus-5-5`): plan lap 1 ready with edits, 9 minor (L1-1 to L1-9); lap 2 ready with edits, 3 minor (L2-1 to L2-3); lap 3 ready; all 12 fixed in Codex's plan text, committed in `42ab24b5`. Implementation lap 1 (reviewed `42ab24b5`) ready with edits, 6 minor (a bare `//` refused, `data:` URLs unscanned, recovery without verification, paths with spaces, a hand-written lap fixture, an unreloaded saved controller), fixed in `41644728`; lap 2 ready with edits, 1 minor (false refusal of inert namespace URLs), fixed in `b894c9f7`; lap 3 ready, nothing open. The handback says the first lap 2 process exited with status 143 before any reply and a fresh session completed it.
- **Left open per the handback `unsettled:`:** no blocker for the owner and no failure needing a change outside `codex/`. It lists: a pre-metadata lap now refuses before native dispatch (Q27), with, in `test_review_sessions.py`, one test replaced, two removed, three changed, two added and one extended; in `test_sites.py` four tests added, one changed and one extended; three tests added in `test_deliverables.py` (named in KI 50 and 72) and one in `test_evidence.py` (KI 8); hosted Sites and live native continuation qualification were outside the handoff.

## Extra review laps

None. Plan 3 of 5, brief set 1, the backlog tool cut 2 (the follow-up lap on its fix, by the owner's word that each fix gets another lap while laps remain), the other nine changes 1 each; Codex's plan 3 of 5 and implementation 3 of 5. No lap was chosen by the user beyond the limit of 5.
