---
type: review
summary: Lap 2 of the lap past the limit, the implementation - ready; L1-1 resolved and no new finding.
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a1ec39-1f3d-73b1-9605-6b5bed2c1c30
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 27c810357904cea29a3c945a6c7933e78f247257
---

# Codex lap 2

## Prompt

---
type: supporting
summary: The request for review lap 2 of the lap past the limit - the implementation of the approved plan, with lap 1's one finding to confirm; what to read, what to judge, how findings are classed and the shape of the reply.
---

# Review request: lap 2, the implementation

You are the independent reviewer (RULE-3, RULE-25) of the implementation of
`docs/supporting/lap-past-limit/plan.md` in this repository: the changes from `b45dddd4`
to the commit that adds this file. Lap 1 reviewed the plan
(`docs/supporting/lap-past-limit/review/plan-lap-1.md`). You run read-only. Write no file,
and launch no other agent or session.

The author ran the three suites with these changes in the working tree, each as its own
process: common 151 of 151, Claude 97 of 97, Codex 290 of 290. A read-only sandbox may not
let you run them; judge by reading, and say so where a finding rests on something you
could not run.

## What the implementation must do

What the plan says, as the maintainer approved it (its "Review and approval state" holds
the approvals word for word): in the Claude edition the user's recorded answer allows a
lap past the lap limit, with no receipt and no script change; one shared sentence and one
Claude host bullet say so; two shared tests pin that the code records such a lap; and a
handover note tells Codex what changed now and what its edition's later adaptation takes.

## Read

- The plan, in full, as it is now.
- `git diff --stat b45dddd4..HEAD`, then the diff of each changed file under `claude/` and
  `common/`.
- `common/reference/stage-common.md`: "Review lap", step 6, in its place among steps 1 to
  8. `claude/reference/host-claude.md`: "Review lap".
- `common/tests/test_amc_check.py`: class `LapPastTheLimit`, with `GitRepo` and
  `ReviewCommand.META`. `common/scripts/amc_check.py`: `cmd_review`, `review_admission`,
  `validate_review_scope` and `review_limit`, as far as the two tests reach them.
- `docs/supporting/lap-past-limit/codex-handover.md`, and your own edition where it or the
  plan makes a claim about it.
- `docs/supporting/lap-past-limit/review/plan-lap-1-triage.md`.

Read further only where a finding needs it.

## Judge

1. Are the sentence and the bullet applied exactly as the plan proposes, and does step 6
   now read without contradiction: the choices, the recorded answer, one more lap, never a
   reset?
2. Do the two tests pin what the plan says: with the metadata `codex-meta` writes,
   `review-admit` admits lap 6 and `review` records it on the recorded answer with no
   receipt file? Would either pass for the wrong reason?
3. Is the handover note accurate about `codex/` and about the shared lines, and is its
   list of what the later adaptation takes complete as far as you can see?
4. Does anything in this change alter what your edition does today, or what a takeover
   between editions does?
5. Keys, tokens or other secrets in any file you read (RULE-17).

If you disagree with a choice the plan states, report it as a finding; no finding means
you accept it. Suggest no speculative edge cases. No style or formatting findings.

## The finding open after lap 1

`resolved` uses its number:

1. **L1-1** **MINOR** — `docs/supporting/lap-past-limit/plan.md:110` — The deferred adaptation omits compatibility for saved extra-lap metadata: codex/scripts/amc_review.py:714 writes review_scope.authorizations, and prior_lap → verify_lap → validate_review_scope rereads it (:323, :375), so removing the allowed key at common/scripts/amc_check.py:647 would reject previously valid records and prevent subsequent review. This is MINOR for the current documentation-only change, but the handover needs to distinguish stopping new writes from preserving historical reads. **Fix:** Add the writer at amc_review.py:714 and historical readers to the group-4 handover, requiring existing authorization-bearing metadata to remain readable without rewriting committed records and a regression test covering that compatibility.

The maintainer chose to have it fixed in the plan and the handover note, with no
known-issues line (`plan-lap-1-triage.md`). In `resolved`, give the number with RESOLVED
or NOT RESOLVED and one sentence of evidence. Then report new problems, at most 5.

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

This is lap 2. Verdict: "ready", "ready with edits" or "not ready". Use "ready" when no
blocking edit is required, even with MINOR findings. The reply must match the JSON schema
you were given.

## Reply

### Earlier findings

1. **RESOLVED** — docs/supporting/lap-past-limit/plan.md:111 and docs/supporting/lap-past-limit/codex-handover.md:71 now identify the authorization writer, while codex-handover.md:78 names the historical readers and requires saved metadata to remain readable without rewriting committed records, with regression coverage.

### Findings

None.

**Verdict:** ready

## Open findings

None.
