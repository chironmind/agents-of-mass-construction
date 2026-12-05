---
type: log
summary: Pre-review gate of spec: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-22): no blocking note. All nine minor notes, G1-1 to G1-9, go to a fresh writer and are fixed now, none deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md` (intake Q7).

Full check, round 1, of the spec and the project glossary. I found no blocking note. I found nine minor notes. The glossary itself has no defect beyond the missing term "gate" (note 8).

Notes G1-1 to G1-9 are new in this work. None is a regression or an incomplete earlier fix. Evidence for each is `code path` or `unverified`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/intake.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/backlog-and-known-issues.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/charter.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/core-check-scripts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/demo-and-backlog-tools.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/host-and-context-scripts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/practices-and-guides.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/procedures-and-texts.md, ~/Projects/amc/docs/supporting/review-policy.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md, ~/Projects/amc/AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md:89 — Phase `charter` says "remaining live rule ids re-pointed" and does not say what those are. The Decisions (line 166-170) say no text keeps rule citations. The ids that stay live are in places the spec does not name. Trigger: the phase renumbers the charter from 1 and strips `(RULE-…)` from headings. Consequence, code path: `tools/backlog.py check` (one of the spec's `checks`, run on every brief) requires every Touches line naming `common/CHARTER.md → RULE-n` to match a `- **RULE-n` heading. It also requires every Touches heading key to exist. Phase `charter` therefore breaks that check, and the 14 charter-keyed Touches lines and the heading-keyed Touches lines in `docs/BACKLOG.md` fail until phase 7. Section tracking is removed only in phase 7. The next brief is blocked on a failing check unless its writer finds this in `exploration/charter.md` → `## 5. What renumbering or retiring costs`. The same section also lists the pinned strings in `claude/tests/test_host_layer.py`. Change: in phase `charter`, name the live ids that must be handled (the BACKLOG Touches lines and the `backlog.py check` rule-id test, the two citation tests and the pinned addendum and checker strings), or say the plan decides them. Origin: new in this work.

G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md:48 — The Constraints cite old charter ids as live: RULE-37 (lines 48-49 and 57), RULE-24 (69), RULE-36 (71), RULE-16 (56) and RULE-21 (74). The lean charter is renumbered from 1 with about 30 rules (line 161-168). Trigger: any agent in phase 2 or later reads the spec against the new charter. Consequence: each id then points at a different rule or at none. Nothing says these ids mean release 2's charter. Evidence: code path, from the Rule ids decision and the `charter` phase. Change: add one line saying the ids in this spec are release 2's charter, or restate each in words.

G1-3 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md:206 — "Kept as they are" says the risk check changes only by the text clean-up (line 206-207). Phase `procedures` (93) and the Backlog entries decision (190-191) trim the risk questions (B32: drop three, merge two). That contradicts the first statement within the spec. Consequence: the plan writer cannot tell whether trimming the questions is in scope. Intake Q14 chose B32 and Q19 kept the risk check, and the spec does not reconcile them. Change: say the risk check's mechanics are unchanged and B32's trim of its questions is the one exception.

G1-4 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md:94 — The spec does not say what happens to some backlog entries and states them neither as decided nor as open. Phase 7 reads "this intake's entry changes made", and Decisions line 187-198 list only some entries. Not addressed:
- B9 (minor findings by context, paused, the opposite of Q2).
- B17 (one charter sitting, which the lean charter overtakes).
- B28 (the step-8 tidy list).
- B44, B48 and B53 (which assume deferral), per `exploration/backlog-and-known-issues.md` → `## 1. Open entries (50)` and `## 3. Entries against the test`.
- The fourth practice in the Practices decision (line 195-198). The owner's words are quoted, but the spec does not say whether it becomes an entry.
The Non-goals say "Any backlog entry not named in Decisions" is not built. That would leave B9 open and contradicting the owner's answer to Q2. Consequence: phase 7's plan writer has to guess, which RULE-14 and the "never guess" rule forbid. Evidence: unverified, since the intake did not decide these. Change: list the entries and state each as closed, kept, re-checked after a named phase, or open for the owner's decision.

