---
type: review
summary: Implementation lap 4 of one review policy (map group 5), the first lap on the change - ready; plan lap 3's L3-1 resolved; one new minor finding: no test pins that the policy refusal comes before the lap-number check.
lap: 4
verdict: ready
reviewer: codex
codex_session: 01a1f429-8074-7c33-9851-b0db442cd537
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 4

## Prompt

# Review request: lap 4, the implementation

You are the independent reviewer (RULE-3, RULE-25) of the implementation of
`docs/supporting/one-policy/plan.md` in this repository: the changes under `common/`,
`claude/` and `docs/` from `1edf6b07` to the commit that adds this file. Laps 1 to 3
reviewed the plan (`docs/supporting/one-policy/review/plan-lap-1.md` to `plan-lap-3.md`).
This is the first lap on the change, so it reviews the whole change, not a narrow lap.
You run read-only. Write no file, and launch no other agent or session.

This change builds on the readiness records (map group 4, `03e1d119` to `80bc8c1d`),
which you have not reviewed yet: its lap 4 is queued behind your adaptation session. That
change is not the subject of this lap; report it only where this change relies on
something in it that is wrong. Your own edition under `codex/` is not the subject either;
report it only where it shows the handover note or the shared change is wrong.

The author ran the suites with these changes in the working tree, each as its own
process: common 142 and Claude 97 after step 1, common 146 and Claude 97 after step 3,
common 147 and Claude 97 after steps 4, 5 and 6, all passing. The Codex suite ran 290
with 50 errors after step 1 (the 50 known) and after step 4 as the handover note lists. A
read-only sandbox may not let you run them; judge by reading, and say so where a finding
rests on something you could not run.

## What the implementation must do

What the plan says, as the maintainer approved it (its "Review and approval state" holds
the approval word for word), in seven steps of one commit each:

1. The offer and the adoption check (part 1): `session.md` "Adoption check", "The loop"
   steps 4 and 7, Setup step 4, "Asking the user"; `readiness.md` "The project's
   policy"; intake's single question; a pointer at each of the five branch steps; the
   merge stops on two different records. Text only.
2. The maintainer, in project-a: the adoption. Nothing committed in AMC.
3. `review_admission` refuses without a committed record; `policy()` and `effective()`
   report `None` where they said `legacy`; tests.
4. The legacy path goes from the shared texts, the three review templates, the
   known-issues template and the Claude checker agent; "Review lap" step 6 names the three
   choices at the lap limit.
5. RULE-12, RULE-36, RULE-13 and the glossary's "readiness policy" and "follow-up lap", as
   approved.
6. Two known-issues lines, each removed only if settled against its finding's own text.
7. The handover note and this request.

## Where the implementation departs from the plan, or fills what it left open

Stated by the author, for you to judge:

- Step 1 was read against the plan by an independent Claude agent before it was
  committed: nothing blocking, five minor points, all fixed in step 1. Workers get the
  policy as it stands after the adoption check, not Setup's read; the progress page shows
  the policy question; a "stop" answer is not reused, so the next command asks again; in
  intake a "no" keeps the interview going; Recover's stash takes only the policy file.
- Details the plan left open: "Stop" is recorded with `--label review-policy`, so Recover
  finds it as `docs/supporting/project-decisions/*-review-policy.md`; Recover commits a
  kept file as `policy: adopt release-readiness-v1` or `policy: not adopted`; the
  branches are listed with `git branch --list '<branch-root>/phase-*'`; the Adopt commit's
  body holds the question, its options and the answer, and the policy record is that
  answer's decision record, with no other written.
- `merge.md`'s sentence sits in "Merge", before both the local and the PR route.
- Step 4: `readiness.md`'s classify sentence reads "A finding's trigger, impact and evidence
  are in the reviewer's or checker's own text; the triage row adds `reason` only when it
  changes the severity". The checker's one tag rule is headed "Tag each note (RULE-11,
  RULE-12), under `release-readiness-v1`:".
- The new tests are `LapNeedsThePolicy` (`common/tests/test_amc_check.py`) and `OnePolicy`
  (`common/tests/test_common_layer.py`). `ReviewRecords` also commits a record, because one
  of its tests records a lap. With the refusal disabled, three of `LapNeedsThePolicy`'s four
  tests fail; the fourth, a committed record admits, passes either way.
- `issues --base main` fails three older lines, not the two the plan names: group 12's
  "Progress page" line (`84fad552`) links a plan as its decision record and fails as the
  Phone line does. It is outside this change and left as it is.
- Step 6 removed both lines; the reasons are in commit `a38e4a2d`. The after state was
  checked in a throwaway clone where the removal was committed.
- The project-a step: the maintainer ran it on 2026-11-19 from this checkout at step 1's commit.
  project-a's `0b7a2d7` on `amc/phase-4` holds the record alone, with the question and answer in
  its body.

## Read

- The plan, in full, as it is now.
- `git diff --stat 1edf6b07..HEAD -- common claude docs`, then the diff of each changed
  file under `common/` and `claude/`, and of `docs/KNOWN-ISSUES.md`.
- `common/reference/session.md`: "Setup", "Asking the user", "Resume", "Adoption check",
  "The loop". `common/reference/readiness.md`: "The project's policy", "Classify and
  record", "Accepted, fixed, and removing a line". `common/reference/stage-common.md`: its
  preamble, "Review lap" and "Known issues". The changed lines of `stages/intake.md`,
  `spec.md`, `plan.md`, `briefs.md`, `build.md` and `merge.md`.
