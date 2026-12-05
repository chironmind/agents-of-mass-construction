---
type: log
summary: Pre-review gate of phase-1/spec-change: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-22): no blocking note. Both minor notes, G1-1 and G1-2, go to a fresh writer and are fixed now, neither deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. G1-2 turns on how the owner reads the spec's phase line, and a change to what a phase delivers goes back through the spec stage (RULE-16): the owner is asked before the fix is written, and the answer goes to the writer word for word.

Extra check 1: all four changes' current text is word for word in the named section (compared against spec.md lines 221-226 and 243-247, and docs/GLOSSARY.md lines 17 and 18). Frontmatter matches the required form. Change 4's condition is stated at its top, so it cannot be misapplied. Change 1 holds: I grepped docs/BACKLOG.md, and the only open-entry Touches items naming code this phase deletes are the ones brief 1 drops (`cmd_deliverables`, `resolve_deliverable_boundary`, `_saved_review_json`, `claude/tests/test_restart.py`).

Extra check 2 (does Change 2 leave the phase line true?): not literally. The phase line (spec.md:117) says B21 "done". Under Change 2, after phase 1 merges, S35 is unbuilt and S22's checks remain until later phases remove their code. The phase line is not reworded, but what the phase delivers is narrowed. It is true only if "B21 done" is read as met by release 3's end, with S22 and S35 moot. Neither the proposal nor the plan's "Decisions for the owner" says the owner is approving that reading (G1-2). Change 3 and Change 4 touch no goal, non-goal or phase.

Extra check 3: Changes 3 and 4 leave no contradicting line in the spec or the glossaries. The only issue is in Change 2 (G1-1).

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md:62-64 — Trigger: the owner approves Change 2 on its stated reason. Consequence: S35 may be neither built nor moot, and the spec would still say B21 is built. Evidence: `reproduced` by `git grep`/code path, new in this work. Two parts. (a) The premise that `amc_readiness.py` goes entirely is not stated in the spec. Phase `minors-fixed` (spec.md:119) says only that "the deferral machinery is gone". `amc_readiness.py` holds `known_issue`, which `amc_check.py:496` calls in the `issues` check for owner-accepted known-issue lines. Owner-accepted lines survive release 3 (spec.md:158-161, 319-320). If `known_issue` stays, a residue of the module survives and S35's premise fails. The plan's own S35 text assumes the whole module goes. (b) The sentence says phases `unused-code`, `minors-fixed` and `reviewer-and-deliverables` "remove `amc_readiness.py`", but `unused-code` removes only `_saved_review_json` and parts of the module. — Change: (a) word the S35 half as conditional, e.g. "S35 is dropped because phase `minors-fixed` removes `amc_readiness.py`", and have the plan confirm `known_issue` goes with it or say where it goes. (b) Name the phases per item: `unused-code` removes `_saved_review_json`; `minors-fixed` removes the module's checks; `reviewer-and-deliverables` removes `Lifecycle.decision`'s callers.
G1-2 [minor] docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md:62-64 — Trigger: Change 2 approved. Consequence: phase `unused-code` as the spec words it, "leftovers of removed features (B21) … are done" (spec.md:117), is not literally met at its merge. S35 is unbuilt, and four of S22's six sites remain until phases 3 and 4 (`_bound_review_record`, `_saved`, `_review`, `Lifecycle.decision`). If the owner reads the phase line strictly, Change 2 changes what the phase delivers, which RULE-16 sends back through the spec stage. Neither this proposal nor the plan's "Decisions for the owner" says which reading the owner is approving. Evidence: code path (spec.md:117 against the plan's "S22 and S35"). Origin: new in this work. — Change: add one sentence to Change 2's proposed text, e.g. "Phase `unused-code`'s 'B21 done' then means S10-S12 built, and S22 and S35 moot by the end of release 3." Also add to the plan's Change 2 decision that approving it is the owner's reading that the phase line stays true; if the owner reads the line strictly, Change 2 goes to the spec stage.

## User decision

2026-11-22. Before the fix was written the owner was asked about round 1's Change 2, twice. Both questions, their options and both answers are kept word for word in `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T203939Z-plan-phase-1-two-tidy-ups-first-answer.md` and `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T204539Z-plan-phase-1-two-tidy-ups-second-answer.md`. The answers: "I don't understand the issue of just proceeding as planned", then "Are you sure it gets deleted, I didn't want to be stuck with leftover code because something was misinterpreted". Neither picks an option. The session was not sure the code is deleted, so no change to the approved spec is approved for S22 and S35: round 1's Change 2 is withdrawn and the plan builds both in this phase, as the spec stands.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-22): G1-1 and G1-2 are reported resolved, by the withdrawal of round 1's Change 2. The changes are renumbered: round 1's Change 1 is Change 1, its Change 3 is Change 2, its Change 4 is Change 3. One new minor note, G2-1: it goes to a fresh writer and is fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. The writer is also told what release 2's procedure does with a proposal: a writer applies every change at the plan's approval (`stage-common.md` → "Changes to approved documents", step 3), so no change can be left for a brief.

