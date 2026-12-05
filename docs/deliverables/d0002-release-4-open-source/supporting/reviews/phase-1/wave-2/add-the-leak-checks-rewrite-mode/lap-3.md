---
type: review
summary: Codex lap 3 on the leak check's rewrite mode (wave 2)
phase: 1
lap: 3
verdict: ready
reviewer: codex
codex_session: 01a236b5-842b-7fa2-b2f8-3605a7981cca
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 7d6e414d985878a2e513631d55b758c3cda15dc2
---

# Codex lap 3

## Prompt

You are the adversarial reviewer of the change for one brief, in this worktree.
Read only: docs/deliverables/d0002-release-4-open-source/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md, the diff from `git diff amc/d0002/phase-1...HEAD`, the files that diff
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
1. **L2-1** **BLOCKING** — `tools/leak_check.py:264` — New functionality: rule 1 still breaks working links in a distinct case. With the existing synthetic never-flag word Lantern, an absolute link from docs/notes.md to root-level Lantern.md becomes ../Lantern.md, then this second names() pass changes it to ../project-c.md. Rule 6 leaves Lantern.md unchanged because its repository-relative filename contains no slash. An in-memory filesystem probe of main('--rewrite', '.') confirmed exit 0 with two files and zero hits despite the missing link target. This blocks the promised link preservation and subsequent link check; it is not an established regression. **Fix:** Protect link targets already mapped and relativized by rule 1 from the subsequent names() pass, and add a regression test for a root-level never-flag filename.
An incomplete fix keeps its ID.
Instead of the first paragraph's list, read only the relevant findings' files (a finding
that names a document by its role means its path in the first paragraph's list) and the
fix's diff, `git diff b1d22933b2bc4cc4364c2cfcd9b45a81c95603f8..HEAD -- tools/leak_check.py tools/test_leak_check.py tools/test_leak_rewrite.py`,
and the named affected-boundary evidence: the test `test_rule_1_a_link_to_a_root_file_rule_6_keeps_still_reaches_it` in tools/test_leak_rewrite.py and `Rewriter.text`, `Rewriter.names` and `Rewriter.path` in tools/leak_check.py. In `resolved`, give each number with RESOLVED or NOT RESOLVED and one
sentence of evidence. Then report new problems in that diff, at most 5.


Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — tools/leak_check.py:264 protects mapped link targets from the subsequent names pass, and tools/test_leak_rewrite.py:127 asserts preserved root-file links; a read-only probe confirmed the fix and that the prior implementation fails this expectation.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome

2026-12-02
- L2-1: resolved at lap 3 (fixed in `7d6e414d`, gate round 3).
- Earlier: L1-1, L1-2, L1-3 and gate note G1-1 resolved at lap 2. Candidates C11, C12 and C13 left open by the owner, each with a `docs/KNOWN-ISSUES.md` line and its decision record.
- Laps used: 3 of 5; 2 left.
- Reviewed: `7d6e414d`. No fix after this lap.
- follow-up review: complete
