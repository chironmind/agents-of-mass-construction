---
type: supporting
summary: The request to Codex for review lap 1 of the plan for one review policy (map group 5) - what to read, what to judge, how findings are classed and the shape of the reply. Written 2026-11-18; run on 2026-11-19 at the maintainer's word ("We can do all the codex planning we want"), with Codex's week at 95% and the usage gate at stop.
---

# Review request: plan lap 1

You are the independent reviewer (RULE-3, RULE-25) of `docs/supporting/one-policy/plan.md`
in this repository, as it is in the working tree, committed or not. It is a plan: none of
its changes has been made. You run read-only. Write no file, and launch no other agent or
session.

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

Under review: whether the plan's account of the code and texts is right; whether its
design carries those answers out without breaking something that stays; the nine "Choices
of this session inside the plan"; and whether the five proposed wordings are enough.

The plan builds on the readiness-records change (`03e1d119` to `80bc8c1d`), which you have
not reviewed yet. Judge this plan against that code as it stands.

## Read

- The plan, in full.
- `docs/supporting/codex-work-review/findings.md`, only these parts: piece 4 F4 and F5
  (lines 811 to 834); the "Remove", "Simplify" and "Build" lists (lines 1135 to 1160);
  decision D2 and its answer (lines 1167 and 1189); step 4 of "Order of the work" (line
  1229).
- `common/scripts/amc_readiness.py`, whole.
- `common/scripts/amc_check.py`: `issue_provenance`, `cmd_readiness`, `cmd_review` as far
  as its call of `review_admission`, `review_admission`, `_reviews`, `_stage`,
  `project_status`.
- `common/reference/readiness.md`, whole. `common/reference/session.md`: "Setup", "Project
  setup", "Asking the user", "Resume" and "The loop". `common/reference/stage-common.md`:
  its opening paragraphs, "Review lap" from "k is the lap's number" to step 8, and "Known
  issues". `common/reference/stages/intake.md`: "The interview" bullet on the review
  policy, and "Finish". `common/reference/stages/spec.md`: "Inputs".
- `common/templates/review-change.md` (the other two review templates have the same policy
  paragraphs) and `common/templates/known-issues.md`.
- `common/CHARTER.md`: RULE-12, RULE-13, RULE-36. `common/GLOSSARY.md`: the rows
  *readiness policy*, *follow-up lap*, *finding*, *checker note*.
- `claude/agents/amc-checker.md`, and `claude/tests/test_host_layer.py` lines 175 to 190.
- `common/tests/test_readiness.py` and, in `common/tests/test_amc_check.py`, the classes
  `LapPastTheLimit` and `ReviewRecords`, as far as a finding needs them.
- Your own edition wherever the plan makes a claim about it: `codex/agents/amc-checker.md`
  (lines 9 and 53), `codex/scripts/amc_review.py` (lines 670 to 690 and 780 to 795),
  `codex/scripts/amc_review_session.py` (lines 240 and 565 to 572),
  `codex/scripts/amc_run.py` (lines 110 to 120 and 615 to 625),
  `codex/scripts/amc_questions.py` (line 84), and the tests the plan names.

Read further only where a finding needs it.

## Judge

1. **The account of today** ("What is true today"). Is each statement right? Name any
   reader of the `legacy` policy value, of `adopted`, or of the legacy rules' text that the
   plan missed, in either edition.
2. **The offer** (part 1). Can a session ask the question, record the answer and commit it
   without guessing? Is "The loop" step 6 the right place, and is exempting `amc:intake`
   sound? Is there a command or a start of a run, in either edition, that reaches a stage
   without passing that step?
3. **The branch of the record** (choice 3). The record is committed on the branch checked
   out when the question is asked. Is the stated limit (a mid-phase adoption is not on
   `main` until the merge) the only consequence? Does it break a brief's worktree, a
   takeover between editions, a nested deliverable, or `status` read from another branch?
4. **The refusal** (part 3, answer A4). Would `review_admission` refusing without a
   committed record wrongly stop a flow that works today in either edition: the plugin's
   own review folders, a lap recorded from a brief's worktree, a continued reviewer
   session, a takeover, an import of earlier laps? Is checking the policy before the lap
   number (choice 5) right for your caller at `amc_review.py:677`?
5. **What stays** (part 6). After the change, does a review recorded before an adoption
   keep its verdict, its lap count and its place in `status`, on project-a's state as the plan
   describes it? Does a known-issues line that links to an owner-decision record still
   pass `issues`? Does `None` in place of `'legacy'` break a consumer?
6. **The removal** (part 4). With the section, the template sentences and the checker's
   second tag rule gone, is any instruction left that sends an agent to them? Is anything
   RULE-11, RULE-12 or RULE-36 requires lost with them?
7. **The sentence at the limit** (part 5, answers A2 and A3). Does each of the three
   choices have a record and a path that works in both editions? Does the reworded step 6
   lose a case the present step covers?
8. **The order of steps.** Can each of steps 1, 3, 4, 5 and 6 be one commit that leaves
   the common and Claude suites passing? Is choice 9 (the two texts disagree between steps
   1 and 4) acceptable, or should the order change?
9. **Your side.** Is the list under "Codex's side" complete and are its line numbers
   right? Is the stated consequence right, that from step 3 until you adapt more of your
   tests fail and your edition cannot admit a lap in a project with no record? Is there a
   cheaper way to keep your edition working in between that the plan should take?
10. **The charter.** Are the proposed sentences in RULE-12, RULE-36 and RULE-13 and the
    two glossary rows enough, and is the claim right that neither addendum changes? Does
    any other rule or row still describe a second policy?
11. Contradictions within the plan, gaps that would leave the implementer unable to act,
    and keys, tokens or other secrets in any file you read (RULE-17).

If you disagree with a choice the plan states, report it as a finding; no finding means
you accept it. Suggest no speculative edge cases. No style or formatting findings.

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

This is lap 1: `resolved` is an empty list. Verdict: "ready", "ready with edits" or "not
ready". Use "ready" when no blocking edit is required, even with MINOR findings. The reply
must match the JSON schema you were given.