Recheck of round 2, `phase-1/spec-change`. Both given notes are resolved, and I raise one new minor note.

I read only the diff and the files your task named. I also read the plan's headings and its "What release 2 reads" bullet on `docs/BACKLOG.md`, and `tools/backlog.py` `_check_touches`.

- **G1-1 and G1-2.** The diff withdraws the old Change 2. The proposal no longer says S22 and S35 are dropped, and it no longer lists phases as removing `amc_readiness.py`. The plan builds both (see its "Decisions for the owner" and "S22 and S35"), so the phase line's "B21 done" stays true and the spec's Decisions need no wording about S22 and S35.
- **Check 1.** The current text of Change 1 matches `spec.md:221-226` (Decisions, "Rule ids") word for word. The current text of Change 2 (the "demo tools" row) and of Change 3 (the "deferral machinery" row) match `docs/GLOSSARY.md:18` and `docs/GLOSSARY.md:17` word for word.
- **Check 2.** No change touches the spec's goals, non-goals or phases.
- **Check 3, glossaries.** Change 1's proposed text is consistent with the rest of the spec. Change 3's proposed text, with the `readiness` check living in `amc_check.py`, is true after the merge and does not contradict the phase `minors-fixed` line. I did not read the two plugin glossaries again. Neither change adds or redefines a term they define, and the proposals use the project glossary's own rows.
- **Check 3, Change 1's widening.** The stated reason holds. `tools/backlog.py` `_check_touches` runs on every entry, done ones included. For a done entry it also resolves sections at the parent of its first commit. The plan records a simulation: done B3 fails on `_answered`, `_in_history` and `_line_in`, which are absent at cd4f0a9b, and done B4 is unaffected. The Change 1 Why cites the plan sections "Notes for the brief writers" and "S22 and S35", and both exist.
- **Check 4.** Nothing in the proposal refers to the withdrawn change or the old numbering. The plan's Change 1 to 3 labels match the new numbering. Change 3's text rests on phase 1's own S35 merge, which the approved spec states, not on a later phase.
- **Check 3, who applies Change 3 and when.** The wording for Change 3 is unambiguous: brief 6 applies it, in the commit that deletes the module, and no earlier. The plan says the same (its "Decisions for the owner" and "Notes for the brief writers", and the briefs table row for brief 6). That ambiguity sits in Changes 1 and 2, covered in G2-1.

notes:
G1-1 [minor] resolved
G1-2 [minor] resolved
G2-1 [minor] docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md:8-51 — Trigger: the owner approves and a writer applies the proposal at the plan's approval, as the file header says ("applied only on approval"). Consequence: only Change 3 states when it is applied. Changes 1 and 2 carry no "When", so the writer cannot tell from the proposal which changes to apply now and which to leave for a brief. Change 2 is the one at risk. The plan (its "Decisions for the owner" and the briefs table) has brief 1 delete the "demo tools" row, so a writer applying it at approval and brief 1 both act on one row. Brief 1 then finds the row already gone. Evidence: code path (the proposal's three Change headers against the plan's "Decisions for the owner"). Origin: new in this work, since the revision added "When" to Change 3 only. The plan also does not say who edits `spec.md` for Change 1; it names only the brief edits to `docs/BACKLOG.md`. — What to change: add a "When" line to Change 1 (applied at approval, in `spec.md`) and to Change 2 (left for brief 1, as the plan says). Alternatively, add a header sentence naming the one change applied at approval and the two left for briefs, and make the plan's decision bullets match.

