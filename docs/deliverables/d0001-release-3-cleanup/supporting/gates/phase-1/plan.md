---
type: log
summary: Pre-review gate of phase-1/plan: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-22): two blocking notes, G1-1 and G1-2, and three minor notes, G1-3 to G1-5. All five go to a fresh writer and are fixed now, none deferred: the minor ones by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. The fresh writer is also given `docs/supporting/consistency-audit/pass-2-scripts.md`, which the first writer's task excluded and G1-2 turns on.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

I also ran read-only searches (`git grep`, `grep`, `sed`) over `common/`, `claude/`, `codex/`, `tools/` and `docs/BACKLOG.md`. I read `docs/supporting/consistency-audit/pass-2-scripts.md` only at S22 and S35. I did not read anything else in `docs/supporting/`.

What I checked and found sound:
- Waves: no file is shared inside a wave. A test file in two rows, `claude/tests/test_host_layer.py` and `common/tests/test_amc_check.py`, has those rows in different waves.
- Test coverage of rows 1 to 4: my searches found no test that pins S1, S2, S8, S9 or S15 beyond what the plan lists. I did not check the test coverage of S5's rows beyond S6, S7, S10, S12 and S13.
- The Codex handoff is ordered among the Claude briefs with its path, and no brief lists a file under `codex/`.
- The demo-tool line list in brief 1 matches `git grep` over `AGENTS.md`, `claude/AGENTS.md` and `claude/tests/test_host_layer.py:215`.
- The four Touches items brief 1 drops are the only ones in `docs/BACKLOG.md` that name code this phase deletes.
- The release 2 files, the `issues` check and `ui: no` are all handled.
- No work is assigned to the session. The one open item, how the build pauses after wave 1, needs the owner's decision.

notes:
G1-1 [blocking] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:47 — Trigger: brief 4 drops `authorizations`, `split` and `source_revision` from `validate_review_scope` (S11). Consequence: `codex/tests/test_review_policy.py:271-278` still fails, so the Codex suite fails and the phase cannot merge (`spec.md` → `## Constraints`: every suite passes before the merge). That test writes a saved sidecar with exactly those three keys, then calls `review.verify_lap` and `review.prior_lap`. `codex/scripts/amc_review.py:339` runs that sidecar through `core.validate_review_scope`. Evidence: code path, named above. The plan's row says only that "Codex writes none of these keys", which is true of the scripts and false of this test. The handoff list in `## Notes for the brief writers` has no S11 item, so Codex is never told to adapt the test. Origin: new in this work; the spec's "S11 needs no Codex wait" came from the report and did not cover the test. — Add S11 to the Codex handoff 1 content and the table row, with the test named. Brief 4 stays after the handoff.

G1-2 [blocking] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:49 — Trigger: B21 is in this phase, and brief 5 is assigned S22 and S35. The plan says their work is "undefined until an input gives it" (`## Gaps`). Consequence: the brief 5 writer cannot say what to change for them, and the phase cannot be called done for B21. Evidence: the plan text, and `docs/supporting/consistency-audit/pass-2-scripts.md`. In it S22 is "merge into one committed(src, path) -> bytes", about 20 lines, across the readers in `amc_check.py`, `amc_readiness.py` and `amc_context.py:420-423`. S35 is "merge amc_readiness.py into amc_check.py or move the review-record readers… no behaviour change. Wait for group 4's review". The plan writer was not given that file. Origin: new in this work. The plan should settle this itself: either define S22 and S35 as brief 5's work, or propose that the spec drop them. S22 and S35 also look overtaken by later phases. `amc_readiness.py` is the readiness check that phase `minors-fixed` removes, and `Lifecycle._committed` is start-journal code that phase `reviewer-and-deliverables` removes. S35 also touches `_Core`, which Codex calls. — State S22 and S35 in the plan, with the audit's text for the brief 5 writer. Or, if they are moot, record that in a spec-change proposal rather than leaving them as an undefined gap.

G1-3 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:120 — Trigger: `docs/GLOSSARY.md` → "demo tools" names the two removed files, but the spec's phase line asks for "every line naming them" to go. The plan records this as a gap and offers no spec-change proposal. Consequence: after the phase the project glossary still defines files that no longer exist, and nothing carries the needed change forward. Evidence: `docs/GLOSSARY.md:18`. Origin: new in this work. — Add a spec-change proposal for the glossary entry, or ask the spec to carry it, instead of only a gap line.

G1-4 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:36 — The plan cites `codex/README.md:243` by line number, a document cited by line number and not by section heading (RULE-2). The same citation is repeated in the handoff bullet at line 88. Evidence: the plan text. — Cite the section heading of `codex/README.md` that lists the subcommands.

G1-5 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:38 — S3 says "Whether `record_lap` reads them is unverified", and the handoff is told to list it as unverified. A read-only search settles it: `git grep -n "reviewer_session\|codex_session\|args.reviewer" -- codex/scripts` returns no hits. Codex scripts never read `args.reviewer`, `args.reviewer_session` or `args.codex_session`. Leaving it unverified passes work to later agents that the plan writer could have done (RULE-13). Evidence: reproduced with that search. — State that Codex does not read these args.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-22): all five notes of round 1 are reported resolved and no new note is raised; none is open, deferred or accepted. The revision also wrote `docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md`, which has its own gate (subject `phase-1/spec-change`).

I checked the diff against the code and found all five notes settled and no new ones. The Codex facts I spot-checked all hold.

- **G1-1:** S11 is now in the table row and in Codex handoff 1. The handoff names `codex/tests/test_review_policy.py:268-278`, and I confirmed those lines write a sidecar with exactly `authorizations`, `split` and `source_revision`. The plan puts brief 4 after the handoff.
- **G1-2:** The plan now has an "S22 and S35" section with the audit's text, a spec-change proposal (Change 2) to build B21 without them, and a brief 6 in a wave 4 that runs only if Change 2 is rejected. Brief 6's files differ in wave from briefs 4 and 5, so the shared-test-file check holds. The `check._Core()` and `readiness_policy` Codex calls it names exist at the lines cited. The proposal file has Changes 1 to 4.
- **G1-3:** Change 3 in the proposal deletes the glossary's "demo tools" row, and the plan lists it as an owner decision.
- **G1-4:** The S1 row cites `codex/README.md` by its heading `## Repeated deliverables (implementation awaiting Claude integration)`. That section does list `deliverables`.
- **G1-5:** The S3 row now says Codex does not read the three arguments. My `git grep` over `codex/scripts` returns no hits, so this is correct.

I also checked the added S12 Codex row. `codex/tests/test_review_readiness.py:30-34` carries the older fields, and handoff 1 lists it.

read: diff

notes:
G1-1 [blocking] resolved
G1-2 [blocking] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved
G1-5 [minor] resolved

## User decision

