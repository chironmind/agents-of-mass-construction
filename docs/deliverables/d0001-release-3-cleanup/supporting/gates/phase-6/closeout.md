---
type: log
summary: Pre-review gate of phase-6/closeout: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): no blocking note. G1-1 to G1-4 are minor, as the checker tagged them, and are fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. They go to a fresh writer as send-back 1. No severity is changed. The `read:` line holds every path under the task's `Must read:` (49). The gate's commands before the checker: `amc_check.py frontmatter` on the draft and `amc_check.py caps` on the deliverable's folder, both `ok`; the spec's `doc_checks` is empty. Orchestrator evidence for G1-4, at `edece1d3`: `claude/tests/test_usage.py` `test_status_has_usage` and `test_status_reads_no_transcript_and_builds_no_report` (`:77-86`) expect all three windows `None` from `project_status`, and `:209` asserts `codex_weekly` at 15% through the `usage` command, not through `project_status`. Whether the budget tests (`:388`, `:475`) reach the status's window read is not checked here: the fix writer is asked to establish it and say which.

I found no blocking problem and three small inaccuracies in `closeout.md`. One more is a gap: the closeout leaves out a weakness the gate record lists.

The rest holds against the records. These match the inputs word for word or by count:
- The commit and merge ids, the lap counts and verdicts, and the gate rounds and send-backs (0 of 2 or 1 of 2).
- The user answers and the stop times.
- The Codex lap and suite figures, which I checked against the handback.
- The phase's one `docs/PROPOSALS.md` line.

The known-issues check passed:
- `amc_check.py issues --base main` printed `ok`.
- The `git log -p` of `docs/KNOWN-ISSUES.md` is empty.
- `git diff --stat 042e7290..HEAD -- common claude tools` is empty.
- C30 and C31 are the only candidates this phase triaged. Both are fixed under the owner's standing word, and the code agrees: `WINDOWS` is gone from the host, and `_take_run_lock(unlink_on_error=…)` exists.
- No lap or gate record has a `## User decision` heading. The one text hit is an inline example in a gate note.

All four notes are minor. None blocks the closeout.

read: D/phase-6/closeout.md, D/phase-6/plan.md, D/phase-6/wave-1/merge-the-duplicated-readers-in-the-common-checks.md, D/phase-6/wave-1/show-only-the-window-meters-on-the-progress-page.md, D/phase-6/wave-1/take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status.md, D/phase-6/wave-2/trim-the-compact-status-and-the-stage-marker-and-share-the-lap-file-pattern.md, D/phase-6/wave-3/write-codex-handoff-1-and-sweep-the-phase.md, D/phase-6/codex-handoff-1.md, D/supporting/reviews/phase-6/plan/lap-1.md, D/supporting/reviews/phase-6/briefs/lap-1.md, D/supporting/reviews/phase-6/briefs/lap-2.md, D/supporting/reviews/phase-6/briefs/triage.md, D/supporting/reviews/phase-6/wave-1/merge-the-duplicated-readers-in-the-common-checks/lap-1.md, D/supporting/reviews/phase-6/wave-1/show-only-the-window-meters-on-the-progress-page/lap-1.md, D/supporting/reviews/phase-6/wave-1/take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status/lap-1.md, D/supporting/reviews/phase-6/wave-2/trim-the-compact-status-and-the-stage-marker-and-share-the-lap-file-pattern/lap-1.md, D/supporting/reviews/phase-6/wave-3/write-codex-handoff-1-and-sweep-the-phase/lap-1.md, D/supporting/gates/phase-6/plan.md, D/supporting/gates/phase-6/risks.md, D/supporting/gates/phase-6/brief/merge-the-duplicated-readers-in-the-common-checks.md, D/supporting/gates/phase-6/brief/show-only-the-window-meters-on-the-progress-page.md, D/supporting/gates/phase-6/brief/take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status.md, D/supporting/gates/phase-6/brief/trim-the-compact-status-and-the-stage-marker-and-share-the-lap-file-pattern.md, D/supporting/gates/phase-6/brief/write-codex-handoff-1-and-sweep-the-phase.md, D/supporting/gates/phase-6/wave-1/merge-the-duplicated-readers-in-the-common-checks.md, D/supporting/gates/phase-6/wave-1/show-only-the-window-meters-on-the-progress-page.md, D/supporting/gates/phase-6/wave-1/take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status.md, D/supporting/gates/phase-6/wave-2/trim-the-compact-status-and-the-stage-marker-and-share-the-lap-file-pattern.md, D/supporting/gates/phase-6/wave-3/write-codex-handoff-1-and-sweep-the-phase.md, D/supporting/issue-candidates.md, R/docs/KNOWN-ISSUES.md, D/supporting/decisions/20261129T010400Z-plan-phase-6-approval.md, D/supporting/decisions/20261129T023109Z-build-phase-6-wave-1-approved.md, D/supporting/decisions/20261129T031742Z-build-phase-6-wave-2-approved.md, D/supporting/decisions/20261129T043548Z-build-phase-6-proceed-before-the-reset.md, D/supporting/decisions/20261129T091904Z-build-phase-6-wave-3-approved.md, R/docs/supporting/codex-d0001-phase-6/handback.md, R/docs/supporting/codex-d0001-phase-6/plan.md, R/docs/supporting/codex-d0001-phase-6/reviews/plan/lap-1.md, R/docs/supporting/codex-d0001-phase-6/reviews/plan/lap-2.md, R/docs/supporting/codex-d0001-phase-6/reviews/plan/lap-3.md, R/docs/supporting/codex-d0001-phase-6/reviews/implementation/lap-1.md, R/docs/supporting/codex-d0001-phase-6/reviews/implementation/lap-2.md, R/docs/supporting/codex-d0001-phase-6/reviews/implementation/lap-3.md, P/common/CHARTER.md, P/claude/CHARTER.md, P/common/GLOSSARY.md, P/claude/GLOSSARY.md, R/docs/GLOSSARY.md, D/phase-5/closeout.md (lines 104-107 only), git log main..amc/d0001/phase-6, git log -p main..amc/d0001/phase-6 -- docs/KNOWN-ISSUES.md, amc_check.py issues --base main

