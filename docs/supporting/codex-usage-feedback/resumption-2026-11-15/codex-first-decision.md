---
type: log
summary: Owner changes execution order to Codex/shared work first, with all Claude work accumulated in a handover for a later owner-run session.
---

# Codex first — 2026-11-15

Owner instruction, verbatim:

> I think that calling Claude from here was a bad idea. For the time being let's focus on codex work only, any things we need Claude to do well write into a handover file and it will implement it once we are done

This is the current execution instruction for the already-approved local work in
`../approval.md` and `../plan.md`. It supersedes the earlier instruction to launch
and coordinate Claude sessions from this conversation.

- Do not launch or resume Claude authors, reviewers, qualification calls or other
  model sessions from this conversation. There was no running Claude job at the
  verified `7ed28b90` checkpoint.
- Continue the approved Codex-owned work and the shared changes needed by it.
  Codex still does not edit `claude/`. Do not add new feature scope.
- Collect Claude implementation, review and live cross-edition work in
  `claude-handover.md` here. Update that one entry document with actual interfaces,
  source commits, evidence and remaining tasks as Codex work completes. The owner
  will run Claude later; preparing a handover is not dispatching it.
- Prepare the Codex/shared portions before the deferred Claude portion. The old
  RC3/P5/RI serial ordering is no longer a reason to launch Claude or ask the owner
  again. Dependencies on its completed adapter must remain explicit in the work
  and handover; preparation is not a passed integration gate.
- Existing reviews certify only their recorded source. Keep implementation reviews,
  remaining lap counts, unresolved findings and final integration requirements
  visible. This instruction does not mark any review complete, reset an allowance,
  or permanently change RULE-3's reviewer-selection policy. Work requiring Claude
  review joins the handover rather than triggering a Claude call here.
- Local offline tests, including the other edition's Python suite, remain valid
  compatibility checks. They do not call a Claude session or substitute for live
  cross-edition qualification.
- No merge, installation, release, publication or hosted/live-project trial follows
  from this change in order. The combined implementation still needs the deferred
  adoption, applicable reviews and integration checks before landing.

The exact protected lifecycle/Sites patch remains approved at `908eb811`.
Codex may apply its common/Codex portions at the relevant implementation point;
the Claude portion belongs in the later handover. No new charter decision is needed.

This record changes workflow only. It does not claim another feature was delivered.
The main checkpoint is `handoff.md`; the Claude entry document is
`claude-handover.md`.

## Later owner clarification — 2026-11-16

The owner now explicitly permits Claude reviews from this conversation, while
keeping implementation with Codex. The exact quote and first pending review are
recorded in `../resumption-2026-11-16/review-only-direction.md`. This supersedes the
review prohibition above. It does not authorize Claude author sessions or reset
existing subjects, lap budgets or integration/release gates.
