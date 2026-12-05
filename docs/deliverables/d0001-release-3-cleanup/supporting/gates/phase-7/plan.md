---
type: log
summary: Pre-review gate of phase-7/plan: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): no note is blocking. The six minor notes, G1-1 to G1-6, go to a fresh writer and are fixed now, none deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. G1-3, G1-4 and G1-5 are candidates C35, C36 and C37 (`supporting/issue-candidates.md`), which the checker was given. For G1-5 the writer is told that the spec's Decisions → "No compatibility with earlier releases" makes the removal release 3 work, so it gets a row here with its Codex handoff item unless the removal cannot be made in step in this phase, and that the choice goes under the plan's owner bullet as one beyond the `## Phases` line, with the alternative.

Gate round 1, `full`, `phase-7/plan`. Six new notes, all [minor]. The plan's line numbers, counts and facts held where I checked them, and its owner question is stated correctly.

**Extra checks**

1. Tests pinning moved or removed text: every pinning test file I found is in its row's files. No test file is in two rows of the same wave (TD, TL and TH are in row 1 in wave 1; TH is in row 4 in wave 2; TL is in row 6 and TH in row 7 in wave 3). The tests that read text rows 5 and 6 change (`test_common_layer.py:64-69`, the `AgentReplies` tests) are covered. Open point: G1-2 below.
2. The plan gives the session no work and leaves the owner nothing an agent could look up. The Codex start condition is a set of read-only commands that Codex runs.
3. Wave file overlaps, dependencies and the closing table all agree with `## Waves`. Nine rows, titles and files match. The one cross-wave dependency (row 6 on row 5 for `spec.md` and `build.md`) is ordered correctly. See G1-1 for the area rule.
4. The owner bullet (lines 59-73) states the G6 question without picking an answer. It says what "No" and "Yes" each change: the rows, the test's names list, the S4 expectation and the two spec sentences. It decides nothing else that is the owner's. G3's and G5's backlog entries and their priority "Later" are listed under "Told".
5. Coverage of the spec's phase line, the Decisions that name this phase, and the barrier sentences G2-G6 is complete. Rows 1 to 8 cover B29, B32, B27, both habits, the older-project setup steps, the guides, and the host-file example at `host-claude.md:343`. Row 9 covers Codex in step. Items beyond the spec (the G5 sentence in `build.md`, the entries' priority) are told. Note G1-1 on row 1's two areas.
6. C35, C36 and C37 are all unsettled by the plan: no row, no `## Phases` line and no reason is given for any of them. Notes G1-3, G1-4 and G1-5.
7. The writer's judgement calls:
   - Question 5: supported. The spec's "three dropped" and G6's "whether question 5 also checks versions" pull against each other, and the plan makes B32's list the "No" answer and says so.
   - B27: supported at HEAD. T10 is done (`settings.md:67` reads `<deliverable-root>/spec.md`). `readiness.md` is gone, and the T28 and T29 searches are empty. T20 and T21 are live at `session.md:29, 65`, `settings.md:75, 77` and `stage-common.md:384-385`.
   - The 18% saving: supported. I recomputed the character counts with Python. The build wave reads 101,970 characters in total. The five moved sections measure 2,364, 4,018, 859, 2,671 and 3,115, and the plan's smaller figures sum to about 18,650, which is 18.3%.
   - The `build.md` sentence for G5: supported. `stage-common.md` "Pre-review gate" step 2 says the checker's task holds only what that step and the stage file name, so the builder's `suppression:` lines have to come in through `build.md`.
   - The Codex start condition: supported. The spec asks only for the Claude briefs merged, none building, and a clean `git status`.
   - B63 and B64 added in this phase: supported. The spec lists the G3 and G5 entries under "Barriers ... built in phase `procedures`", and only G7's is assigned to `backlog-and-records`. B62 is the highest id today, and the template and `holds_entries` conditions hold.
   - The Codex test that fails between merges: supported. Only `host-codex.md:37` cites a section row 1 moves. The spec requires the Codex suite to pass at the phase merge, and the sequential-handoff rule allows ordering the work this way. Phase 6 ran the same way.