2026-11-22. The revision checked in round 2 proposed building backlog entry B21 without S22 and S35, and the owner was asked about it, twice. Both questions, their options and both answers are kept word for word in `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T203939Z-plan-phase-1-two-tidy-ups-first-answer.md` and `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T204539Z-plan-phase-1-two-tidy-ups-second-answer.md`. The answers: "I don't understand the issue of just proceeding as planned", then "Are you sure it gets deleted, I didn't want to be stuck with leftover code because something was misinterpreted". Neither picks an option. The session was not sure the code is deleted, so no change to the approved spec is approved for S22 and S35 and the plan builds both in this phase, as the spec stands.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits (the owner's two answers above)
- Disposition (orchestrator, 2026-11-22): pass, no note. The checker says what it did not verify: it ran no backlog simulation or test suite, and confirmed the plan's quoted line spans only by spot checks. The plan changes once more for note G2-1 of the spec-change proposal's gate (who applies each proposed change, and when), so a round 4 follows.

I found no problems in the diff. The plan is revised correctly for building S22 and S35 in this phase, and I raise no new notes. No notes were open.

**Verified, point by point**
1. **Brief 6 is unconditional.** `git grep` for "not approved", "only if", "Change 4", "if built" and "moot" in the plan finds nothing. The summary, the table row, the wave 4 section and the briefs table all say brief 6 runs. The owner-decisions section says outright that S22 and S35 are not a choice.
2. **No reliance on a later phase.**
   - The plan now rests on the spec: `spec.md` → `## Phases` says `minors-fixed` removes "the deferral machinery", not `amc_readiness.py` by name, and `issues` calls `known_issue` (`amc_check.py:496` in release 2).
   - Release 2's `issues` check (`~/Projects/amc-release/common/scripts/amc_check.py`, 468-510) skips any line already in the base or the template. It never tests that a location file exists. `known_issue` compares the location as a string (`amc_readiness.py:180-181`).
   - The status reader `_known_issues` (1342) only parses lines. `tools/backlog.py` reads `docs/KNOWN-ISSUES.md` only for a per-entry gap line. So KNOWN-ISSUES lines 22, 28 and 32 naming the deleted file break nothing.
   - The spec does state that the last phase fixes or puts to the owner "every remaining known-issues line" (`## Phases`, `backlog-and-records`, and `## Decisions`, "Known issues", "in phase 7"). That is the phase the plan names.
3. **Factual claims.**
   - **Group 4's review is B3, and B3 is done.** `tools/backlog.py show B3` gives `Status: done`. Audit lines 41 and 174 name group 4 as `amc_readiness`'s `triage` and `effective`. `cef1396e` is an ancestor of HEAD. `implementation-lap-4.md` is tracked.
   - **The `check` and Touches claims hold.**
     - `_check_touches` (`tools/backlog.py:412-441`) unions a done entry's current and parent-of-first-commit sections.
     - At the parent of B3's first commit (`03e1d119^`), `_answered`, `_in_history` and `_line_in` are absent, and the other B3 items are present.
     - At the parent of B4's first commit (`5c4cf0b9^`), `effective`, `known_issue` and `policy` are all present.
     - The only entries naming `amc_readiness.py` are B3, B4, B20, B21 and B22 (`BACKLOG.md` 128, 189, 796, 824, 852), so B3, B20, B21 and B22 are the right four to re-point and B4 stays. B21's `_saved_review_json` is covered by brief 1.
   - **The `issues` check still reaches the known-issue check.** The tests cited exist: `test_readiness.py:142, 158, 345`, `test_amc_check.py:1026-1060`, and the "Missing committed review evidence" and "committed and unchanged" texts at 832-837.
   - **One Codex handoff is enough.**
     - `grep` over `codex/` finds `readiness_policy`/`_Core` only at `amc_policy_adoption.py:15, 38, 136`, `test_review_sessions.py:174`, and `_Core` at `amc_run.py:748`, `test_deliverables.py:13` and `test_iteration.py:549`. The handoff covers the three `readiness_policy` sites and the test, and `_Core` stays.
     - Nothing in `codex/` names `amc_readiness`, `known_issue`, `ORIGINS` or `OLDER`.
     - Every other `check.*` name Codex uses (`review_readiness`, `render_lap`, `immutable_review_text` and the rest) is untouched by brief 6.
     - `readiness_adoption` and `POLICY_PATH` do not exist on the branch yet (`git grep` finds `readiness_adoption` only in the plan). Brief 2 adds them in wave 1, before Codex starts, and brief 6 only fills them.
4. **Extra checks.**
   - Test files in two rows are always in different waves: `test_readiness.py` in waves 1, 3 and 4; `test_amc_check.py` in waves 2, 3 and 4; `test_host_layer.py` in waves 1, 2 and 4.
   - Briefs 1 and 2 share no file.
   - Brief 6's row holds `test_deliverables.py` and `test_host_layer.py:169, 177`, the only test hits for `amc_readiness`/`readiness_policy`.
   - The plan assigns no work to the session and leaves nothing to the owner that an agent could look up.
5. **Renumbering matches the spec-change proposal.** Change 1 is the Touches change, Change 2 is the "demo tools" row, and Change 3 is the "deferral machinery" row. The plan uses those numbers throughout. The `phase-1-spec-change.md` headings match.
6. **No brief lists a file under `codex/`.** Brief 6 is one coherent task: it moves one module into `amc_check.py`, with one renaming rule and one `committed()` helper, and the test and backlog edits follow from that. Nine files is a lot but mechanical, so I would not split it. The plan is 293 lines against a cap of 300.

**Not verified:** I did not run the backlog simulation or any test suite, and I did not confirm the exact line spans quoted in the plan beyond the spot checks above.

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/KNOWN-ISSUES.md, ~/Projects/amc/docs/supporting/consistency-audit/pass-2-scripts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md, ~/Projects/amc/docs/BACKLOG.md, ~/Projects/amc/tools/backlog.py, ~/Projects/amc-release/common/scripts/amc_check.py, ~/Projects/amc-release/common/scripts/amc_readiness.py, ~/Projects/amc/common/scripts/amc_check.py, ~/Projects/amc/common/scripts/amc_readiness.py, ~/Projects/amc/common/scripts/amc_context.py, ~/Projects/amc/common/tests/test_readiness.py, ~/Projects/amc/common/tests/test_amc_check.py

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: user's edits (the owner's two answers above)
- Disposition (orchestrator, 2026-11-22): pass, no note; no note of this subject is open, deferred or accepted. The revision is the plan's side of the fix for note G2-1 of the spec-change proposal's gate (`docs/deliverables/d0001-release-3-cleanup/supporting/gates/phase-1/spec-change.md`, round 2): every proposed change is applied at the plan's approval, as release 2 does, and no brief applies one. The checker says what it did not verify.

I found no new note and no open note; G2-1's fix on the plan's side is complete. Nothing in the plan rests on a later phase, assigns work to the session, or lists a `codex/` file.

**Verified**
- **Release 2's rule (`stage-common.md` lines 486-494).** On the plan's approval a writer puts each proposed text in place of its current text, and the approval commit takes those documents. All three changes are applied at approval and no brief applies one, so the plan's choice to drop `docs/GLOSSARY.md` from the briefs is right. The proposal's header and each "When" line say the same.
- **Check 1, changes and timing.** In the diff, the plan's Decisions section, its line 135 and its line 155 all match the proposal.
  - Change 1 is `spec.md` → "Rule ids".
  - Change 2 is the "demo tools" row reworded without its two paths.
  - Change 3 is the "deferral machinery" row.
  - `docs/GLOSSARY.md` is gone from the briefs table (briefs 1 and 6), the Wave 1 text, the Wave 4 text and both writer notes. A grep of the plan finds it only on lines 135 and 155, as exclusions.
  - "What release 2 reads" says the proposal is applied at its approval.
  - Lines 132 and 160-161 still say "as Change 1 allows" for the Touches edits, which is consistent: the permission holds from approval, and brief 1 and brief 6 do the edits.
