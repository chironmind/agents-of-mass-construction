---
type: review
summary: Plan lap 1 of the reviewer-route removal - ready with edits; one blocking and one minor finding, both about steps the plan left unstated.
lap: 1
verdict: ready with edits
reviewer: codex
codex_session: 01a1e90e-f3cf-7d70-9a21-1ed4265d4d5f
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 3a6dd0a458e52a1328bc116d7cd0f8a0ae009769
---

# Codex lap 1

## Prompt

---
type: supporting
summary: The request to Codex for review lap 1 of the plan to remove the Claude edition's Codex-reviewer route - what to read, what to judge, how findings are classed and the shape of the reply.
---

# Review request: plan lap 1

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/reviewer-route-removal/plan.md` in this repository, at the commit that
adds this file. It is a plan: none of its code changes has been made. You run read-only.
Write no file, and launch no other agent or session.

## What the plan must do

Remove the Claude edition's Codex-reviewer route (`claude/scripts/amc_codex_review.py`,
`claude/scripts/amc_codex_rpc.py`) and restore the review lap `main` had, with the
reviewer's model, effort and context window as flags, while keeping what the shared code
and the Codex edition need from the Claude host.

The maintainer decided the removal. Its grounds are in
`docs/supporting/codex-work-review/findings.md`; read only these parts of that file:
"Piece 3" findings F1, F9 and F11 (from line 562), "Piece 4" findings F2 and F3 (from line
778), and "Decisions that come first" (from line 1162). Whether to remove the route is not
under review. Whether this plan removes it correctly and completely is.

## Read

- The plan, in full.
- The parts of the findings named above.
- `claude/scripts/amc_host.py` as it is, and `git show main:claude/scripts/amc_host.py`.
- `claude/reference/host-claude.md`: "Review lap", "Deliverable boundary" and
  "Host-specific files"; and "Review lap" in `git show main:claude/reference/host-claude.md`.
- `common/reference/stage-common.md`: the review-lap steps, from "k is the lap's number".
- `common/scripts/amc_check.py`: `validate_meta`, `cmd_review` and `review-admit`.
  `common/scripts/amc_context.py`: `boundary` and `resolve_boundary`.
- The root `AGENTS.md`: "Deliverable boundary hooks".
  `docs/supporting/codex-usage-feedback/contracts.md`: C1.
- `common/CHARTER.md`: RULE-3 and RULE-12. `claude/CHARTER.md`: the RULE-3, RULE-12
  paragraph.
- Your own edition where the plan makes a claim about it: `codex/scripts/amc_manage.py`
  (`host_boundary`, `transition`), `codex/scripts/amc_review.py` and
  `codex/scripts/amc_review_session.py` where they test for `claude-app-server-v1`, and the
  tests under `codex/tests` that load the Claude host.
- The tests the plan names under `claude/tests`, as far as you need them.

Read further only where a finding needs it.

## Judge

1. Would the Claude edition work after steps 1 to 6: a lap runs, its metadata passes
   `validate_meta`, the common `review` records it, usage attributes it, and `status` and
   the boundary hooks still answer? Name anything the plan leaves in place that still
   depends on the route, and anything it removes that something else needs.
2. Would the Codex edition and a takeover between editions still work, and would all three
   suites pass? The plan says nothing under `codex/` has to change.
3. The withdrawal hook kept as a refusal: does it meet the shared contract (C1)?
4. The restored lap text: does it fit the shared review-lap steps on this branch
   (`review-admit`, `$P`, `$P.json`, `$P.meta.json`, a nested deliverable's lap paths)?
5. The two proposed charter edits: do they say what the edition would then do, and does
   either conflict with another rule or with the Codex edition's obligations? The wording
   is the maintainer's: report conflicts, not style.
6. The plan's claim that RULE-12 and RULE-3's sentences on continued laps need no edit for
   this change.
7. Contradictions within the plan, gaps that would leave the implementer unable to act,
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

1. **BLOCKING** — `docs/supporting/reviewer-route-removal/plan.md:77` — The retained brief-takeover test at claude/tests/test_takeover.py:229 and the boundary test being moved from claude/tests/test_codex_review.py:1024 both expect “Only a reviewer attempt”, which the proposed refusal message replaces. These assertions would fail the required Claude suite unless adapted; this is a static finding, and the suites were not run. **Fix:** Include updates to both retained withdrawal-refusal assertions, preserving their checks that unfinished briefs remain pending.
2. **MINOR** — `docs/supporting/reviewer-route-removal/plan.md:66` — The removal list omits another route dependency in the retained _lap_sessions function: claude/scripts/amc_host.py:402 uses _review.REVIEWS when deliverable-index resolution fails. Removing _review without replacing this reference makes usage raise NameError instead of using its existing fallback; this is MINOR because it affects recovery from invalid index state. **Fix:** Explicitly replace _review.REVIEWS in that fallback with the host-independent legacy reviews path while retaining the context-derived deliverable ledgers.

**Verdict:** ready with edits

## Open findings

1. **L1-1** **BLOCKING** — `docs/supporting/reviewer-route-removal/plan.md:77` — The retained brief-takeover test at claude/tests/test_takeover.py:229 and the boundary test being moved from claude/tests/test_codex_review.py:1024 both expect “Only a reviewer attempt”, which the proposed refusal message replaces. These assertions would fail the required Claude suite unless adapted; this is a static finding, and the suites were not run. **Fix:** Include updates to both retained withdrawal-refusal assertions, preserving their checks that unfinished briefs remain pending.
2. **L1-2** **MINOR** — `docs/supporting/reviewer-route-removal/plan.md:66` — The removal list omits another route dependency in the retained _lap_sessions function: claude/scripts/amc_host.py:402 uses _review.REVIEWS when deliverable-index resolution fails. Removing _review without replacing this reference makes usage raise NameError instead of using its existing fallback; this is MINOR because it affects recovery from invalid index state. **Fix:** Explicitly replace _review.REVIEWS in that fallback with the host-independent legacy reviews path while retaining the context-derived deliverable ledgers.
