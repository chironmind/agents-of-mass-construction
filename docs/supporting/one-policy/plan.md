---
type: plan
summary: One review policy (group 5 of the map of open work) - a project with no adoption record is asked the policy question before its next stage, and no review lap runs without the record; project-a adopts; then the legacy review path goes from the shared texts, the review templates, the checker agent and the code; one sentence in RULE-12 and in `stage-common.md` names the user's three choices at the lap limit. Written 2026-11-18; reviewed by Codex in three plan laps (ready at lap 3); steps 1 to 7 and the five wordings approved 2026-11-19.
status: approved
---

# One policy (map group 5)

"You" is the maintainer. This is a plan: nothing under "The design" has been made. Step 0
saves this plan and the request for Codex's plan lap 1. Steps 1 to 7 wait for that lap,
which waits for Codex's reset on 2026-11-21 10:22 UTC, and for your approval after it.

## Context

Your answer D2 (2026-11-17): "One policy": fix the two faults that stop `status` under the
new policy, then offer it to project-a and delete the old path. Group 4 fixed the two faults.
This plan is the rest, from two findings of the review of Codex's work:

- **Piece 4 F4.** The charter holds only the new policy. A project that has not adopted it
  is governed by 12 lines in `readiness.md`, while the stage files tell every project the
  new behaviour. On project-a the steps cannot be followed as written.
- **Piece 4 F5.** `main`'s RULE-12 named the user's choices at the lap limit ("accept it as
  is, apply a proposed fix, or run one more lap"). Now it says "concrete choices once".

Outcome: AMC has one set of review rules. A project with no adoption record is asked for
it once, before its next stage. Records made before an adoption keep their meaning.

## What this plan builds on

Group 4's change (seven commits, `03e1d119` to `80bc8c1d`, on `codex/deliverable-plan`,
not pushed). **Codex has not reviewed that change: its lap 4 is queued.** This plan edits
the same functions: `review_admission` as `1ccce183` rewrote it, `effective` and `triage`
as `03e1d119` and `b7118bb8` left them, `_reviews` and `project_status` as `7c60d7c8`
left them, and RULE-36 as `5e713fa9` left it. If lap 4 changes any of them, parts 3 and 4
below are checked again before they are built. Suites today: common 142 and Claude 97
pass; Codex's has 50 known errors until it adapts
(`docs/supporting/readiness-records/codex-handover.md`).

## What is true today

Checked on 2026-11-18 at `80bc8c1d`.

1. **No record means `legacy`.** `policy()` (`common/scripts/amc_readiness.py:41`) returns
   `{'policy': 'legacy', 'adopted': False}` when `docs/supporting/review-policy.md` is
   absent. `effective()` (`:178`) then passes a review gate only on a raw `ready` with no
   open finding. `triage()` (`:104`) refuses: "Policy deferral requires recorded policy
   adoption".
2. **A lap is admitted without a record.** `review_admission` (`amc_check.py:1138`) checks
   the lap number and the limit only. `cmd_review` calls it again before recording (`:814`).
   So a reviewer run can be spent before the triage refuses.
3. **A review recorded before the adoption keeps its raw verdict.** `effective()`
   (`:194` to `:201`): no triage beside it and its lap file older than the adoption commit
   gives `policy: 'legacy'` and the raw gate. `_reviews` and `_stage` (`amc_check.py:1189`,
   `:1278`) then leave that subject out of the policy's gate. This stays.
4. **The policy is asked at intake only** (`stages/intake.md:56` to `:62`), with "retain
   legacy" as its second answer. `readiness.md:15` says an existing project "adopts through
   an explicit owner decision", and no step asks for one. `session.md` "Setup" step 4 runs
   `readiness --root` and does nothing with `adopted: false`.
