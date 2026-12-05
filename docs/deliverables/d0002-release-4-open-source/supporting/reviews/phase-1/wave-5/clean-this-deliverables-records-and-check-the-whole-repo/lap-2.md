---
type: review
summary: Codex lap 2 on wave 5's records cleanup: ready; L1-1 resolved, no new findings
phase: 1
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a23878-457d-7d03-a325-26becff219de
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 33b9fd0d1f50dfbbe4a23113efb4467a8bd0db29
---

# Codex lap 2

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

This is lap 2; the change has been revised since lap 1. Read
everything the first paragraph lists, in full. These findings were open after lap 1;
`resolved` uses their numbers:

1. **L1-1** **MINOR** — `docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T092856Z-briefs-phase-1-name-matching-ignores-case.md:8` — Incomplete cleanup: the brief requires two-word name leftovers to become the label alone, but this line retains a project's second word after a generic label placeholder. The removed display-name example confirms the fragment's origin. The passing leftover check misses this form because it matches concrete labels. This predates the revision, so it is not a confirmed regression; MINOR because one partial name remains without a demonstrated execution or handoff failure. **Fix:** Handle the generic label placeholder in the scripted leftover step and its check, removing the remaining project-name suffix.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T092856Z-briefs-phase-1-name-matching-ignores-case.md:8 now retains only the generic label placeholder, with the project-name suffix removed.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome

2026-12-02
- L1-1 (minor): resolved at lap 2 (fixed in `33b9fd0d`, gate round 3).
- Laps used: 2 of 5; 3 left.
- Reviewed: `33b9fd0d`. No fix after this lap.
- follow-up review: complete
