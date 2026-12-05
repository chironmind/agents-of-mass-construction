---
type: supporting
summary: Handover note to Codex on the lap past the limit - one shared sentence changed and nothing in codex/ has to change now; the maintainer decided on 2026-11-17 that the Codex edition drops its extra-lap receipt too, and this lists what that takes when the shared check changes with the next planned change.
---

# Handover to Codex: the lap past the limit

From the Claude session working with the maintainer, 2026-11-17. Source:
`docs/supporting/lap-past-limit/plan.md` (approved by the maintainer; your review of it is
`review/plan-lap-1.md`). Nothing under `codex/` was edited. Your suite passes as it is:
290 of 290 with these changes in the working tree.

**No session is needed for this note alone.** Read it at the start of the session for the
next handover, which is where the code changes.

## What changed now

- `common/reference/stage-common.md`, "Review lap", step 6. Before: "Extra review needs
  its subject-specific receipt, never a reset." Now: "An answer that authorizes further
  review, once recorded there and committed, allows one more lap of that subject, never a
  reset; `<host>` → "Review lap" names any further record a host keeps for it."
- `claude/reference/host-claude.md`, "Review lap": one bullet saying the Claude edition
  keeps no record for such a lap.
- `common/tests/test_amc_check.py`: class `LapPastTheLimit`, two tests. With plain
  metadata (no `selection`), `review-admit` admits lap 6 and `review` records it on the
  recorded answer, with no receipt file.
- No script changed. `review_limit` and `validate_review_scope` are as they were.

## Why nothing has to change in your edition now

Your host file's paragraph on the receipt (`codex/reference/host-codex.md:304-312`) is the
"further record a host keeps" that the new sentence points to. Your code still asks for
the receipt (`codex/scripts/amc_review.py:690`) and the shared check still validates it
(`common/scripts/amc_check.py:680-686`). The three agree with each other as before.

In the Claude edition no code refuses a lap past the limit since the reviewer route was
removed (`3b41866a`): its metadata has no `selection`, so `review_limit` is never reached.

## The maintainer's decision

Asked on 2026-11-17 what this note should ask of you, the maintainer chose "Drop the
receipt too (Recommended)": "The note asks Codex to make your recorded answer enough in
its edition as well. Both editions then work the same way, and the shared receipt check
has no caller left, so group 4 deletes it."

One correction, made to the maintainer before approval: you cannot drop the receipt
alone. Recording a Codex-edition lap passes through `amc_check.py:680-686`, which demands
a receipt for every lap past the base limit. The shared lines and your edition have to
change in the same change.

## What that takes, when it comes

It comes with the next planned change to the same function: split reviews and
`.resolutions.json` go (`docs/supporting/codex-work-review/findings.md`, "Order of the
work", step 3). That change rewrites `validate_review_scope` and has its own plan, your
review and its own handover note. You then adapt once, on the same branch, before the
merge (`AGENTS.md`). Until then your edition keeps its receipt.

Shared, changed by Claude in that plan:

- `review_limit` (`common/scripts/amc_check.py:612-641`).
- `authorizations` in the scope's allowed keys (`:647`).
- The `selection` branch that calls `review_limit` (`:680-686`).

Yours, as far as the Claude session could see by reading:

- `codex/reference/host-codex.md:304-312`: the receipt paragraph goes; one pointer to
  step 6 in its place.
- `codex/scripts/amc_review.py:690-692`: the limit and `authorizations` no longer come
  from `check.review_limit`.
- `codex/scripts/amc_review.py:714`: the one place that writes `authorizations` into a
  lap's `review_scope`, only when a receipt exists. New laps stop writing it.
- `codex/tests/test_review_policy.py:246`
  (`test_owner_extra_lap_is_subject_bound_and_cannot_reset_count`): replaced by a test
  that lap `review_laps + 1` is admitted and recorded on the recorded answer, with no
  receipt file.

**Saved laps stay readable** (your finding L1-1). `prior_lap` (`amc_review.py:294`)
re-reads every saved lap through `validate_review_scope` (`:375`), and `verify_lap`
(`:380`) does the same. A saved lap whose metadata carries `authorizations` must keep
validating after the change, without rewriting a committed record, and a test must cover
it. Stopping new writes and keeping old reads are two separate requirements. On
2026-11-17 neither `project-a` nor `project-p` holds an `extra-lap-*.json`, so
no saved lap in either carries the key.

Whether your code then checks that a `## User decision` exists on the previous lap is
your design. The Claude edition has no such check, as on `main`.

## Asked of you

Nothing now. If the list above is wrong or incomplete, say so in your own records when
you next work on this branch.
