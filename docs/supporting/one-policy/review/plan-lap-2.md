---
type: review
summary: Plan lap 2 of one review policy (map group 5) - not ready; four of lap 1's five findings resolved, the carried-answer finding not; two new blocking findings (an interrupted adoption makes status pick the wrong stage before recovery; a carried answer runs before recovery and revalidation) and two minor ones (the copy's source branch for spec work; differing records on two branches).
lap: 2
verdict: not ready
reviewer: codex
codex_session: 01a1f2b2-1830-7af0-b8e6-4e46e0bf93f5
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

## Prompt

# Review request: plan lap 2

You are the independent reviewer (RULE-3, RULE-25) of `docs/supporting/one-policy/plan.md`
in this repository, as it is in the working tree: the changed plan, the lap 1 records and
this file are not committed. It is a plan: none of its changes has been made. You run
read-only. Write no file, and launch no other agent or session.

This is lap 2; the plan has changed since lap 1. A fresh session reviewed lap 1
(`docs/supporting/one-policy/review/plan-lap-1.md`); its triage is
`docs/supporting/one-policy/review/plan-lap-1-triage.md`.

The working tree also holds uncommitted work of another group (map group 12:
`claude/reference/host-claude.md` "Clear" step 1, `claude/AGENTS.md`,
`docs/KNOWN-ISSUES.md`, `docs/supporting/away-from-desk/`) and a reworded heading of
RULE-36 in `common/CHARTER.md`. None of it is under review here.

## What the plan must do

Leave AMC with one set of review rules. A project with no adoption record is asked the
policy question before its next stage, and no review lap runs without the record. project-a, the
one live project past intake with no record, adopts in a step the maintainer does. Then
the legacy review path goes from the shared texts, the three review templates, the Claude
checker agent and the shared code. One sentence in RULE-12 and in `stage-common.md` names
the user's three choices at the lap limit. The Codex edition adapts afterwards from a
handover file, on the same branch.

Decided by the maintainer and not under review: that there is one policy and the legacy
path goes (answer D2 in `docs/supporting/codex-work-review/findings.md`), and the four
answers A1 to A4 in the plan's "Your answers".

