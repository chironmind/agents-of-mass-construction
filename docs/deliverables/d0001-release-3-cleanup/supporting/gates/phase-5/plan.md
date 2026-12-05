---
type: log
summary: Pre-review gate of phase-5/plan: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-25): G1-1 is blocking and goes to a fresh writer. The nine minor notes, G1-2 to G1-10, go to the same writer and are fixed now, none deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. So does the spec-change gate's G1-1 (`supporting/gates/phase-5/spec-change.md`), since the plan's writer writes the proposal. No severity is changed. G1-1's evidence checked by the orchestrator: `common/reference/session.md:173` (The loop step 4) takes the run lock; `common/reference/stages/intake.md:30-31` (step 4) says to release the idle stage lock before the start; `common/scripts/amc_check.py:1335` (`lock`) and `common/scripts/amc_context.py:228-231` (the start) use the same `amc-run.lock` and the start raises "Project run lock is held" when it exists. G1-4 is C27 (`supporting/issue-candidates.md` → `## C27`). The `read:` line holds every path under the task's `Must read:`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, ~/Projects/amc/docs/GLOSSARY.md (lines 1-60), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/closeout.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/codex-handoff-1.md, ~/Projects/amc/AGENTS.md, ~/Projects/amc/claude/AGENTS.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/host-and-context-scripts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/core-check-scripts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/procedures-and-texts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (lines 225-260, ## Q2, Q3, Q7, Q10, Q18, Q23, Q24, Q27, Q28), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/issue-candidates.md (lines 290-end: C24, C25-C26, C27), ~/Projects/amc/docs/supporting/review-policy.md (lines 1-60), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/phase-5-spec-change.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md; also at HEAD: common/scripts/amc_context.py, common/scripts/amc_check.py (1-130, 410-500, 640-960, 1110-1370), claude/scripts/amc_host.py (grep, 15-24, 345-372, 560-580, 625-698), common/tests/test_deliverables.py, common/tests/test_amc_check.py (1-135, 303-330, 540-560 and greps), common/tests/fixture_host/scripts/amc_host.py, common/tests/test_common_layer.py (15-25, 60-72), claude/tests/test_host_layer.py (85-200), claude/tests/test_usage.py (150-175, 500-560, 600-660), common/reference/session.md (12-60, 136-182), common/reference/stages/intake.md (1-45), common/reference/settings.md (64-78), claude/reference/host-claude.md (85-93, 165-196, 270-308, 370-377), claude/templates/progress.html (580-610), claude/templates/project-agents.md (10-18), claude/agents/amc-builder.md (36-42), claude/skills/pbbm/SKILL.md, claude/skills/intake/SKILL.md, common/CHARTER.md (HEAD, greps and 120-200), docs/BACKLOG.md (B27), codex files by grep and codex/tests/test_deliverables.py (1-30, 100-176), codex/scripts/amc_run.py (705-720), codex/scripts/amc_host.py (155-180), codex/README.md (230-240)

I re-ran S1 to S5, C1 to C4 and the Codex call table: counts and line numbers match HEAD (63/11, 72/13, 19/3, 79/16, 99/11; 43/12, 43/7, 18/17, 106/13). Extra check 1 holds for row and wave file sets; no test file is in two rows of one wave.

notes:
G1-1 [blocking] plan.md:206-209 (row 5), :188-189 (row 4) — Row 5 drops intake step 4's "run it before the stage lock, or release this session's idle stage lock first and reacquire after success" as a "boundary-lock sentence". The start still takes the same `amc-run.lock` (`common/scripts/amc_context.py:228-231`; row 4 keeps it, same message), and the session takes that lock at `common/reference/session.md:173` (The loop step 4), before intake step 4, which session.md:177-179 explicitly runs for a next-deliverable intake. Trigger: an intake following the rewritten step 4. Consequence: `deliverable-start` fails "Project run lock is held", so intake cannot start a deliverable (regression). Evidence: code path; unverified whether every intake holds the lock at that moment. Origin: new in this plan; the exploration's "dead" reading (procedures-and-texts.md §3, item 5) missed loop step 4. Fix: row 5 keeps the instruction to release the session's idle stage lock before the start and take it again after, and says the start fails while the lock is held.
G1-2 [minor] plan.md:138-144 (row 1 new test (c)) — it passes without the task. A committed `docs/supporting/handoff.md` with no index and no `docs/spec.md` or `docs/supporting/intake.md`: today's `start` computes `exists` False (`amc_context.py:295`), so the snapshot branch (`:318`) never runs and no `legacy-d0001-handoff.md` is written even now. Fix: write the legacy fixture as TD:190-206 does (approved `docs/spec.md`, closeouts, intake, a committed handoff) so the current code writes the snapshot, then assert none after.
G1-3 [minor] plan.md:134-135, :233 — tests removed while the behaviour stays. TD:208-216 (row 1) is the only test of the retained refusal "The current deliverable is unfinished" (`grep -rn unfinished common/tests claude/tests`: only TD:215), and TD:298-307 (row 6) is the only test of the slug refusals `../escape`, `/absolute`, 65 characters, which row 1 keeps in `start_deliverable` ("What stays", line 40). Neither gets a replacement, so the checks are left unproved (RULE-11). Fix: add to row 1 a start with an incomplete current deliverable raising `ContextError` "unfinished", and keep the three slug cases against `start_deliverable`, dropping only the version, active, extra-key and duplicate-id cases.
G1-4 [minor] plan.md:206-209 — C27 is not settled. `common/reference/stages/intake.md:19` ("Resume/Stop leave the input in a project decision with `state: recorded`, not a pending revision") is named nowhere in the plan; row 5 edits step 4 only (`:22-33`), and the sentence stays with its "pending revision" beside the removed pending intent. Fix: row 5 states what happens to it (reword to what the Claude edition does, or keep it as Codex's recorded state with the reason), and C27 is added to the leftover list.
G1-5 [minor] plan.md:206-209 — leftover missed by the sweep: `common/reference/stages/intake.md:41` ("The transaction does this once for new deliveries") names the removed start transaction; S1's `start transaction` does not match it, so row 5's check passes with it left. Fix: add it to row 5, as "the start does this".
G1-6 [minor] plan.md:174-178 (row 3) — Codex's own `Controller.recover` is not named. Phase 4's plan line 227 and handoff §5 send it to "phase 5's handoff", and intake "Step 6 · Touches" lists "Codex's `Controller.recover` (from a handoff note)"; this plan and row 3 never mention it (`grep Controller` over plan.md: none). Fix: row 3's handoff names it (`codex/scripts/amc_run.py:753` and its tests), as Codex's own, left to Codex's plan to judge, so it is not lost.
G1-7 [minor] plan.md:176 — "eleven skills" is false at HEAD. `git grep -n -i "index hash" -- codex` gives 16 lines: `codex/GLOSSARY.md:17`, 4 agents, 10 skills (briefs, build, intake, merge, pbbm, plan, settings, spec, status, visuals), `codex/templates/handoff.md:8`. The figure is carried over from C24, which counted 17 parts for 16 lines. Fix: write ten skills, and let the handoff list the files.
G1-8 [minor] plan.md:48-49 vs :225-227 — `review` is said to refuse with "No deliverable yet", but `cmd_review` calls `review_location` first (`amc_check.py:653`), which raises "Path does not belong to a known deliverable" or "Review output must stay in the shared subject ledger" on an empty `contexts`; only `review-admit` reaches `active_context`. Fix: say `review` refuses (message as `review_location` gives it), and let test (a) cover `review-admit`, not "No deliverable yet" for `review`.
G1-9 [minor] plan.md:51-57 — the "For the owner at the plan stop" list is not all real decisions with consequences. Item (1) is a mechanism the spec's Constraints already force, with no alternative or consequence. Item (2) names no consequence of dropping the overwrite guard (a reused slug path is overwritten; exploration §3 "Overwrite guard") or the unmerged-brief check (a start with unmerged brief markers or worktrees goes ahead). Items (3) and (4) carry theirs only by reference. Fix: for each, state what now happens, the alternative, and what the choice changes.
G1-10 [minor] plan.md:220-240 (row 6), :116-117 — unverified: row 6 packs three removals (guards, index hash, legacy layout) and a new behaviour (no deliverable: `resolve` None, four commands refusing, `decision` rerouted) across CTX, CHK, HOST and three test files, with three new test groups. The plan calls row 1 "the largest", yet row 6 has more separate edits, and a brief over 150 lines or more than one short task would fail the caps check and need a split. Fix: either show that its brief fits 150 lines, or split it (for example guards and hash in one brief, "No deliverable yet" in a later one, in different waves because they share files).

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-25): every round 1 note, G1-1 to G1-10, is settled by the send-back's diff; no blocking note is open, so the gate passes. G2-1 and G2-2 are minor, their severity unchanged, and are fixed now, not deferred, by the owner's standing answer (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`): they go to the plan's next writer, the risk-mitigation writer (or a fresh fix writer if the risk report has no mitigation to apply), before Codex's first lap, and that revision's recheck settles them. Evidence checked by the orchestrator: `git grep -n "\.recover(" -- codex` at eed5c01b lists, besides `amc_run.py:753` and the test_iteration and test_pbbm lines row 3 names, `test_pbbm.py:292`, `test_questions.py:267, 291, 303, 327` and `test_runtime.py:244, 291, 302, 306, 330, 335, 347` (and `:415, 418`), so G2-1's gap is wider than stated; `common/tests/test_deliverables.py:208-214` asserts `git status --porcelain` unchanged and no `docs/deliverables.md` after `context` and `project_status`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, diff (git diff b86a3bed -- plan.md docs/GLOSSARY.md; the output was large, I read the plan itself in full and the diff's start), ~/Projects/amc/common/tests/test_deliverables.py (lines 186-310 only), ~/Projects/amc/common/reference/stages/intake.md (lines 15-45 only), ~/Projects/amc/common/scripts/amc_context.py (lines 223-232, 290-296, 350-356 only), ~/Projects/amc/common/tests/test_amc_check.py (lines 1-4 only), ~/Projects/amc/claude/tests/test_host_layer.py (lines 94-106 only), ~/Projects/amc/codex/tests/test_deliverables.py (line 137 only)

G1-1 settled: row 5 (plan:219-223) now says the start takes the run lock and fails "Project run lock is held" while any run holds it. It says to release this session's idle lock before the start, take it again after success, and never release another run's. `locked` at `amc_context.py:228-231` has that message.
G1-2 settled: row 1 test (c) (:149-151) writes the legacy fixture by literal path (done intake, approved spec, closeouts, a handoff). It cites CTX :295, 318-321 for why today's start writes the snapshot.
G1-3 settled: (e) tests the "unfinished" refusal and (f) the three slug cases against `start_deliverable`. Row 6 drops only the version, active, extra-key and duplicate cases.
G1-4 settled: row 5 (:216-218) rewrites intake.md:19, gives the reason (`state: recorded` is Codex's own, `amc_run.py:676`), and tags it C27. `git grep -l stages/intake -- codex` was not run by me.
G1-5 settled: row 5 (:223) turns `:41` into "The start does this". S1's `the transaction` matches intake.md:41 (S1 gives 4 hits in intake.md).
G1-6 settled with a gap (G2-1): row 3 (:183-187) names `Controller.recover` (`amc_run.py:330, 753`) as Codex's own, left to its plan.
G1-7 settled: "ten skills", with the 16 lines listed by file. `git grep -n -i "index hash" -- codex` gives 16.
G1-8 settled: the "No deliverable yet" bullet (:48-50) has `approve`, `mark` and `review-admit` refuse with that message, and `review` refuse in `review_location`. Row 7's test (a) covers only `mark` and `review-admit`.
G1-9 settled: each of the four owner items now has now / instead / changes, with consequences. Item 2 names the overwrite guard (CTX :354-355, which the code confirms) and the unmerged-brief check.
G1-10 settled: row 6 is now guards only, and row 7 is hash, legacy layout and "No deliverable yet", in a later wave. The size line is updated.

Consistency after the split:
- Row, wave and search citations match the closing table. 8 briefs, 6 waves.
- No two briefs in a wave share a file. Wave 1 rows 1 and 2, and wave 3 rows 4 and 5, are disjoint.
- Every file that two rows touch sits in different waves: CTX, CHK and TD (rows 1, 4, 6, 7), HOST (4, 7), test_usage and test_amc_check (2, 7), test_host_layer (4, 8).
- Counts re-run at HEAD (`git grep -n` and `-l` over A and `codex/`): S1 64 in 11, S2 73 in 13, S3 19 in 3, S4 79 in 16, S5 99 in 11, C1 43 in 12, C2 43 in 7, C3 18 in 17, C4 106 in 13. All true.
- Every file with an S1 to S5 hit falls in some row's files or is a named stay-line.
- Plan is 298 lines (cap 300).
- The reworded lines (wave 2 intro, row 3 end, row 4 lock and fixture-host bullet, S5, C4) change nothing they said. Fixture host: `test_amc_check.py:2-3` says "defaults.json only", and `common/tests/fixture_host/scripts/amc_host.py` exists. `docs/GLOSSARY.md` is unchanged.

New notes:
G2-1 [minor] plan.md:184-185 — Row 3's list of Codex's `Controller.recover` call sites omits `codex/tests/test_questions.py:267` (`resumed.recover()`). Evidence: `git grep -n "\.recover(" -- codex` (code path) lists it with test_iteration, test_pbbm and amc_run. Origin: new in this plan. Consequence: Codex's handoff lists an incomplete set of tests, though it says the counts are re-measured. Change: add `test_questions.py:267`, and `test_pbbm.py:292`, which the same command also lists.
G2-2 [minor] plan.md:141-142 (row 1) with :257-264 (row 7 test (a)) — Row 1 deletes all of TD `test_inspection_and_legacy_draft_resume_never_initialize` (:208-216). Besides "unfinished", which (e) now covers, it proves that `context` and `project_status` write nothing and create no `docs/deliverables.md`. Row 7's (a) asserts the empty-project output but not that nothing is written. Evidence: code path, TD lines 208-216. Consequence: the "inspection never initializes" proof is lost (RULE-11), unverified whether another test covers it. Origin: new in this plan. Change: add to row 7's (a) `git status --porcelain` unchanged and no `docs/deliverables.md` after `context` and `project_status` in the fresh repository.

notes:
G1-1 [blocking] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved
G1-5 [minor] resolved
G1-6 [minor] resolved
G1-7 [minor] resolved
G1-8 [minor] resolved
G1-9 [minor] resolved
G1-10 [minor] resolved
G2-1 [minor] plan.md:184-185 — row 3's `Controller.recover` call-site list omits `codex/tests/test_questions.py:267` (and `test_pbbm.py:292`) — add them.
G2-2 [minor] plan.md:141-142, :257-264 — row 1 deletes the only test that `context` and status write nothing and create no index on an empty project, and row 7's (a) does not replace it — add a no-write assertion to row 7's (a).

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations
- Disposition (orchestrator, 2026-11-25): G2-1 and G2-2 are settled by the risk-mitigation writer's diff, and both medium mitigations are applied; no note is open. The gate passes. The plan is at its cap, 300 of 300 lines.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, diff (git diff 7228deb8 -- plan.md docs/GLOSSARY.md), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/risks.md (## 7. Shared resources and the medium item under ## Further findings only)

- G2-1 [minor] settled: plan.md:185-186 now names every Controller.recover call site by `git grep -n '\.recover(' -- codex`, with "22 in 5 files". Matches HEAD: 22 hits in amc_run.py, test_iteration.py, test_pbbm.py, test_questions.py, test_runtime.py. Definition amc_run.py:330 is named separately and is not a hit.
- G2-2 [minor] settled: row 7's (a) (plan.md:259-260) now asserts that after context and status `git status --porcelain` is unchanged and no docs/deliverables.md exists. That restores the "inspection never initializes" proof row 1 deletes with TD :208-216.
- Mitigation `## 7. Shared resources`, applied: row 3's end (plan.md:176-178) adds that nothing changed in common, claude, tools, with `git diff --stat <HEAD before Codex writes>..HEAD -- common claude tools` empty. It is a brief step with a command and no owner work.
- Further-findings mitigation, applied: row 3's `unsettled` line (plan.md:189-190) now includes each kept Codex call reading an entry's `layout` key or a missing index; row 7's tests (plan.md:266) say each failing Codex test goes in `unsettled:` by name; row 3 names the `.recover(` sites by the git grep command. The Codex suite runs on rows 4 to 8 (plan.md:121), so row 7's run is covered. The blocker rule is unchanged at plan.md:88.
- Consistency: the closing table, wave and row citations and the 22-in-5 count all hold. Row 3's Controller.recover passage keeps its source citation (D -> phase-4/codex-handoff-1.md -> ## 5. What stays) and drops only the partial line list. Row 1's TD bullet keeps its meaning: life.start becomes amc.start_deliverable, pending() goes, boundary is patched, _hook gives None, and id == 'd0001'.
- Item 4, not a defect: `git merge-base main HEAD` is 2d72a935, so "base" is true. `git diff --stat 2d72a935 HEAD` shows only 7 doc files under docs/deliverables/d0001-release-3-cleanup, so no code line moved and the cited line numbers hold. "and HEAD" is loosely stale wording; the risk report rates it low with no mitigation. No note.

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-25): Codex's lap 1 findings L1-1 to L1-3 are settled by the fix's diff; no note is open. The gate passes. The plan is at its cap, 300 of 300 lines.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, diff

L1-1 settled. `require_transition_finished` is called at `amc_run.py:331` as the first line of `recover`. It is defined at `amc_state.py:230-237` and reads only `amc-transition.json`. The plan now keeps the rest of `recover`, its call at `:753` and its tests. The pin `test_questions.py:320-329` is a crash-then-`recover()` answer-replay test and is named as a keeper. The counts check out: 22 `.recover(` lines in 5 files, and `recover` spans `:330-403`.

L1-2 settled. The wave-3 text now has the check allow both designated worktrees. build.md `## Waves` step 1 creates `<worktree-root>/phase-<N>-<S>`, with S the brief file name (the title in kebab-case). The plan's two `W/phase-5-…` names match the closing table's titles. W is `<git-common-dir>/amc-worktrees/d0001`, which matches session.md. Nothing is left to the session. The check sits in each builder's brief and `unsettled:` carries a failure.

L1-3 settled. In `ApproveCommand` (`:954-1007`), every `GitRepo` path that the guard at CHK `:1228` rejects is listed: `plan.md`, `draft.md`, `done.md`, `rev.md`, `missing.md`, `glossary.md`, `log.md`, `gone.md`, `a.md`, `b.md`, `c.md`. `body.txt` is used only with `--body-file`, so it correctly stays. The `docs/supporting/risks.md` file at `:941` is a staged extra, not an approval path, so it is not rejected. S5 also misses it, but that is harmless. The three admissions at `:819, 844, 886` match the lines in the test file. The `"deliverable"` key comes from CHK `:947`. The behavioural assertions are kept. I did not re-run the "26 of 46, then 3" replay; it is unverified, but nothing I read contradicts it.

Consistency. The plan is 300 lines, at the cap. The other changes keep their words:
- Row 3's `as_dict()` keys are the same six.
- Row 3's heading tightening, "(phase 4's shape)", still points at D's phase-4 handoff.
- The removed blank lines after the `### Wave N` headings and `## Briefs` change no words.

