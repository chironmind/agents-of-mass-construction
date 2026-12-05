---
type: log
summary: Run 6 plan repeats the old spec approval behavior; the reviewed shared fixes already cover plans and brief sets.
phase: 1
status: observed; shared source coverage verified; installed demo unchanged
---

# Plan approval coverage

Maintainer feedback, verbatim:

> the plan approvval has the same issue as the spec review we should make sure the spec fix also applies to plan

Observed read-only from the AMC checkout on 2026-11-05. Project paths below are
relative to `~/Projects/project-t`.

## Run evidence

- `bed14fd`: phase-1 plan review lap 1, not ready.
- `be08731`: lap 2, ready with edits; five new minor findings after the earlier
  findings were resolved. Reviewer recorded as Claude Opus 5.5 / xhigh.
- `a59326e`: plan gate round 3 passes the minor fixes; `0c3efcb` records the fix milestone.
- `docs/supporting/decisions/phase-1-plan-approval-20261105.md` records the pending
  approval question, a short plan summary, and Approve / Request changes / Stop.
  It explicitly says no further Claude lap is required for those minor fixes.
- At observation, latest commit was `19ca5e9`, correcting approval record frontmatter.

This follows the unchanged installed Codex 0.1.1 procedure. All 74 installed files
still match the reviewed package manifest. It is not a run of the new source policy.

## Verified scope of the prepared fix

The five source files in `../review-followup/final-verification.json` still match
their reviewed hashes. `codex/reference/stages/spec.md`, `plan.md`, and `briefs.md`
all follow `reference/stage-common.md` throughout and explicitly use its Approval
procedure. Therefore the already-reviewed source change covers all three stages:

- Minor fixes receive another independent review while laps remain.
- Approval shows a useful inline brief, current review coverage and lap count, and
  an optional read-only walkthrough. The plan retains its phase/wave/brief context
  and any proposed changes to the approved specification.
- A walkthrough does not approve the document; required stage-specific choices and
  stop behavior remain intact. No-stop approvals do not create an unseen brief.

No additional runtime change is necessary. Plan is explicitly included in the
[Claude handoff](../claude-handoff.md) and future demonstration coverage. The live
demo package was not changed; this behavior becomes available after package update.