5. **Where the legacy rules are written:**
   - `common/reference/readiness.md`: "Select the project policy" (`:7` to `:28`) and
     "Legacy projects before adoption" (`:168` to `:179`).
   - `common/reference/stage-common.md`: `:9` to `:12`, `:285`, and "Known issues" `:508`
     to `:515`.
   - `common/reference/session.md`: `:43` to `:45`, `:57` to `:59`.
   - `common/reference/stages/intake.md:56` to `:62`; `stages/spec.md:12` to `:14`.
   - The three review templates (`review-document.md`, `review-briefs.md`,
     `review-change.md`), the same three places in each: the `Project policy:` line, the
     sentence "Under legacy policy retain its earlier severity rule…", and "Under legacy
     assess all open findings."
   - `common/templates/known-issues.md:16`.
   - `claude/agents/amc-checker.md:8` to `:9` and `:59` to `:60`, pinned by
     `claude/tests/test_host_layer.py:182` to `:184`.
   - Glossary: the rows *readiness policy* and *follow-up lap* (one clause each).
6. **The choices at the limit.** RULE-12: "present the remaining blockers and concrete
   choices once". `stage-common.md` "Review lap" step 6 (`:317`): "fix within authorized
   scope, accept the specific risk/change the requirement, or authorize further review".
   Since groups 3 and 4 each of `main`'s three choices has a record: an `accepted` row, a
   `fixed` row reported as not re-reviewed, and an answer under `## User decision` that
   admits one more lap.
7. **The projects.** project-a has no record: branch `amc/phase-4`, stage briefs, eleven review
   subjects, `phase-4/briefs` at lap 1 "not ready" (stopped by the usage gate). All its
   known-issues lines link to owner-decision records. project-p has no record: stage done,
   so its next command is an intake. AMC's own repository has adopted.
8. **Two other meanings of "legacy" are not this plan's.** The legacy layout of a
   deliverable (`amc_context.py`, RULE-5) and a legacy standalone lap (`amc_check.py:681`)
   stay as they are.
9. **Left by group 4 for this plan:** `common/templates/known-issues.md:14` and the
   sentence at `readiness.md:41` still ask for the old row's trigger, impact, evidence and
   recovery.

## Your answers, 2026-11-18

Each was a question with options; the answer is the option chosen, as it was shown.

| # | Question | Answer |
|---|---|---|
| A1 | What a project with no adoption record does once the legacy path is gone | "Asked first, no review without it": the next session of any command asks the policy question once, before the stage starts. Yes: recorded, committed, the run goes on. No: the run stops there. Intake keeps asking it for a new project |
| A2 | Which choices the sentence at the lap limit names | "Accept, fix unreviewed, one more lap": "At the lap limit the user is asked once what to do with the remaining blockers: accept them as they are, have them fixed with no further review, or allow one more lap." |
| A3 | Where that sentence is written | "RULE-12 and step 6": you replace one sentence of RULE-12; `stage-common.md` step 6 uses the same three and says which record each leaves |
| A4 | Whether `review-admit` also refuses a lap with no record | "Yes, review-admit refuses": about 3 lines and 2 tests in shared code; Codex's fixtures that admit a lap need an adoption record |

## The design

### 1. The offer to a project past intake (shared text)

- `session.md` "Setup" step 4: read `readiness.md` → "The project's policy", run
  `<check> readiness --root <project root>` and give the policy to stage workers. A `FAIL`
  here is shown and does not stop the run: the adoption check, at step 4 of "The loop",
  recovers a record left uncommitted and stops on any error left (intake commits its
  record only at Finish, `intake.md:60`).
- `session.md`, a new section "Adoption check" (RULE-36), in three parts:
  1. **Recover.** If `docs/supporting/review-policy.md`, or a `policy: not adopted`
     decision record, is on disk and not committed, an interrupted run left it. Show its
     `git diff --stat` and ask: keep, stop, or stash, as "Resume" step 2 does. Keep:
     commit it alone, unchanged, with that decision, without a writer or a gate. Stop:
     release the lock and stop.
  2. **Read.** `<check> readiness --root <project root>`. `FAIL`: show the line, release
     the lock and stop.
  3. **Adopt.** `adopted: true`: go on. `adopted: false`: when another branch of the same
     deliverable holds a committed record, the owner has answered: copy that file
     unchanged (`git show <branch>:docs/supporting/review-policy.md`), commit it alone as
     `policy: adopt release-readiness-v1`, naming the branch and its commit in the body,
     and go on. From a phase branch, that branch is `main`. From `main`, it is the
     highest-numbered `<branch-root>/phase-*` branch that holds one, found by listing the
     branches and not from `active_phase`, which a draft spec and a revision leave empty.
     With none, ask the policy question as `readiness.md` → "The project's policy" says.
     **Adopt:** write the record with the question and answer word for word and the
     policy block, commit it alone as `policy: adopt release-readiness-v1`, and go on.
     **Stop:** record the answer with `<check> decision --project`, commit it alone as
     `policy: not adopted`, release the lock and stop. The next command asks again.