The wave-3 and row 3 citations, the "Codex in step" table and the closing table agree. The plan assigns no work to the session and leaves nothing to the owner that an agent could look up.

pass

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 2
- Disposition (orchestrator, 2026-11-25): Codex's lap 2 findings L2-1 and L2-2 are settled by the fix's diff; no note is open. The gate passes. The plan is at its cap, 300 of 300 lines.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, diff, ~/Projects/amc/common/tests/test_amc_check.py (lines 600-730), ~/Projects/amc/claude/tests/test_usage.py (lines 140-189, 610-650), ~/Projects/amc/common/scripts/amc_check.py (lines 1180-1200), ~/Projects/amc/common/scripts/amc_context.py (lines 136-150)

- L2-1 settled. The plan (lines 159-162) now has the index helper run before the first record in the walk, open-intake and compact tests (`:631, 684, 704`). The compact test's handoff and expected path move to `D1/supporting/handoff.md`. At HEAD, `compact_status` reads `deliverable_context(root).paths['handoff']` (CHK `:1192`), so with an index that is the D1 path. The first, index-free compact steps (`:697-703`) keep passing. The helper's own `D1/supporting/intake.md` is overwritten by the tests' later intake writes, and their assertions are unchanged.
- L2-2 settled. The plan (lines 164-166) adds `supporting/intake.md` under `d0001-first`. CTX `:143-145` raises "Indexed intake is missing" for any nested entry without one. d0002's intake already exists in the fixture (`:629`).
- The writer's extra addition to `UsageCommand` is right. Its lap (`:166-167`) needs an index to be found under a nested D1, so writing the helper's two files as literal text in `self.root` is consistent. The test reads only the subject, lap, session and total of each lap (`:186-187`), so the added `deliverable` key does not affect it.
- Item 2: nothing I read contradicts the writer's replay of 0 failures. The other `StatusCommand` tests (revision, usage, awaiting) write no deliverable records. The two files' other classes are covered by S5's moves, the `ApproveCommand` list and the `UsageFixture` index.
- Item 3: consistent. "29 of 98 (26 of `GitRepo`'s 46)" matches the lap 1 fix, and the closing table and the row 2 and row 7 citations are unchanged. The three removed blank lines change nothing. In CommonMark a paragraph directly under a heading is fine, and an ordered list starting at `1.` can interrupt a paragraph, so row 1's `1.` after the wave 1 paragraph still renders as a list. "TD's imports" is meaning-neutral. The plan is 300 lines, at the cap.
- Item 4: the plan still assigns no work to the session, and every lookup it leaves is a brief step with a `git grep` or `sed` command.

pass

## Round 6 (recheck)

- Checked: 7f78a9c2
- Send-backs: 0 of 2, revision: RULE-16 correction (C28, from wave 2's builder)

The diff settles C28 and the wording reads correctly.

- **C28:** both places now say row 8's `test` also lists, without failing, the `codex/` key reads of `layout` and `index_hash` and the README's `context [--boundary]`. The two places are Approach → "Leftover check" and row 8's last bullet.
- **Evidence:** `git grep` over `codex/` returns the key reads in `amc_host.py` (lines 147 and 178), `amc_questions.py` (142 and 152) and `amc_run.py` (113). It also returns `codex/origin.json:3` and `codex/tests/test_deliverables.py:209`. Line 234 of `codex/README.md` does contain `context [--boundary]`.
- **Meaning kept:** S1 to S5, C1 to C4 and the stay-lines are unchanged.
- **Wording:** both sentences read correctly.
- **One extra change, not a defect:** the diff also moves the frontmatter `status` from `draft` to `approved`. I take that as the approval step, not part of the correction, and raise no note on it.

pass
