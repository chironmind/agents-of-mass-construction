---
type: review
summary: Codex lap 1 on phase 2's plan: not ready, one blocking finding (each brief's leftover check would hit wording a later wave removes)
phase: 2
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a24e1c-ac37-7253-a15a-897303e4d3e3
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer of docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md for the project in this
repository. Read only: docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/risks.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/closeout.md, docs/BACKLOG.md (lines 1411-1445: entry B86, whose Plan line names the intake record), docs/deliverables/d0003-public-ci-and-marketplace/supporting/intake.md (lines 10-57). Do not look anywhere else.

Report missing necessary context instead of guessing.

What this document must do: split phase 2 (same-vendor-reviewer) of the spec into waves of briefs, say which run in parallel, and end with a table, one line per brief, giving its wave, title and files, including every existing test that pins the behaviour it changes. Its `ui` is yes, and there is no design folder: it adds a User interface section giving the screens, their content, layout and interactions, and the files that render them.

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

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md:189` — New planning contradiction, not a confirmed regression: every brief must run the global leftover check and return only the listed exceptions. However, wave 1 necessarily retains the host's “No fallback reviewer” and “no settings of its own” wording, whose removal belongs to wave 3 (lines 152–156). Neither occurrence is an allowed exception (lines 192–198). Following the plan therefore blocks earlier briefs or forces agents to edit files outside their assigned scope. **Fix:** Scope each brief's leftover check to its own removals, allowing explicitly identified occurrences owned by later briefs until those briefs land.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md:189` — New planning contradiction, not a confirmed regression: every brief must run the global leftover check and return only the listed exceptions. However, wave 1 necessarily retains the host's “No fallback reviewer” and “no settings of its own” wording, whose removal belongs to wave 3 (lines 152–156). Neither occurrence is an allowed exception (lines 192–198). Following the plan therefore blocks earlier briefs or forces agents to edit files outside their assigned scope. **Fix:** Scope each brief's leftover check to its own removals, allowing explicitly identified occurrences owned by later briefs until those briefs land.

## Outcome

2026-12-07
- L1-1: fixed in 4bed956 (the plan's `### Lines that stay`: each brief's leftover check covers only its own row's removals, with wave 3's occurrences allowed until it lands; gate 4 on phase-2/plan, pass). Checker-verified; lap 2 reviews it.
- Gate notes: none open on phase-2/plan.
- Laps used: 1 of 5; left: 4.
- Reviewed commit: 1e13cd4. Fixed commit: 4bed956.
- follow-up review: due