- `common/scripts/amc_readiness.py`: `policy`, `effective`. `common/scripts/amc_check.py`:
  `review_admission`, the head of `cmd_review`, `_reviews`, and `project_status` where it
  reads the policy.
- `common/tests/test_amc_check.py`: `GitRepo.adopt`, `LapPastTheLimit`,
  `LapNeedsThePolicy`, `ReviewRecords`. `common/tests/test_readiness.py`: the two changed
  tests. `common/tests/test_common_layer.py`: `OnePolicy`. `claude/tests/test_host_layer.py`:
  the checker test.
- `common/CHARTER.md`: RULE-12, RULE-13, RULE-36. `common/GLOSSARY.md`: "readiness
  policy", "follow-up lap".
- `docs/supporting/one-policy/codex-handover.md`, and your own edition where it or the plan
  makes a claim about it.
- `docs/supporting/one-policy/review/plan-lap-3-triage.md`.

Read further only where a finding needs it.

## Judge

1. The adoption check: can an orchestrator of a loop command reach a stage's draft, gate
   or review without a committed record by any path: a carried approval or change
   request, a resume, a branch step that changes the branch, a copied record? Does
   Recover keep a record left uncommitted from steering `status`? Is anything the plan's
   part 1 asks for missing?
2. `review_admission`: does it refuse with no record, with a record not committed or
   changed, and with a malformed one, admit with a committed one, and refuse before the
   lap-number check and before `cmd_review` writes anything? Does a test fail without each?
3. The reports: do `status` and `readiness --review` still read an unadopted project
   without error, and does a review recorded before the adoption keep its raw verdict with
   policy `None`?
4. The legacy path: does anything left in `common/` or `claude/` tell an agent to apply a
   legacy rule? Was anything removed that a kept path still needs, in either edition's use
   of the shared code?
5. "Review lap" step 6 and RULE-12: are the three choices and the record each leaves
   consistent with `readiness.md` → "Accepted, fixed, and removing a line" and with
   `review_admission`'s check past the limit?
6. The wordings: RULE-12, RULE-36, RULE-13 and the two glossary rows, applied exactly as
   the plan states them?
7. The two removed known-issues lines: settled, read against their findings' own text?
8. The handover note: accurate about the shared code and about `codex/`, and complete as
   far as you can see?
9. Keys, tokens or other secrets in any file you read (RULE-17).

If you disagree with a choice the plan or this request states, report it as a finding; no
finding means you accept it. Suggest no speculative edge cases. No style or formatting
findings.

## The finding open after lap 3

`resolved` uses this number:

1. **L3-1** **MINOR** — `docs/supporting/one-policy/plan.md:112` — Recovery covers published policy/refusal files but leaves unspecified an interruption after Codex saves an Adopt answer and before review-policy.md is written: codex/scripts/amc_run.py:172 saves the answer, and lines 195–204 retain its receipt while clearing pending. File-only recovery can consequently ask again instead of completing the saved adoption; this is MINOR because the identified consequence is duplicate questioning, not bypassed adoption enforcement, and the future adaptation was not executable for verification. **Fix:** Extend Recover and the Codex handover to identify saved adoption answers and receipts, complete the policy record from their exact contents, and reuse them before asking another adoption question.

Standing disposition (`plan-lap-3-triage.md`): fixed in item 2 of the plan's "Codex's
side", which the handover note carries as its item 2. The Claude edition holds no saved
answer at that point, so an interruption there asks again.

In `resolved`, give the number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when evidenced impact prevents this change from working as
planned or the next authorized step from proceeding, violates an essential release
constraint, or is an unintended regression of previously working required behaviour.
Other defects and defensive improvements are MINOR: they are recorded for later and
require no fix or extra lap. A defensive safeguard against credible serious harm can still
block.

Each finding has its file, its line (null if none) and one concrete remedy in `fix`. In
`problem`, state the workflow or requirement, the trigger, the impact, the evidence and the
reason for the severity. Label anything you could not check. The orchestrator records the
final disposition.

## Reply

This is lap 4. Verdict: "ready", "ready with edits" or "not ready". Use "ready" when no
blocking edit is required, even with MINOR findings. The reply must match the JSON schema
you were given.

## Reply

### Earlier findings

1. **RESOLVED** — docs/supporting/one-policy/codex-handover.md:99–102 carries the recovery requirement from plan.md:366–369: complete an unwritten adoption record from the saved answer verbatim without asking again.

### Findings

1. **MINOR** — `common/tests/test_amc_check.py:799` — The refusal tests always request lap 1 with an empty ledger, while LapPastTheLimit always adopts, so moving the policy check below the next-lap check would leave these tests passing and the required diagnostic precedence unprotected. This is MINOR because amc_check.py:1147 currently orders the checks correctly; the coverage gap was assessed by reading, without running suites that write fixtures. **Fix:** Add a test requesting lap 2 with no policy record and no committed laps, asserting the policy error rather than the next-lap error.

**Verdict:** ready

## Open findings

1. **L4-1** **MINOR** — `common/tests/test_amc_check.py:799` — The refusal tests always request lap 1 with an empty ledger, while LapPastTheLimit always adopts, so moving the policy check below the next-lap check would leave these tests passing and the required diagnostic precedence unprotected. This is MINOR because amc_check.py:1147 currently orders the checks correctly; the coverage gap was assessed by reading, without running suites that write fixtures. **Fix:** Add a test requesting lap 2 with no policy record and no committed laps, asserting the policy error rather than the next-lap error.
