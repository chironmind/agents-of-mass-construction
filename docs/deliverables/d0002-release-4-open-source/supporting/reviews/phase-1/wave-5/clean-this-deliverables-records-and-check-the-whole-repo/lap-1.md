---
type: review
summary: Codex lap 1 on wave 5's records cleanup: ready with edits, one minor (a generic label placeholder still followed by a project name's second word)
phase: 1
lap: 1
verdict: ready with edits
reviewer: codex
codex_session: 01a23869-bded-7951-94d1-0af1b1c7e589
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: efb379d1093a9a1ab6255730021f40542e67d74d
---

# Codex lap 1

## Prompt

You are the adversarial reviewer of the change for one brief, in this worktree.
Read only: docs/deliverables/d0002-release-4-open-source/phase-1/wave-5/clean-this-deliverables-records-and-check-the-whole-repo.md, the diff from `git diff amc/d0002/phase-1...HEAD`, the files that diff
touches, and docs/GLOSSARY.md. Do not look anywhere else. The change has already passed its
brief's test, the project's checks, and the check that it changes only the brief's files.
The diff's removed lines hold personal data that this change removes, and your reply is kept in a tracked record: never quote a removed text, a name, or a word joined to a label; name it by its kind and give file:line.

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

1. **MINOR** — `docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T092856Z-briefs-phase-1-name-matching-ignores-case.md:8` — Incomplete cleanup: the brief requires two-word name leftovers to become the label alone, but this line retains a project's second word after a generic label placeholder. The removed display-name example confirms the fragment's origin. The passing leftover check misses this form because it matches concrete labels. This predates the revision, so it is not a confirmed regression; MINOR because one partial name remains without a demonstrated execution or handoff failure. **Fix:** Handle the generic label placeholder in the scripted leftover step and its check, removing the remaining project-name suffix.

**Verdict:** ready with edits

## Open findings

1. **L1-1** **MINOR** — `docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T092856Z-briefs-phase-1-name-matching-ignores-case.md:8` — Incomplete cleanup: the brief requires two-word name leftovers to become the label alone, but this line retains a project's second word after a generic label placeholder. The removed display-name example confirms the fragment's origin. The passing leftover check misses this form because it matches concrete labels. This predates the revision, so it is not a confirmed regression; MINOR because one partial name remains without a demonstrated execution or handoff failure. **Fix:** Handle the generic label placeholder in the scripted leftover step and its check, removing the remaining project-name suffix.

## Outcome

2026-12-02
- L1-1 (minor): fixed in `33b9fd0d`, gate round 3 (recheck) resolved. The brief's `test` cannot see this form (its leftover check matches concrete labels only) and is not the builder's to edit; the fix was made by the leftover script, extended to the generic placeholder, and checked by a search of the brief's files.
- Laps used: 1 of 5; 4 left.
- Reviewed: `efb379d1`. Fixed: `33b9fd0d`.
- follow-up review: due
