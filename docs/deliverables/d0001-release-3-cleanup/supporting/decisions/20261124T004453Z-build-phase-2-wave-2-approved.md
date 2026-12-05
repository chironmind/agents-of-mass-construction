---
type: log
summary: build-phase-2-wave-2-approved: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Build, phase 2: wave 2, the lean charter, is merged into the phase branch (5 of 12 briefs). Do you approve both charter files word for word? Their full text is on the progress page: common/CHARTER.md (190 lines, 31 rules numbered from 1) and claude/CHARTER.md (40 lines). To change the wording, type your changes as the answer: a new brief rewords the files, built and reviewed like this one, and I ask again.

Readiness: Codex reviewed the change twice (2 laps of 5). Lap 1: ready with edits, one blocking finding. The new rule that every finding is fixed said every fix passes the brief's test, which a spec or plan fix doesn't have. A fresh builder split that sentence into a gate for documents and a gate for changes. Lap 2 reviewed the fix: ready, resolved, nothing new. Effective readiness: ready. Nothing is deferred or accepted, and the known issues list gained nothing.

The gate: every command passed in each round. Round 1 didn't count: its checker relied on the builder's table instead of reading the old charter and the files the old rules moved to. Round 2 read everything and raised one minor note, the moved records tree, which you kept as it is. Round 3 passed the fix.

On the phase branch after the merge: the five checks pass (156, 64 and 32 tests; plugin validation passed with one warning; 61 backlog entries, 0 errors). Codex's suite: 299 tests, 1 failure. That test checks that the charter's named rules exist, and the plan expects it to fail until Codex re-keys its side. Wave 3 waits for it to pass.

Choices the builder made beyond the plan's list of what leaves. Approve them or reword them:
- Dropped the old supporting-folder rule's promise of a hook.
- Dropped the old vendor rule's sentence about records in each vendor's own supporting folders (AGENTS.md still says it).
- Dropped the old commits rule's sentence about indexed work and the old changes rule's sentence about new deliverables.
- The addendum's progress page now updates "at the points the procedures name", not "after every step".
- The addendum's header now says it "never contradicts" the common charter, instead of "where it seems to contradict, the common charter wins".

The approval brief's two doubts, checked. The builder's full old-rule table was traced row by row by the round 2 checker; it is below. The old addendum's scope entry is covered by the new rule 19 (one active deliverable) and rule 31 (the project-wide run lock; another deliverable only at your request, and no approval carries over). Its host transfer leaves, as intake decided.

The approval brief, word for word:

Approval brief: wave 2 stop, build phase 2 (deliverable d0001), branch amc/d0001/phase-2 at b9ef516b. Policy release-readiness-v1.