Under review: whether each change resolves its finding without breaking something that
stays, and the choices the changes added or altered (1, 2, 3, 10 and 11 of "Choices of
this session inside the plan").

## Findings open after lap 1

All five were BLOCKING. What the plan changed for each:

1. **The check ran before the stage's branch was settled.** The adoption check moved from
   loop step 6 to step 7, after the stage file's branch step, and runs `readiness` again on
   that branch. A record committed on the deliverable's other branch is copied unchanged
   and committed alone; the question is asked only when neither branch holds one (part 1;
   choices 1 and 3). Each of the five branch steps gains a pointer line (choice 10).
2. **An interrupted intake's uncommitted record stopped Setup.** Setup's `readiness` read
   shows a `FAIL` and goes on. "Resume" step 2 keeps an uncommitted adoption record, or a
   `policy: not adopted` decision record, and commits it alone without a writer or a gate;
   `stage-common.md` Setup step 5 names it. The adoption check stops on any error left
   (part 1; choice 11).
3. **A carried approval or change request ran before the question.** No step moved for
   this. The plan's argument is in choice 1: a stop is asked after a commit on the stage's
   branch, that stage passed the check, and nothing changes branch before step 7, so the
   carried answer acts on a branch that holds the record. "Verification" adds a check that
   project-a has no stop open before step 1.
4. **Step 1 renamed a heading whose references changed in step 4.** The three references
   (`session.md:43`, `stage-common.md:10`, `intake.md:57`) change in step 1 (part 1;
   "Files"; "Steps").
5. **The handover missed the continuity-qualification fixture.** "Codex's side" has a new
   item 4a for `amc_review_session.py:595` to `:606`, item 2 is rewritten for the new
   placement, and the closing paragraph names the consequence.

Also changed, not from a finding: "Stop" is recorded with `<check> decision --project`.

## Read

- The plan, in full.
- Lap 1 and its triage.
- `common/reference/session.md`: "Setup", "Resume", "The loop", "Asking the user".
- `common/reference/stage-common.md`: lines 9 to 12, "Setup" step 5, "Approval".
- The branch step of each stage file: `stages/spec.md` "Inputs", `stages/plan.md`
  "Branch", and "Inputs" step 1 of `stages/briefs.md`, `stages/build.md` and
  `stages/merge.md`; `stages/intake.md:56` to `:62` and its resume lines; the merge of a
  phase branch in `stages/merge.md`.
- `common/reference/readiness.md`, whole.
- `claude/reference/host-claude.md`: "An approval with the clear".
- `common/scripts/amc_readiness.py`, whole; in `common/scripts/amc_check.py`:
  `cmd_readiness`, `review_admission`, `project_status`, and the `decision` command with
  its `--project` flag.
- The reference tests: `common/tests/test_common_layer.py` and
  `claude/tests/test_host_layer.py`, `test_every_section_reference_resolves`.
- Your own edition for items 2 and 4a of "Codex's side": `amc_review_session.py:590` to
  `:645`, `amc_review.py:570` to `:585`, `amc_preflight.py`, and how a run starts and
  resumes.

## Judge

1. **Each of the five.** Is it resolved by the plan as it now stands? For finding 3 the
   plan argues instead of changing a step: is the argument sound on every path that
   carries an approval or a change request, in both editions?
2. **The placement.** Follow these paths through the changed part 1 and say where any of
   them reaches drafting, a gate or a review lap without a committed record on the
   checked-out branch, or stops where it should go on: a fresh loop command; a resumed
   intake with an uncommitted record; an adoption interrupted between writing and
   committing; a carried approval, and a carried change request; a spec revision started
   on the phase branch; briefs, build or merge started on `main`; the plan stage when its
   branch does not exist yet.
3. **The copy between branches.** Does copying a committed record from the deliverable's
   other branch carry out A1 without inventing an answer (RULE-36)? Is "the other branch"
   always defined where the check runs? Does the phase merge then meet the same file on
   both sides without a conflict, and what happens if the two branches hold different
   records?
4. **Setup no longer stops on a `readiness` error.** Does anything between Setup and the
   adoption check rely on a readable policy, or act on an unreadable one?
5. **Step order.** Does every step leave the common and Claude suites passing? Step 1 now
   touches the five stage files and three references: do the reference tests accept the
   new pointers?
6. **The handover.** Are items 2 and 4a right about your edition, and is anything else of
   yours broken by the changed placement that the list does not name?
7. **What the changes introduced.** Any new defect in the changed text.

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when evidenced impact prevents this change from working as
planned or the next authorized step from proceeding, violates an essential release
constraint, or is an unintended regression of previously working required behaviour.
Other defects and defensive improvements are MINOR: they are recorded for later and
require no fix or extra lap. A defensive safeguard against credible serious harm can still
block.

Report at most 10 findings, most important first, each with its file, its line (null if
none) and one concrete remedy in `fix`. In `problem`, state the workflow or requirement,
the trigger, the impact, the evidence and the reason for the severity. Label anything you
could not check. The orchestrator records the final disposition.

## Reply

In `resolved`, give each of the five findings of lap 1 by its number with RESOLVED or NOT
RESOLVED and one sentence of evidence. Verdict: "ready", "ready with edits" or "not
ready". Use "ready" when no blocking edit is required, even with MINOR findings open or
deferred. The reply must match the JSON schema you were given.

## Reply

### Earlier findings

1. **RESOLVED** — docs/supporting/one-policy/plan.md:115 places the fresh readiness check after the stage’s branch step, removing the original wrong-branch check.
2. **RESOLVED** — docs/supporting/one-policy/plan.md:106 permits recovery after Setup’s failure, and line 111 explicitly exempts kept policy records from writer/gate processing, resolving the intake-specific deadlock.
3. **NOT RESOLVED** — docs/supporting/one-policy/plan.md:431 relies on validity at the earlier stop, while claude/reference/host-claude.md:235 still executes carried answers before recovery or current-policy validation.
4. **RESOLVED** — docs/supporting/one-policy/plan.md:144 moves all three heading references into step 1, and in-memory checks using both suites’ reference rules accepted the rename and five pointers; full suites were not run.
5. **RESOLVED** — docs/supporting/one-policy/plan.md:360 explicitly requires the synthetic adoption record in the continuity fixture’s first commit, matching codex/scripts/amc_review_session.py:595–606; the native probe was not run.

### Findings

1. **BLOCKING** — `docs/supporting/one-policy/plan.md:111` — If adoption on a newly created plan branch is interrupted before committing, the uncommitted policy makes the historical spec review unsettled and status selects spec (common/scripts/amc_check.py:1173–1188 and :1278–1281), so session.md’s loop step 5 rejects amc:plan/pbbm before Resume can recover it. This required recovery path remains blocked, reproduced in memory; Codex likewise only marks dirty work as kept before its stage routing can pause (amc_run.py:372–375 and :560–562). **Fix:** Recover and commit interrupted policy records before stage-eligibility routing in both editions, then recompute status before selecting the stage.
2. **BLOCKING** — `docs/supporting/one-policy/plan.md:431` — A carried Claude approval or change request with a subsequently modified or unreadable policy passes the newly non-stopping Setup and executes approval, a revising writer or a gate at loop step 4 (claude/reference/host-claude.md:235–244), before recovery and revalidation. The earlier stop’s commit proves only past validity, so this violates the required pre-work check; checking project-a for an old pending stop does not cover later dirty resumes. **Fix:** Before executing a carried answer, recover pending policy work and validate or obtain adoption on that answer’s execution branch, preserving the carried answer unchanged.
3. **MINOR** — `docs/supporting/one-policy/plan.md:121` — The copy source is under-specified for spec work: common/scripts/amc_check.py:1271–1272 returns active_phase=null for a draft spec, and codex/scripts/amc_run.py:760 explicitly clears it for revisions, so phase-<N> is not always defined even when phase branches exist. This could cause a redundant question instead of reusing adoption; no live occurrence was verified, so this is MINOR. **Fix:** Define how spec runs identify an existing phase branch of the same deliverable independently of active_phase, including the case where no phase branch exists.
4. **MINOR** — `docs/supporting/one-policy/plan.md:438` — Identical copied bytes support the stated conflict-free addition, but adopted:true bypasses comparison when both branches already hold different valid records, and the phase merge can still conflict (common/reference/stages/merge.md:97–99). Record edits are supported by common/tests/test_readiness.py:353–357; no divergent live pair or merge was tested, making this a MINOR missing recovery instruction. **Fix:** Specify that differing records are preserved and explicitly reconciled at merge without inventing an owner answer, and qualify the no-conflict guarantee as applying only to identical bytes.

**Verdict:** not ready

## Open findings

1. **L1-3** **BLOCKING** — `docs/supporting/one-policy/plan.md:108` — Claude handles a carried approval or change request at session.md's loop step 4, before the proposed question at step 6; host-claude.md:223–244 can apply documents, merge, or dispatch a revising writer and gate there. A saved change request in an unadopted project therefore reaches stage work before the offer and can encounter the mandatory-policy refusal, blocking the promised adoption-before-work flow. **Fix:** Place recovery and the adoption check before carried approval/change-request handling can execute stage work.
2. **L2-1** **BLOCKING** — `docs/supporting/one-policy/plan.md:111` — If adoption on a newly created plan branch is interrupted before committing, the uncommitted policy makes the historical spec review unsettled and status selects spec (common/scripts/amc_check.py:1173–1188 and :1278–1281), so session.md’s loop step 5 rejects amc:plan/pbbm before Resume can recover it. This required recovery path remains blocked, reproduced in memory; Codex likewise only marks dirty work as kept before its stage routing can pause (amc_run.py:372–375 and :560–562). **Fix:** Recover and commit interrupted policy records before stage-eligibility routing in both editions, then recompute status before selecting the stage.
3. **L2-2** **BLOCKING** — `docs/supporting/one-policy/plan.md:431` — A carried Claude approval or change request with a subsequently modified or unreadable policy passes the newly non-stopping Setup and executes approval, a revising writer or a gate at loop step 4 (claude/reference/host-claude.md:235–244), before recovery and revalidation. The earlier stop’s commit proves only past validity, so this violates the required pre-work check; checking project-a for an old pending stop does not cover later dirty resumes. **Fix:** Before executing a carried answer, recover pending policy work and validate or obtain adoption on that answer’s execution branch, preserving the carried answer unchanged.
4. **L2-3** **MINOR** — `docs/supporting/one-policy/plan.md:121` — The copy source is under-specified for spec work: common/scripts/amc_check.py:1271–1272 returns active_phase=null for a draft spec, and codex/scripts/amc_run.py:760 explicitly clears it for revisions, so phase-<N> is not always defined even when phase branches exist. This could cause a redundant question instead of reusing adoption; no live occurrence was verified, so this is MINOR. **Fix:** Define how spec runs identify an existing phase branch of the same deliverable independently of active_phase, including the case where no phase branch exists.
5. **L2-4** **MINOR** — `docs/supporting/one-policy/plan.md:438` — Identical copied bytes support the stated conflict-free addition, but adopted:true bypasses comparison when both branches already hold different valid records, and the phase merge can still conflict (common/reference/stages/merge.md:97–99). Record edits are supported by common/tests/test_readiness.py:353–357; no divergent live pair or merge was tested, making this a MINOR missing recovery instruction. **Fix:** Specify that differing records are preserved and explicitly reconciled at merge without inventing an owner answer, and qualify the no-conflict guarantee as applying only to identical bytes.
