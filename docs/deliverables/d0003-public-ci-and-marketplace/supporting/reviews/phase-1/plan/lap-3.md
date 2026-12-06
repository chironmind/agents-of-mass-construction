---
type: review
summary: Codex lap 3 on phase 1's plan: the lap 2 fix and minor fix
phase: 1
lap: 3
verdict: not ready
reviewer: codex
codex_session: 01a24bb4-2ed4-78f2-8a16-08c773afb416
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 3

## Prompt

You are the adversarial reviewer of docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md and docs/deliverables/d0003-public-ci-and-marketplace/supporting/phase-1-spec-change.md for the project in this
repository. Read only: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/phase-1-spec-change.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md. Do not look anywhere else.

Report missing necessary context instead of guessing.

What this document must do: split phase 1 (agent-rules) of the spec into waves of briefs, say which run in parallel, and end with a table, one line per brief, giving its wave, title and files, including every existing test that pins the behaviour it changes. Its `ui` is yes, and there is no design folder: it adds a User interface section giving the screens, their content, layout and interactions, and the files that render them. With the spec-change proposal: each change gives its document, section heading, current text word for word and proposed text, and none changes goals, non-goals or phases.

Review as an adversary, but only for what matters:
1. Contradictions within the document, or with its inputs or the glossary.
2. Gaps that would leave a later stage or an agent unable to act.
3. Wording an agent would plausibly misread in a way that changes what it does.
4. Anything likely to cause bloat or review loops that never end.
5. Keys, tokens or other secrets in any file you read.
Suggest no speculative edge cases.

A finding is BLOCKING when it stops the deliverable or its next stage (the next agent unable to act included), breaks a constraint of the spec, or breaks behaviour that worked; any other finding is MINOR.

No style or formatting findings. Report at most 10 findings, most important first, each
with its file, line (null if none), and one concrete remedy in `fix`. In `problem`, state
workflow/requirement, trigger, impact, evidence and reason for severity; distinguish a
confirmed regression (before revision and changed behaviour), an incomplete earlier fix,
an existing limitation, new functionality, or unknown origin. Label untested recovery and
uncertainty. First reported now does not establish a regression.

This is lap 3. These findings were open after lap 2;
`resolved` uses their numbers:
1. **L2-1** **MINOR** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md:23` — Incomplete revision of the review inputs, not a confirmed runtime regression: the risk report still describes withdrawn spec-change Changes 2–3 and requires an Artifact probe before approval (lines 23–24 and 47–48), whereas plan.md:188–201 prohibits scratchpad writes and :249–253 proposes accepting explicitly unprobed behavior because the tool is unavailable. Following the stale mitigation can send the next reviewer back to a prerequisite the revised plan cannot satisfy, creating avoidable review loops. MINOR because the operative boundary is clear; Artifact prompt handling and recovery remain untested. **Fix:** Update the risk report to assess row 10's project-only workflow and proposed acceptance of its untested Artifact behavior, removing the withdrawn exception and reconciling the preapproval probe requirement.
An incomplete fix keeps its ID.
Instead of the first paragraph's list, read only the relevant findings' files (a finding
that names a document by its role means its path in the first paragraph's list) and the
fix's diff, `git diff 46d9706464d6ad6aea1c49b3df617468238e79bb -- docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md docs/deliverables/d0003-public-ci-and-marketplace/supporting/phase-1-spec-change.md docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md docs/GLOSSARY.md`,
and the named affected-boundary evidence: docs/deliverables/d0003-public-ci-and-marketplace/spec.md (its `## Constraints` on the Codex brief and the run boundary, `## Checks`, and its frontmatter `merge:`), and the user's decision that added the plan's row codex-brief-step, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T134746Z-plan-phase-1-candidate-c2-codex-brief-step.md. In `resolved`, give each number with RESOLVED or NOT RESOLVED and one
sentence of evidence. Then report new problems in that diff, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md:23–24 now assesses the project-only Artifact workflow and removes the preapproval probe requirement, while line 48 defers verification until the tool is available.

### Findings

1. **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:133` — New restriction introduced by this diff; runtime impact is untested: the previous 'read nothing outside the project' becomes 'read or run nothing', allowing only task-supplied files and the named tool build; row 3 adds the same execution prohibition at lines 102–106. When required checks use ordinary executables installed outside the checkout, an agent can plausibly refuse them because the exceptions never permit the normal installed toolchain. This conflicts with spec.md:137–146's mandatory checks and exceeds its write-focused run boundary at lines 74–79. BLOCKING because following the new wording can prevent builders from running required checks. **Fix:** Explicitly permit the normal installed toolchain in both rows while retaining the restrictions on outside-project data reads and requiring agent, script and test writes to remain inside the project.

**Verdict:** not ready

## Open findings

1. **L3-1** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:133` — New restriction introduced by this diff; runtime impact is untested: the previous 'read nothing outside the project' becomes 'read or run nothing', allowing only task-supplied files and the named tool build; row 3 adds the same execution prohibition at lines 102–106. When required checks use ordinary executables installed outside the checkout, an agent can plausibly refuse them because the exceptions never permit the normal installed toolchain. This conflicts with spec.md:137–146's mandatory checks and exceeds its write-focused run boundary at lines 74–79. BLOCKING because following the new wording can prevent builders from running required checks. **Fix:** Explicitly permit the normal installed toolchain in both rows while retaining the restrictions on outside-project data reads and requiring agent, script and test writes to remain inside the project.

## Outcome

2026-12-06
- L3-1 [blocking]: fixed in 65060a6 (gate 8 on phase-1/plan, pass): the reads list and rows run-boundary-procedures and agents-follow-conventions permit installed tools; outside-project data reads stay restricted and writes stay in the project. Checker-verified; lap 4 reviews it.
- Laps used: 3 of 5; left: 2.
- Reviewed commit: 9f6304e. Fixed commit: 65060a6.
- follow-up review: due
