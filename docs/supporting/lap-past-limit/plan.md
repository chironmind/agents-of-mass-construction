---
type: plan
summary: Let the maintainer allow a review lap past the lap limit by their recorded answer (group 3 of the map of open work) - one shared sentence, one Claude host bullet, two tests and a handover note to Codex; no script changes. Revised after Codex's review lap 1 and approved by the maintainer on 2026-11-17; implemented, and found ready by Codex's review lap 2 on 2026-11-18.
status: approved
---

# The lap past the limit (map group 3)

"You" is the maintainer. Step 0 was approved in plan mode on 2026-11-17. Revised the same
day after Codex's review lap 1: finding L1-1 is fixed here (`review/plan-lap-1.md`,
`review/plan-lap-1-triage.md`). Steps 1 to 5 were approved in the chat the same day and
are carried out. Step 6, Codex's review of the change, ran on 2026-11-18 at your word:
ready, L1-1 resolved, no new finding. The change is committed and not pushed.
See "Review and approval state" at the end.

## Context

The review of Codex's work (`docs/supporting/codex-work-review/findings.md`, piece 2 F2,
piece 3 F9) found that a review lap past the lap limit was refused unless a hand-written
`extra-lap-<k>.json` receipt existed, and that no Claude instruction said how to allow one.
The closing section's answer: "the owner's recorded answer allows it". This plan reads
that as: your answer, recorded word for word under `## User decision` in the lap file, is
what allows the lap, as on `main`. The closing section holds no separate answer on step 2.

Outcome wanted: at the limit you say "one more lap", it is recorded, and the lap runs. No
receipt, no new command.

## What is true today

Read from the code on `codex/deliverable-plan` at `b45dddd4`. Not run before this plan was
written. Step 1 pins it with tests.

- **Claude edition, code: nothing refuses the lap any more.** The refusal was in the
  reviewer route that group 1 removed (`3b41866a`). The receipt check `review_limit`
  (`common/scripts/amc_check.py:612`) has two callers left: `validate_review_scope`, only
  when the metadata has `selection` (`:680-686`), and `codex/scripts/amc_review.py:690`.
  The Claude lap's metadata (`codex_lap_meta`, `claude/scripts/amc_host.py:587`) holds
  provider, session, CLI version, model and effort: no `selection`, no `review_scope`.
  `review-admit` on a subject with no declared split checks the name and number only
  (`amc_check.py:1553`).
- **Claude edition, instructions: one sentence stands in the way.**
  `common/reference/stage-common.md:320`: "Extra review needs its subject-specific
  receipt, never a reset." `claude/reference/host-claude.md` says nothing about it.
- **Codex edition: still refuses without the receipt**, and
  `codex/reference/host-codex.md:304-312` says how to write one by hand.
