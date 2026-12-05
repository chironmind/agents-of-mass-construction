---
type: supporting
summary: Consistency audit pass 1b (2026-11-20) - the owner's decisions of 2026-11-01 to 13 checked against the plugin's texts. About 100 found, 93 classified - 73 said, 13 superseded, 4 contradicted (all in the charter or glossary while the procedures follow the owner - stages once per project, the change checker reading the charter, the collision guard's wording), 1 missing (RULE-11's never-to-review clause, removed 2026-11-15), 2 ambiguous. Read-only; one Opus agent, $5.12 at list.
---

# Consistency audit, pass 1b: the owner's older decisions against the texts

One Opus 5.5 agent, read-only, wrote no file; its report follows as it returned it. Cost:
89 requests, 13,733,310 tokens, $5.12 at list (re-reads $2.69, newly cached $1.08, output
$1.35). Scope: decisions of 2026-11-01 to 13, with pass 1 read first; `codex/` and
`findings.md` not read.

## Sources read
- consistency-audit/pass-1.md: the whole file.
- v1-build/plan.md: Decisions (18-33), Interview (207-253), Codex review and open-finding answers (254-283).
- v1.1-build/plan.md: Context (9-20) and Interview with the PARKED.md exchange (171-219).
- demo-restart/plan.md: Context (9-42) and Maintainer's answers (163-198).
- v1.2-build/plan.md: Context (9-45), Codex review and After approval (506-635), Interview (636-705).
- v1.3-build/plan.md: Context, Decisions and Interview (9-44, 280-351). Also audit-plan.md Interview (175-193) and the handoff.md choices (session choices only).
- v1.4-build/plan.md: Context (8-24), Interview and Later decisions (307-388). run3-report.md head and quotes.
- v1.5-build/plan.md: Context (8-39), Interview and Later decisions (192-250). run4-report.md head and maintainer notes.
- codex-plugin: intake.md whole (102 lines); plan.md purpose (1-36).
- vendor-split/plan.md: Context and Decisions (9-62), Interview (335-496). vendor-split-codex/plan.md: Clarification (115-122).
- codex-usage-feedback: interview.md whole; proposal.md feedback (13-22); plan.md 1-54 and 258-269; approval.md whole.
- claude-reviewer-continuity: plan.md §2 (55-120); approval.md.
- review-readiness: owner-direction.md and approval.md whole; proposal.md 1-33. Its owner words are dated 2026-11-15, which is outside my window; pass 1 did not list them.
- charter-review/lap1-5: grep only. Dated 2026-10-31, with no owner answers beyond lap 4's approval.
- Memory: the six pre-window feedback files.
- Plugin texts:
  - Whole: common/CHARTER.md, claude/CHARTER.md, both defaults.json, claude/GLOSSARY.md, session.md, settings.md, stages/intake.md, host-claude.md.
  - Ranges: stage-common.md 1-345, 346-456, 532-565; briefs.md 28-62; project-agents.md; template heads; amc-writer.md 1-35.
  - Greps: common/GLOSSARY.md rows, the agents, merge.md, risk-questions.md, progress.html, AGENTS.md 20-34, .claude/settings.json, docs/KNOWN-ISSUES.md head.
  - Script spot checks: amc_check.py (temp, validation, types) and amc_host.py:514.
- History checked: git log -L on RULE-11; git show 0274a67b and f035770d.
- Not read: codex/ and findings.md.

## Contradicted
- CU-4 2026-11-12 "we need to allow multiple intakes and specs and see them as per deliverable rather than for the project once" (codex-usage-feedback/proposal.md:20). The charter and procedures follow it: RULE-5/6/16 (CHARTER.md:53-65, 168-169), intake.md:16-34, the intake skill, host-claude.md:277-296.
  - common/GLOSSARY.md:57 (stage): "Intake and spec come first, once per project. The spec is revisited only under RULE-16." — The opposite of the decision. It also contradicts the same file's "Deliverable context" (:69-73). The glossary is given to every agent (RULE-14), so a writer or checker can act on it.
  - GLOSSARY.md:31 "intake: The interview that opens a project" and :56 "spec: A project's goals…" — These frame both as one per project. Loose wording, not counted separately.
- v1.5 Q2 2026-11-05 "Brief, inputs, project glossary (Recommended)" (v1.5-build/plan.md:200), confirmed by vendor-split D4 2026-11-06 "Claude's version (Recommended)": "Code checks read brief, inputs, project glossary, whole diff and touched files; charter for documents only" (vendor-split/plan.md:393-395).
  - common/CHARTER.md:101-103 (RULE-11): "a checker reads the scoped work against its inputs, this charter and the glossaries" — This applies to every subject, so a code check reads the charter too.
  - Drafts 8 and 9 had the code clause. Commit 0274a67b removed it on 2026-11-15 (the review-readiness rewrite, approved as a sequence; the owner never singled this point out).
  - stage-common.md:140-147, amc-checker.md:15-17 and GLOSSARY.md:15 still follow D4, so the charter disagrees with its own procedures.
