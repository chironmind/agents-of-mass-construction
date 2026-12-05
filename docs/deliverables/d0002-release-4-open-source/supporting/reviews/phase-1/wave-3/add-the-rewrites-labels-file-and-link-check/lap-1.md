---
type: review
summary: Codex lap 1 on wave 3's change: not ready; the link check refuses a link to a folder that untracked files keep (blocking), labels follow lower-case order (minor)
phase: 1
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a236c6-dca2-74c0-aea1-65a085f76b1c
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: ae66217b58cb52d894fca7147014c99bada3c098
---

# Codex lap 1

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

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `tools/leak_check.py:379` — The new link guard falsely refuses a previously valid rewrite. If tracked Lantern/plan.md moves to project-c/plan.md while untracked Lantern/cache.bin remains, a changed index.md linking to ](Lantern) still resolves on disk. However, Tree marks Lantern gone and reports a broken link. An in-memory reproduction returned (1 resolved before, 0 after, 1 broken); the existing rename code leaves this nonempty directory intact. This contradicts the brief's disk-backed resolution requirement and introduces exit 1 where the previous rewrite could proceed, blocking subsequent work. **Fix:** Preserve former tracked directories in the after-tree when untracked entries would keep them present after the planned renames.
2. **MINOR** — `tools/leak_check.py:302` — New label allocation sorts lowercase lookup keys instead of the names required by the brief's sorted() order. For the existing fixture names, sorted() yields EXF, Lantern, example-forge, but an in-memory reproduction assigns project-a to example-forge, project-b to EXF and project-c to Lantern. The new expectation in tools/test_leak_rewrite.py:266 pins this different ordering. This is a functional requirement mismatch, but does not itself prevent rewriting. **Fix:** Allocate and append missing labels in sorted() order of their original names, retaining lowercase keys for lookup, and correct the existing exact-content test expectation.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `tools/leak_check.py:379` — The new link guard falsely refuses a previously valid rewrite. If tracked Lantern/plan.md moves to project-c/plan.md while untracked Lantern/cache.bin remains, a changed index.md linking to ](Lantern) still resolves on disk. However, Tree marks Lantern gone and reports a broken link. An in-memory reproduction returned (1 resolved before, 0 after, 1 broken); the existing rename code leaves this nonempty directory intact. This contradicts the brief's disk-backed resolution requirement and introduces exit 1 where the previous rewrite could proceed, blocking subsequent work. **Fix:** Preserve former tracked directories in the after-tree when untracked entries would keep them present after the planned renames.
2. **L1-2** **MINOR** — `tools/leak_check.py:302` — New label allocation sorts lowercase lookup keys instead of the names required by the brief's sorted() order. For the existing fixture names, sorted() yields EXF, Lantern, example-forge, but an in-memory reproduction assigns project-a to example-forge, project-b to EXF and project-c to Lantern. The new expectation in tools/test_leak_rewrite.py:266 pins this different ordering. This is a functional requirement mismatch, but does not itself prevent rewriting. **Fix:** Allocate and append missing labels in sorted() order of their original names, retaining lowercase keys for lookup, and correct the existing exact-content test expectation.

## Outcome

2026-12-02
- L1-1: fixed in `7c8ac57b`: the link check's after-tree keeps a former folder that still holds an untracked entry on disk, and a folder held only by tracked files still counts as gone; new test `test_a_link_to_a_folder_an_untracked_file_keeps_still_resolves`. Gate `phase-1/wave-3/add-the-rewrites-labels-file-and-link-check` round 2, resolved.
- L1-2: fixed in `c56dfc8f`: labels are given out and appended in `sorted()` order of the original names, lower-case forms kept as lookup keys; the exact-content expectation in `test_an_absent_labels_file_is_written_kept_and_appended` corrected. Gate round 2, resolved.
- Candidate C14 (a percent-encoded link target): left open by the owner, no code; `docs/KNOWN-ISSUES.md` line, decision `supporting/decisions/20261202T124734Z-build-phase-1-c14-percent-encoded-link-left-open-scoped.md`.
- Laps used: 1 of 5; 4 left.
- Reviewed: `ae66217b`. Fixed: `7c8ac57b`, `c56dfc8f` (after merging the phase branch, `83fcfdfa`).
- follow-up review: due (lap 2)
