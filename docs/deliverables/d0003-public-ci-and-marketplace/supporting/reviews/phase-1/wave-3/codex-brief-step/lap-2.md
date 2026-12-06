---
type: review
summary: Lap 2 of the change that adds the Codex brief step to the briefs stage, after the fix of L1-1 and L1-2
phase: 1
lap: 2
verdict: not ready
reviewer: codex
codex_session: 01a24d01-a9ee-76e3-bdc5-05159b9f5083
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: e95b68b8a0b08fa74d980f2533ec57f037c60fd2
---

# Codex lap 2

## Prompt

You are the adversarial reviewer of the change for one brief, in this worktree.
Read only: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/codex-brief-step.md, the diff from `git diff amc/d0003/phase-1...HEAD`, the files that diff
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
1. **L1-1** **BLOCKING** — `common/reference/stages/briefs.md:12` — New functionality gap: when all table briefs are approved or merged but codex-brief.md is absent, line 10 directs the agent to Finishing before the added missing-file instruction. The required Codex handover can therefore remain unwritten, blocking the next Codex stage. This follows from the instruction ordering; execution of this resume path was not tested. **Fix:** Make the Finishing shortcut conditional on the required Codex brief being present, routing a missing Codex brief through drafting, review and approval first.
2. **L1-2** **BLOCKING** — `common/reference/stages/briefs.md:67` — The new gate route lacks necessary context: lines 63–65 require every brief to use a phase-<N>/brief/<slug> subject and supply its row, while lines 66–70 explicitly give the Codex brief neither a row nor that subject but still require the same gate. The replacement input is named, but the gate subject owning this check is not. The next agent must invent that routing before approval; actual command failure is unverified because the gate contract is outside the permitted reading scope. **Fix:** Specify in the new exception which existing gate subject owns the Codex brief's check, retaining the plan's ### Codex brief as its input and avoiding a separate per-row subject.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — common/reference/stages/briefs.md:10–14 now prevents the Finishing shortcut when codex-brief.md is absent and explicitly requires drafting, review and approval.
2. **NOT RESOLVED** — common/reference/stages/briefs.md:70 assigns phase-<N>/brief/codex-brief despite the brief explicitly prohibiting that subject pattern for the Codex brief; an authorized existing gate subject remains unidentified within the permitted context.

### Findings

1. **BLOCKING** — `common/reference/stages/briefs.md:10` — New functionality gap: when all table briefs are approved or merged but codex-brief.md exists as a draft, the existence-only condition sends the run directly to Finishing, bypassing the review and approval required at lines 49–50 and 81–87. This can occur when resuming after drafting the previously missing Codex brief. Blocking because the next Codex stage lacks an approved handover; this recovery path was not executed, and the finding follows from the instruction ordering. **Fix:** Require the Codex brief to be approved before taking the Finishing shortcut, routing an existing unapproved draft through review and approval.

**Verdict:** not ready

## Open findings

1. **L1-2** **BLOCKING** — `common/reference/stages/briefs.md:67` — The new gate route lacks necessary context: lines 63–65 require every brief to use a phase-<N>/brief/<slug> subject and supply its row, while lines 66–70 explicitly give the Codex brief neither a row nor that subject but still require the same gate. The replacement input is named, but the gate subject owning this check is not. The next agent must invent that routing before approval; actual command failure is unverified because the gate contract is outside the permitted reading scope. **Fix:** Specify in the new exception which existing gate subject owns the Codex brief's check, retaining the plan's ### Codex brief as its input and avoiding a separate per-row subject.
2. **L2-1** **BLOCKING** — `common/reference/stages/briefs.md:10` — New functionality gap: when all table briefs are approved or merged but codex-brief.md exists as a draft, the existence-only condition sends the run directly to Finishing, bypassing the review and approval required at lines 49–50 and 81–87. This can occur when resuming after drafting the previously missing Codex brief. Blocking because the next Codex stage lacks an approved handover; this recovery path was not executed, and the finding follows from the instruction ordering. **Fix:** Require the Codex brief to be approved before taking the Finishing shortcut, routing an existing unapproved draft through review and approval.

## Outcome

2026-12-06.
- L1-2 (blocking): settled by the user's decision to correct the brief (`supporting/decisions/20261206T203459Z-build-phase-1-codex-brief-gate-subject.md`, commit df154b7; brief gate round 4, pass); `briefs.md` already named `phase-<N>/brief/codex-brief` from e95b68b, so no code change; confirmed in gate round 3, committed b946c66.
- L2-1 (blocking): fixed in 28962e1 (gate round 3, recheck, pass), committed b946c66.
- Laps used: 2 of 5; left: 3.
- Reviewed: e95b68b; fixed: 28962e1 (after the phase branch, with the corrected brief, was merged in at 0fbdf35).
- follow-up review: due (lap 3).
