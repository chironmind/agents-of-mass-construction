---
type: review
summary: Codex lap 1 on the leak check's rewrite mode (wave 2)
phase: 1
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a236a0-3251-7443-8a58-5f47ff8a9ab6
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 9b90513a21a34bc9f5fd4f6171617cb728c44d90
---

# Codex lap 1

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

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `tools/leak_check.py:321` — New functionality violates the required rescan and exit-code contract for absolute PATH arguments. Rewriter.path() replaces the home prefix with '~' even when the selected path was not renamed. Git treats that tilde literally and selects no files, allowing exit 0 while an unrewritten email remains. Read-only probes confirmed that Git selects the permitted file through its absolute path but selects nothing through the rewritten tilde path. This is blocking because the rewrite can falsely report a clean result. **Fix:** Normalize PATH arguments to repository-relative paths before applying rename transformations and rescan those actual paths.
2. **BLOCKING** — `tools/leak_check.py:260` — New functionality breaks rule 1's requirement to preserve working links when combined with rule 6. With the existing synthetic never-flag word Lantern, an absolute link from docs/notes.md to docs/Lantern.md becomes Lantern.md, which loses the slash needed for rule 5 to recognize the name; rule 6 nevertheless renames the target to docs/project-c.md. In-memory probes confirmed both transformations and that the resulting broken link has no scan hit. This blocks the promised link preservation and the subsequent link check. **Fix:** Apply rule 6's path mapping to the link target and source folder before computing the relative target, preserving the line and fragment suffixes.
3. **MINOR** — `tools/leak_check.py:250` — New functionality incompletely implements rule 2 for ordinary sentence-ending punctuation. An in-memory probe of 'The home directory is /home/<name>.' with that synthetic home left the home path unchanged because the trailing period fails the negative lookahead. The committed home-path alternative then prevents username replacement. The rescan still reports the hit, limiting the impact to a failed rewrite of this input; this is MINOR. **Fix:** Allow sentence-ending punctuation after the current home path while retaining protection against matching longer home-directory names.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `tools/leak_check.py:321` — New functionality violates the required rescan and exit-code contract for absolute PATH arguments. Rewriter.path() replaces the home prefix with '~' even when the selected path was not renamed. Git treats that tilde literally and selects no files, allowing exit 0 while an unrewritten email remains. Read-only probes confirmed that Git selects the permitted file through its absolute path but selects nothing through the rewritten tilde path. This is blocking because the rewrite can falsely report a clean result. **Fix:** Normalize PATH arguments to repository-relative paths before applying rename transformations and rescan those actual paths.
2. **L1-2** **BLOCKING** — `tools/leak_check.py:260` — New functionality breaks rule 1's requirement to preserve working links when combined with rule 6. With the existing synthetic never-flag word Lantern, an absolute link from docs/notes.md to docs/Lantern.md becomes Lantern.md, which loses the slash needed for rule 5 to recognize the name; rule 6 nevertheless renames the target to docs/project-c.md. In-memory probes confirmed both transformations and that the resulting broken link has no scan hit. This blocks the promised link preservation and the subsequent link check. **Fix:** Apply rule 6's path mapping to the link target and source folder before computing the relative target, preserving the line and fragment suffixes.
3. **L1-3** **MINOR** — `tools/leak_check.py:250` — New functionality incompletely implements rule 2 for ordinary sentence-ending punctuation. An in-memory probe of 'The home directory is /home/<name>.' with that synthetic home left the home path unchanged because the trailing period fails the negative lookahead. The committed home-path alternative then prevents username replacement. The rescan still reports the hit, limiting the impact to a failed rewrite of this input; this is MINOR. **Fix:** Allow sentence-ending punctuation after the current home path while retaining protection against matching longer home-directory names.

## Outcome

2026-12-02
- L1-1: fixed in `b1d22933`: each PATH is made repo-relative before the rename rules, so the rescan runs on paths git selects; new test `test_an_absolute_path_is_rescanned_at_its_files`. Gate `phase-1/wave-2/add-the-leak-checks-rewrite-mode` round 2, resolved.
- L1-2: fixed in `b1d22933`: rule 1 maps the link target and the source folder through rule 6 before computing the relative link; new test `test_rule_1_a_link_to_a_file_rule_6_renames_follows_the_new_path`. Gate round 2, resolved.
- L1-3: fixed in `b1d22933`, with gate note G1-1 (the same defect): the home path followed by `.`, `-` or `_` becomes `~`, and `<home>.old` or `<home>-2` stay; new test `test_rule_2_a_home_path_ending_a_sentence_becomes_the_tilde`. Gate round 2, resolved.
- Candidate C11 (a tracked file missing from disk): left open by the owner, no code; `docs/KNOWN-ISSUES.md` line, decision `supporting/decisions/20261202T120935Z-build-phase-1-c11-missing-file-left-open.md`.
- Laps used: 1 of 5; 4 left.
- Reviewed: `9b90513a`. Fixed: `b1d22933` (after merging the phase branch, `ef2b858e`).
- follow-up review: due (lap 2)
