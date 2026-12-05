---
type: review
summary: Plan lap 1 of the lap past the limit - ready; one minor finding, that saved extra-lap metadata must stay readable when the receipt goes.
lap: 1
verdict: ready
reviewer: codex
codex_session: 01a1eb51-a811-7531-a746-6a61810f96f6
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

---
type: supporting
summary: The request to Codex for review lap 1 of the plan for the lap past the limit - what to read, what to judge, how findings are classed and the shape of the reply.
---

# Review request: plan lap 1

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/lap-past-limit/plan.md` in this repository, as it is in the working tree:
the plan and this file are not committed. It is a plan: none of its changes has been made.
You run read-only. Write no file, and launch no other agent or session.

## What the plan must do

Let the maintainer allow a review lap past the lap limit by their recorded answer, with
the smallest change: in the Claude edition now, and in the Codex edition with the next
planned change to the same code.

Two things are decided by the maintainer and are not under review: that the recorded
answer allows the lap, with no receipt, and that the Codex edition drops its receipt too
(the plan's "Review and approval state"). Whether the plan's account of the code is right
and its change is enough is under review.

## Read

- The plan, in full.
- `docs/supporting/codex-work-review/findings.md`, only these parts: piece 2 F2 (line
  356), piece 3 F9 (line 630), the "Simplify" list (line 1147) and "Order of the work"
  steps 2 and 3 (line 1222).
- `common/reference/stage-common.md`: "Review lap", from "k is the lap's number" to the
  end of step 8.
- `common/scripts/amc_check.py`: `review_limit`, `validate_review_scope`, `validate_meta`,
  `cmd_review` and `review_admission`.
- `claude/scripts/amc_host.py`: `codex_lap_meta`, `cmd_codex_meta` and `register`.
  `claude/reference/host-claude.md`: "Review lap".
- `common/CHARTER.md`: RULE-12, RULE-25, RULE-37 and the closeout rule that lists extra
  laps (line 378). `common/reference/readiness.md`: the paragraph on the limit (lines 166
  to 170) and "Legacy projects before adoption".
- Your own edition where the plan makes a claim about it:
  `codex/reference/host-codex.md` lines 304 to 312; `codex/scripts/amc_review.py` around
  line 690, and wherever `authorizations` or `extra-lap` is written or read;
  `codex/tests/test_review_policy.py` line 246.
- `common/tests/test_amc_check.py`: `GitRepo` and `ReviewCommand`, as far as the two
  planned tests need.

Read further only where a finding needs it.

## Judge

1. The plan's account of today's code. In the Claude edition, does any code path refuse or
   fail a lap numbered above `review_laps`, for a subject with no declared split and the
   metadata `codex-meta` writes? Name any path the plan missed: `review-admit`, `review`,
   `readiness`, `status`, `issues`, the closeout, a hook.
2. With the proposed sentence and bullet, can a Claude-edition orchestrator at the limit
   act without guessing: present the choices, record the answer, run lap k+1, and run no
   further lap without a new answer? Does the sentence conflict with another instruction
   in `stage-common.md`, `readiness.md` (adopted or legacy), the review templates or the
   glossary?
3. While the Codex edition's receipt remains, are the shared step 6, your host file's
   paragraph and your code consistent with each other under the proposed sentence?
4. The two tests: do they pin what the plan says, and would they pass before the edits?
   Is anything the change relies on left untested?
5. The plan's claims about the Codex edition: that its suite passes unchanged; that it
   cannot drop the receipt unless `amc_check.py:612-641`, `:647` and `:680-686` change in
   the same change; and the list of what the later adaptation takes. Name anything missing
   from that list, such as another reader or writer of `authorizations` or `extra-lap`, or
   committed metadata that would stop validating.
6. Deferring the code change on both sides to the next planned change (split reviews and
   `.resolutions.json` go): does anything break or mislead in the meantime, in either
   edition or in a takeover between them?
7. The plan's claim that no charter edit is needed.
8. Contradictions within the plan, gaps that would leave the implementer unable to act,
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

## Reply

### Findings

1. **MINOR** — `docs/supporting/lap-past-limit/plan.md:110` — The deferred adaptation omits compatibility for saved extra-lap metadata: codex/scripts/amc_review.py:714 writes review_scope.authorizations, and prior_lap → verify_lap → validate_review_scope rereads it (:323, :375), so removing the allowed key at common/scripts/amc_check.py:647 would reject previously valid records and prevent subsequent review. This is MINOR for the current documentation-only change, but the handover needs to distinguish stopping new writes from preserving historical reads. **Fix:** Add the writer at amc_review.py:714 and historical readers to the group-4 handover, requiring existing authorization-bearing metadata to remain readable without rewriting committed records and a regression test covering that compatibility.

**Verdict:** ready

## Open findings

1. **L1-1** **MINOR** — `docs/supporting/lap-past-limit/plan.md:110` — The deferred adaptation omits compatibility for saved extra-lap metadata: codex/scripts/amc_review.py:714 writes review_scope.authorizations, and prior_lap → verify_lap → validate_review_scope rereads it (:323, :375), so removing the allowed key at common/scripts/amc_check.py:647 would reject previously valid records and prevent subsequent review. This is MINOR for the current documentation-only change, but the handover needs to distinguish stopping new writes from preserving historical reads. **Fix:** Add the writer at amc_review.py:714 and historical readers to the group-4 handover, requiring existing authorization-bearing metadata to remain readable without rewriting committed records and a regression test covering that compatibility.
