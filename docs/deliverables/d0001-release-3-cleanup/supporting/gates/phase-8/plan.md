---
type: log
summary: Pre-review gate of phase-8/plan: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands: `frontmatter` on the plan and `caps` on the deliverable folder, both `ok` (259 of 300 lines); the spec's `doc_checks` is empty.
- Disposition (orchestrator, 2026-11-30): G1-1 is blocking; G1-2 to G1-8 are minor, their severity unchanged. All eight go to a fresh writer and are fixed now, none deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. The checker's first reply said the stale-line evidence held "for the lines I opened" and that it had read three lines of `supporting/issue-candidates.md` cut short, so the session continued the same checker once to finish both points; its second reply is below the first. It leaves one line it "could not tell fully" (known-issues line 14, whose own text is in `docs/supporting/review-readiness/plan-triage.md`, outside what the checker may read): the fix writer is given that record and settles the line with evidence.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/closeout.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/backlog-and-known-issues.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/demo-and-backlog-tools.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/practices-and-guides.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/core-check-scripts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (lines 404-414 and 426-615, i.e. all of Q1 to Q28 including the named ones; not the rest of the file), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/risks.md (## 6 and ## 7 only, by awk), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/issue-candidates.md (lines 418-440, 184 and 258, each cut to 800-1800 characters, so read in part), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261129T143935Z-plan-phase-7-lap-metadata-removal-goes-to-last-phase.md, ~/Projects/amc/docs/KNOWN-ISSUES.md, ~/Projects/amc/tools/backlog.py, ~/Projects/amc/tools/test_backlog.py, ~/Projects/amc/docs/templates/backlog-entry.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md; in part or by grep/sed only: ~/Projects/amc/docs/BACKLOG.md (heading list, B28, B44, B48, B53, B62-B64, lines 1-20 and the lines the plan cites, plus a script over all entries), ~/Projects/amc/docs/supporting/codex-work-review/findings.md (D5 and step 8 lines only), ~/Projects/amc/common/scripts/amc_check.py (render_lap, cmd_review, review_location, _owner_answer, issues code), ~/Projects/amc/common/tests/test_amc_check.py (lines 100-135, 316-380, 795-825), ~/Projects/amc/AGENTS.md (lines 1-12, 50-70, 125-225), ~/Projects/amc/CLAUDE.md (lines 11-25), ~/Projects/amc/docs/templates/plan-summary.md, ~/Projects/amc/claude/AGENTS.md (grep), codex/ (grep and short sed: test_review_sessions.py, amc_host.py, amc_manage.py, amc_run.py, amc_usage.py), ~/Projects/amc-release/common/scripts/amc_check.py (lines 325-375, 440-523, 1335-1370), common/reference/stage-common.md and claude/templates/project-agents.md (grep and short sed), phase-7 codex-handoff-1.md and plan.md (grep and first 40 lines); not read: amc-notes-triage.md, the other exploration reports, phase-7 plan whole. A python3 import of tools/test_backlog.py (to count tests) may have refreshed the git-ignored tools/__pycache__; nothing else was written.

I re-measured and found these true: BACKLOG.md 2043 lines and 64 entries; the 25 finished entries total 849 lines; KNOWN-ISSUES.md has 64 lines and the plan's groups (37 + 17 + 5 + 4 + 1) cover each exactly once; 225 record-code files (55,797 lines), split 82 (19,627 lines) and 143 (36,170 lines) with the folder counts as stated; S1 counts (32, 40, 147), S2 count (5); the `render_lap` callers and the four Codex tests that omit `meta` (491, 513 through 556 and 562, 570); `tools` suite 32 tests; the five new-entry quotes are word for word in intake.md (:556 and :544); the release 2 code facts (`issues`, `status`, `caps`, `diff` globs, which cross `/`); no wave-mate shares a file; the Codex order follows the sequential-handoff rule, and row 8 runs the Codex suite with `PYTHONDONTWRITEBYTECODE=1`. The stale-line evidence holds for the lines I opened, except line 25 below. The writer's readings are supported by the spec and intake, including the fifth entry (G7 is in the spec's "Barriers"). The single-line figure faults are G1-2 and G1-6.

notes:
G1-1 [blocking] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md:74 — KI line 25 (Implementation L1-8, "Blocker terminology can be read as requiring a user question", `common/GLOSSARY.md`) is judged stale only because "release blocker" is in no `common` or `claude` file. The glossary row it names is unchanged: `common/GLOSSARY.md:10` still says a blocker is "A problem the orchestrator cannot resolve on its own, so it asks the user", while "blocker" still names a blocking finding or limitation in `common/reference/stage-common.md:399` ("is a blocker, not an observation"), `claude/templates/project-agents.md:35` ("each blocker it found") and `common/GLOSSARY.md:34` (lap: "the blockers left"). The exploration's section 6 (backlog-and-known-issues.md) lists this line under "Real defects", not under the vanishing lines. Trigger: row 7 removes the line with no owner question. Consequence if still true: a line the spec says must be fixed or put to the owner is dropped (spec Decisions → "Known issues"). Evidence: code path (the cited rows and lines); the original finding's text lives in the review-readiness triage record, which I may not read. Origin: new in this plan. Settle by: showing that no text still reads "blocker" both ways, or moving KI 25 out of the 37 into the owner questions (for instance O6) or into a fix row.
G1-2 [minor] plan.md:158 — S4 says `meta=None|before lap metadata existed` over `common claude tools codex` gives "2 (AC); after, none". It gives 3 lines: `common/scripts/amc_check.py:662`, `:663` and `common/tests/test_amc_check.py:363` (`def review(..., meta=None)`, a test helper that substitutes `self.META` and is not `render_lap`'s default). Row 8's builder cannot reach "none" while the helper stays, and the brief's last step would fail or send the builder to edit a line outside the task. Evidence: reproduced (`git grep -n -E 'meta=None|before lap metadata existed' -- common claude tools codex`). Origin: new in this plan. Fix: say 3 and list TA:363 among the lines that stay, or narrow the pattern (for instance `meta=None, reviewed|before lap metadata existed`).
G1-3 [minor] plan.md:182-187 and 254 — Row 3 rewrites the "Backlog" text of `AGENTS.md` but not its frontmatter summary at `AGENTS.md:3`: "...the backlog of open work and its overlap rule...". After row 3 removes "Overlapping entries" (:200-216) the summary describes a rule that is gone, and S1's regex (`overlaps`, not "overlap rule") will not catch it. Evidence: code path (`grep -n -i overlap AGENTS.md` gives :3 beyond S1's hits). Origin: new in this plan. Fix: add `AGENTS.md:3` to row 3 ("the backlog of open work") and keep it in the row's test.
G1-4 [minor] plan.md:132-134 and 156 — Row 4 removes B10, and the plan keeps `docs/PROPOSALS.md:10` ("792 bytes against 1,468 for B10's trim ... not planned: B10's approved design keeps every other key") as a line S2 allows, with no brief changing that file. The line then names an entry no file holds (git history only), and `docs/PROPOSALS.md` is one of the non-record files the spec's Goals say must meet the test for what stays. Evidence: code path (`git grep -nE '\bB10\b' docs/PROPOSALS.md`). Origin: new in this work (the phase removes the target). Fix: add `docs/PROPOSALS.md` to row 3's or row 4's files with the line reworded, or record that the owner accepts the dangling pointer (O-question or "Told").
G1-5 [minor] plan.md:188-189 against 121-124 — Row 3 (wave 1) writes `CLAUDE.md:24` "(`docs/KNOWN-ISSUES.md`)" for the status-line fact that was "(known gap B38)", i.e. a pointer to KI line 116. O6's second answer, "Remove them", has row 7 (wave 4) remove KI 116, after which the guide points at a line that is gone, and the fact (a trial points every project's status line at this checkout) is held nowhere. Evidence: code path (CLAUDE.md:24, KI 116, plan O6). Origin: new in this plan (a text written before a later row can remove its target). Fix: make the row 3 sentence not depend on the line (state the fact with its sentence, no pointer), or add CLAUDE.md:24 to row 7's files for the "Remove them" answer.
G1-6 [minor] plan.md:46-52 (row 5 content for B65 to B69, also 53-62) — Two defects. (a) The plan cites into other documents by line number where a section heading exists (`stage-common.md:404`, `:176-178`, `:400-402`, `:410-411`, `:142`, `session.md:130`, `intake.md:408-412`, `:556`, `CLAUDE.md:18-19`, `AGENTS.md:151`), which RULE-2 as the checker rule lists says to avoid; the entries row 5 writes would carry them. (b) The facts row 5 writes into B69, "AC reads `## User decision` only in a lap file (`:1008-1040`)", sit below `render_lap`; row 8 (wave 4, after row 5) deletes one line at AC `:668-670` (`if meta:` becomes unconditional), so the entry's citation is off by one at the phase's end (A text a brief writes must hold after later rows, check 9). Evidence: code path (`_owner_answer` at AC:1007-1040; render_lap at :662-670). Origin: new in this plan. Fix: cite `_owner_answer` and the headings by name in the entries (and in the plan where the text is copied into briefs); keep line numbers only for measured counts.
G1-7 [minor] plan.md:150-158 — "Leftover check" is used other than as `docs/GLOSSARY.md:25` defines it ("`git grep` of every name the brief removes or renames, over the non-record files and `codex/`"). S1 and S2 search A (`common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md`) with no `codex/`; the separate Codex search (plan.md:135-136) covers `backlog|BACKLOG|plan-summary` and ids, not S1's removed names. I ran S1's regex over `codex/` and it finds nothing today, so no defect follows now, but a brief's check cannot show that stays true. Origin: new in this plan. Fix: add `codex` to S1 and S2's search path, or say in the plan why the glossary's definition is not meant here.

