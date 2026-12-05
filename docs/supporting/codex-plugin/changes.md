---
type: log
summary: Changes to the Codex edition plan mapped to independent Claude findings and local investigation evidence.
status: review-ready
---

# Plan revisions

The plan remains a proposal until maintainer approval. Review input snapshots and raw
replies are retained in `reviews/`; no previous verdict is overwritten.

Latest result: [Claude lap 3](reviews/lap-3.md) returned `ready`, with no open findings.
The current plan is byte-identical to [that reviewed snapshot](reviews/lap-3-plan.md).

## Revision for lap 2, 2026-11-04

Requested reviewer: exact model `claude-opus-5-5`, effort `xhigh` (extra high).
The earlier lap used the `opus` alias resolved to the same model at `high`; it is not
relabeled as extra high. Local investigation is in [investigation.md](investigation.md).

| Finding | Plan change |
|---|---|
| L1-1 | Step 0 uses one inert skill and hand-authored candidate fixtures. The real eight commands and complete two-way resume are tested after implementation. |
| L1-2 | The Codex package owns a deterministic transition command for both directions, usable without the exhausted source model. It prepares existing target-readable records and uses `docs/supporting/handoff.md`; it does not require changes to Claude's plugin. Model rebinding, authority, history, locks and spec/phase agreement are explicit. |
| L1-3 | Retained phases in the spec, confirmed by RULE-6 and the current status reader. One-shot covers the approved spec phases through local merge, explicitly sets `stops: []`, and retains checks, independent reviews and required decisions. |
| L1-4 | Step 0 ends with a concrete continuation/transition design and exact proposed charter wording, reviewed by Claude and approved by the maintainer before implementation. Probe permission alone cannot authorize a new runtime design. No routine extra approval is added within the subsequently approved scope. |
| L1-5 | Guided continuation expressly requires a new session; another turn in the same chat does not count. |
| L1-6 | Added early installed-package isolation qualification and an explicit proposed sibling-package fallback if it fails. Local nested-stub validation, inventory and six existing host tests passed; installation remains a later probe. |
| L1-7 | Provider identity lives in Markdown metadata/body, preserving the strict finding JSON schema. A local fixture proved those keys survive existing validation/status reads; complete resume remains to be tested. |
| L1-8 | Both modes use one `pbbm` phase chain; the controller only manages fresh sessions and the approved phase range. |

Related clarification: target Claude retains its existing clear prompts and provider-specific
usage reader. Host takeover preserves review requirements even when the old orchestrator is
now the required reviewer. It does not promise available quota or false historical totals.

These are author changes submitted for review, not claims that Claude has accepted them.

## Lap 2 result and revision for lap 3

Claude Opus 5.5 at verified `xhigh` resolved all eight lap-1 findings. It returned
`not ready` with L2-1 (blocking) and L2-2 (minor), preserved in [lap 2](reviews/lap-2.md).

- **L2-1:** One-shot is now a recorded grant bound to the approved spec revision, phases
  and merge policy. Only a Codex settings overlay waives stops; shared `amc.json.stops`
  stays unchanged. Completion, spec change, guided mode or takeover deactivates the grant;
  interrupted one-shot resumes only after validating the same grant. Added qualification
  for expiry, resume and mode/host transitions.
- **L2-2:** Added merged Codex-built briefs to the early compatibility fixtures, including
  target-role bindings and retained historical model/effort allowlists. Locally confirmed
  that the unchanged validator accepts a merged brief's historical model when the project
  settings include it; source-model aliases are not dispatched for future Claude builders.

The shared-settings overlay is the simpler way to satisfy the stop-restoration intent:
there is no persisted empty stop list to leak into the unchanged Claude edition.

## Lap 3 result

Claude resolved L2-1 and L2-2 and reported no new findings: `ready`. Both follow-up laps
pinned `claude-opus-5-5` with `--effort xhigh`; a native `/effort status` preflight confirmed
`xhigh`, and the actual review model was verified in initialization and final usage.
The original lap 1 remains recorded at `high` effort.

The revised plan was not changed after the successful review. Its schema, carried-finding
resolution and final empty findings list validated. The original plugin and tests remain
unchanged; implementation approval and live runtime qualification are still pending.
