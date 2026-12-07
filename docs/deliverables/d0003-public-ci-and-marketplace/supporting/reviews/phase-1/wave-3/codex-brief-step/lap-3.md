---
type: review
summary: Lap 3 of the change that adds the Codex brief step to the briefs stage, after the fix of L2-1 and the brief's correction for L1-2
phase: 1
lap: 3
verdict: ready
reviewer: codex
codex_session: 01a24d13-086e-7920-be46-7525535a35d5
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 28962e14772c8c75fe59890a7d14364c39ff5c60
---

# Codex lap 3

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

This is lap 3. These findings were open after lap 2;
`resolved` uses their numbers:
1. **L1-2** **BLOCKING** — `common/reference/stages/briefs.md:67` — The new gate route lacks necessary context: lines 63–65 require every brief to use a phase-<N>/brief/<slug> subject and supply its row, while lines 66–70 explicitly give the Codex brief neither a row nor that subject but still require the same gate. The replacement input is named, but the gate subject owning this check is not. The next agent must invent that routing before approval; actual command failure is unverified because the gate contract is outside the permitted reading scope. **Fix:** Specify in the new exception which existing gate subject owns the Codex brief's check, retaining the plan's ### Codex brief as its input and avoiding a separate per-row subject.
2. **L2-1** **BLOCKING** — `common/reference/stages/briefs.md:10` — New functionality gap: when all table briefs are approved or merged but codex-brief.md exists as a draft, the existence-only condition sends the run directly to Finishing, bypassing the review and approval required at lines 49–50 and 81–87. This can occur when resuming after drafting the previously missing Codex brief. Blocking because the next Codex stage lacks an approved handover; this recovery path was not executed, and the finding follows from the instruction ordering. **Fix:** Require the Codex brief to be approved before taking the Finishing shortcut, routing an existing unapproved draft through review and approval.
An incomplete fix keeps its ID.
Instead of the first paragraph's list, read only the relevant findings' files (a finding
that names a document by its role means its path in the first paragraph's list) and the
fix's diff, `git diff e95b68b8a0b08fa74d980f2533ec57f037c60fd2..HEAD -- common/reference/stages/briefs.md`,
and the named affected-boundary evidence. In `resolved`, give each number with RESOLVED or NOT RESOLVED and one
sentence of evidence. Then report new problems in that diff, at most 5.

Affected-boundary evidence for L1-2: in lap 2 it was NOT RESOLVED only because the brief said the Codex brief "has no `phase-<N>/brief/<slug>` subject". The user decided to correct the brief (decision record docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T203459Z-build-phase-1-codex-brief-gate-subject.md): its `## Context` → "Changes:" item 3 in docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/codex-brief-step.md now says "since the Codex brief is not a row; its gate subject is `phase-<N>/brief/codex-brief`". Read that item and common/reference/stages/briefs.md "Review and approval" step 1, where the fix of lap 1 named that subject.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — The amended brief names `phase-<N>/brief/codex-brief` at docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/codex-brief-step.md:46, matching common/reference/stages/briefs.md:70–71, which retains the plan's `### Codex brief` as input without a separate per-row subject.
2. **RESOLVED** — common/reference/stages/briefs.md:11 requires the Codex brief to be approved or merged before the Finishing shortcut, and line 14 explicitly routes an existing unapproved draft through review and approval.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome

2026-12-06.
- L1-2 (blocking): RESOLVED in lap 3, against the brief corrected by the user's decision (`supporting/decisions/20261206T203459Z-build-phase-1-codex-brief-gate-subject.md`).
- L2-1 (blocking): RESOLVED in lap 3 (fix 28962e1).
- No new findings.
- Laps used: 3 of 5; left: 2.
- Reviewed: 28962e1; fixed: none.
- follow-up review: complete.