Goal
- Replace release 2's charter (536 lines changed, 37 rules) with a lean charter and a short Claude addendum. The brief says about 30 rules in 165-190 lines, numbered from 1 (brief; plan ### The lean charter (brief 5)).
- Results: common/CHARTER.md is 190 lines with 31 rules; claude/CHARTER.md is 40 lines.
- Left out: the "v1" sections, the demo project and demo run, the fallback reviewer, token use on every call, the legacy tree, and rule-id citation or no-reuse sentences (spec ## Decisions → "Lean charter", "Demo logic removed", "Rule ids").
- Also changed: common/reference/session.md ## Setup (records tree added, 22 lines) and claude/tests/test_host_layer.py ADDENDUM (re-pinned, same meaning).

What the charter now says (common/CHARTER.md; approve word for word)
- Intro: common to both editions. An addendum "adds no rule and never contradicts this page". Only the maintainer changes either file.
- Why this exists: audit trail plus spec-driven development, so "every decision stays queryable". It also "fills in the gaps and provides barriers to AI agents". A rule, step or piece of code stays only if a real run needs it for the audit trail or the process, or it is a barrier. Otherwise it "names the incident that justifies it, or it goes".
- Who does what:
  - 1 Orchestrator: one host session. It gives every document, check and brief to a subagent and "never reads a whole document, diff or source file itself". It alone talks to the user. Answers are recorded word for word.
  - 2 Subagents: write and build with only what the task needs. Hand-in over read-in. Each role runs on the model its provider documents as best suited. Model and effort are settings.
  - 3 Reviewer: independent; prefer the other provider. Each lap records provider, model, effort and session. "A reviewer is required": with none available, the work is saved and the run stops.
  - 4 User: answers intake, chooses settings, approves at stops (plan, brief set, wave, phase merge). Asked only where session.md → "Asking the user" lists, or for a blocker. A question is concrete, never only a file path.
- The stages:
  - 5 Intake: one deliverable; one question at a time; recorded word for word, secrets replaced. An optional design step for a UI project.
  - 6 Spec: goals, non-goals, constraints, phases, check commands, decisions. The reviewer reviews it; the user approves it.
  - 7 Plan: next phase only. Ends with a table (wave, title, files). A brief's files include every test that pins the behaviour. The user approves at a stop.
  - 8 Briefs: one short task each, with frontmatter. The writer checks the plan's test list. No shared new name in one wave. Fakes copy the real signature.
  - 9 Build: waves in order, parallel briefs each in their own worktree. A fix starts by merging the phase branch. The next wave starts once the whole wave has merged.
  - 10 Closeout and merge: one closeout file per phase. Checks rerun on the phase branch. The user approves the merge to main. A failure is fixed by a new brief.
- Review:
  - 11 Checks before review: a checker reads the work first. A blocking note sends it back. Every note is fixed as a finding is. After the send-back limit, the user is asked once. "Accepting a note never turns a failed check into a pass."
  - 12 Every finding is fixed:
    - Blocking means it stops the deliverable or next stage, breaks a spec constraint, or breaks working behaviour. Any other finding is minor.
    - "Each one, blocking or minor, is fixed" before approval or merge. It stays open only by the user's recorded decision, which lists it as a known issue.
    - Any fix gets another lap until a lap finds nothing or the limit (five) is reached. From lap 3 a lap reads only earlier findings and the fix's diff.
    - Gate: "for a document, the checks for documents; for a change, the brief's test and the project's checks; for both, a checker reading the fix's diff".
    - After the limit, minor fixes get the checks only. The user is asked once about blockers: accept, fix with no further review, or one more lap.
  - 13 Known issues are the user's decisions: only the user's recorded decision adds a line to docs/KNOWN-ISSUES.md. Fixing an issue removes its line.
- The audit trail:
  - 14 Words mean one thing: the glossaries are authoritative. An agent adds a term it introduces.
  - 15 Commits name their source: a brief's commit includes the brief's path. Other commits name their stage. History is not rewritten.
  - 16 Approved documents change three ways: small correction (noted in the closeout); other change (one plain question to the user, recorded); goals, non-goals or phases (back through spec). The first two never start a new lap.
  - 17 Secrets stay out of commits, logs and the supporting folder.
  - 18 Records are committed markdown. Review exchanges and a decision record of every question are kept in the supporting folder.
  - 19 Layout: project, deliverable, phase, wave, brief. One layout (a folder per deliverable). One deliverable is active at a time. "Starting a deliverable is one commit".
  - 20 The supporting folder is for "why" questions. Agents do not read it by default.
  - 21 The project says how it is built: a marked AMC section in AGENTS.md; if AGENTS.md exists without one, the user is asked first. It gives reviewers no instructions.
- Keeping it small:
  - 22 Documents are short and written for agents. Each kind has a cap, which is a setting. A draft over its cap is tightened, then split; "content is never dropped to fit".
  - 23 The plugin starts small: this covers what gets built. An edge case is handled only after it has happened. "An idea needs no incident to be a backlog entry." How a project built with the plugin starts is the user's choice.
  - 24 Markdown first. A script only where the answer must be the same every time. Python standard library only.
  - 25 Ideas that serve no rule are proposed, not built. Agents add to a project's PROPOSALS but never take from it. Agents never write to the plugin's folders; AMC problems go to amc-notes.md.
  - 26 Each vendor owns its edition: common/, claude/, codex/. Either may read the other's area. A common/ change lands only when every edition's tests pass; the other vendor adapts on the same branch.
- Context, progress and usage:
  - 27 Every stage starts in a fresh context from committed records. The session commits everything at the end of each stage.
  - 28 Progress is visible: stages through review laps, risks, "the meters of the three usage windows", the awaiting question (readable on a phone), proposals and known issues. It "computes and shows no token use".
  - 29 Risks are checked before review. Mitigations are listed in the approval question so the user can drop any. A mitigation "never works around a safeguard".
  - 30 Usage is checked before each batch; a batch that would not fit is not started. A stop commits the work with a handoff note. "Token use is reported only when the user asks."
  - 31 One command runs a phase. A project-wide run lock. An interrupted run resumes from records; uncommitted work goes to the user, never discarded. "No approval carries over" to another deliverable.
- Addendum (claude/CHARTER.md), keyed by the lean ids:
  - RULE-1: one Claude Code session; subagents are amc:amc-*.
  - RULE-2: Opus for spec, plans and design. Sonnet for other documents, checks and inspecting. Sonnet or Opus for builders as the brief says. Named by alias. The session runs on the model the user starts it with; Opus is recommended. Fable only when settings say so.
  - RULE-3, 12 reviewer: Codex. A fresh read-only session each lap, no fallback, no continued session. When Codex cannot review, the run saves its work and stops.
  - RULE-4, 27: context can't be cleared programmatically. The user clears it by approving with plan mode's clear-context option, or by typing /clear. At a stop that ends its stage, that approval is the stop's answer. Declining with text is a change request.
  - RULE-5: Claude Design artifact for a UI project.
  - RULE-19: CLAUDE.md points to AGENTS.md; .claude/settings.json holds the settings.
  - RULE-21: setup writes the CLAUDE.md pointer; if one exists, the user is asked first.
  - RULE-28: private claude.ai artifact, opened at run start. It updates "at the points the procedures name". If artifacts are unavailable, say so once and carry on.
  - RULE-30: usage read from the status line (5-hour and weekly windows) and Codex's session files (weekly window).

What left and where it went
- Dropped: ## Not in v1; ## v1 is done when; old RULE-26 (demo project); RULE-18's "After the demo project" clause; the deferral sentences of old RULE-11, 12, 13, 36; the fallback sentences (Why this exists, RULE-3, RULE-32); the legacy tree with its legacy and byte rules; token use in old RULE-28 and RULE-32 and the addendum's transcripts; the addendum's "Scope" entry, including its host transfer.
- Moved:
  - Old RULE-22 indexed tree → session.md ## Setup.
  - Old RULE-13's list → session.md "Asking the user", unchanged.
  - Caps and risk values (old RULE-19, 29) → common/defaults.json caps, settings.md, stage-common.md "Risk check".
  - Old RULE-31 and 34 host details → host-claude.md "Models", "Design".
  - Old RULE-30 → claude/AGENTS.md.
  - Old RULE-25 → AGENTS.md "How changes are made".
- Merged:
  - Old RULE-36 → into lean 12 and 13.
  - Old RULE-37 → lean 26.
  - Old RULE-35 → lean 21.
- Renumbered from 1; no rule text asks texts to cite ids.
- Drafting choices beyond the plan's list (builder's report):
  - Dropped old RULE-23's hook promise (exploration report §4).
  - Dropped old RULE-37's sentence on records in each vendor's own docs/supporting/<work>/ folders. AGENTS.md → "Areas and who edits them" still says it.
  - Dropped old RULE-15's sentence on indexed work and old RULE-16's sentence on new deliverables.
  - The addendum's progress page now updates "at the points the procedures name", not "after every step".
  - The addendum header now says it "never contradicts" the common charter, replacing "where it seems to contradict, the common charter wins".