read: docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md, diff, docs/deliverables/d0001-release-3-cleanup/spec.md, docs/GLOSSARY.md, tools/backlog.py, docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, docs/BACKLOG.md

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, revision: draft
- Disposition (orchestrator, 2026-11-22): pass. G2-1 is reported settled and no new note is raised; no note of this subject is open, deferred or accepted. The fix differs from the note's suggestion: every change is applied at the plan's approval, as release 2 does, and none is left for a brief; the "demo tools" row is reworded without its two file paths, not deleted, and the "deferral machinery" row no longer names a file.

G2-1 [minor] is settled by the diff, and I found no new note.

What I verified:
- Release 2 rule: `~/Projects/amc-release/common/reference/stage-common.md` lines 486-494 say a writer puts each proposed text in place of its current text on the plan's approval, and the approval commit takes those documents. All three changes are therefore applied at approval, and none can be left to a brief. The new header and the three "When" lines say so.
- Check 1, current texts:
  - Change 1's current text is word for word in `~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md`, `## Decisions`, "Rule ids" (lines 220-226).
  - Change 2's current text matches `~/Projects/amc/docs/GLOSSARY.md` line 18.
  - Change 3's current text matches `~/Projects/amc/docs/GLOSSARY.md` line 17.
- Check 2, goals, non-goals and phases: all three changes touch only Decisions or a glossary row, so none alters them. `spec.md` line 117, the phase line, is unchanged and still uses the term "demo tools".
- Check 3, proposed texts:
  - Change 1 adds a statement that phase `unused-code` comes before `charter`'s plan stop. The phase order at `spec.md` lines 115-116 confirms that. It rests on nothing a later phase must do.
  - Change 2's row names no file. It is true before and after brief 1 and keeps the term defined (RULE-14), as the phase line needs. `spec.md` line 198 speaks of release 2's charter and plugin glossaries, not `docs/GLOSSARY.md`, so nothing contradicts it.
  - Change 3's text names no file, so it is true before and after brief 6. It lists "the `readiness` command and its code", which `spec.md` line 119 (phase `minors-fixed`) removes only later. That does not affect whether it is true at approval.
- Check 4, self-contained proposal: the header, each change's document and section, the current text and the proposed text are enough for a writer to apply every change without reading the plan.
- Check 5, the plan agrees with the proposal (`~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md`):
  - Line 135 says Change 3 is applied at approval, "not by brief 6".
  - Line 155 says the "demo tools" row is "not brief 1's: Change 2 sets it at the plan's approval".
  - Line 209 says the proposal is applied at the plan's approval.
  - Lines 220-235 say approval applies Changes 1 to 3, each "true from then to the merge".
  - Line 132 says brief 6 re-points Touches lines "as Change 1 allows", so no brief applies a change.

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations
- Disposition (orchestrator, 2026-11-22): pass, no note; no note of this subject is open, deferred or accepted. The risk mitigations split the plan's brief 6 in two, so the brief that deletes `common/scripts/amc_readiness.py` is now brief 7; only that number changed here, in Change 3's "Why".

The diff changes only the two "brief 6" mentions in Change 3's "Why" (lines 70 and 72), now "brief 7". No current or proposed text differs from the committed revision.

- Check 1: the diff has exactly those two changed lines, both in Change 3's "Why".
- Check 2: brief 7 is the right number. The plan's "Brief 7, S35" section says `amc_readiness.py` "moves into `amc_check.py` and is deleted". Its closing table also gives S35 as brief 7 and S22 as brief 6.
- Check 3: no other line is made untrue by the split. The other brief mentions in the proposal (lines 10, 19, 20, 29, 40-43, 52, 53, 73) either name brief 1, name no specific brief, or cite the plan section "S22 and S35", which still exists.

pass

## User decision

