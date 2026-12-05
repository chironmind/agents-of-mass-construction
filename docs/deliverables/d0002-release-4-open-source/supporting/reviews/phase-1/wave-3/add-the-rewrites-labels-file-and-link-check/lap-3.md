---
type: review
summary: Codex lap 3 on wave 3's change: ready; L2-1 resolved, no new findings
phase: 1
lap: 3
verdict: ready
reviewer: codex
codex_session: 01a236d7-5582-75c3-9875-0328924081e5
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: dcc467a925a3e2d5298f3923a16970a08250ed9f
---

# Codex lap 3

## Prompt

You are the adversarial reviewer of the change for one brief, in this worktree.
Read only: docs/deliverables/d0002-release-4-open-source/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md, the diff from `git diff amc/d0002/phase-1...HEAD`, the files that diff
touches, and docs/GLOSSARY.md. Do not look anywhere else. The change has already passed its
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

This is lap 3. These findings were open after lap 2;
`resolved` uses their numbers:
1. **L2-1** **MINOR** — `tools/leak_check.py:303` — New label-allocation functionality processes independent names before shared aliases, contrary to the brief's sorted-name allocation with the folder labelled first when needed. With an absent labels file, never Lantern, always EXF example-forge, and project folder example-forge, an in-memory reproduction assigns EXF project-b, Lantern project-a, example-forge project-b; sorted-name processing should encounter EXF first, allocate project-a to its folder and alias, then project-b to Lantern. This is a new-functionality mismatch, not an established regression; it is MINOR because rewriting can continue. **Fix:** Process missing independent names and aliases together in sorted original-name order, allocating an alias's folder on demand before assigning its shared label.
An incomplete fix keeps its ID.
Instead of the first paragraph's list, read only the relevant findings' files (a finding
that names a document by its role means its path in the first paragraph's list) and the
fix's diff, `git diff c56dfc8fb9b6a8a42d1751c7e891c56e86797131..HEAD -- tools/leak_check.py tools/test_leak_check.py tools/test_leak_rewrite.py`,
and the named affected-boundary evidence: the brief's `## Context` lines 28 and 29 (the `always <name> <folder>` share, the label form and `sorted()` order, a label never changes, a gap is not filled) and line 43 (what the labels-file test must cover). In `resolved`, give each number with RESOLVED or NOT RESOLVED and one
sentence of evidence. Then report new problems in that diff, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — tools/leak_check.py:298 combines independent names and aliases for sorted allocation with folders labelled on demand, and tools/test_leak_rewrite.py:279 asserts the correct mapping, confirmed by in-memory checks.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome

2026-12-02
- L2-1: RESOLVED by lap 3. L1-1 and L1-2 were RESOLVED by lap 2.
- Candidate C14 (a percent-encoded link target): left open by the owner, no code; `docs/KNOWN-ISSUES.md` line, decision `supporting/decisions/20261202T124734Z-build-phase-1-c14-percent-encoded-link-left-open-scoped.md`.
- No finding open; none accepted or left unfixed.
- Laps used: 3 of 5; 2 left.
- Reviewed: `dcc467a9`. Fixed: none since.
- follow-up review: complete