- **Live projects:** project-a has three lap files numbered 6 or higher and no receipt (laps
  from `main`'s time). project-p has neither. Both have `review_laps` 5.

## Charter

Rests on **RULE-12**: "At the lap limit, present the remaining blockers and concrete
choices once; no automatic extra lap or reset", and the closeout rule
(`common/CHARTER.md:378`): "Each extra lap the user chose under RULE-12 is listed in the
phase closeout with its reason." The charter names no receipt. **No charter edit.**
RULE-37 governs the shared file; RULE-25 the two reviews.

## The change

| File | Change |
|---|---|
| `common/tests/test_amc_check.py` | Two tests (below) |
| `common/reference/stage-common.md` | One sentence in "Review lap", step 6 |
| `claude/reference/host-claude.md` | One bullet in "Review lap" |
| `docs/supporting/lap-past-limit/` | This plan, `review/`, `codex-handover.md` |

No script changes. `codex/` is not touched.

**The sentence**, `stage-common.md:320`.
Now: "Extra review needs its subject-specific receipt, never a reset."
Proposed: "An answer that authorizes further review, once recorded there and committed,
allows one more lap of that subject, never a reset; `<host>` → "Review lap" names any
further record a host keeps for it."
The last clause keeps the Codex edition consistent while its receipt still exists.

**The bullet**, `host-claude.md`, after the "Every lap is a fresh session" bullet:
"A lap past the limit needs only the user's recorded answer (`stage-common.md` → "Review
lap", step 6). This host keeps no record for it."

## Tests

In `common/tests/test_amc_check.py`, a new class on the existing `GitRepo` fixture
(`:680`), with the plain metadata of `ReviewCommand.META` (`:308`):

1. `review-admit --subject spec --lap 6` exits 0 and prints the subject and lap.
2. `review` records `docs/supporting/reviews/spec/lap-6.md` when `lap-5.md` holds an open
   finding and a `## User decision` with the question and "one more lap", and no
   `extra-lap-6.json` exists. The carried finding is read from above the decision.

Both are expected to pass before any edit: they guard against the refusal returning
through shared code. **If either fails, the implementer stops and reports**: this plan's
premise is wrong.

## Codex's side, by handover file

Your answer of 2026-11-17: "Drop the receipt too". One correction to how the option was
described to you: Codex cannot drop the receipt alone. Recording a Codex-edition lap passes
through `amc_check.py:680-686`, which demands a receipt for every lap past the base limit,
so the shared lines must change in the same change.

So `docs/supporting/lap-past-limit/codex-handover.md` says:

- **Changed now:** the one shared sentence and two shared tests. No shared code. The
  Codex suite is expected to pass unchanged.
- **Nothing to adapt now:** `host-codex.md:304-312` stays true under the new sentence.
  No Codex session is needed for group 3 alone.
- **The maintainer's decision,** word for word: the Codex edition drops the receipt too.
- **What that takes, listed for the later session:**
  - `codex/reference/host-codex.md:304-312`: the receipt paragraph goes; one pointer to
    step 6 in its place.
  - `codex/scripts/amc_review.py:690-692`: limit and `authorizations` no longer come from
    `check.review_limit`.
  - `codex/scripts/amc_review.py:714`: the one place that writes `authorizations` into a
    lap's `review_scope`, only when a receipt exists. New laps stop writing it (L1-1).
  - `codex/tests/test_review_policy.py:246`: replaced by a test that lap `review_laps + 1`
    is admitted and recorded on the recorded answer, with no receipt file.
  - Shared, changed by Claude: `review_limit` (`amc_check.py:612-641`), `authorizations`
    in the scope's keys (`:647`), the `selection` branch (`:680-686`).
  - **Saved laps stay readable (L1-1).** `prior_lap` (`amc_review.py:294`) re-reads every
    saved lap through `validate_review_scope` (`:375`), and `verify_lap` (`:380`) does the
    same. A saved lap whose metadata carries `authorizations` must keep validating after
    the change, without rewriting a committed record, and a test must cover it. Stopping
    new writes and keeping old reads are two separate requirements. Neither project-a nor
    project-p holds a receipt on 2026-11-17, so no saved lap there carries the key.
- **When:** with group 4 (findings, "Order of the work", step 3: split reviews and
  `.resolutions.json` go), which already rewrites `validate_review_scope` and hands over
  to Codex. Codex adapts once, on the same branch, before the merge (`AGENTS.md`). Until
  then the Codex edition keeps its receipt, which works as documented.

Alternative, not recommended: the note asks Codex to remove those shared lines itself now.
It closes Codex's side with group 3 but has Codex adapt the same function twice.

## Steps and what each costs

No subagents in any step. Nothing is committed until you ask.

0. **Save the plan and run Codex's plan lap 1.** This file; the request in
   `review/plan-lap-1-request.md`; the lap with the `codex exec` line in
   `host-claude.md:50`; the reply and the triage beside the request.
   - Codex: about 1.3M tokens, mostly cached, about one point of its week (93% to about
     94%). Group 1's plan lap: 1.29M, 4 min 38 s.
   - The usage gate refuses the lap (reading below). It runs past the gate on your answer,
     which covers this one lap. The reading is taken before and after.
1. **The two tests**, run alone first. About 40 lines.
2. **The sentence** in `stage-common.md`.
3. **The bullet** in `host-claude.md`.
4. **The handover note.**
5. **All three suites, then the records.** Suites: common, Claude, Codex (149, 97 and 290
   tests at group 1's close). They spend no model tokens; the first run is timed. Records:
   the map's group 3 entry; group 4's entry gains the shared receipt check and Codex's
   receipt-drop.
6. **Codex's review of the change (lap 2).** About 1.2M tokens, about one point, which
   reaches the gate's 95% ceiling. You are asked first: run it, or wait for 21 November.

## Not in this change

- No code check on the Claude side that a recorded answer exists. `main` had none, and
  the refusal was never asked for (F2: "Plan only").
- No change to `review_limit` or any script: only Codex-edition metadata reaches it, and
  removing it now would break Codex's suite. It goes with group 4.
- No lap inside a project. A real sixth lap is a Codex lap; group 6's trial is the first.
- "Review partitions" in `stage-common.md` and its budget extensions: group 4.

## Verification

- Step 1's tests pass before and after the edits.
- All three suites pass, counts reported against 149, 97 and 290.
- `grep -rn -i "receipt" common/reference claude/reference` shows no receipt tied to an
  extra lap outside "Review partitions".
- `git status` shows nothing under `codex/`.
- Step 6 of `stage-common.md` read once more as an orchestrator on project-a would read it, at
  lap 5 with an open blocker: the three choices, the recorded answer, lap 6.

## Review and approval state

**The task, 2026-11-17, the limits word for word.** "Use no subagents while planning. My
Fable week is at 72% and my all-models week at 55% until 21 November 07:00. Say what a
step costs before it spends tokens." "Codex is at 93% of its week until 21 November: ask
me first whether this plan's Codex review waits for the reset, and run no Codex lap
without asking." "Never edit codex/. Commit only when I ask."

**Interview, 2026-11-17, word for word.**

- Question: "Should Codex's review of the group 3 plan (the lap past the limit) wait for
  Codex's weekly reset on 21 November? Codex is at 93% and the usage gate stops at 95%."
  - "Wait for the reset (Recommended)": "The plan is saved now and nothing is implemented
    until Codex's plan lap after 21 November. No Codex usage now. Only group 4 waits on
    group 3; groups with no dependencies can go on meanwhile."
  - "Run the plan lap now": "One Codex lap now: about 1.3M tokens, mostly cached, about
    one point of Codex's week (93% to about 94%). The later review of the change needs a
    second point, which reaches the 95% ceiling."
  - "One lap after the reset": "You approve and I implement now; a single Codex lap after
    21 November reviews the plan and the change together. Half the Codex cost, but it
    departs from RULE-25's order: review before approval."
  - Answer: "Run the plan lap now".
- Question: "Since group 1, only the Codex edition still demands the hand-written
  extra-lap-<k>.json receipt. What should the handover note ask Codex to do about it?"
  - "Drop the receipt too (Recommended)": "The note asks Codex to make your recorded
    answer enough in its edition as well. Both editions then work the same way, and the
    shared receipt check has no caller left, so group 4 deletes it."
  - "Keep Codex's receipt": "The note only tells Codex the shared sentence changed. The
    Codex edition keeps refusing without a receipt. The editions differ, and after a
    takeover from Claude to Codex a further lap needs receipts written by hand for laps
    the Claude edition allowed."
  - Answer: "Drop the receipt too (Recommended)". Corrected before approval, in the chat
    and in "Codex's side" above: Codex cannot drop the receipt before the shared lines
    change, so both go with group 4.

**Approval.** Step 0 approved in plan mode, 2026-11-17, with the plan as it stands above.

**Usage gate before lap 1, 2026-11-17:** `stop: codex_weekly 93% resets
2026-11-21T10:22:29+00:00 (needs 39.5% + reserve 3%, max 95%)`.

**The plan and the request are not committed** when lap 1 runs: the reviewer reads the
working tree.

**Codex's review lap 1, 2026-11-17: ready**, one MINOR finding, L1-1 (the handover list
omitted the writer and the readers of `authorizations`). 614,265 tokens, of which 515,584
cached; 3 min 35 s. The gate reading afterwards was the same line, still 93%. Details in
`review/plan-lap-1-triage.md`.

**Second interview, 2026-11-17, word for word.**

- Question: "Codex's one MINOR finding on the group 3 plan (L1-1: the handover list omits
  where 'authorizations' is written and re-read) can be handled two ways. Which do you
  want?"
  - "Fix it in the plan (Recommended)": "I add the writer, the readers and the
    keep-old-laps-readable requirement to the plan's handover list now. No known-issues
    line. The triage says so in words, and Codex's review of the change confirms it."
  - "Defer by the policy": "The plan stays as reviewed. The triage row is 'deferred' with
    a line in docs/KNOWN-ISSUES.md, which stays until group 4 removes the proof rule, as
    group 1's two lines do. You schedule the fix."
  - Answer: "Fix it in the plan (Recommended)".