2026-11-22. Before the plan's stop the owner asked, in chat, that release 3 remove all demo logic, and answered one question on its scope: "Oh and yes, let's remove all demo logic, including those 3 bullets you sent", and, of the three notes that cite a past demo run as the incident behind a rule, "Keep those three notes". Both are kept word for word, with the session's messages they answer, in `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T224735Z-plan-phase-1-steering-remove-all-demo-logic.md` and `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T224735Z-plan-phase-1-demo-incident-notes-stay.md`. Change 4 is the draft of the change to the approved spec that this calls for.

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits (the owner's two answers above)
- Disposition (orchestrator, 2026-11-22): no blocking note. All four minor notes, G5-1 to G5-4, go to a fresh writer and are fixed now, none deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. On G5-1 the session read the scout's line itself: it says "never the project's `archive/` folder: records of an earlier run would mislead you", names no demo, and was not among the pieces the owner was shown or chose; so the writer is told to take it out of what goes, and the owner is told. On G5-4: the checker confirms that no phase's line covers deleting `common/demo/rough-idea.md`; a change to a phase's wording cannot be proposed here, so the owner is told at the plan's stop how that piece gets a phase. The checker says what it could not verify.

Recheck of `phase-1/spec-change`, gate round 5. Change 4 is applicable and consistent with the spec, with four minor notes. No note was open going in.

**Verified (by reading and grep, not on trust):**
- **Check 1.** Both current texts of Change 4 are word for word in `spec.md`: "Demo tools removed" at lines 234-236 and the last two lines of "Lean charter" at 198-199. They are two separate Current/Proposed pairs, each labelled, so a writer can apply them without ambiguity. The decision-record paths exist, and the "Decisions →" headings Change 4 cites (The test for what stays, Records, Finished entries, Kept as they are) exist. The header "three" to "four" is correct.
- **Check 2.**
  - `unused-code` line 117 covers the two scripts and their tests "and every line naming them". The guide lines (`AGENTS.md:23,146`, `claude/AGENTS.md:37,53,54,180,197,198,311`) and `claude/tests/test_host_layer.py:215` are covered by that wording.
  - `charter`'s line (lean charter in the owner's wording; both plugin glossaries fixed to match) covers dropping RULE-26, the RULE-18 clause, the v1 demo run and the `common/GLOSSARY.md:21` entry.
  - `backlog-and-records`: B8 has `Status: done`, so it is a finished entry that goes. Its line 343 is inside B8.
  - `procedures`: see G5-1.
  - The writer is right that `common/demo/rough-idea.md` fits no phase line. Saying it goes "only once a phases change gives it a phase" does not itself change goals, non-goals or phases. See G5-4 for its effect.
- **Check 3.** The charter hits (`common/CHARTER.md:176,315,378,380`) are placed under `charter`.
  - Placed under a phase: `host-claude.md:354`, `amc-scout.md:26`, `common/GLOSSARY.md:21`, `claude/demo/*`, `claude/tests/test_restart.py`, `claude/tests/test_audit.py`, `BACKLOG.md:343`.
  - `BACKLOG.md:909` is a Touches line naming `test_restart.py`. I judged it covered by "every line naming them" and removed anyway with Touches in `backlog-and-records`.
  - The codex hits are exempted or handed off.
    - Handed off: `codex/demo/permissions.toml`, `amc_package.py:12`, `README.md:33`, `host-codex.md:546,551`. Line 546 sits under "Project files (RULE-35)" and line 551 is likely in the same section; the section it sits in was not confirmed, and those lines are also not named in the plan's decisions.
    - Exempted: `host-codex.md:132` (under "Subagent"), `host-codex.md:215` (under "Review lap"), `README.md:185-186` (under "Qualification and later work"), `README.md:204` (under "Native images and visual checks"), `visuals.md:88,110` (under "Generate or edit" and "Browser and screenshot checks"), `test_evidence.py:1`.
  - Kept or exempt: `BACKLOG.md:1089` is B31's "Your words" quote, which is exempt. `claude/AGENTS.md:79` is the `demo-restart/` folder name, exempt. The three kept notes are `claude/AGENTS.md:127`, `claude/AGENTS.md:215` and `common/reference/stages/intake.md:51`.
  - Not about the demo, no hits found: `PROPOSALS`, `KNOWN-ISSUES`, `templates`, `claude/CHARTER.md`, `claude/GLOSSARY.md`.
