---
type: supporting
summary: The request for review lap 2 of the reviewer-route removal - the implementation of the approved plan, with lap 1's two findings to confirm; what to read, what to judge, how findings are classed and the shape of the reply.
---

# Review request: lap 2, the implementation

You are the independent reviewer (RULE-3, RULE-25) of the implementation of
`docs/supporting/reviewer-route-removal/plan.md` in this repository: the changes from
`242cba83` to the commit that adds this file. Lap 1 reviewed the plan
(`docs/supporting/reviewer-route-removal/review/plan-lap-1.md`). You run read-only. Write
no file, and launch no other agent or session.

The author ran the three suites at `299c8919`, each as its own process: common 149 of 149,
Claude 96 of 96, Codex 290 of 290. A read-only sandbox may not let you run them; judge by
reading, and say so where a finding rests on something you could not run.

## What the implementation must do

What the plan says, as the maintainer approved it (its "Review and approval state" holds
the approvals word for word, the two charter edits included): remove the Claude edition's
Codex-reviewer route, restore the one-command review lap with the reviewer's model, effort
and context window as flags, restore `codex-meta`, keep both deliverable boundary hooks,
usage by deliverable and the readiness wording, and apply the two approved charter edits.

## Read

- The plan, in full, as it is now.
- `git diff --stat 242cba83..HEAD`, then the diff of each changed file under `claude/` and
  `common/`. The three deleted files need not be read.
- `claude/scripts/amc_host.py` as it is, whole; `git show main:claude/scripts/amc_host.py`
  where you compare.
- `claude/reference/host-claude.md`: "Review lap", "Deliverable boundary" and
  "Host-specific files".
- `common/reference/stage-common.md`: the review-lap steps, from "k is the lap's number".
  `common/scripts/amc_check.py`: `validate_meta` and `cmd_review`.
  `common/scripts/amc_context.py`: `boundary` and `resolve_boundary`.
- `docs/supporting/reviewer-route-removal/codex-handover.md`, and your own edition where it
  or the plan makes a claim about it.

Read further only where a finding needs it.

## Judge

1. Is the route removed completely, and does everything that stays still work: `usage`
   (its fallback for an unreadable deliverable index included), `budget`, `codex-meta`,
   `status`, `context --boundary`, and `deliverable-resolve` through the Claude host?
2. Does the host file's "Review lap" fit the shared review-lap steps on this branch, and
   would a lap run that way record through the common `review` with `codex-meta`'s output?
3. Do the removed tests leave untested any behaviour the plan says stays? The plan's
   "Steps 2 to 6" entry names what was not replaced.
4. Are the two charter edits applied exactly as approved?
5. Is the handover note accurate about `codex/`?
6. The one stated departure from the plan (where the kept boundary tests went).
7. Keys, tokens or other secrets in any file you read (RULE-17).

If you disagree with a choice the plan states, report it as a finding; no finding means
you accept it. Suggest no speculative edge cases. No style or formatting findings.

## The findings open after lap 1

`resolved` uses their numbers:

1. **L1-1** **BLOCKING** — `docs/supporting/reviewer-route-removal/plan.md:77` — The retained brief-takeover test at claude/tests/test_takeover.py:229 and the boundary test being moved from claude/tests/test_codex_review.py:1024 both expect “Only a reviewer attempt”, which the proposed refusal message replaces. These assertions would fail the required Claude suite unless adapted; this is a static finding, and the suites were not run. **Fix:** Include updates to both retained withdrawal-refusal assertions, preserving their checks that unfinished briefs remain pending.
2. **L1-2** **MINOR** — `docs/supporting/reviewer-route-removal/plan.md:66` — The removal list omits another route dependency in the retained _lap_sessions function: claude/scripts/amc_host.py:402 uses _review.REVIEWS when deliverable-index resolution fails. Removing _review without replacing this reference makes usage raise NameError instead of using its existing fallback; this is MINOR because it affects recovery from invalid index state. **Fix:** Explicitly replace _review.REVIEWS in that fallback with the host-independent legacy reviews path while retaining the context-derived deliverable ledgers.

In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of
evidence. Then report new problems, at most 5.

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