- v1.2 after approval, 2026-11-02, on the collision guard: "The same new name? Are we sure this is what this is about ? I thought it was about something that was creating a new function in each brief … rather than create in one and update in another". Then "Checker judges (Recommended)" (v1.2-build/plan.md:594-599).
  - common/CHARTER.md:76 (RULE-8): "Briefs in one wave introduce no shared new name." — Draft 5 wording, written before the owner's correction and never updated. By its letter it lets two briefs create the same thing under different names. briefs.md:51-58 does follow the owner ("creates nothing another brief of its wave also creates, under any name"). Lowest impact of the three.

## Missing
- v1 R11 2026-11-01: "once the budget is elapsed, it should never go to review, it should go to the user explaining what was caught, how it was fixed…". Then "One more attempt or stop; amend (Recommended)", i.e. amend RULE-11 in CHARTER.md (v1-build/plan.md:270-283).
  - Commit f69637fd added the clause. Commit 0274a67b removed it on 2026-11-15.
  - RULE-11 now says only "After the configured send-back limit, ask the user once with a concrete choice" (CHARTER.md:114-115). It no longer says that unready work never reaches review, or that the question shows what failed and what each attempt changed.
  - The procedures still say it: stage-common.md:199, 206-217.
  - Where it belongs: RULE-11, CHARTER.md:114-115 (a maintainer edit).

## Ambiguous
- common/reference/settings.md:29-30, the stops question: "with none ticked, a phase runs through, pausing only for blockers, usage stops … and changes". It sits against D18 2026-11-06 "Codex only (Recommended)", whose chosen option says that in Claude "every stage still ends with your clear (RULE-27)", and the one-shot wish in v1.2 (plan.md:687) and codex-plugin intake (:47). It also differs from RULE-33 (CHARTER.md:354-355). In the Claude edition a phase still pauses at every stage end for the clear dialog, and the user is not told so. It fits if "pausing" means approvals only.
- common/reference/risk-questions.md:4-6 (`claude_code: 2.1.317`, `codex: 0.166.0`, `reviewed: 2026-11-03`). The owner said on 2026-11-01 "These questions will need updating with every model release" (v1.1-build/plan.md:186-188), now RULE-30 (CHARTER.md:337-340).
  - claude/AGENTS.md:252 and :272 record Claude Code 2.1.325 and 2.1.328, checked 2026-11-18/19, with no update to the questions.
  - The rule is stated. Whether the update is overdue depends on whether every point release counts; Q9 "Tool facts" flags the gap at run time.

## Superseded
- Context clearing:
  - v1.1 "Every phase" (2026-11-01) → v1.2 "clear per stage", approved with "Happy with all of the charter edits" (2026-11-02, plan.md:667-676).
  - That → v1.4 "Shouldnt we approve=clear at the end of each stage?" (2026-11-04, v1.4-build/plan.md:382).
  - Then v1.5 "Go straight on" and "Second dialog" (2026-11-05). All of it is now in claude/CHARTER.md:15-22 and host-claude.md:153-275.
- v1.2 "Fresh agent per stage (Recommended)" (2026-11-02, :702) → v1.3 Q5 "Session runs them (Recommended)" (2026-11-03, v1.3-build/plan.md:349).
- v1.3 Q5's own mechanism ("You type /clear at each stop; context grows between stops") → v1.4 approve=clear (2026-11-04).
- v1.4: the plan stop "goes on after approval" in the same context (2026-11-04, :371) → "approve=clear at the end of each stage", the same day (:382).
- v1.1 "Nothing hard coded" → "Maybe we skip this one for now" (2026-11-01, :190) → v1.2 "AMC init… We need to decide what can be configured" (2026-11-02), then D17 "Codex's version" (2026-11-06), now settings.md:21-52.
- v1.1 "every model release" → v1.2's approved RULE-30 edit, "drop the model pin" (2026-11-02, :676): the questions follow Claude Code and Codex releases, not a model.
- Minor findings being fixed, which now follow the 2026-11-15 owner direction ("only what is stopping us from being able to go live is going to be fixed", review-readiness/owner-direction.md:14), one-policy (2026-11-18) and M1 (2026-11-19, pass 1):
  - v1.2 "lap 3 ended some briefs with ready with edits… not sure why we didn't implement those" (2026-11-02, :662).
  - v1.4 Q3 "Accepted limitations (Recommended)", whose option said review rules stay, with minors fixed (2026-11-03, :336).
  - Vendor-split D1 "Codex's version (Recommended)", a review lap after every minor fix (2026-11-06, :381-383).
