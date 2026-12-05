---
type: supporting
summary: Planned Claude-owned adaptation of shared deliverable context, pending plan approval and common implementation.
---

# Claude adapter handoff — planned, not dispatched

Read `plan.md` P3–P5 and `contracts.md` C1, approved maintainer amendments, and the
eventual common resolver API/tests. This handoff authorizes no implementation today.

Codex provides `common/scripts/amc_context.py`, shared command/status contracts and
legacy/nested fixtures. Before implementation, Claude must obtain Codex RULE-12 review
and recorded maintainer approval of its adapter plan. Then implement its own files on
the same feature branch and obtain Codex implementation review. Do not edit `codex/`.

Required changes:

- Resolve intake/spec/phase/review/risk/design/handoff paths from the shared context.
- Let explicit next-deliverable intake pass the done-stage guard without overwriting
  legacy intake. Preserve resume and RULE-16 revisions within one active deliverable.
- Implement both boundary hooks and C1's routing/recovery/usage-marker contracts, so
  saved pending state cannot cross into a new deliverable.
- Refuse transition while either host has pending items; preserve them and allow scoped
  withdrawal on the inactive host through C1's common command. Accept an explicit source
  plugin root in both directions; missing adapters name the recovery command. Test source
  and inactive-target pending state, missing-adapter recovery and takeover only when both
  hooks are clear. Unapplied-input records are non-pending.
- Update Artifact progress to show active/history identity and scoped pending decisions.
  Preserve ArtifactData semantics and all Claude approval/clear behavior.
- Save selected designs to the scoped design root; retain legacy `docs/design/`.
- Attribute new usage/audit/stage markers to deliverables; preserve historical attribution.
- Update pointer templates and demo audit/restart readers where they assume one spec.
- Run Claude tests with scratch/bytecode outside its source tree; add actual coverage
  for legacy/nested operation and cross-host handoff. Both editions' suites are mandatory.

Expected file set is P5's proposed row; Claude's reviewed, maintainer-approved adapter
plan may correct it. Report a missing file/contract before adding scope. Retain reviews
and checks according to `review-subjects.md`, with Claude's records and handoff
under `docs/supporting/deliverables-claude/`. Do not merge until all suites and both
vendors' required reviews are complete. Maintainer controls publication and merge.
