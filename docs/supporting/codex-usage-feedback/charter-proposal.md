---
type: supporting
summary: Maintainer-only charter and addendum amendments proposed for repeated deliverables and optional Sites; not applied.
---

# Proposed maintainer amendments

These are reviewable instructions for the maintainer, not edits to an authoritative
charter. Keep rule IDs. Other approval, reviewer, ownership and privacy rules stay in force.

| Rule/location | Proposed amendment |
|---|---|
| RULE-5 | Intake starts or resumes one deliverable in a continuing project. Its record is in the resolved deliverable supporting directory (legacy: `docs/supporting/`; nested: `docs/deliverables/<id>-<slug>/supporting/`). After completion, the user's next intake starts a new record and may cite settled project decisions instead of re-asking them. |
| RULE-6 | A spec governs one deliverable and its phases; that deliverable has its own intake citations, review and approval. Project glossary remains shared. |
| RULE-10 | Completion of all approved phases completes the deliverable. It does not close the project to future intake, grant authority for another deliverable or create owner acceptance beyond recorded decisions. |
| RULE-15 | Commits for new indexed work name deliverable identity as well as stage/phase or brief path. Historical commits are not rewritten. |
| RULE-16 | Revisions change the active deliverable's approved documents. New deliverables receive fresh intake/spec approval; earlier execution approvals do not carry forward. |
| RULE-18 | Decision and review records may be in the deliverable's supporting tree. Project-level attempt indexes and private scratch may stay shared when new records carry deliverable identity. |
| RULE-22 | Add the indexed layout below, preserve the existing layout as a supported first-deliverable layout, and define project-wide versus deliverable-owned records as C1 specifies. |
| RULE-27 | Fresh stage/wave contexts pin the active deliverable as well as the stage; saved handoff makes that identity explicit. |
| RULE-28 | Progress shows the active deliverable and completed-deliverable history, with the source revision/time for hosted snapshots. |
| RULE-33 | The phase command is scoped to one deliverable. Project-level locking prevents concurrent runs; another deliverable starts only at the user's request after completion. |
| RULE-34 | The selected design is saved with every required source/asset under the deliverable's design directory; the legacy layout keeps `docs/design/`. |
| RULE-36 | Candidate issues live in the resolved deliverable supporting directory (legacy: `docs/supporting/issue-candidates.md`; nested: `docs/deliverables/<id>-<slug>/supporting/issue-candidates.md`). The project-wide known-issues list links the actual scoped or project-level decision accepting the limitation. |
| Codex addendum RULE-28 | Native progress/inline briefs remain the default; optional Sites presents committed progress and designs where available, with native fallback and the same recorded approvals. |
| Codex addendum RULE-13/16/33/35 | Bind execution grants, revisions, controller continuation and host transition to the active deliverable; preserve existing permission and approval boundaries. |
| Claude addendum corresponding lifecycle/design/progress bullets | Bind existing Claude host actions to the shared active deliverable and paths; retain Claude's artifact and approval implementations. Maintainer coordinates wording with Claude's adapter plan. |

Indexed layout (existing project-wide settings/guidance retained):

```text
docs/
  GLOSSARY.md, PROPOSALS.md, KNOWN-ISSUES.md
  deliverables.md                     committed ID/layout index
  supporting/
    handoff.md                       current-deliverable pointer
    amc-notes.md, executions/, temp/  shared notes/attempt index/private scratch
    project-decisions/, start-recovery/  project choices and preserved start recovery
  deliverables/
    d0001-first-delivery/
      spec.md, risks.md, design/
      supporting/                    intake, decisions, gates, reviews, handoff
      phase-1/                       plan, risks, closeout, wave-N briefs
    d0002-next-feature/
      ...
```

An adopted legacy `d0001` keeps `docs/spec.md`, `docs/phase-N/` and its other original
paths. New nested `d0002` and later entries coexist without moving that history. This
is compatibility, not duplicate authoritative copies of the current spec.

Maintainer approved the implementation plan on 2026-11-12 (`approval.md`). Applying these
protected amendments remains a maintainer action; no charter/addendum has been edited.

## Additional reviewer-availability requirement — draft, 2026-11-13

Interview I3 requests same-vendor review when the other provider runs out of allowance.
The separate draft `reviewer-fallback/plan.md` and exact proposed wording in
`reviewer-fallback/charter-amendment.md` cover RULE-3, RULE-25, RULE-32, the matching
addenda and the now-requested v1 capability. These additions have not been reviewed or
approved. They do not amend the already-approved lifecycle/Sites proposal by implication.