- Vendor-split D5 "Codex's version (Recommended)", every candidate issue an owner question and an unresolved one blocking merge (2026-11-06, :397-399) → the 2026-11-15 owner direction and one-policy A1-A4 (2026-11-18): an adopted deferral policy with no per-issue question (CHARTER.md:289-290). The candidate file and the `decision:` provenance link are still in place (builder.md:57-68, writer.md:44-49, templates/known-issues.md).
- v1.2 RULE-13 wording "Apply as proposed" (2026-11-02, :617-621) → reworded with D5 (2026-11-06) and one-policy (2026-11-18). Current: CHARTER.md:144-153.
- codex-plugin "Approve spec, then run" and "they one shot it and at that point we would need to automatically clear" (2026-11-04, intake.md:47, 88) → D18 "Codex only (Recommended)" (2026-11-06) for the Claude edition.
- Restated later, not superseded (already in pass 1, not repeated):
  - audit-plan 2026-11-03 "I'd like my orchestrator to default to fable" (v1.3-build/audit-plan.md:177). It is the first record of D1 (2026-11-14, pass 1 "Planned"). claude/CHARTER.md:40-41 ("Opus is recommended"), written on 2026-11-06, has disagreed with it ever since.
  - 2026-11-13 "keep a reviewer sub agent alive until it returns ready", then "Let's do that" (claude-reviewer-continuity/plan.md:63-95) → F21 and review D1 (pass 1 "Missing").
  - 2026-11-13 I3, same-vendor review → pass 1 "Missing".

