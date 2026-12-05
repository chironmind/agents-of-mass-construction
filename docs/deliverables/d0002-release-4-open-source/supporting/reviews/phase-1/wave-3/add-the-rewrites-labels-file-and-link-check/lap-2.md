---
type: review
summary: Codex lap 2 on wave 3's change: ready with edits; L1-1 and L1-2 resolved; labels for always-names are handed out after the other names, not in sorted order (minor)
phase: 1
lap: 2
verdict: ready with edits
reviewer: codex
codex_session: 01a236d1-3f86-7550-bed8-6a95b8045c8b
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: c56dfc8fb9b6a8a42d1751c7e891c56e86797131
---

# Codex lap 2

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

This is lap 2; the change has been revised since lap 1. Read
everything the first paragraph lists, in full. These findings were open after lap 1;
`resolved` uses their numbers:
1. **L1-1** **BLOCKING** — `tools/leak_check.py:379` — The new link guard falsely refuses a previously valid rewrite. If tracked Lantern/plan.md moves to project-c/plan.md while untracked Lantern/cache.bin remains, a changed index.md linking to ](Lantern) still resolves on disk. However, Tree marks Lantern gone and reports a broken link. An in-memory reproduction returned (1 resolved before, 0 after, 1 broken); the existing rename code leaves this nonempty directory intact. This contradicts the brief's disk-backed resolution requirement and introduces exit 1 where the previous rewrite could proceed, blocking subsequent work. **Fix:** Preserve former tracked directories in the after-tree when untracked entries would keep them present after the planned renames.
2. **L1-2** **MINOR** — `tools/leak_check.py:302` — New label allocation sorts lowercase lookup keys instead of the names required by the brief's sorted() order. For the existing fixture names, sorted() yields EXF, Lantern, example-forge, but an in-memory reproduction assigns project-a to example-forge, project-b to EXF and project-c to Lantern. The new expectation in tools/test_leak_rewrite.py:266 pins this different ordering. This is a functional requirement mismatch, but does not itself prevent rewriting. **Fix:** Allocate and append missing labels in sorted() order of their original names, retaining lowercase keys for lookup, and correct the existing exact-content test expectation.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — tools/leak_check.py:407 preserves directories containing untracked entries, and the in-memory reproduction now returns 1 resolved before, 1 after, and 0 broken.
2. **RESOLVED** — tools/leak_check.py:303 sorts original names, and tools/test_leak_rewrite.py:277 now expects EXF, Lantern, example-forge with labels project-a, project-b, project-c.

### Findings

1. **MINOR** — `tools/leak_check.py:303` — New label-allocation functionality processes independent names before shared aliases, contrary to the brief's sorted-name allocation with the folder labelled first when needed. With an absent labels file, never Lantern, always EXF example-forge, and project folder example-forge, an in-memory reproduction assigns EXF project-b, Lantern project-a, example-forge project-b; sorted-name processing should encounter EXF first, allocate project-a to its folder and alias, then project-b to Lantern. This is a new-functionality mismatch, not an established regression; it is MINOR because rewriting can continue. **Fix:** Process missing independent names and aliases together in sorted original-name order, allocating an alias's folder on demand before assigning its shared label.

**Verdict:** ready with edits

## Open findings

1. **L2-1** **MINOR** — `tools/leak_check.py:303` — New label-allocation functionality processes independent names before shared aliases, contrary to the brief's sorted-name allocation with the folder labelled first when needed. With an absent labels file, never Lantern, always EXF example-forge, and project folder example-forge, an in-memory reproduction assigns EXF project-b, Lantern project-a, example-forge project-b; sorted-name processing should encounter EXF first, allocate project-a to its folder and alias, then project-b to Lantern. This is a new-functionality mismatch, not an established regression; it is MINOR because rewriting can continue. **Fix:** Process missing independent names and aliases together in sorted original-name order, allocating an alias's folder on demand before assigning its shared label.

## Outcome

2026-12-02
- L1-1, L1-2: RESOLVED by lap 2.
- L2-1: fixed in `dcc467a9`: own names and `always <name> <folder>` names are labelled together in `sorted()` order of the original names, a folder labelled on demand just before the name that shares it; `test_an_absent_labels_file_is_written_kept_and_appended` changed (its first run now has `always EXF example-forge`), every check the brief requires of it kept. Gate `phase-1/wave-3/add-the-rewrites-labels-file-and-link-check` round 3, resolved.
- Laps used: 2 of 5; 3 left.
- Reviewed: `c56dfc8f`. Fixed: `dcc467a9` (after merging the phase branch, `28c177f5`).
- follow-up review: due (lap 3)