- `session.md` "The loop" step 4, right after the lock is taken: the adoption check, on
  the checked-out branch, before a carried approval or change request is acted on and
  before step 5 reads `status`. If the check stops the run, the carried answer is not
  acted on and nothing of it is recorded: its handoff's own failure line applies, and the
  user types the stop's command and is asked again.
- `session.md` "The loop" step 7: when the stage file's branch step changed the branch
  (`stages/spec.md` → "Inputs"; `stages/plan.md` → "Branch"; "Inputs" step 1 of briefs,
  build and merge), parts 2 and 3 of the adoption check run again on that branch, before
  the stage drafts, gates or reviews anything. Each of those five branch steps gains one
  line pointing to the check. `amc:intake` does not run "The loop": its interview asks.
- `stages/merge.md`, where a phase branch is merged: when both sides hold
  `docs/supporting/review-policy.md` with different bytes, the merge stops on it. Ask the
  user (a blocker) which record stands; never combine the two into a new answer.
- `session.md` "Asking the user": the list gains "for the review policy of a project that
  has none recorded".
- `readiness.md`: "Select the project policy" becomes "The project's policy". It keeps the
  record's format and the sentences on historical verdicts and existing findings. It says
  what the question tells the owner: blockers and regressions of required behaviour are
  fixed; other findings are recorded for later and only the owner schedules them; reviews
  and acceptances already recorded keep their meaning; findings still open get a recorded
  disposition. Two options: adopt, or stop the run. Its sentences "No adoption record means
  legacy…" and "A declined or pending adoption leaves legacy behavior in place" go.
- `intake.md:56` to `:62`: the same single question. A "no" stays in the interview, and
  intake tells the user that the next command will ask again and stop without it.
- References to the renamed heading, in this step and by name only: `session.md:43`,
  `stage-common.md:10`, `intake.md:57`. The reference tests of both suites need them in
  the same commit as the rename.

### 2. project-a adopts (your step, between steps 1 and 3)

Named under "The step in project-a" below.

### 3. No review lap without the record (shared code)

- `policy()`: a missing record returns `{'policy': None, 'adopted': False}`. JSON shows
  `null` where it showed `"legacy"`.
- `effective()`: a review recorded before the adoption reports `policy: None` and its raw
  gate, as today under the name `legacy`. An unadopted project is still read without error:
  `status` and `readiness --review` are reports and refuse nothing.
- `review_admission`: before the lap-number check, it reads the record as `status` does
  (the working tree, which must equal `HEAD`). Not adopted: `CheckError` "No review policy
  is recorded for this project: ask the owner the policy question (readiness.md, "The
  project's policy") and commit docs/supporting/review-policy.md". A record that cannot be
  read gives its own error. `review-admit` and `review` both pass through it, in both
  editions.
- Comments: `amc_readiness.py:165`, `amc_check.py:1415`.

### 4. The legacy path goes (shared text, templates, the Claude checker agent)

- `readiness.md`: the section "Legacy projects before adoption" is deleted. The sentence at
  `:41` says where each thing is recorded: trigger, impact and evidence in the reviewer's
  or checker's own text; the row adds `reason` only on a changed severity (group 4's row).
- `stage-common.md`:
  - `:9` to `:12`: the readiness steps are the project's adopted policy; a stage never
    starts without the record (`session.md` → "Adoption check"); reviews recorded before
    the adoption are never reinterpreted.
  - `:267` to `:274`: `review-admit` also needs the committed adoption record.
  - `:508` to `:515`: "A legacy explicit acceptance" becomes "an acceptance that is not a
    triage row", with the same requirement; "Without adoption use the legacy path in
    `readiness.md`" goes.
- `session.md:57` to `:59`: an existing project with no record is asked by the adoption
  check ("The loop" step 4).
- `spec.md:12`: "when present" goes, and the bullet moves after the `main` bullet: the
  policy is read on the stage's branch.
