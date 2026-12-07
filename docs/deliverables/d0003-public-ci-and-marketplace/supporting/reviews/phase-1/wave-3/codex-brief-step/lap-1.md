---
type: review
summary: Lap 1 of the change that adds the Codex brief step to the briefs stage
phase: 1
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a24cfd-824f-7f32-b988-b78619682195
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 8b133c630830c28b1e340f92dba14063506f6f35
---

# Codex lap 1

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

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `common/reference/stages/briefs.md:12` — New functionality gap: when all table briefs are approved or merged but codex-brief.md is absent, line 10 directs the agent to Finishing before the added missing-file instruction. The required Codex handover can therefore remain unwritten, blocking the next Codex stage. This follows from the instruction ordering; execution of this resume path was not tested. **Fix:** Make the Finishing shortcut conditional on the required Codex brief being present, routing a missing Codex brief through drafting, review and approval first.
2. **BLOCKING** — `common/reference/stages/briefs.md:67` — The new gate route lacks necessary context: lines 63–65 require every brief to use a phase-<N>/brief/<slug> subject and supply its row, while lines 66–70 explicitly give the Codex brief neither a row nor that subject but still require the same gate. The replacement input is named, but the gate subject owning this check is not. The next agent must invent that routing before approval; actual command failure is unverified because the gate contract is outside the permitted reading scope. **Fix:** Specify in the new exception which existing gate subject owns the Codex brief's check, retaining the plan's ### Codex brief as its input and avoiding a separate per-row subject.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `common/reference/stages/briefs.md:12` — New functionality gap: when all table briefs are approved or merged but codex-brief.md is absent, line 10 directs the agent to Finishing before the added missing-file instruction. The required Codex handover can therefore remain unwritten, blocking the next Codex stage. This follows from the instruction ordering; execution of this resume path was not tested. **Fix:** Make the Finishing shortcut conditional on the required Codex brief being present, routing a missing Codex brief through drafting, review and approval first.
2. **L1-2** **BLOCKING** — `common/reference/stages/briefs.md:67` — The new gate route lacks necessary context: lines 63–65 require every brief to use a phase-<N>/brief/<slug> subject and supply its row, while lines 66–70 explicitly give the Codex brief neither a row nor that subject but still require the same gate. The replacement input is named, but the gate subject owning this check is not. The next agent must invent that routing before approval; actual command failure is unverified because the gate contract is outside the permitted reading scope. **Fix:** Specify in the new exception which existing gate subject owns the Codex brief's check, retaining the plan's ### Codex brief as its input and avoiding a separate per-row subject.

## Outcome

2026-12-06.
- L1-1 (blocking), L1-2 (blocking): fixed in e95b68b (gate round 2, recheck, pass), committed 18fcbe8.
- Gate notes G1-1, G1-2 (minor): fixed in the same commit, resolved in the same gate round.
- Laps used: 1 of 5; left: 4.
- Reviewed: 8b133c6; fixed: e95b68b (after the phase branch was merged in at 9545917).
- follow-up review: due (lap 2).