notes:
G1-1 [minor] D/phase-6/closeout.md:93 — The "Suites" line puts every result "at `5f10e3ce`", but the handback ties several of them to earlier commits. Trigger: the owner reads the line before the merge question. Consequence: it overstates what the records show passed at the final commit (code path: `handback.md` "Verification"). The handback says these hold at the signed implementation `64e9fa5f`, or at no stated commit:
 - `git status --porcelain` empty.
 - Each suite run in its own process with bytecode off and its own `TMPDIR`.
 - The focused run of 22 tests. At `5f10e3ce` the handback says only "all three focused status and lock-write tests also passed".
 - The backlog check (62 entries, 0 errors) and `claude plugin validate` (exit 0 with warnings). Neither is tied to a commit.
 
 At `5f10e3ce` the handback records only the four suite totals (Codex 307 in 146 s, common 137, Claude 56, tools 32), and `common claude tools` unchanged since `042e7290`. Origin: new in this closeout. — Change: give the four totals at `5f10e3ce`. Put the 22 tests, the empty `git status --porcelain`, and the bytecode and `TMPDIR` setup at `64e9fa5f`. Say the backlog check and plugin validation are recorded without a commit. Or have the session run them at the branch head and cite that.

G1-2 [minor] D/phase-6/closeout.md:51 and :64 — The closeout says the handoff names "these four differences" in its section 9, but the list it gives is not what section 9 holds.
 - The closeout's list is: `:584`, the omitted `codex/tests/test_deliverables.py:240`, `test_review_sessions.py:205` and `test_review_policy.py:246`.
 - Section 9 (`codex-handoff-1.md` lines 135-139) names four different things: `:584`; the omissions `test_deliverables.py:240` and `test_review_sessions.py:205`; the `amc_usage.py` range (318 vs 317); and the `project_status` row (5 vs 21 lines).
 - `test_review_policy.py:246` is not in section 9 at all. Gate round 1's G1-2 itself raised only `:584` and `:240`.
 
 Trigger: a reader traces "the four differences" through the handoff. Consequence: the count is right but the content is wrong (code path: handoff section 9, gate `brief/write-codex-handoff-1-and-sweep-the-phase.md` round 2 disposition). Origin: new in this closeout. — Change: list section 9's four differences. Say separately that G1-2's fix also made the brief list `test_review_policy.py:246`.