- The three review templates: `Project policy: release-readiness-v1.` with no
  placeholder; the "Under legacy policy…" sentence and "Under legacy assess all open
  findings." go.
- `common/templates/known-issues.md`: line 16 goes; line 14 follows RULE-36 as group 4
  left it (the linked record gives the finding's id and disposition and names the review
  or report that holds its text).
- `claude/agents/amc-checker.md`: one tag rule; the task names `release-readiness-v1`.

### 5. The sentence at the lap limit

`stage-common.md` "Review lap" step 6, proposed:

> 6. At the lap limit, ask the user once what to do with the remaining blockers: accept
>    them as they are, have them fixed with no further review, or allow one more lap
>    (RULE-12). A material release-risk decision that remains before the limit is put the
>    same way, once, with its concrete options. Preserve the actual question and answer
>    under `## User decision`. Each choice leaves its record. Accepted: an `accepted`
>    triage row and its known-issues line. Fixed with no further review: a `fixed` row,
>    reported as not re-reviewed (`readiness.md` → "Accepted, fixed, and removing a
>    line"). A prose appendix alone does not clear the gate. One more lap: the answer,
>    once recorded there and committed, allows one more lap of that subject, never a
>    reset; `<host>` → "Review lap" names any further record a host keeps for it. A change
>    to the requirement follows RULE-16.

The step's last sentence, on an owner review stop, is unchanged.

### 6. What stays

- Reviews, verdicts, lap counts and acceptances recorded before an adoption (RULE-36).
- A known-issues line whose `decision:` is an owner-decision record and not a triage
  (`issue_provenance`, `known_issue()` returning False).
- The legacy layout and legacy standalone laps.
- Workers and reviewers are still given the policy's name.
- The four glossary rows that say "under the adopted readiness policy": with one policy
  they are right as they stand (F4).

## Charter and glossary: wordings for your approval

Nothing here is applied before you approve it. As in groups 1 and 4, the implementation
session then applies exactly the approved text, in step 5. Neither addendum changes.

**RULE-12**, one sentence (A2, A3).

- Now: "At the lap limit, present the remaining blockers and concrete choices once; no
  automatic extra lap or reset."
- Proposed: "At the lap limit the user is asked once what to do with the remaining
  blockers: accept them as they are, have them fixed with no further review, or allow one
  more lap. There is no automatic extra lap or reset."

**RULE-36**, one sentence changed and one added (A1, A4).

- Now: "Existing accepted records retain their meaning; new policy takes effect in a
  project through a recorded adoption, never by silently rewriting earlier reviews."
- Proposed: "Existing accepted records retain their meaning; the policy takes effect in a
  project through the owner's recorded adoption, never by silently rewriting earlier
  reviews. A project with no recorded adoption is asked for it before its next stage, and
  no review lap runs until it is recorded."

**RULE-13**, one clause (A1). Recommended, because the rule's list is exhaustive ("asked
only"). Without it the question rests on "a blocker the orchestrator cannot resolve",
which also holds.

- Now: "…for a held run lock or uncommitted work at resume (RULE-33), where the host…"
- Proposed: "…for a held run lock or uncommitted work at resume (RULE-33), for the review
  policy of a project that has none recorded (RULE-36), where the host…"

**Glossary, *readiness policy*.**

- Now: "…`release-readiness-v1` permits evidenced non-blocking deferrals; absent adoption
  preserves legacy review rules and owner acceptances. RULE-12, RULE-36."
- Proposed: "…`release-readiness-v1` permits evidenced non-blocking deferrals. A project
  with no recorded adoption is asked for it, and no review lap runs until it is recorded;
  reviews and owner acceptances recorded before the adoption keep their meaning. RULE-12,
  RULE-36."

**Glossary, *follow-up lap*.** The sentence "Legacy projects retain their recorded rules
until adoption." goes; the rest of the row stays.

## The step in project-a

One step, yours, after step 1 is committed on the branch checked out in `~/Projects/amc`
(project-a loads the plugin from this checkout) and after Codex's reset (the session start runs
the reviewer preflight).

