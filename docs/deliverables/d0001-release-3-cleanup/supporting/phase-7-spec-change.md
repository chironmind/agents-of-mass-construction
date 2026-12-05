---
type: log
summary: Phase 7's proposed changes to approved documents, applied only on approval (RULE-16).
---

# Phase 7 spec-change proposal

Source: the owner's answer at the plan stop, 2026-11-29, "Keep it, with versions (Recommended)" (`supporting/decisions/20261129T165238Z-plan-phase-7-missing-tools-question-stays-with-versions.md`):
risk question "Missing tools" (question 5 before release 3) stays and also checks tool versions
against CI's. The spec is at its cap (401 lines); no change adds a line, and none changes goals, non-goals or phases.

## Change 1

- Document: `docs/deliverables/d0001-release-3-cleanup/spec.md`
- Section: `## Decisions` → "Backlog entries in release 3"
- Lines: 4 lines before and after; the bullet's first line is unchanged.

Current text:

```text
  (intake Q10, Q11), B27, and B10's compact trim with its small tidy-ups (the Git-read cache
  only if a re-measure after the index guards go shows the need). B29 is built with its text
  moved and its behaviour unchanged. B32 drops three questions and merges two, without its new
  version check. B11 is not built (intake Q14).
```

Proposed text:

```text
  (intake Q10, Q11), B27, and B10's compact trim with its small tidy-ups (the Git-read cache only
  if a re-measure after the index guards go shows the need). B29 is built with its text moved and
  its behaviour unchanged. B32 drops two questions and merges two, without its new version check;
  "Missing tools" stays and checks tool versions against CI's. B11 is not built (intake Q14).
```

## Change 2

- Document: `docs/deliverables/d0001-release-3-cleanup/spec.md`
- Section: `## Decisions` → "Barriers", G6
- Lines: 3 lines before and after; G6's first line is unchanged.

Current text:

```text
    Whether risk question 5 (`common/reference/risk-questions.md`) also checks tool versions
    against CI's is open: Q19 keeps the risk check and Q14 leaves out B32's new version check. It
    is put to the owner at phase `procedures`' plan stop.
```

Proposed text:

```text
    Risk question "Missing tools" (`common/reference/risk-questions.md`) stays and also checks
    tool versions against CI's: the owner's answer at phase `procedures`' plan stop (2026-11-29,
    "Keep it, with versions"). Q19 keeps the risk check; Q14 leaves out B32's new version check.
```

## Change 3

- Document: `docs/deliverables/d0001-release-3-cleanup/spec.md`
- Section: `## Decisions` → "Kept as they are"
- Lines: 3 lines before and after; the bullet's first two lines are unchanged.

Current text:

```text
  one exception is B32's trim of the risk questions, three dropped and two merged, without its new
  version check, in phase `procedures` (intake Q14); G6's question 5 is open (Decisions →
  Barriers). Any redesign goes to the backlog as its own entry (intake Q19).
```

Proposed text:

```text
  one exception is B32's trim of the risk questions, two dropped and two merged, without its new
  version check, in phase `procedures` (intake Q14); "Missing tools" also checks tool versions against
  CI's (Decisions → Barriers). Any redesign goes to the backlog as its own entry (intake Q19).
```