G1-5 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md:199 — The Barriers decision says G2-G6 are closed in "the builder, the checker, the plan and brief writers and the change review". G6 (the spec's checks match CI, and risk question 5 checks tool versions) lives in `stages/spec.md` → Draft and `risk-questions.md`. Neither is named, and a risk-question change sits oddly with the "Kept as they are" decision. G5 (lint suppressions) and G3's `cmd_diff` part are script work. Consequence: the G6 sentence has no named owner, so it is either dropped or built outside the stated list. Evidence: attachment 2, G6, "What the texts lack" (in `intake.md` → `## Rough idea`). Change: name where G6's sentence goes (the spec writer and risk question 5), or send G6 to the backlog like G7, and say which of G3-G6 are sentences and which are backlog entries.

G1-6 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md:161 — The lean charter decision lists the decisions it states: purpose, minors, laps, incidents, reviewer, one layout and one-commit start. It omits "token report on demand". Today's charter RULE-28 says progress shows "token use", and RULE-32 says token use is "shown with the project's progress". The Claude addendum RULE-32 reads usage from session transcripts. Phase `scripts` makes the report on demand, and no later phase touches the charter. Consequence: after phase 5 the approved charter and the code disagree, or the owner approves wording that already says on demand without the spec asking for it. Evidence: code path, `common/CHARTER.md` RULE-28 and RULE-32. Change: add the on-demand token report (Q11), and the removal of demo-tool references, to what the lean charter states.

G1-7 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md:208 — Goal and Records decision versus ownership. "`docs/supporting/` holds no record code" and phase 7 delete record code. The largest folders (`codex-usage-feedback/`, 62 MB, and its `source-archive/` copies of `codex/scripts`) are Codex's records, which each vendor writes in its own `docs/supporting/<work>/` folders (`AGENTS.md` → Areas). Q6 says Codex does the same in step. The spec's Constraints ban only paths under `codex/`. Consequence: a phase 7 brief may list Codex-owned record folders, or the goal cannot be met without Codex's part. Evidence: code path, `AGENTS.md` → "Areas and who edits them". Change: say which folders are Codex's to clean in step, and that no Claude brief lists them.

G1-8 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md:136 — "Every fix passes the gate first" uses "gate". Neither plugin glossary nor the project glossary defines "gate" (they define only "gate record" and "usage gate"), so RULE-14 is not met. The Lap rule decision names "lap rule" and the review rule as terms the same way. Consequence: the reader cannot tell which gate this is. Change: add "gate" (the pre-review checks of one subject: the brief's test, the project's checks and the diff check) to `docs/GLOSSARY.md`, or write the checks out.

G1-9 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md:192 — Two loose ends in the finished-entries rules. (a) Decisions say "B34 … is closed", while the Finished entries decision (185-186) and phase 7 remove closed entries from the file. Intake Q8 said a dropped entry is "closed in the backlog with that reason". Q28 says "closed in the backlog when the last phase rewrites it". The spec does not say whether B34 stays with its reason or is removed with the reason only in git history. (b) Goal line 18-20 says every text in `docs/` meets the test for what stays and "what fails it is removed", while a Non-goal (line 43) says the written records are not thinned. `docs/` holds those records. Consequence: the plan writer is unsure what to do with B34 and how far the goal reaches into `docs/`. Evidence: unverified. Change: state B34's end state and where its reason is kept, and limit the goal's reach in `docs/` to non-record files.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft

All nine round-1 notes are resolved by the diff, and I raise no new note.

- G1-1: the Rule ids decision now lists each live id the renumbering breaks, with line ranges (the two citation tests, the pinned strings, the guide and backlog ids, the `backlog.py check` rule and heading tests). Phase `charter` points to that list and requires `backlog.py check` to pass.
- G1-2: a line at the top of the spec says every rule id in it means release 2's charter.
- G1-3: "Kept as they are" now says the mechanics are unchanged and names B32's trim of the risk questions as the one exception.
- G1-4: B9, B17, B28, B44, B48, B53 and the fourth practice each now have a stated end state or a named owner decision.
- G1-5: Barriers now splits G2 to G6 into sentences and backlog entries, and names where each goes. G6's sentence goes to `stages/spec.md` -> Draft, and risk question 5 is put to the owner at the `procedures` plan stop.
- G1-6: the lean charter decision now includes the on-demand token report and the removal of demo-tool references.
- G1-7: Records names Codex's record folders, says Codex cleans them in step, and says no Claude brief lists them.
- G1-8: `gate` is now defined in `docs/GLOSSARY.md`.
- G1-9: B34 ends removed from the backlog, with its reason kept in the intake record, and the goal's reach in `docs/` is limited to non-record files.

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations

I ran the diff and read all of it. I also read risks.md sections 6 and 7 and intake Q3, Q5 and Q24. I found no new notes, and there were no open notes to settle.

- **Section 6 (size and time):** The spec now splits the citation removal by area, one brief each: `common/`, `claude/`, the guides and the backlog. It has the approved plan carry the Touches answer before any brief is written. It has the records deletion built as a single scripted `git rm`. Each of these matches the report's mitigation, and the lines add nothing the report does not ask for.
- **Section 7 (shared resources):** The spec now lists the release-2 reads as files no brief changes beyond the spec's stated edits. It adds the closeout `issues` check on the phase branch. It has the phase write its Codex handoff only after all Claude briefs have merged, with no Claude brief building while Codex works. Each of these matches the report's mitigation.
- **Owner's answers (Q3, Q5, Q24):** No changed line contradicts them. Codex still works on the same local phase branch before the merge, in step. The Q24 phase order is untouched.
- **Mitigation rules:** The mitigations change the project's design and setup. They do not work around a safeguard, assign work to the orchestrating session, or leave a lookup fact to the owner.
- **Citations:** Every new citation into another document goes by section heading, not line numbers.

I did not open `merge.md` (`## Closeout`) or the `amc_check.py` command line, so I did not check that they exist as the new text cites them. My instructions said to read nothing else.

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-22): no blocking note open. The new minor note, G4-1, goes to a fresh writer and is fixed now, not deferred (the owner's standing answer, intake Q7, the decision record named in round 1).

L1-1 and L1-2 are both resolved. The fix leaves one new minor note: the spec and the risk report now give two different start conditions for Codex.

I read the diff, `risks.md` section 7, `core-check-scripts.md` lines 49-55 and the intake lines you named (G7, Q3, Q5, Q20, Q24).

- **L1-1:** The spec now lets the phase plan order several Codex handoffs among the Claude briefs. The Claude brief that removes shared code Codex calls goes after the handoff that stops the call. That removes the circular prerequisite on `review_policy`, `_Core`, `readiness_policy` and `REVIEW_ROOT`. Exclusive working-tree access is kept. Codex starts only with all earlier briefs merged, no brief building and a clean `git status`. Claude resumes only after Codex's commit with a clean status. Every suite must still pass before the phase merges into `main`. This fits Q3 (in step, merge only when every suite passes) and Q5 (local merge on the same phase branch).
- **L1-2:** The G7 entry is added under phase `backlog-and-records`. Its text matches the G7 text in `intake.md` (every `## User decision` links a record, through step 4's single decision reader). It fits Q20 (scripts go to the backlog) and Q24 part (g).

read: diff, docs/deliverables/d0001-release-3-cleanup/risks.md, docs/deliverables/d0001-release-3-cleanup/supporting/exploration/core-check-scripts.md, docs/deliverables/d0001-release-3-cleanup/supporting/intake.md

notes:
L1-1 [blocking] resolved
L1-2 [minor] resolved
G4-1 [minor] docs/deliverables/d0001-release-3-cleanup/spec.md:61 — The spec cites `risks.md` → `## 7. Shared resources` for the rule that the two never share the tree. That section's mitigation (`risks.md` lines 91-92) says Codex's work waits until the phase's Claude briefs have all merged. The changed lines let a handoff come before later Claude briefs, so an agent reading both sees two different start conditions. The tree is never shared under either rule, so this is not blocking. Evidence: code path, by reading the two texts. Origin: new in this fix. — Add a clause to the spec saying the sequential-handoff rule replaces the wait-for-all wording in that mitigation, or reword the risk report's mitigation to match.

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: blocker fix of lap 1

The added clause at spec.md:61-67 says the sequential-handoff rule replaces the mitigation's wording that Codex waits until all of the phase's Claude briefs have merged. The mitigation in `risks.md` → `## 7. Shared resources` does say that wait-for-all wording. A reader of both texts now knows which start condition governs, so G4-1 is settled. I raised no new note on the changed lines.

pass

## Round 6 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 2's minor finding (L2-1), on the owner's standing decision (intake Q7)

The diff settles L2-1. The G7 bullet now requires each `## User decision` section to link a record "at its own scope, the deliverable's or the project's". That no longer forces the project-wide `docs/supporting/decisions/`, so this deliverable's nested decision records are valid. It also matches RULE-18, which keeps decision records in the resolved supporting tree for their deliverable or project scope. The diff changes only that one line, so I raise no new note.

notes:
L2-1 [minor] resolved