- **Check 4.** The charter passages that treat the demo project as part of AMC are exactly RULE-18's clause, RULE-26 and `## v1 is done when`, and Change 4 names all three. The wording about the lean charter ("names no demo tool, demo project or demo run") is consistent with the spec's "Lean charter" entry, which already says the v1 sections go. `claude/CHARTER.md` has none. "Both plugin glossaries follow" is vacuous for `claude/GLOSSARY.md`, which has no demo entry, but harmless.
- **Check 5.** `spec.md` mentions the demo only at lines 117, 198 and 234-236. Line 117 ("demo tools are removed with their tests and every line naming them") still holds, and nothing depends on the dropped "next demo run" sentence.
- **Check 6.** What Change 4 says of Codex goes no further than a handoff may ask. The `amc_package.py` claim is true in substance: `SHARED_FILES` at line 14 lists `demo/rough-idea.md`, line 12 packages `demo/permissions.toml`, and a missing input raises. The line cite is off, see G5-3.
- **Check 7.** The spec is 322 lines now. Change 4 replaces 3 lines with about 35 and 2 with 4, so about 357 with Change 4 alone. I did not total Changes 1 to 3. The writer's 365 is plausible and under the 400 cap.
- **The plan.** Its "Decisions for the owner at this plan's stop" describes Change 4 as the proposal does, including the rough idea needing a phases change.

**Could not verify:** whether runs 2, 3 and 6 in the lines named in G5-2 are demo runs. I also did not total Changes 1 to 3's effect on spec length.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md, ~/Projects/amc/common/CHARTER.md, ~/Projects/amc/claude/CHARTER.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, diff

notes:
G5-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md:88-101 — The "Why" says each part goes in a phase whose `## Phases` line "already does that work". That is not so for `procedures` (spec line 122), which names `host-claude.md` and `stage-common.md` splitting (B29), B32, B27 (T-fixes unrelated to the demo), the barrier sentences, setup steps and the guides. Evidence: `code path`, new in this work. Removing "the demo's `archive/**`" from `claude/reference/host-claude.md:354` could ride on the B29 rewrite. Editing `claude/agents/amc-scout.md:26` is in no `procedures` item; it relies on "the text clean-up every procedure gets", which Decisions → "Kept as they are" applies to the stage-end dialog, risk check and design step. As worded, placing the scout edit there adds to what `procedures` delivers, which a proposal may not do. — Say plainly in the Why and the `procedures` bullet that the phase line does not name these two edits, which ride on the text clean-up of the files it rewrites, or put them to the owner at the plan stop. Do not claim the line covers them.

G5-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md:105-110 — The rule keeps "a note citing a past demo run as the incident behind a rule" and then says "the three are" two in `claude/AGENTS.md` and one in `intake.md`. `claude/AGENTS.md:227` ("run 4: 5 refusals of `archive`; run 3: 4") is a note citing run 4, which line 215 calls a demo run, as the incident behind the Deny-rules fact. It fits the rule but is not one of the three, and it uses no whole word "demo", so Change 4 neither places nor exempts it. The same goes for `claude/AGENTS.md:188,194` (run 2; whether it is a demo run is unverified) and `claude/AGENTS.md:213`, which cites run 3. Consequence: a brief writer or checker cannot tell whether these go, and the "three" count contradicts the rule. Evidence: `code path` (grep of `claude/AGENTS.md`), new in this work. — Name these lines as kept or as removed, or reword so the count does not claim "three" for what the rule keeps.

G5-3 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md:140-141 — The citation `codex/scripts/amc_package.py:14, 27-28` for "refuses a missing input" is off by one. Line 14 is `SHARED_FILES`. Line 27 is the "escapes its root" raise, and the refusal `if not path.is_file()` / `raise ValueError('Missing runtime input…')` is at lines 28-29 (grep-verified). A reader following 27-28 lands on a different error. Evidence: `code path`, new in this work. — Change to `:14, 28-29`.

G5-4 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md:99-100,134-139 — The proposed entry opens "Everything that treats the demo project as part of AMC goes". Its rough-idea bullet then says `common/demo/rough-idea.md` goes only once a phases change gives it a phase, and nothing in the spec or the plan names a route or owner for that change beyond "a phases change". The owner's chosen option lists the rough-idea file among what goes. Until a phases change, `common/demo/rough-idea.md` stays after release 3, against both this entry's first sentence and the Goals ("what fails it is removed"). Evidence: `code path`, new in this work. — Qualify the first sentence ("except `common/demo/rough-idea.md`, which waits for a phases change") so the entry does not contradict itself, and have the plan's stop question offer that phases change as an explicit option.