- A gate round-2 checker traced the builder's full old-rule to lean-rule table row by row against the old and new files; it found no mismatch (gate record, Round 2).

Decisions
- Owner on gate note G1-1 (minor): the tree in session.md ## Setup is a verbatim copy that still lists legacy-d0001-handoff.md, review-policy.md, start-recovery/ and "legacy d0001 stays above". The owner chose "Keep the tree (Recommended)". Today's code still writes or reads three of them, and each later phase that removes that code removes its line (supporting/decisions/20261124T002049Z-build-phase-2-g1-1-keep-the-tree.md). No known-issues line was written.
- Review lap 1 finding L1-1 (BLOCKING): RULE-12 required "the brief's test" for every fix, which cannot apply to a spec or plan fix. Fixed in 475a7c51 (RULE-12 gate sentence now split by document or change). The meaning is otherwise unchanged. Source: lap-1.md ## Open findings, triage.md.

Exact checks (session, at b9ef516b, after the merge)
- common/tests: 156 OK. claude/tests: 64 OK. tools: 32 OK.
- claude plugin validate claude: passed, 1 warning, exit 0.
- python3 tools/backlog.py check: 61 entries, 0 errors.
- Codex suite: 299 tests, 1 failure, References.test_shared_named_actions_and_host_rules_are_defined, which the plan expects until Codex's commit.
- Charter line counts, read by me: 190 and 40.
- Gate round 3 at 475a7c51: the brief's test, the spec's five checks and diff pass.

