---
type: supporting
summary: The request to Codex for review lap 1 of the plan for the readiness records - what to read, what to judge, how findings are classed and the shape of the reply.
---

# Review request: plan lap 1

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/readiness-records/plan.md` in this repository, as it is in the working
tree: the plan and this file are not committed. It is a plan: none of its changes has been
made. You run read-only. Write no file, and launch no other agent or session.

## What the plan must do

In one change: remove split reviews and the proof files for retiring a known issue; make
`status` report an unsettled subject and carry on; shrink the triage row and let an
acceptance recorded by `<check> decision` count; remove the shared receipt check for a lap
past the limit while saved laps that carry `authorizations` stay readable; and remove 16
known-issues lines. The Codex edition adapts afterwards from a handover file, on the same
branch.

Decided by the maintainer and not under review: that these things go (answers D4 and D5 in
`docs/supporting/codex-work-review/findings.md`, and the receipt in
`docs/supporting/lap-past-limit/plan.md`), and the four answers A1 to A4 in the plan's
"Review and approval state". Whether the plan's account of the code is right, whether its
design carries those answers out without breaking something that stays, and the five
"Choices of this session inside the plan" are under review.

## Read

- The plan, in full.
- `docs/supporting/codex-work-review/findings.md`, only these parts: piece 2 F1 (line
  344), F3 and F4 (lines 365 to 381), F9 (line 410); the "Remove" and "Simplify" lists
  (line 1135); answers D4 and D5 (line 1183); step 3 of "Order of the work" (line 1225).
- `docs/supporting/lap-past-limit/codex-handover.md`, and your own finding L1-1 in
  `docs/supporting/lap-past-limit/review/plan-lap-1.md`.
- `common/scripts/amc_readiness.py`, whole.
- `common/scripts/amc_check.py`: `cmd_decision`, `issue_provenance`, `review_limit`,
  `validate_review_scope`, `cmd_review`, the functions from `_review_bytes` to
  `review_admission`, `_reviews`, `_phase`, `_stage`, `project_status`, `compact_status`.
- `common/reference/readiness.md`, whole. `common/reference/stage-common.md`: "Review
  lap" from "k is the lap's number" to the end of "Review partitions", and "Known issues".
- `common/CHARTER.md`: RULE-12, RULE-36. `common/GLOSSARY.md`: "known issue".
- `common/tests/test_readiness.py` and, in `common/tests/test_amc_check.py`, the classes
  `ReviewPartitions`, `LapPastTheLimit` and `DecisionsAndKnownIssues`, as far as a finding
  needs them.
- Your own edition wherever the plan makes a claim about it: `codex/scripts/amc_review.py`
  (lines 294 to 380, 670 to 720, 780 to 795), `codex/scripts/amc_review_session.py` (lines
  240 and 568), `codex/reference/host-codex.md` (lines 272 to 277 and 304 to 312), and the
  tests the plan names.

Read further only where a finding needs it.

## Judge

1. **The account of today's code** ("What is true today"). Is each statement right? Name
   any reader, writer or caller the plan missed, in either edition, of: `review_admission`,
   `review_limit`, any `_split_*` function, `_review_decision`, `SPLIT_ROOT`,
   `settlements.json`, `.resolutions.json`, `extra-lap-*.json`, or the `authorizations`,
   `split` and `source_revision` keys of a scope.
2. **The row** (part 1). Can an orchestrator write a triage and have it validated without
   guessing? Do the 29 saved files with 13-field rows keep validating under the rules as
   stated? Does `issues` still pass for a line whose `decision:` is an old triage, a new
   triage with a `deferred` row, and a `<check> decision` record named by an `accepted`
   row? Is anything RULE-12 or RULE-36 requires lost with the dropped fields, beyond the
   one sentence the plan proposes to edit?
3. **A removed line** (part 2). Is "the line was once in `docs/KNOWN-ISSUES.md`, by
   `git log -S` on its issue and location, and is absent now" a sound test that an issue
   was resolved and not merely never listed? Name a realistic case where it gives the
   wrong answer: a line reworded and not removed, a triage read from another branch or
   revision, a deliverable's own layout.
4. **The gate** (part 3). With "nothing open means complete", is there a state in which a
   gate opens that RULE-12 keeps closed? With the adoption record's hash no longer
   compared, what is lost?
5. **`review-admit`** (part 4, answer A1). Would the new check wrongly refuse a flow that
   works today in either edition: a lap whose file is written and not yet committed, a
   retry after a failed attempt, a change reviewed from a brief's worktree, a nested
   deliverable, a takeover between editions, a continued reviewer session, the plugin's
   own review folders outside `docs/supporting/reviews/`? Is a `## User decision` section
   in the committed lap k-1 a sound sign of the maintainer's answer?
6. **The scope** (part 4). Does every saved lap keep validating once `validate_review_scope`
   drops its `split` and `selection` branches and the comparison of lap with limit? Is a
   lap past the limit then recorded honestly?
7. **`status`** (part 5). After the change, does any of F1's three states still end in a
   `FAIL` line? Is holding the stage at an unsettled subject the right behaviour, and can
   an unsettled subject from long ago trap a project at an early stage?
8. **The order of steps.** Can each of steps 1 to 5 be one commit that leaves the common
   and Claude suites passing, given how `amc_readiness.py` and the split code call each
   other? Would another order be safer?
9. **Your side.** Is the list under "Codex's side" complete and are its line numbers
   right? Is the stated consequence right: that from step 3 until you adapt, your suite
   fails and your edition cannot run a review lap from this checkout? Is there a cheaper
   way to keep your edition working in between that the plan should take?
10. **The charter.** Is the claim right that only one RULE-36 sentence and one glossary
    entry need the maintainer's edit, and that neither addendum changes? Do the `fixed`
    row for a blocking finding (choice 1) or the saved settlement read without its proofs
    (choice 3) conflict with a rule?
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