## Round 6 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: user's edits (the owner's two answers above)
- Disposition (orchestrator, 2026-11-22): no blocking note. G5-1 to G5-4 are reported resolved. Two new minor notes, G6-1 and G6-2, go to a fresh writer and are fixed now, neither deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. That is this revision's second send-back of two; if the next round leaves a note open, the owner is asked how to go on. The checker counts the spec at 381 lines with all four changes applied, under its cap of 400, and says what it did not verify.

Of the four open notes, G5-1 to G5-4 are resolved by the diff. I raise two new minor notes.

Open notes
- G5-1: The scout's line (`claude/agents/amc-scout.md:26`) names no demo and is worded as a general guard. The proposal now lists it as not demo logic and decides nothing more about it. The host-file example at `claude/reference/host-claude.md:354` is said plainly to be in no `## Phases` line. It rides on phase `procedures`' rewrite of that file (B29). The same file's "Denied paths" bullet says the session reads the denied paths from `.claude/settings.json`, so the example drives no behaviour. The spec's wording, "B29 is built with its text moved and its behaviour unchanged" (spec line 245), allows this. The proposal no longer claims the phase line covers it.
- G5-2: The rule now decides, not a count. The three notes the owner was shown are named as such. The other notes citing a numbered run are kept and listed, with the search used. I ran that search. Every hit is a kept note or goes with a deleted file or section, except the lines in G6-1.
- G5-3: The citation is now `codex/scripts/amc_package.py:14, 28-29`. I checked it: line 14 is `SHARED_FILES`, and lines 28-29 are `if not path.is_file()` and `raise ValueError('Missing runtime input…')`.
- G5-4: The first sentence now carries the qualifier, and the rough-idea bullet agrees with it. The route is `amc:spec <the change>`, the owner's command to give between phases. That matches `~/Projects/amc-release/common/reference/stage-common.md` lines 470-473: a change to goals, non-goals or phases goes back through `amc:spec`. Nothing assigns the command to the session or a brief. The bullet now says Codex's change must first stop packaging the file.

Extra checks
1. Both current texts of Change 4 are word for word in `~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md` (lines 234 and 198). Change 1's current text is also still there. I checked this by script over the proposal's code blocks. The diff touches only Change 4 and its "Why".
2. No goal, non-goal or phase line changes in wording or in effect. The scout statement is a fact about that line, and the proposal decides nothing more.
3. I read intake.md:51 and `claude/AGENTS.md` lines 127, 179, 188, 194, 213, 215 and 227. They are notes citing a run as evidence, not demo-as-part-of-AMC text. The line numbers for the further files match: `amc-designer.md` 33-36, `amc_host.py:130`, `amc_check.py:73-74` and 452, `test_usage.py:254`, and `test_amc_check.py:113` and 1000.
4. The rough-idea piece checks out. `SHARED_FILES` at `amc_package.py:14` includes `demo/rough-idea.md`.
5. Applying Change 4's replacements by script gives a spec of 381 lines, under the 400 cap.
6. A writer can apply every change from the proposal alone, each as a current-text to proposed-text swap.
7. The plan's decisions (`plan.md` lines 223-227) describe the rough-idea part as the proposal does. They say it waits for `amc:spec` between phases, and refusing Change 4 means only the two tools go. They omit the host-file exception (G6-2).

Not verified: whether `host-claude.md:354` sits under the "Project files" heading. The proposal names that heading, and I did not read the heading lines.

read: diff

notes:
G5-1 [minor] resolved
G5-2 [minor] resolved
G5-3 [minor] resolved
G5-4 [minor] resolved
G6-1 [minor] docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md:132-139 — The search the text gives also hits `claude/AGENTS.md:198` ("Audit check. On run 2, `audit.py` per-role totals…"), `claude/tests/test_audit.py:227`, and `claude/tests/test_restart.py:138,231`. The proposal neither keeps nor places these hits. Trigger: a brief writer or checker reading "the same rule keeps the others citing a numbered run" with the search finds line 198 citing "run 2". The plan's brief 1 (`plan.md:150`) removes that bullet because it names `audit.py`. Consequence: the writer cannot tell whether to keep it. Evidence: `code path` (the grep over `claude/AGENTS.md` and `claude/tests`). Origin: new in this work (the fix added the search). — Add one clause: the hits that name the deleted tools or their tests (the "Audit check" bullet and the two deleted test files) go with them under `unused-code`, not as kept notes.
G6-2 [minor] docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:223-227 — The plan's description of Change 4 for the owner says "each part placed by phase in the proposal". It does not say that the host-file example "(the demo's `archive/**`)" is in no phase's line and rides on phase `procedures`' B29 rewrite, as the proposal's "Why" now says. Trigger: the owner approves from the plan alone. Consequence: the owner approves an edit in no `## Phases` line without being told. Evidence: `code path` (comparing the two files). Origin: new in this work. — Add that exception, in a clause, to the Change 4 bullet.