- Question: "Codex's plan review of group 3 (the lap past the limit) is 'ready'. Do you
  approve steps 1 to 5: two tests, one sentence in stage-common.md, one bullet in
  host-claude.md, the handover note, then all three suites and the records? Nothing is
  committed."
  - "Approve steps 1 to 5": "I carry them out now in this session: about 25 tool calls
    and 6k to 8k output tokens by my estimate, no subagents, no Codex usage. I stop before
    Codex's review of the change and ask you first."
  - "Not yet": "I finish step 0's records (the triage) and stop. Steps 1 to 5 wait for
    you."
  - Answer: "Approve steps 1 to 5".

**Steps 1 to 5, carried out 2026-11-17, not committed.**

- Step 1: both tests passed before any other edit, so the plan's account of the code
  holds: with plain metadata, `review-admit` admits lap 6 and `review` records it with no
  receipt file.
- Steps 2 to 4: the sentence, the bullet and `codex-handover.md`, as proposed above.
- Step 5: common 151 of 151 (149 and the two new tests) in 18 s, Claude 97 of 97 in 18 s,
  Codex 290 of 290 in 180 s. `git status` shows nothing under `codex/`. The only mentions
  of a receipt left in `common/reference` and `claude/reference` are two in "Review
  partitions" (`stage-common.md:420`, `:448`), neither about an extra lap.

**Your answer on step 6 and the commits, 2026-11-18, word for word.** Told that the
review of the change would cost about 0.6M tokens by lap 1's measure (not the 1.2M
estimated above), that the gate still printed `stop:` at 93%, and that three modified
files and this folder were uncommitted: "1. You can run it 2. Please commit".

**The commits, signed, on `codex/deliverable-plan`, not pushed.** `f4414a1c` (this plan
and the plan review), `20fbe368` (the two tests), `85df61ff` (the sentence and the
bullet), `27c81035` (the handover note and the request for lap 2), `ac24ded6` (lap 2 and
its triage).

**Codex's review lap 2, 2026-11-18: ready.** L1-1 RESOLVED, no new finding. Reviewed
commit `27c81035`. 307,534 tokens, of which 238,592 cached; 1 min 29 s. The gate reading
went from 93% to 94% over both laps (921,799 tokens together). `readiness` on lap 2 with
its triage: `verdict: ready`, `effective_verdict: ready`, `gate_complete: true`, no open
finding. Details in `review/implementation-lap-2-triage.md`.

**Closed.** Nothing is open in this group. Left for the next planned change (split reviews
and `.resolutions.json` go): the shared receipt check and the Codex edition's receipt, as
`codex-handover.md` lists them.
