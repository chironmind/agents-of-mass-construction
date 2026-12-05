---
type: log
summary: Phase 2's proposed changes to approved documents, applied only on approval (RULE-16).
---

# Phase 2 spec-change proposal

Both changes record an owner's answer at phase `charter`'s plan stop in the spec, so later phases'
plans read it there (`phase-2/plan.md` → "The Touches decision (owner, at this stop)", "B17 (owner,
at this stop)"). Approving the plan applies both.

## Change 1

Document: `docs/deliverables/d0001-release-3-cleanup/spec.md`. Section: `## Decisions` → "Rule ids".

Current text:

```
  `python3 tools/backlog.py check` passes at every phase's merge (Checks), including after a later
  phase renames a heading a Touches line names. How (re-point those Touches lines in each such
  phase, or bring the Touches part of the backlog-tool change into phase `charter`) is open for the
  owner's decision at phase `charter`'s plan stop. The approved plan carries that answer before
  any of the phase's briefs is written, so its briefs make `check` pass at its merge
  (`<deliverable-root>/risks.md` → `## 6. Size and time`).
```

The current text is the first six lines of the passage only; the line's rest, from "Phase
`unused-code` comes before that", stays as it is.

The owner's answer: option (b), stop the Touches check now
(`supporting/decisions/20261123T202646Z-plan-phase-2-touches-check.md`).

Proposed text:

```
  `python3 tools/backlog.py check` passes at every phase's merge (Checks), including after a later
  phase renames a heading a Touches line names. The owner's answer at phase `charter`'s plan stop:
  phase `charter` brings the Touches part of the backlog-tool change forward, so `check` no longer
  reads Touches from its first wave and no later phase re-points them. The Touches fields stay,
  unchecked, their rule ids meaning release 2's charter, until phase `backlog-and-records` removes
  section tracking (Decisions → Backlog tool; `<deliverable-root>/risks.md` → `## 6. Size and time`).
```

## Change 2

Document: `docs/deliverables/d0001-release-3-cleanup/spec.md`. Section: `## Decisions` → "Entries
the intake did not name", the B17 item.

Current text:

```
  - B17 (one charter sitting): the report reads the lean charter (intake Q15) as its sitting, but
    it also waits for wordings from B11 and B13-B15, which stay open. Whether it closes once phase
    `charter` merges or stays open for them is put to the owner at phase `charter`'s plan stop.
```

The owner's answer: it closes once phase `charter` merges
(`supporting/decisions/20261123T202841Z-plan-phase-2-b17-one-charter-sitting.md`).

Proposed text:

```
  - B17 (one charter sitting): the report reads the lean charter (intake Q15) as its sitting, but it
    also waits for wordings from B11 and B13-B15, which stay open. The owner's answer at phase
    `charter`'s plan stop: it closes once phase `charter` merges. Like every finished entry it is
    removed from `docs/BACKLOG.md` in phase `backlog-and-records` (intake Q25).
```