1. In `~/Projects/project-a`, type `/amc:briefs` with one added line: "Stop
   after the review-policy question is answered and its record is committed: release the
   lock and do not start the briefs stage." The exact paste-in text is given at that time.
2. The session start runs, then the loop asks the policy question at step 4, right after
   it takes the lock, on `amc/phase-4`. You answer.
3. On "Adopt" the record is committed alone on `amc/phase-4` and the session stops.

Then, from the AMC session and read-only: `readiness --root` reports the adoption;
`status` shows the same stage and the same eleven subjects with their laps and verdicts;
`review-admit` admits `phase-4/briefs` lap 2. Step 3 starts only after that.

Not part of the step: triaging the open findings of `phase-4/briefs` lap 1. The briefs
stage does that first when project-a's work resumes.

project-p needs nothing from you now: its next intake asks.

## Files

| File | Change | Step |
|---|---|---|
| `common/reference/session.md` (Setup step 4, the new section "Adoption check", The loop steps 4 and 7), `common/reference/readiness.md` (first section) | the offer and the adoption check | 1 |
| `common/reference/stage-common.md` (line 10, the heading's name), `common/reference/stages/intake.md` (line 57, the heading's name) | the renamed heading | 1 |
| `common/reference/stages/spec.md`, `plan.md`, `briefs.md`, `build.md`, `merge.md` | one pointer line at each branch step; in `merge.md` also the sentence on two different records | 1 |
| `common/scripts/amc_readiness.py`, `common/scripts/amc_check.py` | part 3 | 3 |
| `common/tests/test_readiness.py`, `common/tests/test_amc_check.py` | below | 3 |
| `common/reference/readiness.md`, `stage-common.md`, `session.md`, `stages/intake.md`, `stages/spec.md` | part 4, part 5 | 4 |
| `common/templates/review-document.md`, `review-briefs.md`, `review-change.md`, `known-issues.md` | part 4 | 4 |
| `claude/agents/amc-checker.md`, `claude/tests/test_host_layer.py`, `common/tests/test_common_layer.py` | part 4 | 4 |
| `common/CHARTER.md`, `common/GLOSSARY.md` | the approved wordings | 5 |
| `docs/KNOWN-ISSUES.md` | two lines, if settled | 6 |
| `docs/supporting/one-policy/` | plan, review records, handover note | 0, 7 |

Nothing under `codex/` is edited.

## Tests

- `test_readiness.py`: `test_legacy_remains_unchanged_until_recorded_adoption` becomes a
  test that a review recorded before the adoption keeps its raw verdict, with `policy`
  `None` before and after. The missing-record assertion at `:498` expects
  `{'policy': None, 'adopted': False}`.
- `test_amc_check.py`: a helper commits an adoption record; `LapPastTheLimit` and every
  other class that records a lap use it. New tests: no record, `review-admit` refuses and
  `review` records nothing; a record written and not committed is refused; a malformed
  record is refused with its own error; a committed record admits.
- `test_host_layer.py:182`: the checker agent has one tag rule and names no `legacy`.
- `test_common_layer.py`: one test that `readiness.md` has no legacy section and no review
  template says "Under legacy".
- Step 1 adds no test: both suites' reference tests (`test_common_layer.py` and
  `test_host_layer.py`, `test_every_section_reference_resolves`) check the renamed heading
  and the new pointers.
- Expected: common about 147, Claude 97, both passing at every commit.

## Steps, one commit each, made only when you ask

0. **This session.** Save this plan as `docs/supporting/one-policy/plan.md` and the request
   as `docs/supporting/one-policy/review/plan-lap-1-request.md`. Stop.
1. The offer and the adoption check (part 1), with the three references to the renamed
   heading and the five pointer lines, so both suites pass at this commit. Text only. Its
   wording is final: "Stop" ends the run.
2. **You, in project-a** ("The step in project-a"). Nothing is committed in AMC.
3. Code and tests (part 3).
4. Texts, templates and the checker agent (parts 4 and 5).
5. Charter and glossary, as approved.
6. `docs/KNOWN-ISSUES.md`: the lines "A2: Legacy fixes also receive the new
   regression-evidence guidance" (line 20) and "Implementation L1-6: Legacy effective-gate
   wording can conflict with prior owner settlements" (line 25). Each is removed only if,
   read against its finding's own text, it is settled; otherwise it stays and I report it.
