---
type: review
summary: Codex lap 2 on the leak check's rewrite mode (wave 2)
phase: 1
lap: 2
verdict: not ready
reviewer: codex
codex_session: 01a236ae-01b8-7042-9141-4236a5cfcbd1
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: b1d22933b2bc4cc4364c2cfcd9b45a81c95603f8
---

# Codex lap 2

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

This is lap 2; the change has been revised since lap 1. Read
everything the first paragraph lists, in full. These findings were open after lap 1;
`resolved` uses their numbers:
1. **L1-1** **BLOCKING** — `tools/leak_check.py:321` — New functionality violates the required rescan and exit-code contract for absolute PATH arguments. Rewriter.path() replaces the home prefix with '~' even when the selected path was not renamed. Git treats that tilde literally and selects no files, allowing exit 0 while an unrewritten email remains. Read-only probes confirmed that Git selects the permitted file through its absolute path but selects nothing through the rewritten tilde path. This is blocking because the rewrite can falsely report a clean result. **Fix:** Normalize PATH arguments to repository-relative paths before applying rename transformations and rescan those actual paths.
2. **L1-2** **BLOCKING** — `tools/leak_check.py:260` — New functionality breaks rule 1's requirement to preserve working links when combined with rule 6. With the existing synthetic never-flag word Lantern, an absolute link from docs/notes.md to docs/Lantern.md becomes Lantern.md, which loses the slash needed for rule 5 to recognize the name; rule 6 nevertheless renames the target to docs/project-c.md. In-memory probes confirmed both transformations and that the resulting broken link has no scan hit. This blocks the promised link preservation and the subsequent link check. **Fix:** Apply rule 6's path mapping to the link target and source folder before computing the relative target, preserving the line and fragment suffixes.
3. **L1-3** **MINOR** — `tools/leak_check.py:250` — New functionality incompletely implements rule 2 for ordinary sentence-ending punctuation. An in-memory probe of 'The home directory is /home/<name>.' with that synthetic home left the home path unchanged because the trailing period fails the negative lookahead. The committed home-path alternative then prevents username replacement. The rescan still reports the hit, limiting the impact to a failed rewrite of this input; this is MINOR. **Fix:** Allow sentence-ending punctuation after the current home path while retaining protection against matching longer home-directory names.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — tools/leak_check.py:323–325 normalizes absolute PATH arguments to repository-relative paths before applying rename transformations.
2. **RESOLVED** — tools/leak_check.py:257–262 maps both source and target before relativizing, fixing the reported docs/Lantern.md case while retaining suffixes.
3. **RESOLVED** — tools/leak_check.py:251 accepts sentence-ending punctuation, and an in-memory probe confirmed that the reported home-path sentence now becomes '~.'.

### Findings

1. **BLOCKING** — `tools/leak_check.py:264` — New functionality: rule 1 still breaks working links in a distinct case. With the existing synthetic never-flag word Lantern, an absolute link from docs/notes.md to root-level Lantern.md becomes ../Lantern.md, then this second names() pass changes it to ../project-c.md. Rule 6 leaves Lantern.md unchanged because its repository-relative filename contains no slash. An in-memory filesystem probe of main('--rewrite', '.') confirmed exit 0 with two files and zero hits despite the missing link target. This blocks the promised link preservation and subsequent link check; it is not an established regression. **Fix:** Protect link targets already mapped and relativized by rule 1 from the subsequent names() pass, and add a regression test for a root-level never-flag filename.

**Verdict:** not ready

## Open findings

1. **L2-1** **BLOCKING** — `tools/leak_check.py:264` — New functionality: rule 1 still breaks working links in a distinct case. With the existing synthetic never-flag word Lantern, an absolute link from docs/notes.md to root-level Lantern.md becomes ../Lantern.md, then this second names() pass changes it to ../project-c.md. Rule 6 leaves Lantern.md unchanged because its repository-relative filename contains no slash. An in-memory filesystem probe of main('--rewrite', '.') confirmed exit 0 with two files and zero hits despite the missing link target. This blocks the promised link preservation and subsequent link check; it is not an established regression. **Fix:** Protect link targets already mapped and relativized by rule 1 from the subsequent names() pass, and add a regression test for a root-level never-flag filename.

## Outcome

2026-12-02
- L1-1, L1-2, L1-3: resolved at lap 2.
- L2-1: fixed in `7d6e414d`: rules 2 to 5 run only on the text between rule 1's link targets, so a target rules 1 and 6 settled is not relabelled; new test `test_rule_1_a_link_to_a_root_file_rule_6_keeps_still_reaches_it` (the first run on that case exits 1, the rescan reporting the remaining path-form never-flag word, which the gate checker found matches the brief). Gate `phase-1/wave-2/add-the-leak-checks-rewrite-mode` round 3, resolved.
- Candidate C12 (an absolute PATH through a symlinked folder): left open by the owner, no code; `docs/KNOWN-ISSUES.md` line, decision `supporting/decisions/20261202T121722Z-build-phase-1-c12-symlinked-path-left-open.md`. Candidate C13 (a second run on such a link relabels it): found a separate case by gate round 3, put to the owner.
- Laps used: 2 of 5; 3 left.
- Reviewed: `b1d22933`. Fixed: `7d6e414d` (after merging the phase branch, `854c55fb`).
- follow-up review: due (lap 3)