8. Spot-checks that held (no discrepancy found):
   - The S1 count is 13, S2 is 14 lines in 7 files, S3 is 6 in 2, S4 is 4 in 1, and S5 is 8 in 4.
   - `stage-common.md` sections at `:208-242`, `:340-392` and `:465-487`.
   - The 12 distinct `<host>` actions, Approval 7 times, and 8 `SKILL.md` files.
   - `claude/AGENTS.md` lines `:16-18, 46-49, 60-64, 67-70, 71-80, 85-86`.
   - `AGENTS.md:50, 56, 103, 151, 166` and `host-claude.md:91, 150, 339-343, 357`.
   - `amc_package.py:14`.
   - TH lines `:84, :135, :240, :259-268`.

**New notes**

G1-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:117 — The spec's Constraints say one area per brief, and the plan's "Size" bullet repeats it, but row 1 (lines 122-142) lists `common/` files (stage files, `session.md`, TD, TL) and `claude/` files (`host-claude.md`, TH). The plan does not say why. The reason I can see is that `host-claude.md`'s seven references to `stage-common.md` → "Approval" would fail `claude/tests/test_host_layer.py:80` (`test_every_section_reference_resolves`) between merges if the work were split. Evidence: code path. Origin: new in this work. Consequence: the plan breaks the spec constraint without saying so, and the plan gate and the owner cannot tell a deliberate exception from an oversight. — Say under "Size" why row 1 spans common and claude and why it cannot be split, or split it in a way every merge's checks pass.

G1-2 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:137-142 — Row 1's tests (b) compare each moved section with its `39f7a348` text, and row 4's last test does the same for HS and HI. Row 1's files include TD, TL and TH, so (b) reads as a suite test. Row 5 (lines 178-180) later removes the walkthrough sentence from SD → "Approval", and row 5's files hold no test file. If (b) is a suite test, it fails at row 5's build, and row 5 cannot edit it. The plan does not say whether (b) and row 4's equivalent run only inside the brief's `test` command or are added to the suites. Evidence: unverified; it follows from the plan's wording. Origin: new in this work. — Say that these equality tests are only in rows 1 and 4's own `test` commands (not committed to the suites), or that they are committed and row 5's change is excluded from them. If they are committed, put the test files in row 5 and say which later edits they must accept.

G1-3 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:177 (row 5; no row names `stages/intake.md`) — C35 is unsettled. `common/reference/stages/intake.md:26-29` (step 4) tells the session to release its run lock before `deliverable-start` and take it again after. Intake follows `stages/intake.md` and not the loop, so nothing makes an intake session hold the lock (`session.md` → "The loop" step 4 is the only take). Evidence: code path. Origin: existing text; `procedures-and-texts.md` §3, contradiction 5, found it ("Dead; intake holds no lock"). Consequence: an intake agent is told to release a lock it never took, or takes one nothing asks for. — Add `common/reference/stages/intake.md` to row 5, which removes dead setup and lock text from the shared texts. State the fix: either delete the release-and-retake clause, or add the missing take. Check first whether Codex's intake holds the lock, and name that check in the handoff.