## Said
- v1 2026-11-01:
  - Q2 and D10, intake answers saved at once and committed at Finish: intake.md:63-81.
  - Q3 adaptive interview that always asks the merge style, and Q8 `merge: local|pr`: intake.md:52-55, 83; templates/spec.md:8; stages/spec.md:42.
  - Q4 JSON via `--output-schema`, with script validation (E1 strict): host-claude.md:68; amc_check.py:154-158, 300.
  - Q5 the lap records prompt plus reply; exec events stay in ignored temp: stage-common.md:290-307; host-claude.md:66-73.
  - Q6 defaults plus a committed amc.json: settings.md; GLOSSARY.md:55.
  - Q7 frontmatter on every document, with E2's agents and reference types: the templates; amc_check.py:73-74.
  - Q1 one skill per stage: claude/skills/*.
- v1.1:
  - Progress page as a claude.ai artifact: claude/CHARTER.md:32-36; host-claude.md:86-115.
  - Risk questions after the spec and each plan, inspecting the project: RULE-29 (CHARTER.md:331-336); stage-common.md:219-221.
- Demo-restart, "intake cuts file is very important": intake.md:35-39.
- v1.2 2026-11-02:
  - Token use on the page: progress.html:208; RULE-28.
  - Five laps: CHARTER.md:117-118; common/defaults.json:3.
  - Commit at every stage end: CHARTER.md:320-322.
  - amc.json always exists; /amc:settings optional; status line part of setup: session.md:61-79; host-claude.md:119-128; GLOSSARY.md:57.
  - Risk check renamed risks.md, run before review, optional: CHARTER.md:331-336; settings.md:46-47.
  - Model agnostic: CHARTER.md:337-338; claude/CHARTER.md:41.
  - Compress, don't cut: CHARTER.md:180-182; stage-common.md:193-196.
  - Models per role: CHARTER.md:341-344; claude/CHARTER.md:37-41; claude/defaults.json:15-20.
  - A run never edits the plugin; project ideas go in the project's own list; PROPOSALS.md, never "parked": CHARTER.md:275-281; stage-common.md:94-98.
  - /amc:pbbm with the stage commands kept; stops default to plan and merge and are configurable: CHARTER.md:151-152, 353-354; settings.md:28-35.
  - Usage gate, a stop saves the work, crash-safe resume, hand-in over read-in: CHARTER.md:28-31, 345-357; stage-common.md:92-110.
  - Docs written for agents: CHARTER.md:178-179.
  - Test census and test-double rule: CHARTER.md:68-70, 76-77. The collision guard as the checker's judgment: briefs.md:51-58.
  - closeout.md: CHARTER.md:87.
  - A subagent builds the design: host-claude.md:298-341.
  - "Ratio of sums": amc_host.py:514.
  - "run" means one command's execution: GLOSSARY.md:51.
- v1.3 2026-11-03:
  - Clear between intake and spec: intake.md:103; host-claude.md:153-180.
  - Design moved to intake: intake.md:87-94.
  - AGENTS.md plus CLAUDE.md when missing: CHARTER.md:266-271; claude/CHARTER.md:49-51; session.md:80-99.
  - The session runs the stages, which also covers the stage-visibility memory: CHARTER.md:21; session.md:15.
  - The gate mirrors RULE-12, with an accept-with-notes option: stage-common.md:112-217.
- v1.4:
  - Risk check kept, with its data tracked: claude/AGENTS.md:293; common/PROPOSALS.md:17.
  - Known-issues file: CHARTER.md:282-300.
  - Writer keeps Bash, with a stray check: amc-writer.md:4, 24-27; stage-common.md:68-76.
- v1.5:
  - One dialog per stop: claude/CHARTER.md:15-22.
  - The merge then goes straight on: host-claude.md:268-269.
  - The change request is a second dialog: host-claude.md:210-219.
  - 0.75 default, also D19: claude/defaults.json:14.
- codex-plugin 2026-11-04:
  - Claude builds, Codex reviews: CHARTER.md:15-17, 33; claude/CHARTER.md:10.
  - Takeover at saved boundaries: claude/CHARTER.md:29-31; host-claude.md:277-292.
  - AMC's purpose: CHARTER.md:12-14.
- Vendor-split 2026-11-06:
  - Q3, Q4, Q6, Q8: CHARTER.md:3-8, 306-312; AGENTS.md:20-34.
  - Q5: AGENTS.md:27-28 and `.claude/settings.json` `Edit(/codex/**)`.
  - D2: stage-common.md:31-41, 291-294, 339-345.
  - D3: stage-common.md:142-165.
  - D6: stage-common.md:358-390; host-claude.md:146-151.
  - D7: claude/CHARTER.md:15-22.
  - D8: CHARTER.md:172-175; session.md:125-128.
  - D9: stage-common.md:553-565.
  - D11: intake.md:47-51.
  - D12: session.md:51-57; host-claude.md:63-64.
  - D13: session.md:139-158.
  - D14: session.md:130-137.
  - D15: host-claude.md:228-231.
  - D16: merge.md:108.
  - D17: settings.md:21-27, 59.
  - D18: no Claude one-shot.
  - D20: stage-common.md:87-93.
  - D21: host-claude.md:353-356; stage-common.md:92-98.
  - D22 and D23: CHARTER.md:360-364; claude/CHARTER.md:44-48.
  - D24: claude/skills/spec.
  - D25: amc_check.py:411; host-claude.md:20-28, 71.
  - E3: project-agents.md:8, 40.
- CU-2 selectable options (Claude side): host-claude.md:30-34; stage-common.md:408-409.
- Outside the window (2026-11-15 direction, not in pass 1): "I'm not ok if we're breaking the code by making a change". Said at CHARTER.md:110-113, 124, 291-292 and stage-common.md:319.

## About the building sessions (not checked)
- v1 P1, P2 and P3: one plan with the demo at the end; purge project-t; Codex reviews before approval (RULE-25 covers the last).
- "please be more concise and precise…" (2026-11-01, the concise-tradeoffs memory).
- PARKED.md exchanges and no-made-up-data (2026-11-01).
- Demo tooling: "Reusable script", the prompt in a file, "Fresh history on main", run 1 archived in project-t, "Yes, before the plan".
- Audit tooling: "Build all three first", "Let's run 3 first".
- "this devours tokens… I wouldnt recommend it for every single project… before sayingghat" (conditional; no text yet).
- v1.4: "Include in v1.4", "Codex plugin next", "stay away from /tmp" (no-tmp memory; plugin side is in pass 1), "remove this probe stuff". Plain-meaning (2026-11-03/04).
- v1.5 Q4 "Claude edition only".
- Vendor-split Q1, Q2 and Q7/Q9 (one by one); "Please merge".
- codex-plugin: "without making any changes", review-request and model instructions, marketplace and AMC-on-AMC later.
- codex-usage-feedback I2 and I4 to I9.
- Codex-only, not checked (codex/ not read):
  - codex-plugin Q1 and Q4.
  - D18 grant mechanics and D26 transition.
  - vendor-split-codex "Continue after spec approval".
  - CU Sites, Codex's exact-string answers, and the >1M Claude-review packet.

## Counts
About 100 owner decisions found in 2026-11-01 to 13. 93 were classified:
- Contradicted: 4 decisions (CU-4, v1.5 Q2, D4, the collision guard), in 3 entries and 4 text locations. All are in the charter or glossary; the procedures follow the owner in each case.
- Missing: 1 (the RULE-11 never-to-review clause, charter only).
- Ambiguous: 2 places.
- Superseded: 13. Plus 3 restated later and already covered by pass 1.
- Said: 73.
- Not checked: 7 Codex-only, and about 20 building-session items.
