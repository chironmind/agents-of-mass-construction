---
type: review
summary: Codex lap 1 on the common procedures' repo-relative hand-in paths (C18): ready, no findings.
phase: 3
lap: 1
verdict: ready
reviewer: codex
codex_session: 01a23c86-c0bb-75e1-bd1e-b19d1c117391
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 353a89b594284e7c8c8d0f562603b76ada245ad9
---

# Codex lap 1

## Prompt

You are the adversarial reviewer of the change for one brief, in this worktree.
Read only: docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/give-repo-relative-paths-in-the-common-procedures.md, the diff from `git diff amc/d0002/phase-3...HEAD`, the files that diff
touches, and docs/GLOSSARY.md; and, by the user's decision before lap 1 ("Sources, rest of phase 3", decision record docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T152824Z-build-phase-3-review-sources-rest-of-phase-3.md, committed on the phase branch), the brief's cited inputs: docs/deliverables/d0002-release-4-open-source/spec.md lines 178-203 (`## Constraints`, C18), docs/deliverables/d0002-release-4-open-source/phase-3/plan.md lines 151-183 (`### C18: the hand-in's path form (briefs 3, 4, 5)`), and common/tests/test_common_layer.py lines 17-53. Do not look anywhere else. The change has already passed its
brief's test, the project's checks, and the check that it changes only the brief's files.

Report missing necessary context instead of guessing.

Review as an adversary, but only for what matters:
1. Behavior that differs from what the brief asks for.
2. Correctness bugs: inputs or states that produce a wrong result or a crash.
3. A test that would still pass if the task were not done.
4. Keys, tokens or other secrets in the diff.
5. Code the change leaves without a caller, or adds where changing or removing existing code would do.
Suggest no speculative edge cases, and do not ask for work outside the brief.

A finding is BLOCKING when it stops the deliverable or its next stage (the next agent unable to act included), breaks a constraint of the spec, or breaks behaviour that worked; any other finding is MINOR.

No style or formatting findings. Report at most 10 findings, most important first, each
with its file, line (null if none), and one concrete remedy in `fix`. In `problem`, state
workflow/requirement, trigger, impact, evidence and reason for severity; distinguish a
confirmed regression (before revision and changed behaviour), an incomplete earlier fix,
an existing limitation, new functionality, or unknown origin. Label untested recovery and
uncertainty. First reported now does not establish a regression.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome

2026-12-03.
- No findings, and the gate left no open note (round 1, pass). Standing decision: the reading scope adds the brief's cited inputs, by the user's answer "Sources, rest of phase 3 (Recommended)" (decision record `20261203T152824Z-build-phase-3-review-sources-rest-of-phase-3.md`).
- Laps used: 1 of 5; left: 4.
- Reviewed: 353a89b594284e7c8c8d0f562603b76ada245ad9; fixed: none.
- follow-up review: complete.