- **Check 2, brief 1 and the phase line.** I ran `git grep` for `restart.py`, `audit.py`, `claude/demo`, `test_restart` and `test_audit` over `AGENTS.md`, `CLAUDE.md`, `claude`, `common`, `tools` and `docs` outside `docs/deliverables` and `docs/supporting`.
  - Beyond the demo files and their tests, the hits are exactly the lines brief 1 is told to remove, plus the glossary row and `docs/BACKLOG.md`:909 (B24's `claude/tests/test_restart.py` Touches item, which brief 1 drops).
  - `AGENTS.md`'s only demo-tools hits are lines 23 and 146, both listed. The `claude/AGENTS.md` hits at lines 37, 53, 54, 180, 197, 198 and 311 all sit in the listed sections.
  - Under option (a) the row no longer names the files, so the phase line is met in full. Under option (b) it is met except for that row, which the plan states, by the owner's word.
  - The `codex/` hits are `amc_audit.py`, a different file, so no line in `codex/` names the demo tools.
- **Check 3, decisions.** The proposal is one answer, and refusing a change is something the owner asks for in their own words, which matches the release 2 text. Changes 1 and 3 give a refused consequence. Change 2 gives options (a) and (b) with what follows from each. `build.md` line 83 stops after a wave only with `wave` in `stops`, as the plan claims for the pause after wave 1, and its options (a) and (b) are concrete.
- **Check 4.** Briefs 1 and 2 still share no file. The proposal does not rest on a later phase. The Change 2 reason relies only on the spec's own phase line.
- **Check 5.** The plan is 300 lines, within the cap. The briefs table matches the wave sections.

**Not verified**
- I did not check the proposal's "current text" against `spec.md` and `GLOSSARY.md` word for word, because that was not in this recheck.
- I did not search `docs/supporting/` for stray mentions, because RULE-23 bars reading it, and a first grep that included it was denied. The plan puts those files outside brief edits.

read: diff
pass

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations
- Disposition (orchestrator, 2026-11-22): no blocking note. Both minor notes, G5-1 and G5-2, go to a fresh writer and are fixed now, neither deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. G5-1 is the same line the mitigations' writer reported as a candidate issue (`docs/deliverables/d0001-release-3-cleanup/supporting/issue-candidates.md`, C4), dispositioned the same way. The checker ran no suite and says it could not verify that each brief fits 150 lines.

Recheck, round 5, `phase-1/plan`. I found two minor notes and no blocking ones. I did not run the suites.

**What I checked**
- **Mitigations (check 1):** Both are applied as the risk report words them.
  - Brief 6 (S22) and brief 7 (S35) are sequential, in waves 4 and 5. "None is needed between briefs 6 and 7" is stated.
  - Leftover checks exist for briefs 1 and 3 to 7.
  - Option (a) carries its reason. `amc.json` is "unchanged until the owner answers". The three conditions are in brief 2's handoff note and the Codex handoff section.
  - No mitigation text assigns work to the session.
- **Nothing lost (check 2):** I compared the new plan with `266f7e79`. The only drops are the verbatim audit quote, its "About 20 lines" and "Group 4 overlap", and the second S35 option ("move the review-record readers"). The plan states S35's first option in full, so the writer does not need the second.
  - Every Codex fact, line reference, test, decision and Touches simulation survives or is restated.
  - The audit citation resolves. `## Duplication` holds S22 (line 97) and `## Complexity without a recorded reason` holds S35 (line 150). Both headings exist.
  - The plan frames that text as "for the writers of briefs 6 and 7" but never says "read it". The plan carries the current line numbers and the work itself, so I am not raising a note.
- **Split (check 3):**
  - Wave 1: briefs 1 and 2 share no file.
  - Wave 2: briefs 3 and 4 share none.
  - Wave 3: brief 5 runs alone.
  - Brief 6 (wave 4) and brief 7 (wave 5) overlap in `amc_check.py`, `amc_readiness.py`, `test_readiness.py`, `test_amc_check.py` and `test_deliverables.py`, but they sit in different waves.
  - `claude/tests/test_takeover.py:115` reaches `Lifecycle.decision` through `deliverable-resolve` with a committed record. `common/tests/test_deliverables.py:182-186` calls `review_readiness` and `issue_provenance`. Both additions are right.
  - `git grep` finds `readiness_policy` and `amc_readiness` in tests only at `claude/tests/test_host_layer.py:169, 177`.
  - No test pins `decision`'s refusal texts.
  - I could not verify the 150-line brief size. That belongs to the brief writers.
- **Backlog (check 4):** `python3 tools/backlog.py check` currently gives "61 entries, 0 errors". `tools/backlog.py:_check_touches` reads sections from the current file united with the parent of a done entry's first commit.
  - Brief 6 removes and renames no Touches item. `Lifecycle._committed` (B21) stays.
  - The five Touches lines naming `amc_readiness.py` are `docs/BACKLOG.md` lines 128 (B3), 189 (B4), 796 (B20), 824 (B21) and 852 (B22). The plan's account of which brief 7 re-points (B20, B21, B22 and B3's three items) and which stays (B4) matches `tools/backlog.py`.
  - Line 1439 (B44) is prose, not a Touches line.
- **Codex (check 5):** No handoff is needed between the halves.
  - `git grep -ohE "\b(check|core)\.[A-Za-z_]+"` over `codex/` shows the only name brief 7 removes is `check.readiness_policy`. It appears at `codex/scripts/amc_policy_adoption.py:15, 38, 136` and `codex/tests/test_review_sessions.py:174`, all in handoff 1.
  - `amc_readiness` does not appear in `codex/`.
  - Codex uses `issue_provenance`, `review_readiness` and `_review_hash` only by their unchanged names.
  - No Codex test matches the error texts of `committed()`'s callers. Codex's "must be committed and unchanged" is its own, in `amc_state.py`.
- **Leftover tables (check 6):** I ran the searches for briefs 1, 3, 4, 5 and 7 and found nothing beyond G5-1 and G5-2. For brief 6 the search finds the hits listed in G5-2.
  - The names are the ones each brief removes or renames, and the stays exist.
  - Hits that fall to brief 1 (`docs/BACKLOG.md:795, 825, 798, 909`) or brief 3 (`claude/AGENTS.md:35`) are removed by those briefs.
- **Glossary (check 7):** The diff adds one row ("leftover check"), sorted correctly, and changes no other row. The definition matches how the plan uses the term.
- **Standing checks (check 8):**
  - The closing table has 7 rows with wave, title and files, and matches the wave sections. The plan is 300 lines.
  - No brief lists a file under `codex/`.
  - The owner is left only decisions with options.
  - The `docs/KNOWN-ISSUES.md` lines naming `amc_readiness.py` stay, and the plan cites the spec for who fixes them (`backlog-and-records`, spec line 123).
  - The plan agrees with `phase-1-spec-change.md` on Changes 1 to 3 and on brief 1 and brief 7.