G1-4 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:111-112 (S5) — C36 is unsettled. `common/PROPOSALS.md:8-11` and `claude/PROPOSALS.md:9-11` still say "this list's three ideas are B31, B32 and B33" ("B34, B35 and B36" in Claude's) and "changes at the charter sitting (B17)". S5 leaves line 11 of both as "(no phase)". Yet row 8 drops the same "(B17)" wording from `AGENTS.md:151` as history, and phase `backlog-and-records` removes B32 and B17 from `docs/BACKLOG.md`. Evidence: code path. Origin: existing text, made stale by this deliverable. — Give a row or a phase the fix, with its reason. Row 8 is the natural one: add `common/PROPOSALS.md` and `claude/PROPOSALS.md` to its files and reword the pointers without ids. Row 8's file list does not contain them today. The files are packaged into Codex's package by `codex/scripts/amc_package.py` (`SHARED_FILES`), so say so in the handoff if the text changes. Then S5's "after" line drops these two entries.

G1-5 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:77-93 — C37 is unsettled. `common/scripts/amc_check.py:662-663`, `render_lap(…, meta=None, …)`, keeps a lap file with no metadata ("written before lap metadata existed"). The spec's "No compatibility with earlier releases" removes old record shapes, and no `## Phases` line names it. Removing it needs Codex in step, because `codex/tests/test_review_sessions.py` (lines 472, 491, 513, 570) calls it with `meta=None`. `codex/tests/test_runtime.py:115` passes `meta`. `common/tests/test_amc_check.py:815` also calls it. Evidence: code path. Origin: existing; phase 4's plan and handoff listed `render_lap(meta=None)` and did not remove it. — The plan must say where it goes. Either a row (`common/scripts/amc_check.py`, `common/tests/test_amc_check.py`) plus a row-9 handoff section for those four Codex call sites, or an explicit statement that it is left with the reason. If it is left, say where it is recorded, for example an entry that phase `backlog-and-records` adds. Note that a script change does not fit a texts phase.

G1-6 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:41-43 (row 2) — Row 2 renumbers the risk questions from 9 to 5, and the plan says "no text names a question by number". But `docs/supporting/risk-check-data.md:12-14` keys its columns Q1 to Q9 to `reference/risk-questions.md`'s numbering, and `claude/AGENTS.md` → "After a run on a project" tells a run to keep adding rows there (row 8 cuts only that section's last sentence). After the trim, the legend's Q numbers point at questions that no longer have those numbers, and a new row's five questions do not fit the nine columns. Evidence: code path (the legend text). Origin: new in this work. — Give the legend a home: a row that adds a one-line note (or a mapping from old numbers to the five names) to that file, or say under "No brief changes" that it is left as a record and new rows use the question names. The same file is a `docs/supporting/` record, and the plan lists no brief for it.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/closeout.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/procedures-and-texts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/practices-and-guides.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/backlog-and-known-issues.md, ~/Projects/amc/docs/supporting/consistency-audit/pass-2-texts.md, ~/Projects/amc/docs/supporting/risk-check-data.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (lines 322-425, ## Q14, ## Q19, ## Q20, ## Q22, ## Q27), ~/Projects/amc/docs/BACKLOG.md (## B27, ## B29, ## B32, and B62 for the id check)

notes:
G1-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:117 — row 1 spans `common/` and `claude/` files against the spec's one-area-per-brief constraint, and the plan gives no reason (the reason I can see is that HC's references to SC "Approval" would fail `test_host_layer.py:80` between merges if split) — say under "Size" why row 1 cannot be split, or split it so every merge's checks pass
G1-2 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:137-142 — rows 1 and 4's "each moved section equals its `39f7a348` text" tests would fail at row 5's build if they are committed to the suites (row 5 removes SD → "Approval"'s walkthrough sentence and lists no test file); the plan does not say whether they run only inside the brief's `test` — say they are only in the brief's `test`, or put the test files in row 5 and say which later edits they must accept
G1-3 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:177 — C35 unsettled: `common/reference/stages/intake.md:26-29` tells the session to release a run lock that nothing makes an intake session take, and no row names that file — add `stages/intake.md` to row 5 and state the fix (delete the release-and-retake clause, or add the take), checking Codex's intake first and naming that check in the handoff
G1-4 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:111-112 — C36 unsettled: `common/PROPOSALS.md:8-11` and `claude/PROPOSALS.md:9-11` keep the stale idea ids and "(B17)" while row 8 drops the same "(B17)" wording from `AGENTS.md:151`, and S5 leaves both as "(no phase)" — give it a row (row 8, adding both files and rewording without ids), note the Codex package copy in the handoff, and drop the two lines from S5's "after"
G1-5 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:77-93 — C37 unsettled: `common/scripts/amc_check.py:662-663` `render_lap(meta=None)` is an old record shape the spec's "No compatibility" removes, with no `## Phases` line and four Codex callers in `codex/tests/test_review_sessions.py` (lines 472, 491, 513, 570) — either add a row plus a row-9 handoff section for those callers, or say it is left, why, and where it is recorded
G1-6 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:41-43 — row 2 renumbers the questions from 9 to 5, but `docs/supporting/risk-check-data.md:12-14` keys its Q1 to Q9 columns to the old numbering and `claude/AGENTS.md` → "After a run on a project" keeps feeding it rows, so the legend and any new row become ambiguous — give the legend a home (a row that adds an old-to-new note, or say under "No brief changes" that it is left as a record and new rows use the question names)

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): every round 1 note, G1-1 to G1-6, is settled by the send-back's diff; no blocking note is open. G2-1 and G2-2 are minor, their severity unchanged, and are fixed now, not deferred (the owner's standing answer, `supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`). G2-2 is candidate C38. G2-1's two remedies are a choice of scope between this phase and phase `backlog-and-records`, beyond the spec's `## Phases` line, with the plan at 297 of 300 lines before the risk check: it is put to the owner (a blocker) before the next send-back. The checker says it settled G1-1, G1-4 and G1-6 from the diff's text alone; the orchestrator checked the two facts the diff rests on at this commit's parent: `codex/scripts/amc_package.py:10-13, 19-20` copies `PROPOSALS.md` from Codex's own root (`HOST_FILES`) and from `common/` (`SHARED_FILES`), not from `claude/`; `claude/reference/host-claude.md:146, 160, 224, 260, 265-266, 274` hold six backticked `stage-common.md` → "Approval" references (the one at `:265` wraps onto `:266`).