The checker's second reply, after the session continued it (2026-11-30):

read: addendum to round 1. Opened now: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/issue-candidates.md lines 184, 258 and 438, each whole. Also, for the 37 lines: ~/Projects/amc/common/scripts/amc_check.py (lines 792-830, 1366-1373, and a script over load_settings, deliverable_context, _take_run_lock for git use), grep and short sed over ~/Projects/amc/common/scripts, claude/scripts, codex/scripts (journal, transition, takeover, withdraw, guidance, AMC:DELIVERABLE, deliverable-starts, recover, legacy, triage, adopt, polic), codex/scripts/amc_manage.py (lines 262-272), the listing of docs/supporting/review-readiness/, and the charters and glossaries by grep. I re-used what I had already opened for: common/schemas/review.schema.json, codex/agents/amc-checker.md, claude/templates/project-agents.md, common/GLOSSARY.md, claude/GLOSSARY.md, common/CHARTER.md, claude/CHARTER.md, AGENTS.md:151 and codex/scripts/amc_host.py. Not read (outside what I may read): the triage records under docs/supporting/review-readiness/, so a finding's own text is known only from its KNOWN-ISSUES.md title. Nothing was written.

Point 1: the 37 lines. Format: `KI n (id): status; the exploration's ## 6 group`.
KI 10 (L1-1): verified (raw-blocker triage wording: `git grep -i triage` over common/CHARTER.md, claude/CHARTER.md and both glossaries gives nothing; amendment is not in the lean charter; subject was `charter-amendment.diff`, a frozen record, see G1-8); "vanishes, D1".
KI 11 (L1-2): verified (adoption marker/adoption check: no 'adopt' in common or claude reference or scripts); "vanishes, D1". Subject is a frozen record, see G1-8.
KI 12 (L1-3): verified (no "individual", "acceptance" or "accepted" in common/CHARTER.md or claude/CHARTER.md); "vanishes, D1".
KI 13 (L1-4): verified (the amended charter summaries are gone with the release-2 charter); "vanishes, D1". Frozen-record subject, G1-8.
KI 14 (L1-5): could not tell fully. "Filtering carried finding numbers" is a triage-filter concern; no triage code remains, and `open_after_lap` (amc_check.py:629-639) carries only unresolved findings with no filter. Its own text is in the unreadable triage record; I judge it gone; "vanishes, D1".
KI 15 (L1-6): verified (AGENTS.md:151 names KNOWN-ISSUES.md); "already stale".
KI 16 (L1-7): verified for the product (the plan's test ordering belongs to the removed readiness proposal); frozen-record subject, G1-8; "vanishes, D1".
KI 17 (L1-8): verified for the product (same-provider coverage of the removed policy/fallback; claude/CHARTER.md:17 "no fallback reviewer"); frozen-record subject, G1-8; "vanishes, D1".
KI 18 (L1-9): verified (review.schema.json `problem` now reads "The requirement, trigger, impact, evidence and reason for severity, as the prompt asks."); "REAL DEFECT". Evidence holds.
KI 19 (A1): verified (`grep -n -i polic common/reference/stage-common.md` gives nothing); "vanishes, D1".
KI 20 (A3): verified (claude/templates/project-agents.md now says "disclosed limitations the user decided to leave open"); "vanishes, D1".
KI 21 (Impl L1-3): verified (no readiness records or readiness code in common or claude; amc_readiness.py absent); "vanishes, D1".
KI 22 (Impl L1-4): verified (amc_readiness.py absent); "vanishes, D1".
KI 23 (Impl L1-5): verified (no split review text or code in common/scripts or claude/scripts); "already stale".
KI 24 (Impl L1-7): verified (codex/agents/amc-checker.md has "a test or check weakened, skipped or removed so it no longer proves what it did"); "REAL DEFECT". Evidence holds.
KI 25 (Impl L1-8): still true on my evidence, see G1-1 in round 1 ("blocker" glossary row unchanged and "blocker" still used for findings); "REAL DEFECT". Extra care applied; the plan's evidence does not show it gone.
KI 28 (R3 L1-3): verified (amc_readiness.py and acceptance receipts gone); "already stale".
KI 30 (R3 L1-5): verified (`amc_context.py` is 114 lines with no `recover` or `legacy`; no deliverable-recover or deliverable-resolve anywhere in common, claude/scripts or codex/scripts); "vanishes, D2".
KI 32 (R3 L1-3, lap 2 copy): verified as 28; "already stale".
KI 34 (R3 L1-5, lap 2 copy): verified as 30; "vanishes, D2".
KI 36 (R3 L2-1): verified (no `legacy` or `recover` in amc_context.py; legacy layout unsupported per intake Q27); exploration group: "deferred minor, not deleted". Extra care applied; evidence shows it gone.
KI 38 (R3 L2-2): verified by code path (cmd_settings -> load_settings has no git call; cmd_lock take -> deliverable_context/_take_run_lock have no git call; `_require_common` needs only a git dir, not a commit); plus the plan's probe; exploration group: "deferred minor, not deleted". Extra care applied; holds.
KI 40 (R3 L2-3): verified (no "legacy", `docs/spec.md` or `docs/phase` in common/GLOSSARY.md or claude/GLOSSARY.md; the phase 7 candidate C20 says the same); "REAL DEFECT". Evidence holds.
KI 50 (R4 L1-3): verified (`git grep -i withdraw -- codex/scripts` empty); "vanishes, D2".
KI 52 (R4 L1-4): verified (codex/scripts/amc_host.py is 92 lines, no boundary or pin); "vanishes, D2".
KI 68 (R4 L1-3, lap 2 copy): verified as 50; "vanishes, D2".
KI 70 (R4 L1-4, lap 2 copy): verified as 52; "vanishes, D2".
KI 72 (R4 L2-1): verified (no pin/origin chain in amc_host.py; the only "origin" text is amc_run.py:681 about a saved controller, a different matter); "vanishes, D2".
KI 74 (RI/Claude L1-1): verified (no start-journal code: `git grep deliverable-starts|start journal` empty; amc_manage.py has no journal); "vanishes, D2".
KI 76 (RI/Claude L1-2): verified (amc_host.py:139 is past its 92 lines; no cross-host boundary); "vanishes, D2".
KI 78 (RI/Claude L1-3): verified (no AMC:DELIVERABLE or guidance sub-block code in codex/scripts; amc_manage.py:268 is now an authorizations receipt, unrelated); "vanishes, D2".
KI 80 (RI/Claude L1-4): verified (claude/tests has only test_amc_statusline.py, test_host_layer.py, test_usage.py); "vanishes, D2".
KI 82 (RI/Codex L1-1): verified (as 76); "vanishes, D2". It is one of D5's three accepted by the owner; O1 tells the owner row 7 removes it.
KI 84 (RI/Codex L1-2): verified (as 80); "vanishes, D2".
KI 106 (Readiness records L1-6): verified (readiness and triage gone; R2's `issues` skips a removed line and reads a reworded one as new content, so no "reported as resolved" path remains); "vanishes, D1".
KI 108 (Readiness records L4-1): verified (amc_check.py cmd_review: `review_location` (936-940) raises unless --out is under docs/deliverables/*/supporting/reviews/, and :694-696 requires the name lap-<n>.md); "REAL DEFECT". Evidence holds.
KI 118 (Codex adaptation L1-5): verified (amc_policy_adoption.py absent from codex/scripts; no adoption check in common); "vanishes, D1".

Result: of the 37, 35 verified, KI 14 could not tell fully (judged gone), KI 25 still true (G1-1, already raised, [blocking]). Of the six lines the exploration lists as "real defects" the plan removes five (18, 24, 25, 40, 108); only 25 fails; plus 36 and 38 from the "deferred minors" group verified.

Point 2: issue-candidates.md lines 184, 258, 438 read whole.
- C15 (line 184), cut part: it says the brief names phase `backlog-and-records` for the three `docs/KNOWN-ISSUES.md` lines "located at the module" (amc_context.py: KI 30, 34, 36) and not for the two B3 and B4 Touches lines. The plan removes both: B3 and B4 by row 4, and KI 30, 34, 36 by row 7 (all verified gone above). So "C15 is settled by the row that removes B3 and B4" holds, and the module lines are covered by row 7. No check changes.
- C20 (line 258), cut part: it only adds that brief 11 reworded the glossary paths (common/GLOSSARY.md lines 20, 27, 60 name deliverable folders) and that the line stays until this phase. Consistent with the plan (KI 40 verified gone). No check changes.
- C37 (line 438), cut part: it names the removal as `common/scripts/amc_check.py:662-668` (the `meta=None` default, docstring and `if meta:` branches), the common test `test_amc_check.py:815`, and a Codex handoff that first stops the no-`meta` calls at `codex/tests/test_review_sessions.py:491, 513, 570`, "behind four `ProductionSession` tests", ordered per Constraints → "Shared code Codex calls". The plan's row 8 (AC 662-670, TA:815), row 6 (Codex's four tests, :491, :513 called at :556 and :562, :570) and the wave order match. Nothing in the cut part changes a check; it adds nothing the plan lacks. (The S4 count fault, G1-2, is unrelated.)

notes:
G1-8 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md:73-74 (KI 10, 11, 13, 16, 17, and 15) against 117-120 (O5) — Inconsistent treatment of findings whose subject is the wording of a frozen record. O5 puts R7 L1-1 to L1-5 (wording of the frozen `final-handoff.md`) to the owner, "written records stay as written". But KI 10, 11, 13, 16 and 17 are findings about `docs/supporting/review-readiness/charter-amendment.diff` and `proposal.md`, frozen records that still exist unchanged with that wording; the plan removes them as stale on the evidence that the readiness machinery and release-2 charter text are gone, which answers the product but not the record wording. Trigger: row 7 removes them with no owner question. Consequence: if the owner reads "wording of a record" as O5 does, the plan decides five lines the owner would have been asked about. Evidence: code path (the records exist; plan lines 73 and 117-120). Origin: new in this plan. Fix: state the rule once (a finding on a retired feature's frozen record is stale), or add these lines to O5.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Commands: `frontmatter` on the plan and `caps` on the deliverable folder, both `ok` (278 of 300 lines).
- Disposition (orchestrator, 2026-11-30): every round 1 note, G1-1 to G1-8, and the known-issues line 14 point are settled by the send-back's diff; no blocking note is open. G2-1 is minor, its severity unchanged, and is fixed now, not deferred (the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`): it goes to a fresh writer as the revision's second send-back. The checker's `read:` line says it opened the two triage records and the three review templates by grep only, and not the spec; a recheck has no `Must read:` list, so the round stands as given.

read: diff (git diff 358aec84 -- plan.md, all), docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md (all 278 lines), docs/supporting/review-readiness/implementation-triage.md (grep of the L1-8 entry, about 15 lines), docs/supporting/review-readiness/plan-triage.md (grep of the L1-1 to L1-9 rows, about 9 lines), docs/KNOWN-ISSUES.md (lines 10-15 in full, plus a line-number list of all 64 lines), common/templates/review-document.md, review-briefs.md, review-change.md (grep of "Open findings"/"BLOCKING" lines only), common/scripts/amc_check.py (open_after_lap, lines 625-642), common/reference/stage-common.md (lines 392-402, headings), common/CHARTER.md (lines 94-100), common/GLOSSARY.md (blocker and lap rows), claude/templates/project-agents.md (lines 30-37), AGENTS.md (lines 3, 80-83, 244-249, grep of "overlap"), CLAUDE.md (lines 22-30), docs/PROPOSALS.md line 10, claude/tests/test_host_layer.py (lines 118-125, 274-282), git grep over common claude AGENTS.md CLAUDE.md for "blocker" and `grep -rn` over codex for "blocker", greps of the four test dirs for blocker, project-agents and "Built with AMC", greps for S1, S2, S4, S5 as the plan gives them; headings of stage-common.md, session.md, amc-checker.md and merge.md. Not opened: the spec, docs/GLOSSARY.md beyond the "leftover check" row, claude/templates/project-agents.md beyond the lines named.

Results by note:

G1-1 resolved (with one minor, G2-1 below). The own text of Implementation L1-8 is a glossary-versus-usage concern. The new row 9 and row 3's "Built with AMC" edit change the one use, "each blocker it found" (`claude/templates/project-agents.md:35` and `AGENTS.md:247`), where a blocking finding is meant, to "each blocking finding". Every other use is "(a blocker)" followed by asking the user, or `stage-common.md:399` ("a limitation that breaks an approved test... is a blocker, not an observation"). That one sits in a passage that says it "is a real decision in every mode" and says to ask the user, so the writer's reading holds. `codex/` uses "blocker" only for a stop that needs the user, and has no "each blocker" (S5 over `codex`: none). No test pins "blocker". No Codex text carries the sentence, so no handoff item is needed.

G1-2 resolved. The pattern `meta=None, reviewed|before lap metadata existed` over search set A gives 2 lines, `common/scripts/amc_check.py:662` and `:663`. TA:363 does not match. The plan says the TA helper stays.

G1-3 resolved. Row 3 now covers `AGENTS.md:3`, and its test includes `grep -ci overlap AGENTS.md` = 0. Today's hits are :3, 137, 187, 191, 200-216, all within the lines row 3 edits or removes.

G1-4 resolved. Row 4 now rewords `docs/PROPOSALS.md:10` ("B10's trim" and "B10's approved design" both appear there) and lists the file in the briefs table. Row 4 is alone in wave 2, so no file is shared. S2 no longer expects a PROPOSALS hit.

G1-5 resolved. Row 3 drops "(known gap B38)" at `CLAUDE.md:24` and keeps the sentence. No pointer is left to a line row 7 may remove. S2 over A, KI and PROPOSALS gives 5 today (`CLAUDE.md:24`, `docs/GLOSSARY.md:16`, KI 114, KI 116, `docs/PROPOSALS.md:10`). After rows 3 and 4 only the KI 114 and 116 hits are left, as the plan says.

G1-6 resolved. The entries and the B44, B48 and B53 facts now cite headings or function names. The headings exist: "Asking the user", "Known issues", "Pre-review gate" (it holds the recheck and minor-fix text), `amc-checker.md` → "full", `merge.md` → "Approval" and `intake.md` → "G7 · Every user decision has a decision record". `_owner_answer` is cited by name.

G1-7 resolved. `codex` is in set A and the glossary definition is cited. S1 measured over A gives 32 outside `tools/`, 40 in `tools/` and 147 in BL, as stated. S5 gives 2. S2 gives 5. S4 gives 2.

G1-8 resolved. KI 10, 11, 13, 16 and 17 (`charter-amendment.diff`, `proposal.md`) join the five Codex handoff lines in O5, ten lines in all. KI 12 (location `common/CHARTER.md`, the live product), 14 and 15 stay stale. I checked each: "individual acceptance" and "release blocker" are in no `common` or `claude` file; RULE-13 is `common/CHARTER.md:101`; `AGENTS.md:151` names KI.

KI 14 point: settled. The plan-triage L1-5 row says to "preserve complete numbered carried findings... No filtering/reindexing". All three review templates paste the previous lap's `## Open findings` verbatim, and `open_after_lap` (`amc_check.py:629`) keeps every unresolved carried finding in order with no filter. The trigger is gone, so stale holds.

Counts: all 64 KI lines fall in exactly one group.
- Stale, 31: 12, 14, 15, 18, 19, 20, 21, 22, 23, 24, 28-40 (7), 50, 52, 68, 70, 72, 74-84 (6), 106, 108, 118.
- Fixed, 1: line 25.
- O4, 17: lines 8, 42-48 (4), 54-66 (7) and 86-94 (5).
- O5, 10.
- O6, 4: lines 26, 110, 114, 116.
- O7, 1: line 112.

The frontmatter figures (31, 1, 32, 9 briefs, 4 waves) match the body. The briefs table has 9 rows, each with wave, title and files. The wave 1 files are disjoint: `tools/*`, the record folders, `AGENTS.md`/`CLAUDE.md`/`docs/GLOSSARY.md`, and `claude/templates/project-agents.md`. Row 7's "none of the 32 removed lines" and the answer total of 32 agree with this.

notes:
G1-1 [blocking] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved
G1-5 [minor] resolved
G1-6 [minor] resolved
G1-7 [minor] resolved
G1-8 [minor] resolved
G2-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md:84-88 and 157-159 — Two defects, both on the new row 9 text. (a) The claim "every live use... means that" (a problem the orchestrator asks the user about) is stated as fact for "the blockers left" (`common/CHARTER.md:98`, glossary "lap" `common/GLOSSARY.md:34`), but there "blockers" are the blocking findings left after the lap limit. That is the same sense row 9 renames for the template ("each blocker it found"), so one sense is renamed and the other kept. Evidence: code path (CHARTER:98, GLOSSARY:34, project-agents.md:35). Consequence: if the owner reads those as the original finding did, KI 25 is fixed in one place only. Origin: new in this plan. Unverified: whether it misleads an agent today. (b) Row 9 says "No test pins it", but `claude/tests/test_host_layer.py:277-281` pins the adjacent sentence `"lap 2 prompt ready" is not worth saying` and its position in the same paragraph (line 36 of the template), and that test file is not in row 9's files. A rewrap of line 35 that splits that phrase would fail the suite and send the builder outside its files. The edit makes the line longer and the sentence lies on the next line, so the risk is low. Evidence: code path. Fix: in the plan, either record "the blockers left" as a deliberate sense of the glossary ("the user is asked about the blocking findings left"), or add a note to the glossary row text in row 3's file list; and have row 9 name `test_host_layer.py:277` as a pinning test it must keep passing without touching it, saying line 36 stays unchanged.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, revision: draft
- Commands: `frontmatter` on the plan and `caps` on the deliverable folder, both `ok` (280 of 300 lines).
- Disposition (orchestrator, 2026-11-30): G2-1 is settled by the second send-back's diff; no note is open and the gate passes. The checker says it did not run the plan's brace-form search; the session ran it as written (`grep -rn -i blocker {common,claude,codex}/tests tools`): three lines, all `start_blockers` (`common/tests/test_deliverables.py:261`, `:265`, `claude/tests/test_host_layer.py:137`), as the plan says.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md (diff, plus lines 1-14 and greps on lines 50, 83-86, 137-160, 199-210, 254), ~/Projects/amc/common/CHARTER.md (lines 90-102), ~/Projects/amc/common/GLOSSARY.md (lines 10 and 34 by grep), ~/Projects/amc/docs/supporting/review-readiness/implementation-triage.md (the whole L1-8 entry), ~/Projects/amc/claude/templates/project-agents.md (lines 30-37), ~/Projects/amc/claude/tests/test_host_layer.py (lines 270-285), ~/Projects/amc/AGENTS.md (lines 80-83, 218-230 and the grep hit at 247), grep over the four test folders and `git grep -w blockers?` over the repo, ~/Projects/amc/common/reference/stage-common.md (lines 396-400)

G2-1 [minor] resolved.

(a) The plan's reason now holds against the sources.
- CHARTER.md:97-98 and glossary "lap" (GLOSSARY.md:34) say "the user is asked once about the blockers left" after the lap limit. Glossary line 10 defines a blocker as "A problem the orchestrator cannot resolve on its own, so it asks the user." At the lap limit the blocking findings left are put to the user, so that use fits the glossary sense.
- "Each blocker it found" after any lap does not fit that sense. The plan now says so and keeps one sense in each place. The old claim that every live use means the glossary sense is gone.
- The Told line (plan lines 140-144) tells the owner this in plain words.
- The finding's own trigger (implementation-triage.md "L1-8") was that agents could turn each blocking finding into a question. That is fixed at the only place that says "blocker" for a lap's findings: template line 35 and its copy at AGENTS.md:247.
- The other live uses I read all say "ask the user (a blocker)". Two I opened are not literally that form. AGENTS.md:82 is "the session asks the maintainer (a blocker)". stage-common.md:399 says a limitation that breaks an approved test or requirement "is a blocker, not an observation", and its context is "Ask when it is found". Both still fit the glossary sense, so "no handoff item" is supported.

(b) What row 9 says is true.
- Template line 35 holds "each blocker it found; a step such as". Line 36 holds `"lap 2 prompt ready" is not worth saying`, so the change does not touch the pinned phrase.
- `claude/tests/test_host_layer.py:276-280` is the test, and the cited range is right. It reads only the template file, and it checks that phrase and its order against the reviewer line and `<!-- AMC:END -->`.
- Row 9 does not say line 35 is pinned. It says the changed words are not pinned, and that the test passes untouched. That is correct.
- No test reads AGENTS.md's "Built with AMC" section. The grep over `common/tests`, `claude/tests`, `tools` and `codex/tests` for "blocker it found", "Built with AMC" and "lap 2 prompt" hit only the three lines in `test_host_layer.py`, at 278-280.

Cuts:
- Row 7 (plan line 254) still removes KI 25, and the figures agree: 31 stale + 1 fixed = 32.
- The frontmatter summary still matches the body and the briefs table (9 briefs, 4 waves).
- The brace form `{common,claude,codex}/tests tools` expands to folders that all exist: `common/tests`, `claude/tests`, `codex/tests` and `tools`. As a `grep -rn` argument it runs as written in bash. I did not run it, because the task banned reruns.
- The plan is 280 lines, under the cap of 300.

I have no new notes.

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Commands: `frontmatter` on the plan and `caps` on the deliverable folder, both `ok` (285 of 300 lines).
- Disposition (orchestrator, 2026-11-30): the checker finds review findings L1-1, L1-2 and L1-3 addressed by the fix writer's diff; the reviewer's lap 2 decides whether they are resolved. No blocking note is open. G4-1 is minor, its severity unchanged, and is fixed now, not deferred (the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`): it goes to a fresh writer as this revision's first send-back. On G4-1 the session read known-issues line 72 and its record's row (`docs/supporting/codex-usage-feedback/reviews/r4-lap-2/triage.md`, L2-1: "An unpinned pre-P4 legacy chain may still block a skill-driven next start", whose recovery is "an exact committed deliverable-resolve withdrawal"): the checker's reading matches the line's own words. Candidate C42 (`supporting/issue-candidates.md`) was given to this checker with known-issues lines 76 and 82: it finds "stale" holds for both and C42 a different trigger; C42's admit-twice claim stays unverified. The checker's `read:` line says it did not open the decision records the lines name, read the spec and the plan in ranges, and did not open B48 or B53; a recheck has no `Must read:` list, so the round stands as given, and its per-line results rest on the code it names.

read: diff, ~/Projects/amc/docs/KNOWN-ISSUES.md (whole, 119 lines), plan.md (sed ranges 1-5, 16, 40-52, 100-150, 225-285 plus greps, not the whole file), spec.md (lines 20-38 and 392-404, plus grep of its goal and known-issues lines; not the whole of Goals, Constraints and Decisions), BACKLOG.md 1428-1440 (B44 only; B48 and B53 not opened), issue-candidates.md (last 30 lines, C42 whole), codex/scripts/amc_run.py (185-200, 360-376, 655-690, 755-775), codex/scripts/amc_host.py (whole), codex/scripts/amc_manage.py (grep, plus 136-168 and 225-296), codex/scripts/amc_review.py 670-729, codex/scripts/amc_review_records.py 30-60, common/scripts/amc_check.py 860-885 and 1022-1046 (review_admission) plus greps; the greps ran over common, claude, codex and tools. I did not open the decision records the KI lines name, because the diff and the code answered each title. I did not rerun the plan's no-commit probe.

**Recount of KI against the plan.** All 64 `- 20` lines fall in exactly one group.
- 29 stale: 12, 14, 15, 18, 19, 20, 21, 22, 23, 24, 28, 30, 32, 34, 36, 38, 40, 52, 70, 72, 74, 76, 78, 80, 82, 84, 106, 108, 118.
- 1 fixed: 25.
- 19 for O4: 8, 42, 44, 46, 48, 50, 54, 56, 58, 60, 62, 64, 66, 68, 86, 88, 90, 92, 94. That is 1 usage, 9 Sites, 4 controller, 5 RC integration. Six of them are "carried" copies: 54, 56, 58, 66, 68 and 88.
- 10 for O5: 10, 11, 13, 16, 17, 96, 98, 100, 102, 104.
- 4 for O6: 26, 110, 114, 116.
- 1 for O7: 112.

29+1+19+10+4+1 = 64. The frontmatter summary (29, 1, 34), the "Known issues" sum, the O4 text (19, removes the 19), the Codex table ("19 lines") and row 7 (29; 34 if all are kept; 30 removed) all agree. No leftover 17, 31 or 32 as a KI count. The plan is 285 lines, under the cap.

**L1-1: addressed.**
- `amc_run.py:197` sets `state='running'` after a non-wave question.
- `:768-770` returns `'paused'` on Stop without resetting the state.
- `:368-372` asks the recovery question when the state is `running`.
- So lines 50 and 68 are still true in part. They now sit in O4 with that evidence, and the withdrawal half is shown gone. The counts are updated everywhere.

**L1-2: addressed.**
- The third O3 answer is "Keep them". It says the plan is not approved, no brief builds, and the change goes through `/amc:spec`.
- The spec's goal is "no record code" and its decisions allow the owner a vendor answer, so no branch leaves record code while a row says there is none.
- "Codex removes them" is consistent. S3 reads 225 after row 2 is dropped. The handoff names six folders and 225. Codex's write area includes the three folders.

**L1-3: addressed.**
- B44's Now line (BACKLOG 1435) names `readiness.md:80` and `amc_readiness.py:172`.
- Row 5 now rewrites only the Now lines O2 chooses, and none under "Leave them as they are".
- Its test says each rewritten entry cites neither file and any other entry equals row 4's output. That is consistent with row 4's test, "every kept entry's text equals today's but the edits above".

**Per-line results (the plan's greps and the code agree; I did not rerun the plan's no-commit probe).**
- KI 19: stale holds. No "polic" in `common/reference`, `claude/agents` or `common/templates`.
- KI 23: stale holds. No `settlement`, `partition` or `triage` in `common/scripts`, `claude/scripts` or `common/reference`.
- KI 30 and 34: stale holds. `amc_context.py` is 114 lines with no recover or fenced code. Codex's recovery question is controller-written through `decision()`, not hand-authored.
- KI 36: stale holds. `common/scripts` has no `legacy`. Codex `initialize` writes only `amc.json`, the sidecar and evidence, and I did not read `initialize_evidence`.
- KI 52 and 70: stale holds. `amc_host.py` registers only `dirty`, `review`, `verify-lap` and `status`. There is no withdraw or deliverable-resolve code.
- KI 72: stale holds, with an evidence gap (G4-1).
- KI 74: stale holds. `start_deliverable` is one commit, and the only "journal" is the archive index in `amc_git.py`.
- KI 76 and 82: stale holds (see below).
- KI 78: stale holds. `AMC:DELIVERABLE` is in no file under `common`, `claude` or `codex`.
- KI 80 and 84: stale holds. `claude/tests/test_takeover.py` is gone, and a test in `common/tests/test_deliverables.py` asserts the takeover commands are gone.
- KI 118: stale holds. There is no policy adoption check in either edition.

**Lines 76 and 82: "stale" holds.**
- The line's own trigger is a boundary hook and a transfer or takeover. That is gone: the glossary "host takeover" says it was removed in release 3, `amc_host.py` is 92 lines so `:139` does not exist, and `amc_manage.py` has no transition.
- The Codex-only part of the risk is covered today. `amc_review.py:682-694` refuses a second dispatch when a validated result for the same deliverable, subject and lap awaits recording.
- Recording binds to the deliverable the `--out` path names (`validate_review_scope`, and `review_admission(..., context.id)`), even after a later start.
- C42 is a different trigger: two editions on one project, with `active_host: codex` read nowhere under `common`, `claude` or `tools` (I confirmed that grep is empty). It is not the line's title. It is already recorded in C42 and the amc-notes, and the line cannot reach its own trigger again.
- This rests on code inspection. I did not reproduce the C42 case, and its admit-twice claim stays unverified.

**New notes**

G4-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md:82 (the 52, 70, 72 table row; line 72's evidence). For KI 72 the plan's evidence is that `pin_context` gives a *settled* controller of another deliverable a fresh state. The line's title is that an *unpinned* chain blocks the next start. For an unsettled, unpinned controller (`old is None`, `workers`, `recovery_required` or `state` running), `pin_context` at `amc_run.py:~672-679` still raises "Resume the checkout for the project before its first intake and settle its saved controller". Trigger: a start while such a controller exists. Consequence: a refusal with a resume path, not a stuck state. Evidence: code path. Origin: existing behaviour, not a regression. "Stale" still seems to hold, because the pre-P4 legacy chain is an earlier-release compatibility case and the spec has no compatibility with earlier releases. But the row does not say so. What would settle it: add one clause to the 52/70/72 row saying the unsettled-unpinned refusal is the designed settle-it-first rule with its resume path, and that the withdrawal route the line names (`deliverable-resolve`) is gone.

notes:
G4-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md:82 — KI 72's stale evidence answers only the settled-controller branch; the unsettled unpinned refusal (`amc_run.py` `pin_context`) still exists — add a clause saying that refusal is the designed settle-first rule with a resume path, the line's withdrawal route is gone, and a pre-P4 chain is outside "no compatibility with earlier releases".

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: blocker fix of lap 1
- Commands: `frontmatter` on the plan and `caps` on the deliverable folder, both `ok` (285 of 300 lines).
- Disposition (orchestrator, 2026-11-30): G4-1 stays open and G5-1 is new; both are minor, their severity unchanged, both are the same matter, and both are fixed now, not deferred (the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`): they go to a fresh writer as this revision's second send-back. The first send-back's writer kept known-issues line 72 in the "stale" group and, in the same final message, reported candidate C43 (`supporting/issue-candidates.md` → `## C43`), which shows this release can still produce the effect the line names. The orchestrator's disposition of C43, given to this round's checker with the code lines, is that line 72 joins the owner's question about Codex's findings that are still live; the checker read the code and agrees. Not traced by the checker: whether a "stop" answer leaves `state` at `'running'`; that is the reviewer's own evidence for L1-1 (`supporting/reviews/phase-8/plan/lap-1.md`).

read: git diff 31789b8b (whole diff, one row), ~/Projects/amc/docs/KNOWN-ISSUES.md line 72 (whole, via sed -n 72p), ~/Projects/amc/codex/scripts/amc_run.py lines 656-690 and 762-772 (Read tool and grep -n), amc_run.py:197, ~/Projects/amc/codex/scripts/amc_state.py:168-180 (grep -n), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/issue-candidates.md (the C40 to C43 entries, tail -40), plan.md grep of lines 3, 71-80 and the figure lines, spec.md grep of "No compatibility with earlier" (line 163)

1. Can a controller saved by this release with no pin be refused at the next start? Yes. `amc_state.py:173-175`: `deliverable_id` returns `None` when no deliverable exists. `amc_run.py:685` then saves `deliverable=None`. After a skill starts a deliverable, `pin_context` finds `self.state` truthy and `old (None) != ident`. `amc_run.py:675-678` then refuses it if any of workers, recovery_required, stage_pending, resume_pending or control_pending is set, or if it is active (pending, or state running, interrupted or pending) and not an open intake-idea. With `old=None` the message is "Resume the checkout for the project before its first intake and settle its saved controller in …" (`:681-682`). `:197` sets `state='running'` after an answer. `:768-770` returns 'paused' on "stop" after `unapplied`. I did not trace whether that path saves 'running' as the final state. The orchestrator's reading of L1-1 is plausible, but I did not verify it. The `:675-678` condition alone shows an unsettled or active unpinned controller is refused. I could not tell from the code what recovery exists, since no checkout of "the project before its first intake" is named.
   The disposition is right on the code path. Line 72's effect (an unpinned saved controller blocks a skill-driven next start) is still producible today. Only the "pre-P4 legacy chain" origin and the `deliverable-resolve` route are gone.

2. C43 is not settled in the plan. Plan line 80 (the 52/70/72 row) still lists line 72 in the "stale" group and calls the refusal "the designed settle-it-first rule". Plan line 71 and 72 (and the `summary` on line 3) count it among the 29 stale lines and 34 put to the owner. Spec Decisions → "Known issues" says every remaining line is fixed or put to the owner, so this removes a line whose effect still exists. I agree with the disposition. Plan line 71's "29 + 1 + 19 + 10 + 4 + 1 = 64" is consistent as written but changes with the move.

3. The clause's claims are true:
   - `:675-682` covers the refusal.
   - "Resume the checkout for …" is quoted correctly from `:682`.
   - "No compatibility with earlier releases" is a bold Decisions item (`spec.md:163`).
   - `amc_host.py:115` is the old line's citation of a check that is gone (the plan itself says the file has 92 lines).
   - `deliverable-resolve` is absent from `common/scripts` and `codex/scripts`, per the row's own grep.
   The clause is accurate, but its conclusion, that the refusal is "designed" and line 72 is stale, does not hold for an unpinned controller this release can save.

4. Nothing else changed in the diff, which is that one row. The figures agree with each other as written: 29 + 1 + 19 + 10 + 4 + 1 = 64, and 19 + 10 + 4 + 1 = 34.

G4-1 [minor] open — The writer added the requested clause, and its facts are true. But the clause's conclusion (stale, "designed settle-it-first rule") is wrong for an unsettled or active controller with no pin, which this release can still save (see 1). The note is settled only by the move below. Tag unchanged. The effect is a refusal with a resume path, evidence is code path, and the origin is an existing limitation.

notes:
G4-1 [minor] open — as above.
G5-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md:80 (with lines 3, 71-72, and the O4 text at about line 119) — Trigger: a Codex controller is run before the first intake and left unsettled or running. It saves no pin (`amc_state.py:173-175`, `amc_run.py:685`). A deliverable is then started through a skill, and the controller is run again. Consequence: `pin_context` (`amc_run.py:675-682`) refuses with "Resume the checkout for the project before its first intake …", and no recovery is named. This is the part of KI line 72 that still holds. The plan nonetheless removes line 72 in row 7 as stale, against spec Decisions → "Known issues". Evidence: code path. Origin: existing limitation, not a regression; C43 is the same finding. — Take 72 out of the stale row at line 80 (leaving 52 and 70). Add 72 to O4's list, or its own owner question about Codex's still-live findings. Recount: stale 28, owner-O4 20, lines put to the owner 35. The sum is 28 + 1 + 20 + 10 + 4 + 1 = 64. Update `summary` (line 3), lines 71-72, O4's "19" (and its KI list), and the row-7 counts that quote 19. Do not remove line 72 in row 7 unless Codex's handback shows it fixed or gone.

## Round 6 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, revision: blocker fix of lap 1
- Commands: `frontmatter` on the plan and `caps` on the deliverable folder, both `ok` (286 of 300 lines).
- Disposition (orchestrator, 2026-11-30): G4-1 and G5-1 are settled by the second send-back's diff; no note is open and the gate passes. The checker says it did not check the split between the owner's own four lines and the progress-page line, which this diff did not touch; round 4's recount holds for it (lines 26, 110, 114 and 116, and line 112). Next is the reviewer's lap 2 on the fixed plan.

read: diff, ~/Projects/amc/docs/KNOWN-ISSUES.md (118 lines; all `- 20` lines listed by grep, cut to 170 characters, plus wc), ~/Projects/amc/codex/scripts/amc_run.py lines 660-689, ~/Projects/amc/codex/scripts/amc_state.py lines 168-179, plan.md hits of grep -w for 19, 20, 28, 29, 30, 34, 35 and of grep for 72, L2-1 and O4 (one line each), and `wc -l` of the plan (286 lines).

G4-1 [minor] resolved. The "designed settle-it-first rule" clause is gone from the stale row, which is now "52, 70 | R4 L1-4 ×2".
G5-1 [minor] resolved. Line 72 is out of the stale row and in O4's list, its ids (`L2-1`) and its count.

Recount against KI, by line number. All 64 `- 20` lines fall in exactly one group.
- **Stale, 28:**
  - 12, 14, 15, 19, 21, 22, 23 (7)
  - 18, 24, 20 (3)
  - 28, 30, 32, 34, 36, 38, 40 (7)
  - 52, 70 (2)
  - 74, 76, 78, 80, 82, 84 (6)
  - 106, 108, 118 (3)
- **Fixed, 1:** 25.
- **O4, 20:** 8; 42, 44, 46, 54, 56, 58, 60, 62, 64 (Sites R6, 9); 48, 66, 50, 68, 72 (controller R4, 5); 86, 88, 90, 92, 94 (RC integration, 5). That is 1 + 9 + 5 + 5 = 20. Line 72 is in O4 and in no stale row.
- **"Carried" copies, 6:** 54, 56, 58, 66, 68, 88. This matches the plan's "6".
- **O5, 10:** 10, 11, 13, 16, 17, 96, 98, 100, 102, 104.
- **O6 and O7, 5:** 26, 110, 112, 114, 116. I did not check the split between O6 (4) and O7 (1), which the diff did not touch.
- **Sum:** 28 + 1 + 20 + 10 + 5 = 64. Put to the owner: 20 + 10 + 5 = 35. Removed whatever the owner answers: 28 + 1 = 29. Kept if every line is kept: 35.

Figures in the plan, all agreeing with the recount:
- **Frontmatter summary (line 3):** 28 stale, 1 fixed, 35 put to the owner.
- **Known-issues sums (lines 71-72):** "28 stale … 1 fixed … 35 … 28 + 1 + 20 + 10 + 4 + 1 = 64".
- **O4 (lines 119-128):** 20 lines, KI list including 72, ids including L2-1, "6 carried at lap 2" and "row 7 removes the 20".
- **Codex table (line 159):** "O4's 20 lines".
- **Row 7 (lines 260 and 264):** "28 stale lines", "35 if every line is kept", "none of the 29 removed lines".
- **Handoff row:** it quotes no count and is unchanged.
- **grep -w:** the only hit left for 19 is "19,627 lines" (line 100), which is record-code lines. The other hits are line numbers or ids (`:20-48`, B20, and similar). No stale count remains and none that counts something else was changed. Nothing in the plan matched 29, 30 or 34 as a bare count.

O4's reason checks against the code:
- **No pin:** `deliverable_id` returns None when no context exists (`amc_state.py:173-175`).
- **Refusal:** `pin_context` (`amc_run.py:668-686`) refuses at 678-682 when a controller is unsettled, or active and not an open intake idea. The message is "Resume the checkout for the project before its first intake and settle its saved controller", which is the plan's "left active, the next start refuses it (`:671-682`)".
- **Chain and withdrawal gone:** the plan's statement that the old chain and `deliverable-resolve` are gone is unchanged from before and stays supported.

O4 reads plainly to the owner. It gives what happens now, then the options "Codex fixes them (Recommended)", "One backlog entry" and "Keep them". Line 72 follows the same answers as the other lines: row 6 lists it, row 7 removes it by Codex's handback, and "Keep" leaves it byte for byte.

Nothing else changed. The diff touches only the summary, the known-issues paragraph, the stale-table row, O4, the Codex table's O4 line and row 7's counts. The briefs table, the waves and `ui: no` are untouched. The plan is 286 lines, under the cap of 300.

pass

## User decision

2026-11-30, at the plan stop, after the reviewer's lap 2 found the plan ready: the seven questions the plan carried for the owner, each asked on its own. Decision records, in order: `supporting/decisions/20261130T102224Z-plan-phase-8-tidy-list-entry-closed.md`, `supporting/decisions/20261130T102339Z-plan-phase-8-three-entries-rewritten-kept-open.md`, `supporting/decisions/20261130T102616Z-plan-phase-8-record-code-split-by-who-wrote-it.md`, `supporting/decisions/20261130T102928Z-plan-phase-8-codex-minor-findings-fixed-in-step.md`, `supporting/decisions/20261130T103252Z-plan-phase-8-record-wording-lines-removed.md`, `supporting/decisions/20261130T103403Z-plan-phase-8-own-four-lines-kept.md`, `supporting/decisions/20261130T103705Z-plan-phase-8-station-name-later-backlog-entry.md`.

Question: Plan stop, question 1 of 7: the backlog entry for the tidy list from the review of Codex's work. Now: the entry is open; it lists the last small items of that review and records that you accepted three of its findings as minor. The plan checked each item against today's files and found every one done or no longer applicable; I re-ran two of its searches and both find nothing. Suggested: close the entry, so the brief that removes finished entries removes it too (git history keeps it). Close it, or keep it open?
Options: Close it (Recommended) — The backlog brief removes the entry together with the other finished ones. Git history keeps its text. | Keep it open — The entry stays in the backlog. Only its tracking fields are cut, like every other entry.
Answer: Close it (Recommended)

Question: Plan stop, question 2 of 7: three open backlog entries written while minor findings could still be deferred (which known-issue lines the check accepts; checker notes on text outside the change; known-issue fixes that cannot share a wave). Now: each entry's "Now:" line describes rules and files that the phase which made minor findings always fixed has removed (two of the files it names no longer exist; I checked), while the gap each entry asks to close is still there in today's texts, by the plan's reading. Suggested: rewrite the three "Now:" lines to today's texts and keep all three open. Rewrite and keep them, close one, or leave them?
Options: Rewrite, keep all three (Recommended) — The backlog brief rewrites each "Now:" line with today's facts. All three entries stay open. | Close one, rewrite two — The entry on known-issue fixes that cannot share a wave is closed and removed. The other two are rewritten and stay open. | Leave them as they are — No text changes. The three "Now:" lines keep describing rules and files that are gone.
Answer: Rewrite, keep all three (Recommended)

Question: Plan stop, question 3 of 7: who deletes the record code in three record folders that no input assigns to a vendor (82 script files: 77 in the folder on Claude's reviewer continuity, 2 in the review-readiness folder, 3 in the v1.2 build folder). Now: the plan has Claude's deletion brief remove all 82, on the ground that docs/ is both vendors' area. I checked who committed them: every commit to the v1.2 build folder carries Claude's co-author line; no commit to the other two folders does, 40 of the 86 commits to the reviewer-continuity folder also change Codex's usage-feedback records, and one of the 12 to the review-readiness folder also changes codex/. So those two look like Codex-session work (not proven: the history has no vendor field). The repo's rule is that each vendor cleans its own record folders. Suggested: split by who wrote them. Who removes them?
Options: Split by who wrote them (Recommended) — Claude's brief removes the 3 files in the v1.2 build folder; Codex removes the 79 in the other two folders, from the handoff. Not in the plan yet: a writer adds it with your other answers. | Claude's brief removes all 82 — The plan as written: one scripted deletion by Claude's brief, in all three folders. | Codex removes all 82 — Claude's deletion brief is dropped; the handoff gives Codex the three folders. | Keep them — This changes the spec's goal that record code goes: the plan is not approved, nothing builds, and the change goes through /amc:spec first.
Answer: Split by who wrote them (Recommended)

Question: Plan stop, question 4 of 7: twenty known-issues lines that are minor findings on the Codex edition, deferred under release 2 with no decision of yours on any of them (one on its usage report, nine on its Sites export, five on its controller, five on its review continuation; six of the twenty are copies carried from a later lap, so fourteen distinct findings). Now: they sit in the list; the script files they name are still there (I checked the four exist), and your intake answer was that minor findings are always fixed. Two of the controller ones were shown live during this plan's review: a "stop" answer leaves the controller marked as running, and a controller saved before a project's first intake can block the next start. Suggested: Codex fixes them in step, from this phase's handoff. That is the larger option: up to fourteen fixes in Codex's code before the phase can merge. What happens to them?
Options: Codex fixes them in step (Recommended) — The handoff lists all twenty. The known-issues brief removes each line Codex reports fixed or gone; one it reports unfixed stays and comes to you at the merge question. | One backlog entry — A new entry in Codex's area carries them as later work. The twenty lines leave the known-issues list now. | Keep them as your decision — They stay in the list unchanged, from now on by your recorded choice.
Answer: Codex fixes them in step (Recommended)

Question: Plan stop, question 5 of 7: ten known-issues lines that are findings on what a kept record says, not on the plugin. Five are on release 2's review-readiness proposal and its draft charter change (wording, a detail left to the build, one review's coverage); the plugin no longer has that work. Five are on a handoff Codex wrote on 2026-11-16 and froze. Now: the ten sit in the list; the three record files still exist (I checked), and the spec says written records stay as written, so no brief edits them. Suggested: remove the ten lines; the records and git history keep the findings. Remove them, or keep them?
Options: Remove them (Recommended) — The known-issues brief removes the ten lines. The records themselves are not touched. | Keep them as your decision — The ten lines stay in the list unchanged, from now on by your recorded choice.
Answer: Remove them (Recommended)

Question: Plan stop, question 6 of 7: four known-issues lines that are your own recorded decisions: on a phone, the clear-context option is missing and an approval or a permission prompt can fail to show; a call to the progress page can wait on a tool permission prompt; the Codex edition's reviewer continuation is not re-qualified on current code; and the status line follows the last checkout that ran AMC. Now: each line links your record, and the plan found each still true in today's texts and scripts (I read the four lines; I did not re-test the behaviours). Suggested: keep the four as they are. Keep them, or remove them?
Options: Keep them as they are (Recommended) — The four lines stay in the list, word for word. | Remove them — The known-issues brief removes the four lines. Your earlier records stay.
Answer: Keep them as they are (Recommended)

Question: Plan stop, question 7 of 7: one known-issues line on the progress page: a station's name sits a few pixels off its neighbours' when the text under the stations differs in height. Now: it is in the list as a deferred cosmetic finding whose cause is untested, by its own words; the tests read the page's text and none opens it in a browser (I checked), so a fix could only be judged by eye. Suggested: move it to a Later backlog entry and remove the line. A backlog entry, fix it now, or keep it?
Options: A Later backlog entry (Recommended) — The backlog brief adds the entry; the known-issues brief removes the line. | Fix it now — The plan comes back to you with a user-interface section and one more brief on the progress page's template: about four more plan lines, and a page change judged by eye. | Keep it as your decision — The line stays in the list unchanged, by your recorded choice.
Answer: A Later backlog entry (Recommended)

Acted on (orchestrator): six answers are the plan's own recommended options. The third is not one of the plan's three: the session checked the commit history of the three folders before asking (every commit to `docs/supporting/v1.2-build/` carries Claude's co-author line; none to `docs/supporting/claude-reviewer-continuity/` or `docs/supporting/review-readiness/` does, 40 of the 86 commits to the first of those also change `docs/supporting/codex-usage-feedback/`, and one of the 12 to the second also changes `codex/`), put that in the question and offered a split, which the owner chose. A fresh writer applies all seven answers to the plan, keeping only each chosen answer and its rows. The round below checks that revision; by this deliverable's lap rule it then gets the reviewer's lap 3.
## Round 7 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits (the owner's seven answers at the plan stop)
- Commands: `frontmatter` on the plan and `caps` on the deliverable folder, both `ok` (290 of 300 lines).
- Disposition (orchestrator, 2026-11-30): the checker finds each of the seven answers applied as the owner gave it and every figure recounted true. No blocking note is open. G7-1 is minor, its severity unchanged, and is fixed now, not deferred (the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`): it goes to a fresh writer as this revision's first send-back. The checker says it read the revised plan whole and not the diff's content.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md (all 290 lines); `git diff c4f9b970 -- plan.md` (only its length, 296 lines, not its content); gates/phase-8/plan.md lines 302-end (`## User decision`, whole); ~/Projects/amc/tools/backlog.py lines 327-403 (`check`, `_check_words`) plus a grep of its definitions; the decision record 20261130T103705Z-plan-phase-8-station-name-later-backlog-entry.md (whole); docs/templates/backlog-entry.md (whole); docs/BACKLOG.md last 60 lines (B63, B64), plus a script reading all its headings; docs/KNOWN-ISSUES.md (grep of the 64 `- 20` lines, cut at 110 characters; line 112 to 500; the `decision:` part of 10 lines); spec.md lines 50-58, 105-112, 383-400; claude/templates/progress.html line 96; claude/tests/test_host_layer.py lines 128, 142, 258; `ls codex/scripts`; git commands (rev-parse, merge-base, ls-files, diff --stat, log). I did not read the diff's content: I read the revised plan whole instead.

**The seven answers**
1. B28 closed: applied. The plan removes B28 in row 4 (the "Finished entries" bullet, row 4 build, the row 4 test) and the O1 line says so.
2. B44, B48, B53 rewritten and kept open: applied. Row 5 rewrites the three "Now:" lines with the facts in "B44, B48, B53". Row 5's test requires each rewritten entry to cite no `readiness.md` or `amc_readiness.py`, and every other entry to equal row 4's.
3. Split by who wrote them: applied. Row 2 is one `git rm` over `docs/supporting/v1.2-build/*.py`, and the closing table lists only that glob. No Claude row or table line lists a file in Codex's five folders. Row 6, the handoff, names the five folders with their counts, the 222, S3 and the end condition "S3 0". Spec `## Constraints` and `## Decisions` → "Records" (one scripted `git rm`; a folder whose vendor the inputs do not name goes to the owner at this stop) are met, and nothing contradicts them. The title "Delete the record code outside Codex's folders" is still true, because `v1.2-build` is outside the five folders.
4. Codex fixes its 20 in step: applied. The handoff row lists them by line, id and the record each `decision:` names. Row 7 removes each line the handback reports fixed or gone, with its carried copy. An unfixed line stays and goes to the merge question. Row 7's test (4 plus the unfixed lines, 4 to 24) holds under the answers together. All four code files named (`amc_usage.py`, `amc_sites.py`, `amc_run.py`, `amc_review_session.py`) exist under `codex/scripts`. The sampled `decision:` records match the plan's mapping.
5. The ten record-wording lines removed: applied. They are KI lines 10, 11, 13, 16, 17 and 96-104. The records are not touched.
6. The owner's four kept byte for byte: applied. They are KI lines 26, 110, 114 and 116, in the row 7 build and test.
7. Station name to a Later entry: applied. Row 5 adds B70 and row 7 removes KI 112. No branch wording for an unchosen option is left.

**Recounts**
- `git ls-files 'docs/supporting/*.py'` gives 225 files, 55,797 lines. By folder: v1.2-build 3 (104), codex-usage-feedback 115 (34,130), codex-plugin 24 (1,776), vendor-split-codex 4 (264), claude-reviewer-continuity 77 (19,421), review-readiness 2 (102). Codex's five total 222 and 55,693. All match the plan.
- Finished entries: I summed the 26 ids' heading-to-next-heading spans in BL: 26 entries, 875 lines. 64 - 26 = 38, and 38 + 6 = 44. The plan's rows and tests agree. `check` today prints "64 entries, 0 errors", and BL is 2043 lines.
- Known issues: there are 64 `- 20` lines.
  - Stale: 7 + 3 + 7 + 2 + 6 + 3 = 28 (lines 12, 14, 15, 19, 21-23; 18, 20, 24; 28-40; 52, 70; 74-84; 106, 108, 118).
  - Fixed: KI 25, 1 line.
  - O5: 10 lines.
  - KI 112: 1 line.
  - O4: 1 + 3 + 2 + 6 + 3 + 5 = 20.
  - The owner's own: 4.
  - 28 + 1 + 10 + 1 + 20 + 4 = 64.
  - 40 certain removals, up to 20 more, 4 kept: consistent in the summary, the "Known issues" bullet and row 7.
- B70 against `check`: it would pass.
  - Its Source path exists, and the `(plan stop Q7)` label is dropped by the ` (` split.
  - Area `claude` and Date format are valid.
  - The quote "A Later backlog entry (Recommended)" is in the decision record's `**Answer:**` line, and that file holds no backlog entries.
  - It is labelled `option you chose`, as B63 and B64 do, and the plan says plainly it is the option's label and not typed words.
- B70's Date 2026-11-30 follows the template's "first time the owner raised it" as "the owner's first word on it"; the plan gives the reason (KI 112 was a policy deferral). That is defensible.
- B70's cited lines hold: `progress.html:96` is `.st`, and `test_host_layer.py:128, 142, 258` read progress.html.

**Notes**
G7-1 [minor] plan.md:14 — The plan says its line numbers are at `ba08956c` "(this branch's base and HEAD)". HEAD is `d4a299fb`; `git merge-base main HEAD` is `ba08956c`. So the statement is false for HEAD.
- Evidence: reproduced. `git diff --stat ba08956c HEAD -- . ':!docs/deliverables/d0001-release-3-cleanup'` shows only `docs/supporting/amc-notes.md` (+1 line). The plan cites no line of that file, so no line number it gives is wrong.
- Origin: new in this plan; the writer named it as left.
- What would settle it: change the words to "(this branch's base; HEAD differs from it only in this plan, the stage's records and `docs/supporting/amc-notes.md`)".

**Checks 6 (plan stage rules), no further note:**
- Wave 1 rows share no file, and neither do rows 7 and 8, or 5 and 6.
- Row 4 (wave 2) and row 5 (wave 3) both touch BL, so they sit in different waves.
- The closing table has 9 rows, matching the rows' waves, titles and files.
- `ui: no` has no User interface section.
- The plan is 290 lines, under the 300 cap.
- The plan assigns no work to the session.

notes:
G7-1 [minor] plan.md:14 — the plan says its line numbers are at `ba08956c` "(this branch's base and HEAD)", but HEAD is `d4a299fb`. HEAD differs from the base only in `docs/supporting/amc-notes.md` (+1 line, which the plan does not cite) and in the plan and stage records. — change to "(this branch's base; HEAD differs only in this plan, the stage's records and `docs/supporting/amc-notes.md`)".

## Round 8 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: user's edits (the owner's seven answers at the plan stop)
- Commands: `frontmatter` on the plan and `caps` on the deliverable folder, both `ok` (290 of 300 lines).
- Disposition (orchestrator, 2026-11-30): G7-1 is settled by the send-back's diff, one phrase on one line; no note is open and the gate passes. Next is the reviewer's lap 3 on the plan with the owner's answers applied.

read: diff (git diff 9e21feab -- plan.md), plus read-only outputs of git merge-base, git diff --stat (two scopes), grep -n 'amc-notes' and wc -l on the plan

G7-1 [minor] resolved. Evidence:
- The diff has one hunk and changes only line 14. Only the parenthetical changed: "(this branch's base and HEAD)" became "(the branch's base; its commits up to this plan's approval change only this plan, the stage's records and `docs/supporting/amc-notes.md`, none cited by line)". The plan no longer names HEAD.
- The merge-base of main and HEAD is ba08956c329b..., as the plan says.
- Outside the deliverable folder, the diff from ba08956c to HEAD lists only `docs/supporting/amc-notes.md` (+1 line).
- Inside the deliverable folder, the diff lists only the plan and `risks.md` under `phase-8/`, plus files under `supporting/`: 7 decision records, gates, reviews with their triage, and the candidates list. That matches "this plan, the stage's records".
- `grep -n 'amc-notes'` finds three hits at lines 14, 60 and 155. Line 60 cites `docs/supporting/backlog/amc-notes-triage.md` by section (→ E6, E10, E15), a different file. Line 155 says `docs/supporting/amc-notes.md` is changed "by none". Neither cites a line number of `amc-notes.md`, so "none cited by line" holds.
- The plan is 290 lines.

pass

## Round 9 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits (a RULE-16 change approved by the owner in the briefs stage)
- Disposition (orchestrator, 2026-11-30): pass; no note. The change is the owner's answer on where Codex's handback goes (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261130T111353Z-briefs-phase-8-codex-handback-place.md`), made by a fresh writer in "Waves" → "Wave 3", item 6 only; the plan is 292 of 300 lines. Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`. The writer's stray check passed with only the plan allowed. Diff: `git diff 05ce90f6 -- docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md`, which also shows the approval's `status` line. No new Codex lap: a RULE-16 change starts none.

I raised no new note. I ran the diff, the grep, the `ls` and `wc -l`, and read two more spots with `sed` and `grep`: plan lines 260-272, and every line that mentions `docs/supporting`.

- **Matches the owner's answer:** Wave 3 item 6 now lets Codex write in `codex/`, its five record folders and `docs/supporting/codex-d0001-phase-8/`. It asks for the committed file `docs/supporting/codex-d0001-phase-8/handback.md`, with one line for each of O4's 20 KI lines: fixed, gone or unfixed. The path follows the earlier phases' folder pattern (`codex-d0001-phase-1` to `-7` exist). The Test line now lists the handback's path among what the handoff names.
- **No contradiction elsewhere in the plan:**
  - Lines 78, 134, 164 and 265-269 only say "Codex's handback reports fixed or gone or unfixed", which fits the new wording.
  - Line 156 ("no brief lists a file in Codex's five record folders") is unaffected, because the handback sits in `docs/supporting/codex-d0001-phase-8/`, not in those five folders.
  - Line 256 keeps `unsettled:` as a separate item, which fits the owner's remark that earlier handbacks had an "unsettled:" section.
- **Nothing beyond the answer:** apart from the `status: approved` line, only those two spots in item 6 changed.
- **Cap:** the plan is 292 lines, under the 300-line cap.
- **Known-issues brief:** row 7 still says only "Codex's handback" without the path. The path is in row 6 of the same plan, so the writer can find it.

pass

## Round 10 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: resume edit (a RULE-16 small correction made in the briefs stage)
- Disposition (orchestrator, 2026-11-30): pass; no note. The correction fixes one wrong fact in "Approach" → "B44, B48, B53": the known-issues template does not say a record "names" its issue; only `common/reference/stage-common.md` does (found by gate note G1-1 of `phase-8/brief/add-the-new-backlog-entries-and-rewrite-the-re-checked-ones`). Made by a fresh writer in two lines; 292 of 300 lines. Commands before the checker: `frontmatter` ok, `caps` ok. Diff: `git diff 0f4dd25b -- docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md`. No new Codex lap: a RULE-16 correction starts none.

pass

## Round 11 (recheck)

- Checked: this commit (the change itself is `cb8804d8`)
- Send-backs: 0 of 2, revision: user's edits
- The revision: a change to the approved plan that the owner approved on 2026-11-30, made in the build stage by a fresh plan writer (`cb8804d8`, 296 of 300 lines): row 2 gains one README line, on checker note G1-1 of the gate of that change. Question and answer word for word: `supporting/decisions/20261130T124126Z-build-phase-8-readme-line-for-the-deleted-scripts.md`.
- Commands (orchestrator, all pass): `frontmatter` on the plan, `caps` on the deliverable; the spec names no `doc_checks`. The writers stray check passed.
- The recheck was given G1-1 word for word, the answer of the owner and the diff `git diff 751f5c74..HEAD -- <the plan>`.
- Disposition (orchestrator, 2026-11-30): pass, no note. The checker read the spec decision on records and found the change within it: the README is a written record that stays, with one line added on the word of the owner, and the deletion is still one scripted `git rm`. Nothing is deferred or accepted.

All four checks hold and I have no new note.

1. **Scope of the diff.** It makes the owner's change and nothing else. It touches three places in `phase-8/plan.md`:
   - The "Size." bullet now reads "row 2 one `git rm` and one README line".
   - `### Wave 1` item 2 gains the README step. The sentence is `The three scripts were removed in release 3; git history holds them.`, added as the last line after one blank line, and the step cites the owner's decision record. The Test line reads "3 paths deleted, that README modified and no other path added or changed; the README holds the sentence as a whole line and loses no line".
   - Row 2 of the `## Briefs` table has Files `docs/supporting/v1.2-build/*.py, docs/supporting/v1.2-build/run1-usage/README.md`.

2. **Other sentences in the plan.**
   - **Searches and sentences checked.** I searched for `v1.2-build`, row 2, the record code and README. The sentences I checked are still true:
     - The glob sentence at line 101, "row 2's glob covers its 3 deletions".
     - The "Record code" paragraph.
     - The O3 answer.
     - The Codex table's 222 files.
     - "No brief lists a file in Codex's five folders".
     - The Wave 1 intro, "a record folder".
   - **Frontmatter `summary`.** "3 record-code files out" still holds, because the README is not record code.
   - **Row 2's glob.** The README path is now in row 2's Files. Line 101 says the glob covers the 3 deletions, and the README is a separate entry in Files. This is not false.

3. **Spec, `spec.md` → Decisions → "Records".** The change sits within the decision and needs no spec change.
   - The decision says "the written records stay", and Goals say the records "lose only their record code". The README is a written record, and the line is an addition. It removes nothing from the record.
   - The deletion is still one scripted `git rm` of the listed paths. The README line is a separate, later step in the same brief. The decision's wording, "build is a single scripted git rm … not file-by-file edits", targets file-by-file edits across the 225 files. This one-line addition does not reintroduce them.
   - Read literally, "build is a single scripted `git rm`" now has one more step, but the owner approved that step on 2026-11-30.

4. **Cap and cited lines.**
   - **Cap.** `wc -l` gives 296 lines, under the cap of 300.
   - **Cited lines.** The plan cites lines only in other files, at `ba08956c`, and says so at the top. Its own line numbers are cited nowhere, so the edit moved none.

read: diff, plan.md (changed parts and search hits), spec.md (Records), run1-usage/README.md

pass

## Round 12 (recheck)

- Checked: this commit (the change itself is `f8cda998`)
- Send-backs: 0 of 2, revision: user's edits
- The revision: a change to the approved plan that the owner approved on 2026-11-30, made in the build stage by a fresh plan writer (`f8cda998`, 298 of 300 lines): in row 4 the opening lines of the backlog gain a second sentence, "A number with no entry in this file names a removed one.", on checker note G1-1 of the gate of that change; the kept lines that name a removed entry stay byte for byte. Question and answer word for word: `supporting/decisions/20261130T141342Z-build-phase-8-one-sentence-for-removed-entry-numbers.md`.
- Commands (orchestrator, all pass): `frontmatter` on the plan, `caps` on the deliverable; the spec names no `doc_checks`. The writers stray check passed.
- The recheck was given G1-1 word for word, the answer of the owner and the diff `git diff 8b35c381..HEAD -- <the plan>`, with the decision record and the plan's Wave 2 section and Briefs table as evidence.
- Disposition (orchestrator, 2026-11-30): pass, no note. The orchestrator read the diff too: one clause of row 4, three lines for one. The reply says it did not read row 5's "any other equals row 4's" (it sits in Wave 3, outside the ranges the task named); the orchestrator checked it: the `test` of wave 3's brief compares with `git merge-base amc/d0001/phase-8 HEAD`, the phase branch after wave 2's merge, so it takes row 4's result as built. Nothing is deferred or accepted.

I checked the diff against the decision record and the Wave 2 section and Briefs table as they now stand. The diff changes only row 4's BL `:16` clause, and it matches the owner's answer.

- **The sentence:** `:16` now adds "A done or closed entry is removed; git history keeps it. A number with no entry in this file names a removed one." The new sentence is word for word what the owner chose.
- **Kept lines:** the added clause says "kept lines naming a removed entry stay byte for byte", which matches the answer ("the 30 lines stay word for word").
- **Record cited:** the clause cites the decision record's filename, and the file exists. The `D/` prefix is the plan's own shorthand for the deliverable folder.
- **Rest of row 4:** the Test line says "every kept entry's text equals today's but the edits above". The new sentence sits in the opening lines, not in an entry, and it is one of "the edits above", so nothing contradicts it.
- **Briefs table:** the table shows row 4's files unchanged, and `docs/BACKLOG.md` is among them.
- **Row 5:** I did not read row 5's "any other equals row 4's". The row 4 text it points to still holds together.

G1-1 is resolved, and I raise no new note.

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261130T141342Z-build-phase-8-one-sentence-for-removed-entry-numbers.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md (lines 226-246 and 287-298 only)

pass

## Round 13 (recheck)

- Checked: this commit (the change itself is `80fe4c98`)
- Send-backs: 0 of 2, revision: user's edits
- The revision: a change to the approved plan that the owner approved on 2026-11-30, made in the merge stage by the orchestrator as `stages/merge.md` says for an added fix brief (`80fe4c98`, 299 of 300 lines): one new last row in the `## Briefs` table, `| 5 | Reword the release condition on backlog entries | AGENTS.md |`, in a new wave 5, and the frontmatter `summary`'s "9 briefs over 4 waves" made "10 briefs over 5 waves". It answers checker note G1-3 of the guides brief's gate (`supporting/gates/phase-8/brief/point-the-guides-at-the-cut-backlog-tool.md`, round 1) and candidate C45 (`supporting/issue-candidates.md`). Questions and answers word for word: `supporting/decisions/20261130T165348Z-merge-phase-8-reword-the-release-condition.md` and `supporting/decisions/20261130T165936Z-merge-phase-8-release-condition-wording.md`. The plan has no `### Wave 5` section: it sits one line under its cap, so the row's facts are in the brief and the two decision records.
- Commands (orchestrator, all pass): `frontmatter` on the plan, `caps` on the deliverable; the spec names no `doc_checks`.
- The recheck was given G1-3 word for word, C45 by its place, both decision records and the diff `git diff 8a77d431..HEAD -- <the plan>`, with the plan's frontmatter and Briefs table and `AGENTS.md`'s release conditions and statuses as evidence.
- Disposition (orchestrator, 2026-11-30): pass, no note. The reply's `read:` line names the wording decision record and not the first one; the first holds only the choice to reword in this run, which the row itself carries out, and the orchestrator wrote both records from the owner's answers. Nothing is deferred or accepted.

Round 13 recheck of `phase-8/plan`: I found no new note, and the change answers the one note it was meant to settle.

1. **Diff scope.** `git diff 8a77d431..HEAD` on `plan.md` changes only the summary's counts (from 9 briefs over 4 waves to 10 briefs over 5 waves) and one new last table row. It adds 2 lines and removes 1. Nothing else changed.

2. **Fit with the owner's answers.** The row is `| 5 | Reword the release condition on backlog entries | AGENTS.md |`.
   - Wave 5 is a new last wave, after waves 1 to 4.
   - The file is `AGENTS.md`, which holds the release condition at line 117: "no deliverable is part-way: each backlog entry going in is `done`".
   - The title names the work. The wording decision record picks "no entry going in is `planned`, `approved` or `built`", which is what the brief will write.
   - This settles G1-3, whose suggested fix was to reword the line.

3. **Counts.** The table has 10 rows and waves 1 to 5, so the summary's "10 briefs over 5 waves" is correct.

4. **Rest of the plan.** I grepped for `wave`, `AGENTS.md`, `117` and `brief`, and read lines 157-188 and 267-286. Nothing contradicts the row.
   - Lines 159-167 describe Codex starting after waves 1 to 3 and wave 4 after Codex's commit. Wave 5 does not conflict with them.
   - The leftover-check searches S1, S2 and S5 do not match the new wording.
   - The plan has no `### Wave 5` section and no numbered row 10. The revision is meant to add only the table row, so I did not raise it.

I did not read anything under `R/docs/supporting/` or `D/supporting/` apart from the wording decision record. In the `read:` line, `R` is `~/Projects/amc` and `D` is `R/docs/deliverables/d0001-release-3-cleanup`.

read: D/phase-8/plan.md (diff, lines 1-8, 157-188, 267-299, grep output), R/AGENTS.md (lines 104-122), D/supporting/decisions/20261130T165936Z-merge-phase-8-release-condition-wording.md

pass
