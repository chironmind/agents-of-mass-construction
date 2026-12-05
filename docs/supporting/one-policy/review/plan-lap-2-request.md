---
type: supporting
summary: The request to Codex for review lap 2 of the plan for one review policy (map group 5) - the five blocking findings of lap 1 and what the plan changed for each, what to read and judge, how findings are classed and the shape of the reply. Written and run 2026-11-19 at the maintainer's word on Codex planning.
---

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