Recheck of `phase-7/plan` at round 2. I read the diff and the spec's two constraint points. I also read `docs/supporting/risk-check-data.md:1-25` and `common/reference/stages/intake.md:15-35`. I did not open the other evidence files named in the task, so G1-1, G1-4 and G1-6 are settled from the diff text alone.

- G1-1, G1-2, G1-4 and G1-6 are resolved by the diff.
- G1-3: the rewording is right for both paths, a session that holds the lock and one that does not.
  - The plan quotes the replacement for `intake.md:26-29`, from "It takes" to "after success.".
  - The following "Never release another run's lock." stays untouched.
  - The row-5 test checks the sentence, and the Codex check is named in the handoff table.
- G1-5: row 9 is added correctly. The tables, the "row N" references and the owner bullet are consistent, and the Codex table row, the failure list and the handoff mention are in place. But the spec's two constraint points do not support the writer's reading of the order, so I raised G2-1 below.
- Table, waves and owner bullet:
  - The table has ten rows and the briefs in each wave share no file.
  - The new test files are listed in their rows.
  - After the renumbering every "row 10" reference points at the Codex handoff.
  - The owner bullet still states the one G6 question without answering it.
- C38 is not handled by the changed lines, so I raised G2-2 below.

read: diff, docs/deliverables/d0001-release-3-cleanup/spec.md, docs/supporting/risk-check-data.md, common/reference/stages/intake.md

notes:
G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved
G1-5 [minor] resolved
G1-6 [minor] resolved
G2-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:77-84, 276-281 — Row 9 (wave 3) removes `render_lap`'s no-metadata path before the Codex handoff (row 10, wave 4). The plan says this agrees with the spec's "Codex in step" because no Codex script calls `render_lap`, only Codex's tests. The spec's words are broader. "Shared code Codex calls, so its removal waits on Codex in step" has the plan put "the Claude brief that removes such code after a Codex handoff whose committed change stops the call". Its other point says a change to `common/` "lands only when every edition's tests pass". Four Codex tests call the removed path (`codex/tests/test_review_sessions.py:491, 513, 570` and the `:488, 555, 561, 567` fixtures; the plan itself says they ERROR from row 9's merge until Codex's commit). Under the spec, row 9 would come after a Codex handoff whose commit stops those calls. Evidence: code path, the spec's `## Constraints`; the plan's own failure list. Origin: new in this work (the fix for G1-5). The spec's list of calls to wait on does not name `render_lap`, so reading it as scripts only is arguable, but the plan states the agreement as fact. Change one of two things. Either make the owner bullet's alternative the default, so the removal goes to phase `backlog-and-records` after this phase's handoff 1. Or say plainly in the "Codex in step" bullet that this reading (tests count as a call) is the plan's choice beyond the spec's list, and put that in the owner bullet's wording. The owner bullet already carries the choice, so this is a wording and ordering fix, not new content.
G2-2 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:163-170 — Row 2 now edits `docs/supporting/risk-check-data.md` but says nothing about its `:8-10` sentence. That sentence reads "the maintainer chose ... to keep the nine risk questions unchanged until other projects add data; the idea of trimming them is in `PROPOSALS.md`". After row 2 it is false: five questions, trimmed, and row 8 rewrites `PROPOSALS.md` so it no longer holds that idea. Consequence: the file says nine and points at a proposal that is gone, next to the new legend note that says five. Evidence: code path, the file's `:8-10` read directly. Origin: new in this work (C38, from the row-2 fix). Change row 2: replace the sentence with a record that release 3 (B32) trimmed the questions to five, with no pointer to `PROPOSALS.md`, and add that to its test; keep the "After a run on any project" sentence.