G1-3 [minor] D/phase-6/closeout.md:56 — The brief 5 entry says to "see 'Codex's matching change' for the owner's word on it". That section (:88) has no owner words, only "the maintainer authorized keeping the separate clean worktree", taken from Codex's own plan and handback. The wave-3 approval answer was only "Continue (Recommended)", and the question flagged the worktree as something for the owner to settle. Trigger: a reader follows the cross-reference. Consequence: no word-for-word authorization exists in the inputs, but the line promises one, and the handoff's start condition (`git worktree list` shows only the main checkout) was set aside on that unrecorded authorization (code path: `handback.md` first paragraph, `codex/plan.md` first paragraph, decision `…wave-3-approved.md`). Origin: new in this closeout. — Change: reword :56 to say the only record of the authorization is Codex's own statement, with no decision record or user words among the inputs. That is what :88 already says.

G1-4 [minor] D/phase-6/closeout.md:26 — The take-usage entry leaves out a weakness recorded in the gate. `gates/phase-6/brief/take-usage-…md` round 2 says brief test (a) "would still pass on a build that removes `latest_codex_weekly`", because its fixture has no Codex sessions. The writer left the test text as it was, and the checker raised nothing. Trigger: a later edit drops the Codex weekly read from `usage_status`. Consequence: test (a) would not catch it. The gap is recorded in the gate but is in neither "Findings that changed something" nor "Policy-deferred findings", so the owner cannot see it. Evidence: gate record; whether another test covers it is unverified. Origin: new in this work. — Change: add one line to the entry that this pin is weak and was not strengthened.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): pass; G1-1 to G1-4 are resolved and no new note is raised. The gate's commands on the fixed draft, before the checker: `amc_check.py frontmatter` and `amc_check.py caps`, both `ok` (99 of 200 lines). The fix writer's `candidate issue:` line, on the weak pin of G1-4, is recorded as `## C32` in `supporting/issue-candidates.md` (`53d46d50`), with its disposition. The checker's "minor residual" is not a note, as it says; the session checked the fact it concerns: `git diff --stat 042e7290..5f10e3ce -- common claude tools` is empty, and so is the same diff to `64e9fa5f`, so the closeout's "unchanged since `042e7290`" is true at both commits.

All four given notes are resolved, and I raised no new note.

- G1-1 [minor] resolved. The "Suites" line now gives the four totals at `5f10e3ce`. It puts the 22 tests, the empty `git status --porcelain`, and the bytecode and `TMPDIR` setup at `64e9fa5f`. It says the backlog check and plugin validation are recorded without a commit. This matches the handback's verification part.
- G1-2 [minor] resolved. The closeout now lists section 9's four differences: `:584`, the omitted `test_deliverables.py:240` and `test_review_sessions.py:205`, the `amc_usage.py` range (318 vs 317), and the `project_status` row (5 vs 21). It says separately that G1-2's fix also made the brief list `test_review_policy.py:246`, which section 9 does not name. The RULE-16 paragraph now says "section 9 differences".
- G1-3 [minor] resolved. The brief 5 oddity now says the only record of the authorization is Codex's own statement, with no decision record or user words among the inputs. This matches the "Codex's matching change" section.
- G1-4 [minor] resolved. The take-usage entry now records the weak pin for brief test (a), which was left unstrengthened. It also says which tests pin the Codex weekly read inside `read_windows`: `BudgetCommand.test_ok_and_each_call_appends_a_record` and `test_a_lap_pair_over_five_hours_is_not_measured`. Both put Codex sessions in the fixture, and `cmd_budget` calls `read_windows`. It says no test with Codex sessions goes through `usage_status` or `project_status`, so a change in `usage_status` alone that drops the reading is caught by none. This holds in `claude/tests/test_usage.py`: the `StatusUsage` tests have no Codex sessions, and the `codex_weekly` 15% assertion is on the `usage` command, not on `usage_status`.

Minor residual: "`common`, `claude` and `tools` unchanged since `042e7290`" now sits in the sentence about `5f10e3ce`. The handback records the empty diff at the signed implementation, `64e9fa5f`. I do not count it as a new note, because it restates a claim that note G1-1 had already described as recorded at `5f10e3ce`.

notes:
G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved

## Round 3 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft (the rerun's redraft, covering all 6 briefs)
- Disposition (orchestrator, 2026-11-29): no blocking note. G3-1 and G3-2 are minor, as the checker tagged them, and are fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. They go to a fresh writer as send-back 1. No severity is changed. The `read:` line holds every path under the task's `Must read:`; it says "all 11 lap files" and names the ten the task listed. The gate's commands before the checker: `amc_check.py frontmatter` on the draft, `amc_check.py caps` on the deliverable's folder and `amc_check.py issues --base main`, all `ok`; the spec's `doc_checks` is empty. On G3-2: this round's task, and the redraft's writer's, named of Codex's records only the handoff and the handback; rounds 1 and 2 also had Codex's plan and its six lap files (`docs/supporting/codex-d0001-phase-6/plan.md`, `reviews/plan/lap-1.md` to `lap-3.md`, `reviews/implementation/lap-1.md` to `lap-3.md`: this record's round 1 `read:` line names each). The session left them out of both tasks; the send-back's writer and the recheck are given them, so the lines stay and are checked against their source.

Round 3 of `phase-6/closeout`: two minor notes, no blocking note. I checked every figure against the inputs and found it correct, except the two points below.

Every path under `Must read:` was read whole. The persisted log output was read whole too. I also looked at the redraft diff, but only as a help.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/closeout.md, ~/Projects/amc-release/common/templates/closeout.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-1/merge-the-duplicated-readers-in-the-common-checks.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-1/take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-1/show-only-the-window-meters-on-the-progress-page.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-2/trim-the-compact-status-and-the-stage-marker-and-share-the-lap-file-pattern.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-3/write-codex-handoff-1-and-sweep-the-phase.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-4/give-a-status-test-a-codex-weekly-reading.md, all 11 lap files under ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-6/ (briefs/lap-1.md, briefs/lap-2.md, briefs/triage.md, plan/lap-1.md, the three wave-1 laps, the wave-2, wave-3 and wave-4 laps), all 15 gate records under ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/gates/phase-6/ (plan.md, risks.md, closeout.md, the 6 brief/ records, wave-1 x3, wave-2, wave-3, wave-4), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/issue-candidates.md (whole), ~/Projects/amc/docs/KNOWN-ISSUES.md, the 8 decision records under ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/codex-handoff-1.md, ~/Projects/amc/docs/supporting/codex-d0001-phase-6/handback.md, the output of `git log --format='%h %s%n%b' main..amc/d0001/phase-6` (read whole from its saved copy), the output of `git log -p main..amc/d0001/phase-6 -- docs/KNOWN-ISSUES.md` (empty), ~/Projects/amc/docs/PROPOSALS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/docs/GLOSSARY.md; diff (the draft's redraft diff, as a help only)

Commands:
- `amc_check.py frontmatter` on the draft printed `ok`.
- `amc_check.py caps docs/deliverables/d0001-release-3-cleanup` printed `ok`. The draft is 110 of 200 lines.
- `amc_check.py issues --base main` printed `ok`.

Read-only git commands I ran for the facts the closeout states:
- The Codex change is 14 files, +213/-84 (summed from `git diff --numstat 042e7290..9bbe22c9`). That matches line 99.
- `git diff --stat 042e7290..5f10e3ce -- common claude tools` is empty.
- `git diff --stat 042e7290..HEAD -- common claude tools` shows only `claude/tests/test_usage.py`, +10.
- Commit times: `e4c5804e` at 05:58 UTC, `71524ca6` at 08:56 UTC, `abdb0444` at 04:35 UTC. All match.
- After `20809efd`, only `25c6f583` touches the plan, risk report or spec.
- `2823e9dd` is the only commit that touches `docs/PROPOSALS.md`.
- A search of the lap and gate records finds no `## User decision` heading. The only hits are inline text.

Findings against the stage's six extra checks:
1. All 6 briefs have an entry with Built, Why, Findings, Policy-deferred and Risks-accepted, kept distinct. The commit hashes, gate rounds, send-backs and lap counts match the records.
2. Every approval answer and RULE-16 answer is word for word as in its decision record.
   - Covered: the plan approval (with the dialog labels not reaching the session), waves 1 to 4, the unsolicited usage-gate answer, the fix-brief question and its "Rejected: Stop" option.
   - The record of the user's word covers only Claude's 5-hour stop. The closeout says plainly that no record covers the Codex weekly stop (`e4c5804e`).
3. `## Known issues`: `docs/KNOWN-ISSUES.md` gained no line, which matches the empty log. C30, C31 and C32 each say what became of them, and that matches `issue-candidates.md` and the gate records.
4. Nothing is silently deferred. The closeout says the phase-branch checks and the Codex suite had not yet run after wave 4's merge, and that wave 4's altered-reading run was not established. No input shows a required check failing.
5. Facts: two defects found, G3-1 and G3-2 below. Everything else I checked matches its source.
6. Every checker note and finding in the lap files and gate records is shown fixed and rechecked, with nothing deferred or accepted. The closeout's "each fixed" sentence is true of the records.

notes:
G3-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/closeout.md:51 — The wave 3 entry's parenthetical says note G1-2 "omits `codex/tests/test_deliverables.py:240`, `codex/tests/test_review_sessions.py:205`, `codex/tests/test_review_policy.py:246`". The raw G1-2 note (`supporting/gates/phase-6/brief/write-codex-handoff-1-and-sweep-the-phase.md`, round 1) names only `amc_review_session.py:584` and `test_deliverables.py:240`. The `:205` and `:246` lines came from the fix writer's re-measure (that gate's round 2 disposition). The same entry's next sentence says G1-2's fix "also made the brief list `test_review_policy.py:246`", which contradicts putting `:246` inside G1-2. Trigger: an owner or later agent reads the entry to learn what the checker raised. Consequence: the checker's note is misattributed and the entry is inconsistent. Evidence: code path (the gate record's note text and round 2 disposition). Origin: kept from the earlier closeout text; an earlier gate round 1 note (closeout G1-2) touched this section but did not catch it. Change: limit the parenthetical to `:584` and `:240`, and say the `:205` and `:246` lines were found in the send-back.

G3-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/closeout.md:54, :101-103 — Some facts about Codex's plan and review laps are not in the inputs I was given (`codex-handoff-1.md`, `handback.md`). They are:
- the plan review's lap 1 "not ready (one blocking: the hook's return shape; five minor)" and lap 2 "ready with edits (one minor: a test of the stored rows)";
- the verdict words "ready with edits" for implementation laps 1 and 2;
- `unlink_on_error=True` on Codex's lock calls;
- "Codex handled both in its plan" (line 54);
- the claim that the full status has "no summary, sessions or coverage".

The handback gives only plan lap 3 ready; implementation laps 1 to 3 in substance (three minor edits, then two, then ready); and the changed-test table. It does not hold the rest. Trigger: a checker or owner verifies these lines from the stated inputs. Consequence: they cannot be confirmed from them. Evidence: unverified. The Codex plan and lap files are outside what I may read. The earlier closeout gate read them in round 1 and raised nothing on these lines, so they are probably right. Origin: kept from the earlier closeout text. Change: either add Codex's plan and its lap files to the writer's inputs, or limit these lines to what the handback and handoff state.

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, revision: draft (the rerun's redraft, covering all 6 briefs)
- Disposition (orchestrator, 2026-11-29): pass; G3-1 and G3-2 are resolved, candidate C33's fix is confirmed, and no new note is raised. Two fresh writers worked between round 3 and this round, counted as two send-backs. Send-back 1 fixed G3-1 on line 51 and, for G3-2, read Codex's plan and its six lap files, found all five facts in them and changed no line; its `candidate issue:` line on line 104 is `## C33` in `supporting/issue-candidates.md` (`f93dd9a7`), checked and confirmed by the session against the handback. Send-back 2 rewrote line 104 for C33; its own `candidate issue:` line on line 101 is `## C34` (`5fe5078a`), checked and not confirmed: the line cites `git diff --stat 042e7290..5f10e3ce` over `common`, `claude` and `tools`, which the session ran (no output) and this round's checker ran again. The gate's commands on the fixed draft, before the checker: `amc_check.py frontmatter`, `amc_check.py caps` and `amc_check.py issues --base main`, all `ok` (110 of 200 lines). The diff from round 3's commit `40786397` changes lines 51 and 104 only. The checker says it did not check line 99's three commit subjects or its "14 files, +213/-84": round 3's checker summed that figure from `git diff --numstat 042e7290..9bbe22c9`, and `git log --format='%h %s'` on this branch gives the three subjects as line 99 has them (`64e9fa5f`, `c426b50e`, `5f10e3ce`).

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/closeout.md (lines 44-110 only), ~/Projects/amc/docs/supporting/codex-d0001-phase-6/handback.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/gates/phase-6/brief/write-codex-handoff-1-and-sweep-the-phase.md, ~/Projects/amc/docs/supporting/codex-d0001-phase-6/plan.md, ~/Projects/amc/docs/supporting/codex-d0001-phase-6/reviews/plan/lap-1.md, ~/Projects/amc/docs/supporting/codex-d0001-phase-6/reviews/plan/lap-2.md, ~/Projects/amc/docs/supporting/codex-d0001-phase-6/reviews/plan/lap-3.md, ~/Projects/amc/docs/supporting/codex-d0001-phase-6/reviews/implementation/lap-1.md, ~/Projects/amc/docs/supporting/codex-d0001-phase-6/reviews/implementation/lap-2.md, ~/Projects/amc/docs/supporting/codex-d0001-phase-6/reviews/implementation/lap-3.md

Commands:
- `amc_check.py ... frontmatter closeout.md`: ok
- `amc_check.py ... caps docs/deliverables/d0001-release-3-cleanup`: ok
- `amc_check.py ... issues --base main`: ok
- `git diff --stat 042e7290..5f10e3ce -- common claude tools`: prints nothing, so line 101's "empty" is true.

G3-1: resolved. The gate record's G1-2 text names only `amc_review_session.py:584` and `test_deliverables.py:240`. The round 2 disposition says the fix writer's re-measure found `test_review_policy.py:246`. The same disposition and round 2's checker lines name `test_review_sessions.py:205`. New line 51 limits G1-2 to `:584` and `:240`. It credits `:205` and `:246` to the send-back re-measure and says they were not part of G1-2's text. That no longer contradicts the next sentence.

G3-2: resolved. I checked all five facts against the Codex files.
- Plan review: lap 1 is "not ready" with one BLOCKING and five MINOR. Lap 2 is "ready with edits" with one MINOR, a test that reads the stored rows. Lap 3 is "ready". Each earlier lap's findings are marked resolved in the next lap.
- Implementation review: lap 1 is "ready with edits" with 3 minor (two export texts, a held-lock test). Lap 2 is "ready with edits" with 2 minor (a positive control for the skipped hook, direct lock-write failure coverage). Lap 3 is "ready" with nothing open. The handback puts the fixes in `c426b50e` (lap 1) and `5f10e3ce` (lap 2).
- `unlink_on_error=True`: plan.md step 3 says it.
- "Codex handled both in its plan": plan.md "Acceptance checks" has the controller's window-only read at `amc_run.py:228-229`. It also has the two extra test pins, "Record both additional test pins under Unsettled".
- Full status has no summary, sessions or coverage: plan.md step 1 says it removes the summary and the hook returns exactly `{"windows": …}`.

I did not check the commit-message strings or the "14 files, +213/-84" figure on line 99. Checking them needs a git command over `codex/`, which is a denied path, and the classifier denied my command. Line 99's authorization of the second worktree matches plan.md and the handback.

C33 and the new line 104: resolved. Every result sits at the commit the handback states for it, or is said to have none.
- At `5f10e3ce` (handback line 19): Codex 307 tests, 146 s, 0 skipped, baseline 304, common 137, Claude 56, tools 32, and the three focused status and lock-write tests passed. This matches.
- At `c426b50e` (handback line 22): all four suites passed again, Codex 307 with 0 skipped, 137/56/32, checkout clean, diff over `common`, `claude` and `tools` empty. This matches.
- At `64e9fa5f` (handback lines 21, 24 and 26): Codex 307 passed and none failed against the phase's common tree. Common 137, Claude 56 and tools 32 ran each in its own process with bytecode off and its own `TMPDIR`. `git status --porcelain` and the diff were empty. This matches.
- The focused run of 22 tests, the backlog check (62 entries, 0 errors) and `claude plugin validate claude` (exit 0 with warnings) have no commit in the handback. Line 104 says "Commit not stated by the handback" for them. This matches.

The diff brought in nothing new that is wrong, and it changed nothing beyond lines 51 and 104.

pass