## Round 7 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, revision: user's edits (the owner's two answers above)
- Disposition (orchestrator, 2026-11-22): pass. G6-1 is reported resolved, and G6-2, which was about the plan, is reported settled on the plan's side (round 12 of `phase-1/plan`); no new note is raised, and no note of this subject is open, deferred or accepted. The checker counts the spec at 384 lines with all four changes applied, under its cap of 400, and says it did not re-read the current texts of Changes 1 and 3, which this diff does not touch.

Recheck of round 7: all clear. G6-1 is resolved, and G6-2 is still consistent with the proposal.

I ran `git diff 4ebcc683` on the proposal and read the changed lines in full. The only change is the new clause after the list of kept notes in Change 4's proposed text (lines 141-144), plus the matching plan edits.

1. **Search hits.** I ran the search as the text gives it, over the five paths it names (`claude/AGENTS.md`, `AGENTS.md`, `CLAUDE.md`, `common/reference`, and the rest of `claude/` and `common/`). Every hit is either a kept note the text names or covered by the new clause. No hit is neither.
   - Kept notes in `claude/AGENTS.md`: lines 127 (the demo run 2 note the owner was shown), 179, 188, 194 (the "Checked 2026-11-03" block), 213 ("Shell variables", run 3), 215 (the 2026-11-05 block) and 227 ("Deny rules").
   - Kept note in `common/reference/stages/intake.md`: line 51.
   - Kept notes elsewhere: `claude/agents/amc-designer.md` lines 33, 34 and 36, `claude/scripts/amc_host.py:130`, `common/scripts/amc_check.py` lines 73, 74 and 452, `claude/tests/test_usage.py:254`, and `common/tests/test_amc_check.py` lines 113 and 1000.
   - Covered by the new clause: `claude/AGENTS.md:198` (the "Audit check" bullet), `claude/tests/test_audit.py:227`, and `claude/tests/test_restart.py` lines 138 and 231.
   - My count of 18 kept hits counts designer lines 33, 34 and 36 separately. The writer counted 13 kept notes plus 4 covered, as stated in your task; I did not try to reconcile the two counts.

2. **Block at `claude/AGENTS.md:179-180`.** A brief writer is not left in doubt. The proposal's rule keeps the block's opening note, "runs 1 and 2's transcripts". Line 180's "for `demo/audit.py`" is not a search hit, so the new clause neither covers it nor contradicts it. The plan's note for brief 1 names exactly what goes in that block: "for `demo/audit.py`" in the opening line, the `restart.py` clause of "Cleanup" and the "Audit check" bullet. The proposal names the "Audit check" bullet in the clause, and the plan names it too. Both agree.

3. **Current texts.** The diff touches only proposed text. "Demo tools removed" (`spec.md:234-236`) and "Lean charter" (`spec.md:198-199`) are still word for word as the proposal quotes them. The current "demo tools" row in `docs/GLOSSARY.md:19` is also unchanged. I did not re-read the quoted current texts of Changes 1 and 3.

4. **"Why" and `procedures` bullet.** Both still say the host-file example is in no `## Phases` line and rides on phase `procedures`' B29 rewrite (proposal lines 96-98 and 158-163). The plan's Change 4 bullet (`plan.md:223-227`) now carries the same exception, so G6-2's side agrees with the proposal.

5. **Cap.** `spec.md` is 322 lines now. Change 4 adds a net 60 lines for the "Demo logic removed" bullet (63 lines of proposed text against 3 current) and 2 for the "Lean charter" lines, so the total is 384, within the 400 cap. That matches round 6's 381 plus the 3 lines this fix added.

read: diff, docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md, docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, docs/deliverables/d0001-release-3-cleanup/spec.md, docs/GLOSSARY.md, claude/AGENTS.md

pass
