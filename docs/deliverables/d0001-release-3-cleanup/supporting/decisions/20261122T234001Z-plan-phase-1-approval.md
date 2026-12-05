---
type: log
summary: plan-phase-1-approval: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Approve the plan for phase 1, "unused-code" (`docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md`), with its four changes to the spec and the glossary, or request changes?

**Readiness.** Codex's review used 3 of 5 laps; no extra lap was asked for. Every verdict was "ready", the last with nothing open, and the review gate is complete (effective readiness: ready). The revision put to you is the one lap 3 read: nothing changed after it, so every fix, and every change made on your words in this stage, was reviewed by Codex and not only passed by the checker. Nothing was deferred and nothing was accepted; the known issues list is unchanged.

**Reviewer's verdicts.**
- Lap 1: ready. One minor finding: the fifth brief stops the check script accepting six older fields in saved review rows, but left the procedure text that promises those fields stay valid. Fixed.
- Lap 2: ready. That fix reported resolved. One new minor finding: the same brief's leftover search forbade the old field names everywhere, the one test row that must keep them to prove an old-shape row is refused included. Fixed.
- Lap 3: ready, no finding. It read that fix and everything else changed since lap 2. Release 2 alone would not have required laps 2 and 3; they ran on the same reading of your intake answer as in the spec's review, that every fix gets another lap while laps remain.

**Checker notes.** The plan's gate ran twelve rounds: two blocking and seven minor notes, all fixed and rechecked. The gate of its spec-change proposal ran seven rounds: nine minor notes, all fixed. The risk report's gate ran two rounds: five minor notes, fixed. None is open. Minor notes were fixed, not deferred, by your standing answer at intake. The checkers ran no test suite; they checked the plan's claims by searching and reading the code.

**What you already decided in this stage, recorded word for word.**
- The two merges of the "leftovers of removed features" entry are built in this phase, as the spec says ("I don't understand the issue of just proceeding as planned"; "Are you sure it gets deleted, I didn't want to be stuck with leftover code because something was misinterpreted").
- The build stops after every wave ("For codex let's do a stop after every wave"). The settings file already says so.
- The first two changes below are fine.
- All demo logic goes, and the notes that cite a past run as the reason behind a rule stay ("Oh and yes, let's remove all demo logic, including those 3 bullets you sent"; "Keep those three notes").

**The four changes to approved documents, applied together when you approve.**
1. The spec, its decisions, "Rule ids". Now: how backlog pointers are kept valid is open until the charter phase's plan. Proposed: adds that this phase, which comes before that stop, drops or re-points a pointer in the brief that deletes or moves the code it names.
2. The project glossary, "demo tools". Now: names the two script files. Proposed: "The Claude edition's two demo scripts, which archive a demo run and split its tokens. Removed in release 3", with no paths.
3. The project glossary, "deferral machinery". Now: "the readiness check (`amc_readiness.py`, `readiness`)". Proposed: "the readiness check (the `readiness` command and its code)".
4. The spec, its decisions: "Demo tools removed" becomes "Demo logic removed", and the last two lines of the lean-charter entry follow. Now: only the two scripts go, and the entry speaks of the next demo run. Proposed: everything that treats the demo project as part of AMC goes, each piece in a named phase: the two scripts in this phase; the charter's demo rule, its "done when a demo run" wording and the plugin glossary's entry in the charter phase, in the wording you approve there; the host file's demo example with that file's rewrite in the procedures phase, which no phase's line names; Codex's demo profile by Codex, in step. The notes that cite a past run stay, and so does the scout's guard against reading a project's archive folder, which names no demo. One piece waits: see "For your word".
To refuse one of them, choose "No, keep planning" and say which.