7. The handover note to Codex and the request for its review of the change.

Between steps 0 and 1: Codex's plan laps (lap 1 ran on 2026-11-19, not ready; its five
findings are fixed in this text; lap 2 reads the fixes); then your approval of steps 1 to
7 and of the wordings.

## Codex's side, for the handover note

Written at step 7; nothing under `codex/` is touched by this plan.

1. `codex/agents/amc-checker.md:9` and `:53`: its checker still has the `legacy` tag rule.
2. Its run start, when the command is not an intake: the adoption check of `session.md`,
   before it acts on a saved answer and before its stage routing. First recover and
   commit a policy record an interrupted run left uncommitted, then recompute status: its
   routing only marks dirty work as kept before it can pause (`amc_run.py:372` to `:375`,
   `:560` to `:562`), and an uncommitted record makes `status` select `spec`. Then
   `readiness --root`; on `adopted: false`, copy a record committed on another branch of
   the deliverable (found by listing branches: `amc_run.py:760` clears `active_phase` for
   a revision), else ask through its own question mechanism; record and commit as
   `readiness.md` says; "Stop" ends the run. Again after a stage's branch step changes the
   branch. Its own mechanism saves an answer before acting on it (`amc_run.py:172`, and
   `:195` to `:204` keep the receipt): when an Adopt answer is saved and the record was
   not written, its recovery completes the record from that saved answer, word for word,
   and does not ask again (lap 3's minor finding). To check: whether a question with no deliverable binding can be asked there
   (`amc_run.py:117`, `amc_questions.py:84`).
3. `review_admission` has a new refusal, raised before the lap-number check. Its callers:
   `amc_review.py:677` (which relies on a refusal of a declared parent), `:687`, `:784`,
   `:792`, and `amc_review_session.py:240`.
4. Its test fixtures that admit or record a lap need a committed adoption record. Today
   one of its 13 test files writes one (`test_review_readiness.py`). The failing tests are
   listed in the note from a run of its suite after step 4.
4a. `amc_review_session.py:595` to `:606` (`_qualify`, run by `amc_preflight.py
   --review-continuity`, `host-codex.md:167`): its synthetic fixture has no adoption
   record. Lap 1 is dispatched without admission (`amc_review.py:574` to `:583`), then
   refused when recorded at `:638` to `:643`, after the native request is spent; lap 2 is
   refused at `:240`. Its first commit (`:606`) needs a committed
   `docs/supporting/review-policy.md` whose `**Asked:**` and `**Answer:**` say it is
   synthetic, with the policy block. No test in its suite runs this probe, so the suite
   run after step 4 will not list it. Traced in the code, not run.
5. `amc_review_session.py:568` to `:570` copies `readiness['policy']`: `None` where it was
   `'legacy'`.
6. `amc_run.py:619` to `:622`: its prompt's "Under adopted policy" still reads true; its
   choice whether to shorten it.
7. project-p has no adoption record. Its stage is done; its next intake asks.
8. The charter and glossary wordings, for information.

From step 3 until Codex adapts, more of its tests fail than the 50 known today, and its
edition cannot admit a lap in a project with no record, and a new continuity
qualification fails in every project after spending one native request (an existing one
is reused; without one its laps use a fresh baseline). Its suite is failing already, so
this joins the same queued session.

## Verification

- Both suites after each of steps 1, 3, 4, 5 and 6. Codex's suite once after step 4,
  read-only, for the list in the handover note (it takes about 180 s).
- project-a, read-only, before step 3 and after step 4: `status` is the same apart from
  `review_policy`; `review-admit` admits `phase-4/briefs` lap 2.
- project-p, read-only, after step 3: `review-admit --subject spec --lap 6` prints the new
  refusal, and `status` still reports stage done.
- AMC: `issues --base main` fails only the two older lines it fails today (RC3-LOCAL-2 and
  the Phone note).
- A search of `common/` and `claude/` for `legacy`: what remains is the layout, the
  standalone lap and the `decision:` field name.
- The offer itself is verified by the project-a step, on the real project. Before step 1,
  read-only: project-a has no stop question open. After the project-a step:
  `git show amc/phase-4:docs/supporting/review-policy.md` shows the record.
- Codex's continuity probe is not run; item 4a of its side names it from the code.
- That git merges a file added with the same bytes on both branches without a conflict
  is relied on by choice 3 and not run here.

## Cost

- **This planning session:** estimated before the reading at $4 to $7 at list price.
  Measured from the transcript through its 31st call: 4,421,872 tokens, $7.31 at list
  price (Claude Fable 5.2: input $8, output $40, cache read $0.20, 1-hour cache write $16
  per million tokens). Cached re-reads 4,140,571 tokens (93.6%), $0.83 (11%); newly cached
  198,645 (4.5%), $3.18 (44%); output 82,594 (1.9%), $3.30 (45%); uncached input 62. The
  last three calls are not in that figure: about $0.85 more, so about $8.20 in all, above
  the estimate. Why: output was twice the estimate, the context reached 230,000 tokens
  against 150,000 estimated (one read printed project-a's whole known-issues list), and looking
  up the rates loaded about 25,000 tokens.
- **Implementation (steps 1 to 7):** group 4's took 61 calls, 12.05M tokens, about $15.50.
  This change is smaller: estimated 7M to 10M tokens, $9 to $13. The wait for the project-a step
  re-caches the context if it lasts over an hour (about $2).
- **Codex:** a full plan lap was 1.29M to 1.55M tokens on group 4's plan and 0.61M on group
  3's. This plan is between them: estimated 0.8M to 1.3M, about one point of its week. The
  review of the change is about the same. Its adaptation session is not measured.
  Measured, plan lap 1 (2026-11-19): 1,459,871 tokens (1,448,762 input, of which
  1,308,160 cached; 11,109 output) in about 5 min 20 s; its weekly reading went from 95%
  to 96%.
- **Checking lap 1's findings and drafting the fixes:** one Claude Opus 5.5 agent,
  read-only, 40 calls, 3,844,635 tokens, $2.90 at list (cached re-reads 3,622,039, $0.72;
  newly cached 151,474, $0.76; output 71,042, $1.42), against about $2 estimated.

## Choices of this session inside the plan

Under review by Codex; no finding means it accepts them.

1. The adoption check runs at "The loop" step 4, right after the lock is taken: before a
   carried approval or change request is acted on, and before step 5 reads `status`. It
   first recovers a policy record an interrupted run left uncommitted, so `status` never
   routes on one. It runs again at step 7 when the stage's branch step changed the
   branch, so the record is on the branch whose laps it admits. Intake is exempt because
   its interview asks. (Changed after lap 1, findings 1 to 3, and again after lap 2,
   findings L1-3, L2-1 and L2-2: the argument that a carried answer was safe without a
   check did not hold for a record changed or left uncommitted since the stop.)
2. The adoption record is the decision record for "Adopt": no second file. "Stop" is
   recorded with `<check> decision --project`: the policy is the project's, not one
   deliverable's.
3. The record is committed on the checked-out branch. A branch of the same deliverable
   that lacks it gets another branch's file copied unchanged when the check runs there,
   and the question is not asked again (`readiness.md`: reuse a recorded answer). The
   source is `main`, or from `main` the highest-numbered phase branch that holds one,
   found by listing branches. Copied bytes are identical, so the phase merge adds the
   same file on both sides. Two branches that already hold different records are not
   compared by the check; the merge stops on them and the user says which stands.
   (Changed after lap 1, finding 1, and after lap 2, findings L2-3 and L2-4.)
4. `policy` is `None` where it was `'legacy'`; no new name replaces it.
5. `review_admission` checks the policy before the lap number, so the refusal names the
   real cause.
6. `status` and `readiness --review` still read an unadopted project without error.
7. The heading "Select the project policy" becomes "The project's policy".
8. Workers and reviewers are still given the policy's name; only the `legacy` half goes
   from the templates and the checker agent.
9. Between steps 1 and 4 the offer's text ("Stop" ends the run) and the legacy section
   disagree for a project that answers "Stop". Only project-a runs from this checkout then.
10. Each stage file's branch step carries a one-line pointer to the adoption check, so
    the check is read where the branch is settled and not only in `session.md`.
11. Setup's `readiness` read no longer stops the run on an error; the adoption check, at
    step 4, does, after recovering a record left uncommitted. "Resume" is not changed:
    by step 6 no policy record is uncommitted. (Changed after lap 1, finding 2, and after
    lap 2.)

## Not read, and open

- Piece 2's F5 and F6 in `findings.md` were outside this session's reading limit. Parts 4
  and 5 are designed from the files as they are.
- Your two weekly readings were left blank in the request and not given since.
- Settled 2026-11-19 by your words ("We can do all the codex planning we want, we aren't
  going to do any codex implementation"): this plan's laps run now. Lap 4 on group 4's
  change stays queued behind Codex's own adaptation session, so this plan is reviewed
  against code Codex has not reviewed.
- Not read by the session that fixed lap 1's findings: project-a and project-p themselves
  (their branch, whether a stop question is open).

## Review and approval state

- 2026-11-18: written in plan mode with answers A1 to A4. Step 0 approved with the plan.
- 2026-11-18: step 0 done. This plan and `review/plan-lap-1-request.md` are saved, and
  committed the same day at your word ("commit what you need to commit"). Not pushed.
- 2026-11-19: Codex's plan lap 1, run at your word with its week at 95%: **not ready**,
  five blocking findings (`review/plan-lap-1.md`). One Opus agent traced each in the
  files: four confirmed, the third partly. All five are fixed in this text
  (`review/plan-lap-1-triage.md`); no answer of yours changes. Not committed.
- 2026-11-19: RULE-36's heading was reworded at your word in the same session ("A minor
  finding is fixed or recorded as a known issue, at the agent's discretion"). The
  sentence of RULE-36 this plan changes is not affected.
- 2026-11-19: Codex's plan lap 2 (`review/plan-lap-2.md`): **not ready**. Lap 1's
  findings 1, 2, 4 and 5 resolved; finding 3 not; two new blocking findings and two minor
  ones. All five open findings are fixed in this text with Codex's own remedies: the
  check moved to step 4 with its own recovery, the copy's source is found by listing
  branches, and two different records stop the merge (`review/plan-lap-2-triage.md`).
  1,309,210 Codex tokens, about 25 minutes; its weekly reading stayed at 96%.
- 2026-11-19: Codex's plan lap 3, narrow (`review/plan-lap-3.md`): **ready**. All five
  findings open after lap 2 resolved. One new minor finding, on Codex's own saved answers,
  fixed in item 2 of "Codex's side" at the session's discretion
  (`review/plan-lap-3-triage.md`). 772,754 Codex tokens, 3 min 52 s; its weekly reading
  stayed at 96%. The three laps together took 3,541,835 Codex tokens and moved its week
  from 95% to 96%.
- Nothing of this is committed: the revised plan, three lap records, three triages and
  two requests are in the working tree.
- 2026-11-19: the revised plan, its lap records, triages and requests committed
  (`1edf6b07`) at your word.
- 2026-11-19: steps 1 to 7 and the five wordings approved: "I approve steps 1 to 7 of
  the plan and its five wordings (RULE-12, RULE-36, RULE-13, and the glossary's
  "readiness policy" and "follow-up lap") as they stand in the plan. Apply the wordings
  exactly." Built in a session on Claude Opus 5.5.
- 2026-11-19: built. Step 1 `306ae7fa`; step 2 by you in project-a, `0b7a2d7` on `amc/phase-4`
  ("Adopt"); step 3 `d71df81c`; step 4 `120df9ba`; step 5 `9bbf65ad`; step 6 `a38e4a2d`,
  both lines removed; step 7 the handover note (`codex-handover.md`) and the request for
  Codex's review of the change (`review/implementation-lap-4-request.md`). Suites: common
  147 and Claude 97 pass; Codex's has 58 failing, the 50 known and 8 the new refusal
  reaches, until it adapts. Not pushed.
- 2026-11-19: Codex's lap 4 on the change (`review/implementation-lap-4.md`): **ready**.
  Plan lap 3's L3-1 resolved; one new minor finding, a missing test of the refusal's
  order, fixed with one test at the session's discretion
  (`review/implementation-lap-4-triage.md`). 1,216,604 Codex tokens, 3 min 18 s; its
  weekly reading went from 96% to 97%. Common 148, Claude 97.