Review
- 2 laps of 5 used; 3 left. Reviewer Codex, gpt-6-astra, xhigh.
- Lap 1 at 38fee6b5: ready with edits, one blocking finding (L1-1). Orchestrator triage: blocking, fixed.
- Lap 2 at 475a7c51: ready, L1-1 RESOLVED, no new findings.
- The latest fix (475a7c51) was reviewed in lap 2.
- Open findings: none. Gate: round 1 incomplete; round 2 full, with minor note G1-1 settled by the owner; round 3 recheck passed.

Deferred limitations and accepted risks
- No finding is deferred, accepted or unfixed. No known-issues line was added.
- The Codex failure and its consequence:
  - References.test_shared_named_actions_and_host_rules_are_defined (codex/tests/test_host_layer.py) reads common/CHARTER.md and fails from this merge until Codex's commit. This is expected (plan ### Codex handoff 1).
  - Consequence: the Codex suite is red on the phase branch until then, and wave 3 does not start until it passes.
- The session.md tree keeps four legacy or recovery entries by the owner's decision (G1-1) until the later phases remove the code.
- session.md still carries old rule citations; brief 6 in wave 3 removes them.
- main is untouched; this reaches main only at the phase merge, after the merge stop.

What approval permits
- Approval of both files is recorded in a decision record. Changes the owner asks for are a RULE-16 change: a new brief rewords the files, is built and reviewed like this one, and this stop is asked again (plan ### The owner's approval of the wording).
- Codex handoff 1 starts once briefs 1-5 have merged to amc/d0001/phase-2, the owner has approved the wording, no brief is building and git status is clean. Codex then:
  - removes its rule citations (295 now) and its citation test failure;
  - re-keys codex/CHARTER.md to the approved charter, with its own reviewer continuation and fallback, and fixes codex/GLOSSARY.md;
  - removes the demo profile and demo logic (handoff list in plan ### Codex handoff 1).
- Wave 3 (briefs 6-12, in parallel) starts once Codex's change is committed on the phase branch, git status is clean, and the Codex suite plus backlog.py check pass there. Briefs 11 and 12 read the approved charter.
- Then phase 2 closeout, the project's checks rerun on the phase branch, and the merge stop for the owner.
- Stop option: the work is saved and the run ends.

doubt: I did not see the builder's old-rule table itself, only the builder's report as given and the gate round-2 verdict that it matched.
doubt: Where the old addendum's "Scope" entry went is my reading. Its text names a host transfer (plan lists "the addendum's host transfer" as leaving), and I found no matching lean entry. Lean RULE-31 and RULE-19 cover its "active deliverable" and "no approval carries over" content only in part.

candidate issue: none

The builder's old-rule table (old rule → fate):
1 → lean 1; the usage clause is in lean 30. 2 → lean 2. 3 → lean 3; fallback, continuation and packet sentences dropped (Decisions → Reviewer; Codex's are its own addendum's). 4 → lean 4. 5 → lean 5; the execution-grant sentence dropped; "no approval carries over" is in lean 31. 6, 7, 8 → lean 6, 7, 8. 9 → lean 9; "no open blocking finding" became "review has passed" (Q2). 10 → lean 10; the completion clause shortened. 11 → lean 11; deferral sentences dropped (Q2). 12 → lean 12; deferral dropped, draft 9 lap rule (Q18). 13 → merged into lean 4; its list is in session.md → "Asking the user"; deferral sentence dropped. 14 → lean 14. 15 → lean 15; the indexed-work sentence dropped. 16 → lean 16; the deliverable-scope sentences dropped (covered by lean 31). 17 → lean 17. 18 → lean 18; the demo clause dropped (Q12); attempt indexes dropped. 19 → lean 22; caps moved to common/defaults.json caps and settings.md → "The questions" (Document caps). 20 → lean 23 (Q26). 21 → lean 24. 22 → lean 19; indexed tree moved to session.md → "Setup"; legacy tree and the legacy and byte rules dropped (Q27, Q10). 23 → lean 20; hook promise dropped. 24 → lean 25. 25 → moved to AGENTS.md → "How changes are made". 26 → dropped (Demo logic removed, Q12). 27 → lean 27. 28 → lean 28; token use dropped (Q11); hosted snapshots dropped. 29 → lean 29; values moved to settings.md → "The questions" (Risk check) and stage-common.md → "Risk check". 30 → moved to claude/AGENTS.md → "At each new Claude Code or Codex release". 31 → the principle is in lean 2; models moved to the addendum's RULE-2 and host-claude.md → "Models". 32 → lean 30; token use and fallback sentences dropped. 33 → lean 31; pending intent dropped; markers are in stages/build.md → "Markers". 34 → merged into lean 5; host details in the addendum's RULE-5 and host-claude.md → "Design". 35 → lean 21. 36 → lean 13; deferral dropped (Q2). 37 → lean 26; its last sentence dropped. "Not in v1", "v1 is done when" → dropped (Lean charter, Q15). Header sentences on citing and reusing ids → dropped (Q17).
Old addendum entry → fate: 1 → RULE-1. 3, 12 reviewer → RULE-3, RULE-12, same meaning. 13, 27 → RULE-4, RULE-27; the deliverable-pin sentence dropped (lean 27 says it). 22 host files → RULE-19; the deliverable-context and legacy sentence dropped. 5, 6, 16, 33, 35 scope → dropped: repeats lean 5, 16 and 31, and the host transfer leaves (Q10). 28 progress page → RULE-28; the update points changed, the "retained" sentence dropped, window meters added. 31 models → RULE-2. 32 usage → RULE-30; reading from transcripts dropped (Q11). 34 design → RULE-5; the legacy design path dropped. 35 pointer file → RULE-21.

**Options:** Approve both files — Your approval is recorded word for word and this run ends. Next you run Codex on its handoff file (phase-2/codex-handoff-1.md) on the phase branch. Once Codex's change is committed and its suite passes, /amc:pbbm starts wave 3: the rule citations come out of common/, claude/ and the backlog. | Stop — Nothing more starts. A handoff note is written and committed, and /amc:pbbm asks this question again later.

**Answer:** Approve both files