notes:
G5-1 [minor] `~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:137` — The brief 4 row of the Leftover checks table lets `common/reference/readiness.md:103` ("add `--triage <path>` for a pre-v1 work record") stay. The only reason given is that it is "a text outside S13's two lines". Trigger: brief 4 rewords the `--review` help (`amc_check.py:1688`) and the `review_readiness` docstring to drop "pre-v1", and the leftover check for `pre-v1` then matches nothing but this line. Consequence: the reference doc keeps the wording S13 calls stale, while the code and the doc describe the same live work-record path differently. Evidence: code path, `git grep -n pre-v1` over `common`, `claude`, `codex`, `tools` and `docs` returns only `readiness.md:103` and `amc_check.py:1688`. Origin: new in this revision, which added the table. Change: either add `common/reference/readiness.md` to brief 4's files and rewords line 103, or give a reason the line must keep "pre-v1". If the second, add that `readiness.md` line to the plan.
G5-2 [minor] `~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:139` — The brief 6 leftover row searches `Source(root, 'HEAD')` over `common`, `claude`, `codex` and `tools`. It matches Codex's own `codex/scripts/amc_policy_adoption.py:121, 131, 180`, which "What stays" does not list. The row also calls the pattern list "now the six sites", but brief 5 has already removed `_saved_review_json`, so the sites are five. Trigger: the builder runs the check as written. Consequence: under the plan's own rule ("any other, `codex/` included, is a blocker in the builder's report") it reports a false blocker. Evidence: reproduced with `git grep -nF "Source(root, 'HEAD')" -- common claude codex tools`. Origin: new in this revision. Change: restrict that pattern to `common/scripts`, or add the three Codex lines to what stays. Say "five sites" (or drop "the six").

## Round 6 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: risk mitigations
- Disposition (orchestrator, 2026-11-22): pass. G5-1 and G5-2 are reported resolved and no new note is raised; no note of this subject is open, deferred or accepted. The fix also corrected one more leftover row its writer found by re-running the searches (the fourth brief's search matched a finished backlog entry's pointer). The checker ran no suite.

I checked the diff and the repository with `git grep` and `sed` and found no new note. Both open notes are settled.

- **G5-1:** The fix settles it.
  - `common/reference/readiness.md` is now in brief 4's files, in the Wave 2 text (plan.md line 272) and the closing table (line 297).
  - S13's row now has brief 4 reword `readiness.md:103`. I confirmed that line still reads "add `--triage <path>` for a pre-v1 work record".
  - Brief 4's leftover row now expects no `pre-v1` hit. The only two `pre-v1` hits in `common`, `claude`, `codex` and `tools` are `readiness.md:103` and `amc_check.py:1688`, and brief 4 now covers both.
  - The claim that no test pins the wording holds. `git grep "pre-v1\|work record\|work-record"` over `common/tests`, `claude/tests`, `tools` and `codex/tests` returns nothing.
- **G5-2:** The fix settles it.
  - Brief 6's patterns are now limited to `common/scripts`. I ran them there and got:
    - `amc_check.py:489` and `1113`
    - `amc_check.py:1074`, which is `_saved_review_json`'s site and goes in brief 5
    - `amc_readiness.py:23`, `61` and `212`
    - `amc_context.py:422`
  - So the five sites left after brief 5 are `amc_check.py:1113` and `489`, `amc_readiness.py:23` and `61`, and `amc_context.py:422`.
  - `effective`'s second hash at `amc_readiness.py:212` is a separate sixth thing that the plan names apart. "Five sites plus `effective`'s second hash" is therefore consistent.
  - The three Codex lines, `codex/scripts/amc_policy_adoption.py:121, 131, 180`, are correctly named as staying and fall outside the new scope.