## User decision

2026-11-29, on G2-1 (where the removal of the lap file's no-metadata path goes), asked before the second send-back. Decision record: `supporting/decisions/20261129T143935Z-plan-phase-7-lap-metadata-removal-goes-to-last-phase.md`.

Question: Phase 7's plan is at 297 of its 300 lines, with the risk check still to add to it (phase 6's plan grew 29 lines at that step). It grew because it now removes leftover code in this phase: the shared script that writes a review record still accepts a record with no reviewer details, an old shape that only three Codex tests still use. The checker notes the spec wants such a removal after Codex has stopped using it, and the plan puts it before. Where should this removal go?
Options: Last phase takes it (Recommended) — This plan drops the removal and stays texts only, about 15 lines shorter (the writer's estimate, not measured). The last phase's plan (backlog and records) removes it with its own Codex handoff. That plan is not written yet: I carry it over in the records and hand it to that plan's writer. | This phase, after Codex — It stays in this phase as a fifth wave, after Codex's handoff: the order the spec gives. The plan will probably pass 300 lines at the risk check, and I would then ask you to raise the cap or split the phase. | This phase, as written — It stays before Codex's handoff. Four Codex tests fail from that merge until Codex's commit, and the plan says this reading of the spec is its own choice.
Answer: Last phase takes it (Recommended)

Acted on (orchestrator): the second send-back takes the removal (row 9) out of this plan, which stays texts only; the plan says the removal is left to phase `backlog-and-records`' plan by this answer, and candidate C37 (`supporting/issue-candidates.md`) carries it to that plan's writer.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): G2-1 and G2-2 are settled by the second send-back's diff, G2-1 by the owner's answer above (the removal leaves this plan; phase `backlog-and-records`' plan takes it), G2-2 with candidate C38. No note is open and none is raised, so the gate passes and the plan goes to the risk check. The plan is 288 of 300 lines.

I checked the diff and the named evidence, and every row and wave reference is consistent. G2-1 and G2-2 are both resolved, with no new notes.

- **G2-1 resolved.** The owner bullet now says the removal is not made in this phase. It says phase `backlog-and-records`' plan takes it, by the owner's answer of 2026-11-29, after a Codex handoff that stops Codex's tests calling it. That does not claim more than "Last phase takes it". It is told, not asked, and the single G6 question is still stated without an answer. The "Codex in step" bullet no longer claims a reading of the spec. Rows 1-8 change texts only, and the Codex handoff is row 9, alone in wave 4. The removal's row is gone from `## Waves` and `## Briefs`, the handoff table, the failure list, the test searches, the frontmatter `summary` (now 9 briefs) and "Checks". The closing table has nine rows, and the wave 3 rows (6, 7, 8) share no file. `render_lap`, `ProductionSession`, `common/scripts/amc_check.py` and `common/tests/test_amc_check.py` no longer appear in any row's files. The remaining hits are only the owner bullet, the row-2 frontmatter-only test note, the S-search docstring (`:533`) and the row-3 `cmd_diff` mention. Every "row N" reference points at the right row.
- **G2-2 resolved.** Row 2 quotes the sentence it replaces as the file has it: `:8-9`, from "The maintainer chose ..." to "is in `PROPOSALS.md`." The "After a run on any project" sentence stays, and a builder can make the edit from the plan's words. The test now checks the B32 record and that `PROPOSALS.md` is absent. The "Yes" branch's new words, "the B32 record says six", match row 2's record sentence, "trimmed the nine risk questions to five".

read: diff, docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261129T143935Z-plan-phase-7-lap-metadata-removal-goes-to-last-phase.md, docs/supporting/risk-check-data.md, docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md (by grep)

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations
- Disposition (orchestrator, 2026-11-29): the risk report's one medium mitigation (`phase-7/risks.md` → `## 7. Shared resources`, here `M-7`) is applied in both parts, with one point open: the new owner question's "Now:" line describes the start condition as it was before this revision. It is minor, not blocking, and is fixed now by a fresh writer, not deferred (the owner's standing answer, `supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`). The plan is 297 of 300 lines.

I checked the diff against the risk report's section 7. Part 1 of the mitigation is applied in full. Part 2 is applied in substance, but its "Now:" line is stale, so M-7 stays open on that one point.

Part 1:
- The new row in the "Codex in step" table (plan line 100) carries the figures from the risk report: 2 commits ahead, 973 behind, two 16-line insertions, the worktree path.
- It names the `git diff main...fix/codex-review-approval-handoff -- codex/reference/host-codex.md` command and tells Codex to run it before editing, keep those paragraphs intact, and report any it must move in `unsettled:`.
- Row 9's `test` (plan line 283) now requires the handoff to hold that exact command, so it fails without it.
- The closing `## Briefs` table is unchanged and still agrees with `## Waves`.

Part 2:
- The bullet opens "Two questions" and the G6 text is undisturbed.
- "No other owner question" is kept.
- The new question has Yes and No lines, and neither is picked.
- Each answer can be applied without replanning.
- The start condition (plan line 107) reads as pending the owner's answer.
- No work is assigned to the session, and no fact is left to the owner that an agent could look up.

M-7 [minor] open — the new question's "Now:" line (plan line 74) says the current start condition "checking only `.git/amc-worktrees/` paths allows it". That describes the pre-revision wording (`ea1eb2d7`). The revised start condition at plan line 107 now requires `git worktree list` to show only the main checkout, plus the worktree only if the owner says yes. So the plan contradicts itself about what "now" is. A brief writer or the owner reading "Now" would take the default to be "allowed" when the plan's own condition defaults to "not allowed".

Evidence is the code path at plan lines 74 and 107. To fix it, reword line 74 to say that the risk report found the earlier start condition allowed the worktree, that this plan's condition now requires only the main checkout unless the owner says yes, and that no record holds the owner's word. Nothing else is open.

The recheck produced no new notes beyond M-7's one open point.

notes:
M-7 [minor] open — as described above: reword `~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:74` so "Now" matches the start condition at line 107.

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: risk mitigations
- Disposition (orchestrator, 2026-11-29): M-7 is settled by the send-back's diff. G5-1 is minor, its severity unchanged, and is fixed now by a fresh writer, not deferred (the owner's standing answer, `supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`): the plan goes to the reviewer with the sentence saying of phase 6's rule only what that rule was.

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md (lines 59-109)

The diff changes only lines 74-76, as the writer said, and the Yes and No lines are unchanged. The new sentence now agrees with the start condition at lines 107-108. It no longer calls the worktree "allowed" by default. It does not pick an answer, and neither the Yes line nor the No line contradicts it. One phrase misstates phase 6's rule, so there is a new note.

notes:
M-7 [minor] resolved
G5-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:75 — The clause "this plan's allows only the main checkout unless the owner says yes, as phase 6's did" attaches "as phase 6's did" to the whole condition, including "unless the owner says yes". Phase 6's rule had no owner exception. Line 79 and the old wording both give it as requiring `git worktree list` to show only the main checkout. A brief writer or the owner could read this as phase 6 also having conditioned on the owner's word. Evidence is the code path at lines 75, 79 and 107-108. This is new in this fix (the clause was added after `733d83b9`). — Reword so "as phase 6's did" covers only the main-checkout requirement. For example: "this plan's requires only the main checkout, plus the worktree if the owner says yes; phase 6's required only the main checkout".

## Round 6 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, revision: risk mitigations
- Disposition (orchestrator, 2026-11-29): G5-1 is settled by the send-back's diff, and no new note is raised; no note is open, so the gate passes and the plan goes to the reviewer's first lap. The risk report's one medium mitigation is applied in both parts (round 4), with nothing the writer could not apply. The plan is 297 of 300 lines.

Checked the diff: only lines 75-76 changed, and the writer's report matches it. The clause now reads "this plan's allows it only on the owner's yes; phase 6's allowed only the main checkout".

G5-1 [minor] resolved. "As phase 6's did" is gone. The phase 6 clause is now a separate statement with no owner exception, and it matches the "No:" line (line 79), which gives phase 6's rule as `git worktree list` showing only the main checkout.

On the changed lines only, I have no new note:
- "it" refers to the worktree `~/Projects/amc-review-handoff`, which the question names in the same sentence, so a brief writer or the owner would not misread it.
- The clause agrees with the start condition at lines 105-108. That condition requires only the main checkout, plus `~/Projects/amc-review-handoff` if the owner's answer is yes. "Allows it only on the owner's yes" is the same rule.
- The clause does not pick an answer; the Yes and No lines are unchanged.

pass

## Round 7 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-29): the reviewer's L1-1 is settled by the fix's diff, and no new note is raised; no note is open, so the gate passes and the plan goes to the reviewer's second lap. The fix has two parts in row 3, by two fresh writers: the Source text's `;` became `,`, and "What is still missing" is named as `nothing` for both entries, a gap of the same kind the first writer found when it checked every field against `tools/backlog.py`'s `check`. The plan is 298 of 300 lines.

I checked the diff and each piece of evidence you named; L1-1 is resolved and I raised no new note.

- **L1-1 (Source):** `check` splits Source on `; ` and takes the path before the first ` (`. The fixed text `D/supporting/intake.md (Q20, gaps G3, G5)` has no `; `, so it yields the single path `docs/deliverables/d0001-release-3-cleanup/supporting/intake.md`, which exists. The "written out" instruction covers the `D/` shorthand.
- **"What is still missing":** `SUBSECTIONS` in `tools/backlog.py` makes `check` fail an empty section, so naming `nothing` (the template's own word) is needed and sufficient. Intake G3 and G5 each give a "Proposed" text that leaves no choice or fact open, so "nothing" does not contradict them.
- **Quote:** `Sentences now, scripts later (Recommended)` is word for word in intake `## Q20`, on both the Options and Answer lines. The file holds no `## B<n> ·` entry headings, so `holds_entries` is false and the quote check passes.
- **Remaining fields:** Priority Later, Status open, Date, Area common, Plan none, and `—` for Approved at and Commits are all values `check` accepts.
- **Other row 3 fields:** Your words has the form `date · path · option you chose` with a `>` quote, which `words()` parses. Touches `common/scripts/amc_check.py → cmd_diff` matches the touches regex, and `cmd_diff` exists at `amc_check.py:355`. What is known is given as the gap's "Proposed" text, which is content from the intake rather than anything to invent.
- **Test and table:** row 3's test still requires `python3 tools/backlog.py check` to pass and `list` to name B63 and B64. The closing table at plan line 56 and `## Waves` still agree.

read: diff, ~/Projects/amc/tools/backlog.py, ~/Projects/amc/docs/templates/backlog-entry.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/intake.md

pass

## User decision

2026-11-29, at the plan stop, after the reviewer's lap 2 found the plan ready: the two questions the plan carried for the owner, each asked on its own. Decision records: `supporting/decisions/20261129T165238Z-plan-phase-7-missing-tools-question-stays-with-versions.md` and `supporting/decisions/20261129T170206Z-plan-phase-7-second-worktree-closed-first.md`.

Question: The spec left one question for this plan stop. Release 3 trims the risk questions from nine to five and drops the one on missing tools. Should that question stay instead, and also check that this machine's tool versions match what the project's CI uses? Now: it is dropped, nothing in the risk check looks at tools or versions, and one new sentence in the spec stage asks for a formatter's check mode and for what CI runs. The gaps text you adopted at intake says a risk question should ask whether local tool versions match CI's. Against it: in the 12 risk reports on record (one project, no CI) the missing-tools question never led to a change. Codex found the plan ready with both answers written out.
Options: Keep it, with versions (Recommended) — Six risk questions. The missing-tools one stays and also compares tool versions with CI's, which closes that gap as the gaps text asks. It changes two sentences of the spec and one brief's work; a writer applies it, then the checker and one more Codex lap run before the approval. | Drop it — Five risk questions, none on tools, as the spec and the backlog entry read today. Tool versions against CI's stay unchecked. The plan stays as Codex reviewed it on this point.
Answer: Keep it, with versions (Recommended)

Question: The risk check found a second Codex worktree open on this machine: ~/Projects/amc-review-handoff, on a Codex fix branch that is 2 commits ahead of main and 973 behind, and that edits the same Codex host file this phase hands to Codex. May it stay open while Codex makes this phase's change? Now: the plan lets Codex start only when the main checkout is the only worktree, unless you say yes. Phase 6's handoff had that same rule, that worktree was open then too, and no word of yours on it is on record. Either way the handoff tells Codex to look at that branch's edit first and keep its paragraphs intact; the checker confirmed the two edits sit in different parts of the file today.
Options: It may stay open (Recommended) — The handoff names that worktree as allowed by this answer. Codex still starts only when no brief is building. That fix branch needs a rebase onto main whenever it lands, with or without this phase. | Close it first — Phase 6's rule: Codex starts only when the main checkout is the only worktree, so that branch is merged or its worktree removed before Codex's part of this phase. That is work for you or Codex outside this run.
Answer: Close it first

Acted on (orchestrator): fresh writers applied both answers to the plan as its own "Yes" line for the first and "No" line for the second said, wrote the spec changes the first needs to `supporting/phase-7-spec-change.md` (gated under `phase-7/spec-change`), and made row 2's test require the new sentence. Round 8 below checks that revision.

## Round 8 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits (the owner's two answers at the plan stop)
- Disposition (orchestrator, 2026-11-29): both answers are applied in full (`A-1`, `A-2`), and no new note is raised; no note is open, so the gate passes. The plan is 292 of 300 lines. The spec-change proposal has its own gate (`supporting/gates/phase-7/spec-change.md`); the plan and the proposal go to the reviewer's third lap together.

I found no new note and both given items are settled.

A-1 [minor] resolved. The diff applies the owner's first answer in full:
- **Count and list:** "six" appears in the frontmatter `summary`, the B32 bullet (with the six names in order), row 2's list, the legend note, the B32 record and the test's names list.
- **Numbering:** it matches `risk-questions.md`. Q1, Q3, Q5, Q6 and Q9 become 1, 3, 4, 5 and 6. Q2 and Q4 merge into question 2. Q7 and Q8 are dropped (Shared resources, Terms and licences).
- **CI sentence:** it sits in question 4 (Q5) before "Never install anything.", which is the end of Q5's text.
- **Test:** it now requires that sentence word for word, so it would fail without it.
- **Legend note:** it maps 4 Missing tools (Q5) and 6 Tool facts (Q9), with `—` under Q7 and Q8 only. That fits `risk-check-data.md` lines 1-16.
- **S4's "after":** it now keeps the `**Missing tools.**` line.
- **Spec-change proposal:** `phase-7-spec-change.md` holds three changes in `## Decisions` and states question 5 stays. The plan says only that the spec changes are in that file, applied on approval, so it agrees.

A-2 [minor] resolved. The plan applies "Close it first" in full:
- **Start condition (row 9 and "Codex in step"):** `git worktree list` shows only the main checkout and `git status` is clean. That is phase 6's rule (`codex-handoff-1.md`).
- **Who closes the worktree:** the owner or Codex, outside this run, and not this phase's briefs.
- **If the worktree is still listed:** Codex does not start, and says so.
- **Unchanged rows:** the handoff-table row on `fix/codex-review-approval-handoff` and row 9's `git diff` test.

On the changed lines I found none of the problems you listed:
- No line states five questions, a dropped Missing tools question, a pending owner question, or a start condition that allows the second worktree.
- The "Told" items are unchanged, the C37 statement included.
- The diff does not touch `## Waves` or the `## Briefs` table, and no row or file was added.

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261129T165238Z-plan-phase-7-missing-tools-question-stays-with-versions.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261129T170206Z-plan-phase-7-second-worktree-closed-first.md, ~/Projects/amc/common/reference/risk-questions.md, ~/Projects/amc/docs/supporting/risk-check-data.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/phase-7-spec-change.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/codex-handoff-1.md

pass