**Risk mitigations applied to the plan (you may drop any).** The risk report has no high answer, two medium and three low. Both medium answers were applied in full; the low answers' mitigations are not applied.
- Size and time (medium). Evidence: folding the readiness script (269 lines) into the check script (1,759 lines) while also merging the file-reading helpers was the largest brief. Change: it is split into two briefs in two waves, and every brief that removes code ends with a search for each removed name, whose expected result the plan lists.
- Shared resources (medium). Evidence: the build did not pause after the first wave, and starting the second wave before Codex's change breaks one of Codex's tests. Change: the Codex handoff states the conditions for starting the second wave; the stop after every wave was recommended, and you chose it.

**Consequences to know; nothing is deferred.**
- Once the fifth brief is merged, this repository's own known-issues check refuses a new or edited known-issue line that points at a saved review record in the old shape. 27 saved records are in that shape, and 56 of the 64 known-issue lines point at one. Nothing in this phase adds or edits such a line, and the phase's closeout check is release 2's, which still accepts them. It follows from the spec's decision that old record shapes go.
- After the first wave you get the wave stop. Continue only once Codex's change is committed and its suite passes: the handoff file tells Codex what to change and gives it one search per item to report.

**For your word.**
- The demo rough-idea file. Removing it needs a phase's wording changed, which only the spec command does, and Codex's packaging copies the file by name, so Codex must stop listing it first. Nothing in this phase depends on it. If you want it gone in this release, say so between phases and I give you the exact `/amc:spec` line.
- Whether the stop after every wave stays for later phases: asked at this phase's merge.
- Still open from the spec stage: one line for the AMC notes file (the spec stage asks for intake's exact check commands, which intake never asks for). I have not added it.

**One correction to the brief below.** Its part 9 says the next stage is the build. The next stage writes the seven briefs; the build follows it. The only stops before the merge are the ones after each wave.

**The approval brief, word for word.**

APPROVAL BRIEF: phase 1 plan (`unused-code`), deliverable d0001, Release 3

1. WHAT PHASE 1 DELIVERS
- Removes unused script code (backlog B20), builds leftovers-of-removed-features (B21) and closes the bypass in `review` (B23), and deletes the two demo tools with their tests and every line naming them.
- 7 briefs in 5 waves, one Codex handoff after wave 1. Each brief that removes code ends with a leftover check.
Source: plan `## Approach`, `## Waves`.

2. THE WORK APPROVED (build order)
Wave 1 (parallel, no shared file):
- Brief 1, Remove the demo tools: deletes `claude/demo/restart.py`, `audit.py` and their two tests; rewords the lines naming them in `claude/AGENTS.md`, `AGENTS.md`, `claude/tests/test_host_layer.py`; drops four backlog Touches items so `backlog.py check` passes.
- Brief 2, Write Codex handoff 1 and add the readiness names it gives Codex: adds `readiness_adoption` and `POLICY_PATH` to `common/scripts/amc_check.py` (with a test in `common/tests/test_readiness.py`) and writes `phase-1/codex-handoff-1.md`. Removes nothing.
CODEX HANDOFF 1 (after wave 1, before wave 2). Codex starts once briefs 1 and 2 are merged to the phase branch, nothing is building and `git status` is clean. Codex is asked to change, in `codex/`:
- read the status `review_policy` key another way (S6);
- stop using `REVIEW_ROOT` in a test (S7);
- change the test that writes a saved sidecar with the old scope fields (S11);
- change the triage row with older fields (S12);
- call `check.readiness_adoption` and `check.POLICY_PATH` instead of `check.readiness_policy` (S35);
- remove `deliverables` from its guide's command list (`codex/README.md`);
- optionally, the three review options its tests set to `None`.
Wave 2 starts only when Codex's change is committed with a message giving each search and its result, `git status` is clean, and the Codex suite passes with `TMPDIR` under `~/Projects/amc-probes/`.
Wave 2 (parallel):
- Brief 3, Remove unused host code (S8, S9, S15): the host's `cli_version` meta, hidden usage path options, `resolve_deliverable_boundary`. Files: `claude/scripts/amc_host.py`, `claude/tests/test_usage.py`, `test_takeover.py`, `test_host_layer.py`, `claude/reference/host-claude.md`, `claude/AGENTS.md`.
- Brief 4, Close the review bypass and drop unused options (S4, S1, S2, S3, S11, S13): `review` always runs admission; drops the `deliverables` subcommand, `context --deliverable`, three `review` options, old scope keys; rewords the "pre-v1" text. Files: `amc_check.py`, `test_amc_check.py`, `readiness.md`.
Wave 3, Brief 5, Remove readiness and status leftovers (S6, S7, S10, S12): status key, `REVIEW_ROOT`, settlements reading, older triage fields. Files: `amc_check.py`, `amc_readiness.py`, `amc_context.py`, `test_readiness.py`, `test_amc_check.py`, `readiness.md`.
Wave 4, Brief 6, Merge the committed checks into one (S22): one `committed()` function for four sites, no behaviour change. Same files as brief 5 plus `test_deliverables.py`, `claude/tests/test_takeover.py`.
Wave 5, Brief 7, Merge the readiness module into the check script (S35): `amc_readiness.py` moved into `amc_check.py` and deleted; re-points B3, B20, B21, B22 Touches lines. Files: `amc_check.py`, `amc_readiness.py`, `test_readiness.py`, `test_amc_check.py`, `test_deliverables.py`, `test_host_layer.py`, `docs/BACKLOG.md`.
Source: plan `## Briefs`, `## Waves`, `### Codex handoff 1`, "Notes for the brief writers".

3. IMPORTANT DECISIONS
- Leftover check: the builder's last step after the suites. `git grep -n` of each removed or renamed name over `common`, `claude`, `codex`, `tools`, root guides, `docs/` less records returns only what the plan's table keeps. Another hit in the brief's files is removed; any other, `codex/` included, is a blocker and is never edited. Brief 2 removes nothing, so has none.
- Briefs 4, 5 and 7 first run, read-only, the handoff searches for their items (4: S11; 5: S6, S7, S12; 7: S35). A hit the plan does not allow means the brief builds nothing and reports a blocker.
- Tests: some change and none is weakened, skipped or deleted except one that exists only for removed code (the spec's rule). Changed: ReviewCommand moves to `GitRepo` plus `adopt()`; the 13-field triage fixtures become small rows; the test of the removed 13-field acceptance now asserts the row is refused; settlements and `cli_version` tests follow their code.
- Not in this phase: S7's `("scope",)` line (phase `scripts`, B10); known-issues line and status changes to B20, B21, B23 (phase `backlog-and-records`); `common/demo/rough-idea.md` and the rest of the demo logic (Change 4).
(a) The plan states as its own reading or checked only in part:
- The spec's "B21 done" means S10, S11, S12, S22, S35 built here: the plan's reading. The spec does not say a later phase deletes `amc_readiness.py` whole.
- Line numbers are at 33a2c68c and held by empty `git diff --stat` to two later commits. Codex facts are `git grep` reads. The Codex suite was not run. That it passes at wave 2's start and after each wave is the plan's reasoning.
- "Tests pass unchanged" claims are read from the cited lines. The gate checker ran no suite or backlog simulation and spot-checked line spans only (round 3). It could not verify each brief fits 150 lines (round 5).
- The backlog Touches effects come from the plan's own simulation with `backlog.sections_of`.
- Round 7 of the proposal gate: the checker did not re-read the current texts of Changes 1 and 3.
- In Change 4, whether runs 1, 3 and 6 were demo runs is not stated in the text. Whether Codex's `exclude_archives` is demo logic is left to Codex.
(b) Open for the owner:
- Change 2 option (a) or (b), put at this approval.
- Any refusal of a change, put at this approval.
- Giving `common/demo/rough-idea.md` a phase: open, the owner's `amc:spec <change>` command between phases.
- When `wave` leaves `stops`: the owner's word at the merge.
Decided, not open: S22 and S35 built here (owner's two answers); stop after every wave.
Source: plan `## Approach`, `### What each item removes`, `### Leftover checks`, `### Decisions for the owner at this plan's stop`.

4. THE FOUR PROPOSED CHANGES (all applied in the approval commit)
- Change 1: `spec.md` → `## Decisions`, "Rule ids". Current: Touches handling is left open to phase `charter`. Proposed: adds that phase `unused-code`, which comes before that stop, drops or re-points any Touches item its brief breaks. If refused: the briefs deleting `cmd_deliverables` and `amc_readiness.py` fail `backlog.py check`, so the phase goes back to the spec stage.
- Change 2: `docs/GLOSSARY.md`, "demo tools" row. Current: names `claude/demo/restart.py` and `audit.py`. Proposed: "The Claude edition's two demo scripts…", no paths. Option (a), recommended, is this change. Option (b) withdraws it, and then the unchanged row is the one line outside the records naming the files. If refused: that row stays as is. The plan does not say whether the term is dropped instead; it notes only that without the row the term is undefined.
- Change 3: `docs/GLOSSARY.md`, "deferral machinery" row. Current: "(`amc_readiness.py`, `readiness`)". Proposed: "(the `readiness` command and its code)". If refused: from brief 7's merge the row names a deleted file.
- Change 4: `spec.md` → `## Decisions`, "Demo tools removed" becomes "Demo logic removed", and "Lean charter" ends. Current: only the two tools go. Proposed: all demo logic goes, except notes citing a past demo run as the incident behind a rule. By phase:
  - `unused-code`: the two tools, their tests and lines (unchanged).
  - `charter`: RULE-26, RULE-18's demo clause, the demo run in "v1 is done when", and the "demo project" glossary row.
  - `procedures`: the host-file example "(the demo's `archive/**`)" in `host-claude.md`, riding on its B29 rewrite.
  - `backlog-and-records`: B8's "demo-run test" goes with B8.
  - Codex removes its demo profile at phase `charter`'s handoff.
  - Stay: three notes the owner named ("Keep those three notes") and the other numbered-run notes by the same rule, the `demo-restart/` record folder, B31's quote, `amc-scout.md`'s `archive/` guard.
  - Waits, in no phase: `common/demo/rough-idea.md` and its part of the `claude/AGENTS.md` "Layout" row. They wait for the owner's `amc:spec <change>` command, and Codex must first stop packaging that file.
  - If refused: release 3 removes only the two tools and their lines.
Source: `phase-1-spec-change.md`, Changes 1-4; plan `### Decisions for the owner at this plan's stop`.

5. CHECK COMMANDS
Spec frontmatter `checks`, exactly:
- `python3 -m unittest discover -s common/tests`
- `python3 -m unittest discover -s claude/tests`
- `python3 -m unittest discover -s tools`
- `claude plugin validate claude`
- `python3 tools/backlog.py check`
Briefs add:
- `TMPDIR=~/Projects/amc-probes/<dir>` on the suites.
- Each removing brief's leftover check.
- Brief 7 also runs the duplicate-name check on `amc_check.py` (`def` and constants, `sort | uniq -d` prints nothing).
- Briefs 4, 5 and 7 run their handoff searches first.
Before the merge: the Codex suite runs on the phase branch and its result goes in the merge question. At the closeout: release 2's check `python3 ~/Projects/amc-release/common/scripts/amc_check.py --host ~/Projects/amc-release/claude issues --base main`.
Source: spec frontmatter `checks` and `## Constraints`; plan `### Leftover checks`, `### What release 2 reads`.

6. RISK MITIGATIONS APPLIED (the owner may drop any)
- Size and time (medium). Evidence: the module merge was the biggest brief, over `amc_check.py` (1759 lines), `amc_readiness.py` (269), `amc_context.py` (518) and three test files. Change: split into brief 6 (S22) and brief 7 (S35), plus a leftover check in each removing brief.
- Shared resources (medium). Evidence: with `stops` `[plan, merge]` the build would not pause, and brief 4 would break `codex/tests/test_review_policy.py:268-278`. Change: the handoff and brief 2 state wave 2's start conditions, and the owner chose a stop after every wave; `amc.json` has `stops: [plan, wave, merge]` since 732f2db1.
- Not applied: the three low answers (live content, sandbox, tool facts).
Source: `phase-1/risks.md` §6, §7; commit `d5b14a79`.

7. LIMITATIONS DEFERRED AND RISKS ACCEPTED
- None deferred and none accepted, under `release-readiness-v1` and the owner's standing answer that every minor finding is fixed.
- Disclosed consequence: once brief 5 lands, this repository's own `issues` check refuses a `docs/KNOWN-ISSUES.md` line that is new or edited and whose decision holds an older-field triage row. The plan's counts: 27 committed records with such rows (the session reran this count in gate round 7), 56 of the 64 known-issues lines name one (15 records). It is the spec's decision that old record shapes go. No brief edits such a line. The closeout runs release 2's check, which still accepts them. Phase `backlog-and-records` fixes or puts each remaining line to the owner.
Candidate issues of this stage:
- C4: `readiness.md:103` "pre-v1" would remain after brief 4. Fixed in the plan, now in brief 4.
- C5: the refusal above. Disclosed, no line written, nothing deferred.
- C6: no search showed whether Codex changed its items. Fixed: searches with stated results.
- C7: same gap for `codex/README.md:243`. Fixed: one search in Codex's commit message.
Source: plan S12 row; `supporting/issue-candidates.md` C4-C7.

8. REVIEW COVERAGE
- Laps: 3 of 5 used, each verdict ready.
  - Lap 1, minor: `readiness.md` still promised older triage fields stay valid. Fixed, no longer open at lap 2.
  - Lap 2, minor: brief 5's leftover check forbade the old field names even in the row asserted refused. Fixed, no longer open at lap 3.
  - Lap 3: no finding.
- Lap 3 read the plan at 20f70276 and the proposal at b6a09af4, so the latest revision was reviewed, not only checked. Nothing deferred or accepted.
- Gates: all notes resolved, none open.
  - Plan: 12 rounds, 9 notes (2 blocking, 7 minor), last four rounds pass.
  - Proposal: 7 rounds, 9 minor notes, last round pass.
  - Risk report: 2 rounds, 5 minor notes, fixed.
Source: `supporting/reviews/phase-1/plan/` laps 1-3 `## Outcome`; `supporting/gates/phase-1/*.md`.

9. WHAT APPROVING PERMITS
- Applied at once: the four changes, in the approval commit.
- Next: the build stage, starting with wave 1.
- Later stops that still ask the owner:
  - after every wave (the `wave` stop);
  - Codex's handoff, which Codex builds at the owner's word;
  - the merge, with the Codex suite result.
- The owner's own commands: continue after each wave, once the handoff conditions hold after wave 1; removing `wave` from `stops` at the merge; `amc:spec <change>` to give the demo rough-idea file a phase.
- Approval does not permit: edits under `codex/` by Claude briefs, building B10 or any later phase, or writing `docs/KNOWN-ISSUES.md` lines.
Source: plan `## Waves`, `### Decisions for the owner at this plan's stop`.

**To read the whole documents.** `docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md` (300 lines, status draft) and `docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md` (199 lines), both also shown on the progress page, https://claude.ai/artifact/DBHhpqsK1Egj6HxRxfN6ia.

**How to answer.** Approving applies the four changes to the spec and the glossary, sets the plan to approved and commits it as `plan phase 1: approved by user`; the next command is `/amc:pbbm`, which writes the briefs. To change anything, a dropped mitigation or a refused change included, choose "No, keep planning" and type the change in your own words: it goes to a fresh writer, and this question is asked again.

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** User has approved your plan