- **`source_revision` row:** The new "stays" entry is correct. Outside brief 4's files, the search matches only `docs/BACKLOG.md:127` (B3's `_split_source_revision`).
- **Check 1:** `readiness.md` appears in the plan only at lines 45 (S13), 137 (brief 4's leftover row), 272 (Wave 2) and 297 (the closing table). Brief 3 changes only `claude/` files, so briefs 3 and 4 still share no file. No other brief lists the file.
- **Check 2:** The plan is right that the Codex handoff needs nothing. `codex/tests/test_host_layer.py:49-58` only reads `common/reference/*.md` for `<host>` section references and `RULE-n` citations. A reword of line 103 that adds neither leaves it unaffected, and S13's row says so.
- **Check 3:** The counts and line references match the repository, as shown above.
- **Check 4:**
  - The closing table's brief 4 row matches the Wave 2 text.
  - The plan is 300 lines, within the cap.
  - The diff touches only the S13 row, three leftover-table rows, the Wave 2 text and one closing-table row. The Wave 2 edit is the "comes after … because" to "follows … as" tightening, with no fact dropped. `docs/GLOSSARY.md` is unchanged.

G5-1 [minor] resolved
G5-2 [minor] resolved

pass

## Round 7 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1's minor finding (L1-1), on the owner's standing decision (intake Q7)
- Disposition (orchestrator, 2026-11-22): no blocking note. The reviewer's finding L1-1 is reported resolved. One new minor note, G7-1: it goes to a fresh writer and is fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. The session ran the count both ways: with the block tags searched as fenced tags (three backticks, then `amc-review-triage` or `amc-issue-triage`) the command gives 27, and `docs/supporting/readiness-records/plan.md` is not among them; that file is a plan (`type: plan`) that names the tags in prose and holds no block. So 27 stands and the plan's wording of its command is what must be made exact. The revision also states, under S12, what the same writer reported as candidate issue C5 (`supporting/issue-candidates.md`): what this repository's own `issues` check refuses once the older fields are no longer accepted. The checker says what it could not verify.

Settled: L1-1 and the writers' claims check out against the diff and the repository. The one new note is a count mismatch (27 in the plan, 28 when I reran its command).

**L1-1.** The diff adds `common/reference/readiness.md` to brief 5 in all three places: the S12 row, the Wave 3 text and the closing table. The S12 row has brief 5 remove the promise at lines 88-90, which says a row saved with the older fields stays valid. The same brief drops `OLDER`. The row also says what the text then says of a row's fields. Brief 4 (wave 2) also lists that file, for line 103. Brief 5 runs alone in wave 3 after brief 4, so no two briefs in one wave share a file.

**Test spots.** Each spot the row names exists and depends on the older fields:
- `common/tests/test_readiness.py:77`, `89` and `100` add `impact` or `evidence` to a row.
- Line 103 asserts `original_severity`.
- Lines 262-271 hold `test_saved_13_field_row_still_validates_and_an_unknown_field_does_not`, which now pins the removed acceptance.

I found no other pin in `common/tests`, `claude`, `tools` or `codex`:
- No other test reads 88-90's wording.
- `common/tests/test_common_layer.py:66-69` keeps "That legacy\nfield name" as the plan says.
- The only other Codex text carrying those fields is the row at `codex/tests/test_review_readiness.py:30-34`, which the plan puts in handoff 1.
- Handoff 1 does not exist yet, because brief 1 writes it. I could only check the plan's claim about it, not its content.

**Brief 5's leftover row.** I ran its searches. Every hit is removed by a brief or listed as staying, with its reason.
- `original_severity` hits are `test_readiness.py:42`, `103` and `162` (all reworked), `readiness.md:88` (removed) and Codex's row (handoff 1).
- `evidence=`, `requirement=`, `trigger=`, `impact=` and `recovery=` hits are `test_readiness.py:44-47` and `163-165` (reworked), Codex's own `amc_pbbm.py` and tests (staying), and Codex's row (handoff 1).
- `'evidence': '` hits at `test_readiness.py:111-112`, `124-125`, `218`, `338`, `test_amc_check.py:725`, `737`, `799` and `test_review_sessions.py:245` are reviewer `resolved` entries, so they stay. All are as listed.
- `'impact': '` hits are `test_readiness.py:77` and `89`, which are reworked.

**The disclosure.**
- `issue_provenance` skips lines found in the base file (`line in prior`, around `amc_check.py:471`) and reads only the rest.
- For a decision record that carries a triage block, `known_issue` (`amc_readiness.py:173-178`) calls `triage`.
- `triage` at 137-141 refuses any key outside `required | OLDER` with "Invalid or duplicate attributed triage finding", so an older-field row is refused once `OLDER` goes.
- `git diff main -- docs/KNOWN-ISSUES.md` is empty.
- Matching `decision:` paths gives 64 lines in all, 15 distinct records and 56 lines naming a record that carries `original_severity`. All three agree with the plan.
- The `## Decisions` quote ("No compatibility with earlier releases"; "old record shapes … all go") is accurate, and the ellipsis only skips "and setup steps".
- The `## Phases` line for `backlog-and-records` is quoted right and cited for no more than it says.
- The `## Constraints` section confirms the closeout runs release 2's own check, which still has `OLDER`, so it still accepts these records.
- Brief files list no `docs/KNOWN-ISSUES.md`, and the spec's `checks` are not shown to re-read older-shape records.

**Other checks.** The diff changes only the three places above plus the row's text. The plan is 300 lines, the cap. No work is assigned to the session. I raised no beyond-spec expectation of a later phase.

**Could not verify.** My reading of `docs/supporting/readiness-records/plan.md` was denied, as it falls outside what RULE-23 allows me to read. I could not tell whether it is a real triage record or counts for another reason. I also did not parse each block to confirm a refused row in each record.

read: diff

notes:
L1-1 [minor] resolved
G7-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:49 — The plan says 27 committed triage records carry older-field rows, from its own `git grep -l` of the two tags over `docs/supporting/*.md`, then `original_severity`, less `prompt.md` and `review.md`. Run as written, that command lists 28. The extra path is `docs/supporting/readiness-records/plan.md`, and I could not tell whether it is a triage record. The 56-of-64 and 15-distinct figures are unaffected. Trigger: a brief writer or the closeout reproduces the count. Consequence: a count off by one, with no effect on any brief (code path: the plan's own command; origin: new in this revision) — Change "27" to the reproducible number, or say which file the command's output leaves out and why.

## Round 8 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: fix of lap 1's minor finding (L1-1), on the owner's standing decision (intake Q7)
- Disposition (orchestrator, 2026-11-22): pass. G7-1 is reported resolved and no new note is raised; no note of this subject is open, deferred or accepted. The checker did not render the table.

G7-1 [minor] resolved. I ran the command the plan now describes and it gives 27, which is the number the plan states.

- Diff scope: it changes only the S12 row at line 49, and the only change is the added clause saying the two block tags are each matched as a fenced block opener (three backticks then the tag). `docs/GLOSSARY.md` is unchanged.
- Table shape: line 49 is still one table row. It had 9 pipe-separated fields before the diff and has 9 after. The extra fields come from the `\|` in its quoted grep patterns, and row 45 has the same quirk. I did not render the table to check the column count.
- Length: the plan is 300 lines, within the cap.

I raise no new note.

pass

## User decision

2026-11-22. The owner answered the plan's last open decision before the plan's stop, in chat: "For codex let's do a stop after every wave". It is kept word for word, with the options as the session had put them, in `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T222618Z-plan-phase-1-stop-after-every-wave.md`. On it `amc.json` has `stops: [plan, wave, merge]` from commit 732f2db1 (`settings: changed by user`), and the plan states the pause as decided. The owner had earlier answered the session's list of what the plan's approval will ask (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T220911Z-plan-phase-1-early-answers-on-spec-changes.md`): the first two proposed spec changes are fine, and a question on the third, answered in chat. The plan's approval is still asked as release 2 asks it.

## Round 9 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 2's minor finding (L2-1), on the owner's standing decision (intake Q7)
- Disposition (orchestrator, 2026-11-22): no blocking note. The reviewer's finding L2-1 is reported resolved. One new minor note, G9-1, and the one gap the session had already recorded (`docs/deliverables/d0001-release-3-cleanup/supporting/issue-candidates.md`, C7: the handoff item for Codex's own guide has no search) go to a fresh writer and are fixed now, neither deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. The revision also closes the gap recorded as C6 (a search with a stated result for each item Codex changes, reported in Codex's commit and run first by the briefs that remove that code) and records the owner's decision above. The checker says what it could not verify.

Recheck of the phase-1 plan for round 9. L2-1 is resolved and A and B hold apart from the known README gap. C is true against `amc.json` and `build.md`, apart from one tense problem (G9-1).

**A. L2-1.** The diff settles it.
- The S12 row (line 49) now tells the brief's writer that `test_saved_13_field_row_still_validates_and_an_unknown_field_does_not` adds the 13-field row's other fields itself, through `triage`'s `changes` or a row of its own. I checked the `Records.triage` fixture in `common/tests/test_readiness.py`: its signature is `triage(self, review, changes=None, ...)` with `row.update(changes[fid])`, so that works.
- The brief 5 leftover row (line 138) allows the older field names in common only in that test's refused row. It forbids them in `common/scripts`, `common/reference`, `Records.triage` and the row in `test_issue_candidate_quote_and_deferred_provenance`.
- Lines 142-146 say the check returns "only what the table keeps", so the three places agree.
- Both tests exist under those names (`test_readiness.py:158` and `:262`).
- No test is told to be weakened, skipped or deleted. The only test change that removes coverage is the removal of a test that exists only for removed code, and that is the already-allowed case.

**B. Codex handoff 1 searches.** I ran each exactly as written. The results match the plan's "now" values, and each search is exact for what Codex is expected to leave.
- **S6:** `codex/scripts/amc_run.py:813, 850`. The pattern also covers a `.get('review_policy')` form. No other Codex reader of the status key exists.
- **S7:** `codex/tests/test_iteration.py:601`.
- **S11:** `test_review_policy.py:268, 271, 272`.
- **S12:** `test_review_readiness.py:30, 32, 33, 34`, then 33 for `evidence`, and that file is the only one holding a triage block. Codex's other `evidence` names are outside the searched files.
- **S35:** `amc_policy_adoption.py:15, 38, 136` and `test_review_sessions.py:174`.
- A wider `git grep` for `authorizations`, `source_revision`, `"split"` and `review_source` over `codex/` found nothing the S11 search misses. The remaining hits are Codex's own: `amc-authorizations.json`, the two sites files, `reference/host-codex.md:166` and `reference/sites.md:46`.
- A Codex test asserting a refusal would hit only on the old-field names. The plan allows exactly that, if Codex's commit message names it. Neither a false blocker nor a missed real one is possible on today's tree.
- **Completeness:** each item the brief 2 note lists as a Codex change before wave 2 (S6, S7, S11, S12, S35) has a search with a stated result. S3's namespace attributes are optional ("if Codex wants") and need none. The only item without a search is the known `deliverables` entry in `codex/README.md` (section at line 227, entry at line 243); I found no other gap.
- **Briefs 4, 5 and 7:** the first-step searches match the items each brief makes fail (4: S11; 5: S6, S7, S12; 7: S35). The step is read-only, needs no `codex/` file in any brief's files, and assigns nothing to the session.
- **Wave 2 start condition:** it reads the same in the brief 2 note (which points at `### Codex handoff 1`) and in the handoff section.
- **Scope:** nothing the plan says about Codex's change goes beyond what the handoff asks of Codex. The commit-message requirement is carried by the handoff file that brief 2 writes.

**C. Owner's decision.**
- The quote "For codex let's do a stop after every wave" is exact.
- `amc.json` has `stops: [plan, wave, merge]` (commit 732f2db1).
- `build.md` `## Waves` confirms that with `wave` in `stops` the build asks the user to continue or stop after the merge that completes a wave.
- Neither edit of `amc.json` is assigned to the session or a brief. The wave 2 conditions are unchanged.
- No other place presents the pause as an open choice. The remaining option lists in the document belong to Change 2.
- Tense problem: see G9-1.

**Compression.** I compared the new plan with `e2574be2`. No fact, file, test, Codex item, line reference or decision was lost, and every pointer resolves.
- The brief 2 note points to `### Codex handoff 1` for the path and the order rule.
- The Wave 1 and Wave 2 sections point to `## Briefs`, where each brief's files are listed.
- The closing table has 7 rows, matching waves 1,1,2,2,3,4,5.
- No two briefs in one wave share a file.
- No brief lists a `codex/` file.
- The plan is 300 lines.

**Not verified:** the wording of the future handoff file, which does not exist yet, and whether Codex's actual change will match its commit-message obligations.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, diff, ~/Projects/amc/amc.json, ~/Projects/amc-release/common/reference/stages/build.md (grep and sed excerpts), ~/Projects/amc/common/tests/test_readiness.py (lines 30-60 and 258-275 only), `git grep` over `codex/`

notes:
L2-1 [minor] resolved
G9-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:231 — The decided item says "On that answer `wave` joins the `stops` (`[plan, merge]`) of `amc.json` … before the build". `amc.json` already has `[plan, wave, merge]` (commit 732f2db1), so the future tense and the old value read as if the edit were still pending and unassigned. Trigger: a later agent reading the plan finds the stated precondition does not match the file. Consequence: it may try the edit itself or report a mismatch; I did not verify any such consequence. Evidence: code path, `amc.json` against line 231. Origin: new in this revision. — Say that `wave` was added to `amc.json` (commit 732f2db1, `stops: [plan, wave, merge]`) on that answer, and that the owner gives the word to remove it at the phase's merge.

## User decision

2026-11-22. Before the plan's stop the owner asked, in chat, that release 3 remove all demo logic, and then answered one question on its scope. Both are kept word for word in `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T224735Z-plan-phase-1-steering-remove-all-demo-logic.md` and `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T224735Z-plan-phase-1-demo-incident-notes-stay.md`: "Oh and yes, let's remove all demo logic, including those 3 bullets you sent", and, of the three notes that cite a past demo run as the incident behind a rule, "Keep those three notes". The session's first list of what else was demo-related was partly wrong (two matches were the words "demonstrates" and "demonstrated") and was corrected in chat before anything was acted on. The change to the approved spec this calls for is drafted as Change 4 of the phase's spec-change proposal, gated as its own subject and put to the owner with the plan; phase 1's briefs do not change.

## Round 10 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: fix of lap 2's minor finding (L2-1), on the owner's standing decision (intake Q7)
- Disposition (orchestrator, 2026-11-22): pass. G9-1 is reported resolved and no new note is raised; no note of this subject is open, deferred or accepted. The revision also gives the last handoff item its search (candidate issue C7), and brings the plan in line with the proposal's new Change 4. The checker says what it could not verify.

**A. G9-1.** `amc.json` reads `stops: [plan, wave, merge]`, and `git log -1 --format='%h %s' -- amc.json` gives `732f2db1 settings: changed by user`. The pause item now states the change as done and cites that commit. It keeps the quoted words, the release 2 citation, the reason and alternative (b), and says the owner gives the word to remove `wave` at the phase's merge. Resolved.

**B. Codex `deliverables` search.**
- Run as written, `` git grep -nF '`deliverables`' -- codex `` returns only `codex/README.md:243`. The line is in the boundary-command list under `## Repeated deliverables (implementation awaiting Claude integration)`, which `codex/README.md:227` heads.
- `git grep -nw deliverables -- codex` lists 7 lines, the 6 others being prose, a heading and paths (`codex/CHARTER.md:26`, `README.md:227`, `amc_manage.py:73`, `amc_questions.py:84, 142`, `test_questions.py:279`). The fixed-string search with backticks matches none of them.
- It cannot match a line that stays, and `deliverable-start` does not match it. It could miss the entry only if Codex lists the command without backticks. That is the plan's own definition of the entry, so it is not a gap.
- "No brief runs it first" is consistent with the plan's rule. `### Codex handoff 1` makes only briefs 4, 5 and 7 run first-step searches, and lists exactly S11, S6/S7/S12 and S35. S1 is not among them. Wave 2's start requires the commit message to report every handoff search, which covers this one.

**C. Demo logic (Change 4).**
- **Plan against proposal.**
  - Line 209 reads "Changes 1 to 4", and the proposal says "All four changes … applied at the plan's approval". Lines 30-32 list phases `charter`, `procedures`, `backlog-and-records` and Codex in step, and place the rough idea in no phase's line. Lines 225-228 agree on all of this.
  - Line 228's refusal ("release 3 removes only the two tools and their lines") is the plan's own statement, since the proposal does not state a refusal. I found no other place that says "three changes".
- **"Phase 1's briefs are unchanged" holds.** Hits for `restart.py`, `audit.py`, `claude/demo`, `test_restart`, `test_audit`, "demo tools" and `demo-restart` outside the records:
  - `claude/AGENTS.md` lines 37, 53, 54, 180, 197, 198 and 311 are all in brief 1's list.
  - `AGENTS.md` lines 23 and 146 are brief 1's.
  - `docs/BACKLOG.md:909` is brief 1's B24 Touches drop.
  - `docs/GLOSSARY.md` "demo tools" is Change 2's.
  - `demo-restart/` at `claude/AGENTS.md:79` stays, as the plan says.
  - The kept notes, `claude/AGENTS.md:127` and the block at 215, contain none of the names and are not in brief 1's edits. The intake.md "run 6" note is outside phase 1's scope.
  - Brief 1's "Audit check" bullet and "Cleanup" clause are inside the 2026-11-03 block, not the kept one.
- **Row at `claude/AGENTS.md:37`.** The plan says the `claude/demo/` part goes (`restart.py` and `audit.py` descriptions) and the rough-idea part stays. Change 4 says the rough-idea part goes only after a phases change. Both agree.
- **Citation "Demo logic removed".**
  - `spec.md:234` still reads "Demo tools removed", so the citation at line 16 does not resolve before approval. Line 225 flags the rename "(now 'Demo tools removed')".
  - It resolves once Change 4 is applied, and a brief writer reads the plan after approval. Nothing is lost, so I raise no note.
- **Glossary.** The "demo logic" row matches Change 4's scope: demo-project treatment as part of AMC, with citing notes excluded. It is a pure addition: the diff shows only that row added, with no existing row changed and the "demo tools" row still unchanged.

**Reflow losses.** I compared the old and new plan text and found no fact, file, test, Codex item, line reference or decision lost.
- `amc_check.py` exists only under `common/scripts/` outside archives, so dropping the prefix at the S7 bullet is unambiguous.
- The release 2 `issues` citation keeps its full path.
- The Wave 1 sentence keeps both claims.
- The S3 rewording keeps the Codex test lines at S3's row, the item that still names them.

The plan is exactly 300 lines, the closing table still has one row per brief, and no brief lists a `codex/` file. I found nothing assigned to the session.

I could not verify that the owner will accept Change 4, or that Codex's later change leaves the search at nothing, as both are future events.

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, ~/Projects/amc/amc.json, ~/Projects/amc/claude/AGENTS.md, ~/Projects/amc/docs/BACKLOG.md

G9-1 [minor] resolved

pass

## Round 11 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, revision: fix of lap 2's minor finding (L2-1), on the owner's standing decision (intake Q7)
- Disposition (orchestrator, 2026-11-22): pass, no note; no note of this subject is open, deferred or accepted. The revision is the plan's side of the fix for the four minor notes of the spec-change proposal's gate round 5 (`docs/deliverables/d0001-release-3-cleanup/supporting/gates/phase-1/spec-change.md`): its entry for Change 4 now says which demo pieces wait for a change to a phase's wording and that giving them a phase is the owner's command.

Recheck, round 11, `phase-1/plan`: nothing new to note, and I found no regression.

1. Change 4 entry against the proposal: agrees. I read plan lines 224-228 against the proposal's Change 4 and its "By phase" list.
   - What goes and what stays match: all demo logic goes, and the notes citing a past demo run stay.
   - Each part is placed by phase in the proposal, and phase 1's briefs do not change.
   - `common/demo/rough-idea.md` and its part of the `claude/AGENTS.md` "Layout" row wait, because no phase's line covers them. They stay until the owner gives them a phase with `amc:spec <the change>` between phases, a change to a phase's wording.
   - A refusal means release 3 removes only the two tools and their lines.
   - `amc:spec` is assigned to the owner alone, and no work goes to the session or a brief.
   - Plan lines 30-32 say the same thing.

2. "Phase 1 does not need them": holds.
   - Brief 1's note (plan lines 147-148) says it edits "the `claude/demo/` part of the `common/demo/rough-idea.md` row (the rough-idea part stays)". So the plan says what brief 1 leaves of the `claude/AGENTS.md:37` row.
   - I ran brief 1's `-wF` search for `restart.py`, `audit.py`, `test_restart.py`, `test_audit.py`, `claude/demo` and `demo tools`, as the plan writes it, over `claude/AGENTS.md`, `AGENTS.md`, `common`, `claude`, `tools` and the glossary. Before brief 1's edit, line 37 matches only through `claude/demo/` and the `restart.py` and `audit.py` words in its description.
   - Once brief 1 removes those, the surviving `common/demo/rough-idea.md` and "The demo project's rough idea (given to `/amc:intake`)" match none of the searched names. The search with `-wF common/demo` returns only line 37, so `common/demo` appears nowhere else outside the deliverable records. The `-wF` match of `claude/demo` does not catch `common/demo`, so the rough-idea part is not flagged as a leftover.
   - No brief's work depends on `rough-idea.md` being present or absent.

3. Rewrapped bullets: identical words. The word-level diff (`git diff --word-diff c347c3ac`) shows no changed words in the `readiness_known_issue …` and `docs/BACKLOG.md: check reads …` bullets. They appear only as unmarked context, so only the line breaks moved.

4. Nothing else changed.
   - The word-level diff has exactly two hunks: the rewrapped bullets and the Change 4 entry. `docs/GLOSSARY.md` is untouched.
   - `plan.md` is 300 lines (`wc -l`).
   - The closing table (plan line 294 onward) is not in the diff, so it still matches the wave sections.

read: diff, docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md, docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, claude/AGENTS.md

pass

## Round 12 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, revision: fix of lap 2's minor finding (L2-1), on the owner's standing decision (intake Q7)
- Disposition (orchestrator, 2026-11-22): pass, no note; no note of this subject is open, deferred or accepted. The revision settles note G6-2 of the spec-change proposal's gate round 6, which was about the plan: the plan's entry for Change 4 now tells the owner that the host file's demo example is in no phase's line and goes with the later rewrite of that file.

Both checks hold. I verified by reading the diff and the proposal's Change 4 text.

1. G6-2 is settled. The Change 4 entry now carries the exception. It names `claude/reference/host-claude.md`'s example "(the demo's `archive/**`)". It says that example is in no `## Phases` line and that phase `procedures`' rewrite of that file (B29) removes it. The proposal's "Why" says the same, so the two match.
2. The tightening lost nothing and made nothing ambiguous.
   - Change 1: the entry still states that brief 1 drops the four items and brief 7 re-points the `amc_readiness.py` ones. If it is refused, the briefs deleting `cmd_deliverables` and `amc_readiness.py` fail `check`, and nothing outside Touches fixes that ("unfixable outside Touches" says the same as the old wording). The phase then goes back to the spec stage to bring the Touches removal forward, which is a phases change.
   - Change 4: the entry still states the owner's word that all demo logic goes and the notes citing a past demo run stay. It still says phase 1's briefs are unchanged, with its line covering only the two tools. It still says `common/demo/rough-idea.md` and its part of the `claude/AGENTS.md` → "Layout" row wait, in no phase's line and not needed by phase 1. They stay until the owner gives them a phase (a change to a phase's wording) with `amc:spec <the change>` between phases. A refusal still means release 3 removes only the two tools and their lines.
3. Nothing else changed. The diff touches only the Change 1 and Change 4 bullets, and `docs/GLOSSARY.md` is untouched. `wc -l` gives 300 lines for the plan. Since no wave section or table row was edited, the closing table still matches the wave sections.

I have no new notes.

pass

## Round 13 (recheck)

- Checked: `518ac018` (the correction's own commit; this commit adds only this round)
- Send-backs: 0 of 2, revision: RULE-16 small correction made in the briefs stage (the row for brief 4 of `### Leftover checks`)
- Disposition (orchestrator, 2026-11-23): pass, no note; no note of this subject is open, deferred or accepted. The correction answers checker note G1-1 of `supporting/gates/phase-1/brief/close-the-review-bypass-and-drop-unused-options.md`, round 1, which found the same omission in the plan's row as in the brief. A fresh plan writer added one sentence to the row's "What stays" cell and nothing else; the session read the word diff itself before the commit (one sentence added, the plan still 300 lines). The plan stays approved: a small correction that keeps the meaning starts no review lap and asks no approval (`stage-common.md` → "Changes to approved documents"). The brief's own fix is rechecked in its gate record.

The added words in the plan's brief-4 leftover row agree with the S11 row and the paragraph under the table, and G1-1 is resolved for the plan.

- **Agreement with the plan:** The S11 row names `test_amc_check.py:868-876` (ReviewRecords) as its pin. The paragraph under the table allows only what the "What stays" column keeps. The brief-5 row words the same kind of exception the same way ("stay in common only in the row that ... asserts is refused").
- **Nothing else changed:** The word diff shows no other cell, row or section changed apart from the frontmatter `status` line, which is not under check.
- **G1-1:** The row now lets `authorizations` and `source_revision` stay in the `ReviewRecords` lines that assert a saved scope carrying them is refused. The row searches only those two names, so naming only those two is correct.

read: diff, docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md

pass

## Round 14 (recheck)

- Checked: `7eeb5867` (the correction's own commit; this commit adds only this round)
- Send-backs: 0 of 2, revision: RULE-16 small correction made in the briefs stage (the row for brief 3 of `### Leftover checks`), answering finding L1-2 of review lap 1 of the brief set
- Disposition (orchestrator, 2026-11-23): the checker finds L1-2 resolved for the plan and raises one minor note, G14-1, on the added words. It is fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. The session read the lines the note names before selecting. Selected, the note's first change: the added words say that the lines that stay are ones brief 3 writes (the test it adds for S9, and the assertion whose message it changes for S15), since neither is in the tree today. Not selected, the note's second change (correct S15's pin): the S15 row of `### What each item removes` is not a line this correction changed, and it is right as it stands. It says the refusal is "pinned at `test_usage.py:541-545` (Boundary) and `claude/tests/test_takeover.py:182-184`", and `claude/tests/test_takeover.py:182-184` is today's `self.withdraw(…)` call (which runs `deliverable-resolve`) with its exit-1 and message asserts ("holds nothing that can be withdrawn"); brief 3 changes that message to "Host lacks resolve_deliverable_boundary". This is the first send-back of this revision, to a fresh plan writer. No known-issues line is written.

L1-2 is resolved for the plan: the added words close the omission in the brief-3 leftover row. I raise one new minor note on the same added words.

What the diff changed:
- Only the brief-3 "What stays" cell. No other cell, row or section differs, so the plan's meaning is otherwise unchanged.

Agreement with the rest of the plan:
- The added words contradict nothing in S9, S15 or the Leftover checks table.
- They follow the same pattern as the exceptions in the brief 4 and brief 5 rows: lines that assert a refusal stay, "only" in a named test.

How tight the exception is:
- It lets stay only the refusal-asserting lines in `test_usage.py` and `test_takeover.py`, nothing broader.
- The other current hits of the searched names in `claude/tests` are covered:
  - `test_usage.py` lines 144-145, 178-179, 194, 303, 476 and 573 are the lines S9 moves to the `AMC_*` variables.
  - `test_usage.py:516` is named as removed in the same row.
  - `test_audit.py` and `test_restart.py` are not brief 3's files, and brief 1 removes them.

read: docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md (diff, rows S9, S15, Leftover checks), claude/tests/test_takeover.py lines 175-188, claude/tests/test_usage.py lines 536-548, git grep over claude/tests

notes:
L1-2 [blocking] resolved
G14-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:134 — The added words name lines that do not exist yet. `git grep` over `claude/tests` finds no `test_hidden_path_options_are_refused` and no `CodexMeta` refusal assertion for the three options. `test_an_unfinished_brief_refuses_in_either_direction` (`test_takeover.py:178-186`) has no `deliverable-resolve` or "Host lacks resolve_deliverable_boundary" line either. S15's pin at `test_takeover.py:182-184` is the brief-recovery withdraw refusal, and the existing "Host lacks" assertions are about `deliverable_boundary`. A builder who follows the row literally would look for existing lines to preserve and find none. The brief's lines 38 and 42 do require new tests, but neither this row nor the S9/S15 rows says so. Evidence: code path (grep). Origin: the S15 pin citation is an existing limitation; the added words are new in this work. — Reword the added words to say the refusal tests are to be added (the brief's new assertions), not existing lines. Correct S15's pin to say where the refusal is asserted today (the `test_usage.py` Boundary test near 541-545, or the new assertion).

## Round 15 (recheck)

- Checked: `70c39301` (the rewording's own commit; this commit adds only this round)
- Send-backs: 1 of 2, revision: RULE-16 small correction made in the briefs stage (the row for brief 3 of `### Leftover checks`)
- Disposition (orchestrator, 2026-11-23): a fresh plan writer reworded the added sentence as round 14 selected; the session read the word diff before the commit (two phrases changed, the plan still 300 lines). The checker finds G14-1 resolved and raises no new note: no note of this subject is open, deferred or accepted, so the gate passes. The plan stays approved: a small correction that keeps the meaning starts no review lap of the plan and asks no approval (`stage-common.md` → "Changes to approved documents"). The brief set's next lap reads the plan as it now stands.

The rewording settles G14-1, and nothing else in the plan changed.

- **Diff scope:** `git diff --stat` shows one file changed with 1 insertion and 1 deletion. The change is the brief 3 row of `### Leftover checks`, and it touches only the two phrases G14-1 named.
- **First phrase:** it now says `test_hidden_path_options_are_refused` is "a test brief 3 adds to `CodexMeta`". A builder will read it as a test to add, not an existing line to preserve.
- **Second phrase:** it now says the line is "at 182-184, today's withdraw refusal, whose asserted message brief 3 changes to 'Host lacks resolve_deliverable_boundary'". That matches `claude/tests/test_takeover.py` lines 182-184 (the `self.withdraw(...)` call, the exit-1 assert, the "holds nothing that can be withdrawn" assert). The old claim that the line asserts `deliverable-resolve` is refused is gone.
- **S15 row:** I did not re-read it. It was not changed and the orchestrator chose to leave it, so it is not treated as changed here. Its `test_takeover.py:182-184` pin is consistent with the reworded row.

notes:
G14-1 [minor] resolved

## Round 16 (recheck)

- Checked: `5919e1f2` (the change's own commit; this commit adds only this round)
- Send-backs: 0 of 2, revision: RULE-16 change approved by the user in the build stage (brief 2 also repairs the stage command's test; the table's row and the note for brief 2)
- Disposition (orchestrator, 2026-11-23): pass, no note; no note of this subject is open, deferred or accepted. The change is the owner's answer of 2026-11-23 (`supporting/decisions/20261123T040144Z-build-phase-1-failing-common-test.md`): the spec's first check failed on the phase branch before any change of wave 1 (`supporting/issue-candidates.md`, C10 and C11), and the repair goes to brief 2. The commands passed before the checker ran: `frontmatter` and `caps` (the plan is still 300 lines). The reply gives its verdict first and its reasons after.

pass

The plan change is the approved one and no more. It makes two edits.
- In the plan's Brief 2 bullet (line 167), it adds that the brief also repairs `StageCommand.test_prints_the_marker_and_validates` in `common/tests/test_amc_check.py`, with no change to the `stage` command.
- In the wave 1 row for that brief, it adds `common/tests/test_amc_check.py` to the files.

Both edits match the brief's diff, which gains the same task and file. The plan stays at 300 lines.

None of the plan's lines that name the second brief or `test_amc_check.py` is contradicted. Three still hold.
- "Brief 2 removes nothing" still holds, because the repair removes no code.
- "Briefs 1 and 2 run in parallel: they share no file" (line 242) still holds, because brief 1's file list does not include `test_amc_check.py`.
- Line 196, "only brief 2 changes" the deliverable folder, is untouched.
