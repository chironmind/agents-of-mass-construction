---
type: review
summary: Codex lap 1 on the change that cleans the other supporting records and the backlog (swap list and sample): ready with edits.
phase: 1
lap: 1
verdict: ready with edits
reviewer: codex
codex_session: 01a237f3-954d-7000-813e-de65aa2b20e0
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 8d830955fdbc1abdf3876e2061e920e6a767ad39
---

# Codex lap 1

## Prompt

You are the adversarial reviewer of the change for one brief, in this worktree.
Read only: docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md, the diff from `git diff amc/d0002/phase-1...HEAD` as below, and docs/GLOSSARY.md. Do not look anywhere else. The change has already passed its
brief's test, the project's checks, and the check that it changes only the brief's files.
This change is a bulk rewrite too large to read whole, so by the owner's decision you read, instead of the whole diff and every file it touches: the evidence file `~/Projects/amc/docs/supporting/temp/gate-tools-20261202T155341Z-1/evidence-clean-the-other-supporting-records-and-the-backlog.md`, generated from that diff (every distinct text swap, its changed words whole, with counts and an example file:line; every one-sided edit; every file status other than a plain modify; and a sample of files), and the full diff of each file under its `## Sample` (`git diff amc/d0002/phase-1...HEAD -- <file>`). Open another touched file's diff only to settle a swap or edit the evidence shows.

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

1. **MINOR** — `docs/supporting/release-3/summary.md:47` — Confirmed rewrite error: the brief requires each project's assigned label. The original parenthetical shorthand identified two projects, but `project-ag and project-ah` now implies `project-ah`; the sampled plan and codex-session-2.md identify the second project as `project-ah`. Readers cannot consistently trace the summary's release-hold condition to those records. MINOR because the detailed plan and handoff retain the correct project list. **Fix:** Replace `project-ag and project-ah` with `project-ag and project-ah`.

**Verdict:** ready with edits

## Open findings

1. **L1-1** **MINOR** — `docs/supporting/release-3/summary.md:47` — Confirmed rewrite error: the brief requires each project's assigned label. The original parenthetical shorthand identified two projects, but `project-ag and project-ah` now implies `project-ah`; the sampled plan and codex-session-2.md identify the second project as `project-ah`. Readers cannot consistently trace the summary's release-hold condition to those records. MINOR because the detailed plan and handoff retain the correct project list. **Fix:** Replace `project-ag and project-ah` with `project-ag and project-ah`.

## Outcome

2026-12-02
- L1-1 (minor): fixed in `197b94ca`, gate round 3 (recheck) resolved.
- The gate's minor notes G1-1, G2-1 and G2-2 (two-word and compound name leftovers), fixed in the same commit by the owner's decision `supporting/decisions/20261202T180652Z-build-phase-1-two-word-name-leftovers-scripted-fix-per-brief.md`: gate round 3 resolved. Round 3 opened G3-1 (minor), for the next fix.
- Laps used: 1 of 5; 4 left.
- Reviewed: `8d830955`. Fixed: `197b94ca`.
- follow-up review: due
