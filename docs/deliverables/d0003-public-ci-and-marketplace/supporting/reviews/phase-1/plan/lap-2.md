---
type: review
summary: Codex lap 2 on phase 1's plan and spec-change proposal
phase: 1
lap: 2
verdict: ready with edits
reviewer: codex
codex_session: 01a24b7f-98cd-7632-8946-5244c60ccfc6
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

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

This is lap 2; the document has changed since lap 1. Read everything the first paragraph lists, in full. These findings were open after lap 1; `resolved` uses
their numbers:
1. **L1-1** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/supporting/phase-1-spec-change.md:25` — Proposed scope change: Changes 2–3 permit the designer, an AMC agent, to write under /tmp, contradicting spec.md's goal at lines 33–34 and docs/GLOSSARY.md's run-boundary definition at line 49. Keeping the goal's wording while instructing agents to reinterpret it changes its substance, contrary to this proposal's prohibition on changing goals. The Artifact alternative remains unprobed (plan.md:228–236); necessity of the exception is therefore unverified. **Fix:** Withdraw Changes 2–3 and resolve the designer's in-project workflow through an Artifact probe and an explicit brief before approval.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:256` — Existing limitation with an incorrectly sequenced repair: spec.md:78–86 requires in-project TMPDIR and records that the common suite fails there until repaired; plan.md:20–23 confirms that failure. Nevertheless, the repair follows claude-usage-windows-unknown in wave 2. Since every brief must pass the common suite (spec.md:137–146), wave 1 cannot clear its required checks to reach the repair. No interim workaround is specified. **Fix:** Put test-temp-folder-in-project in a prerequisite wave and schedule claude-usage-windows-unknown afterward to avoid their shared test file.
3. **L1-3** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:62` — New restriction conflicts with existing required behaviour: the outside-read allowance omits the leak check's private list and project-folder-name inputs, which docs/GLOSSARY.md:30 and :41 explicitly describe. Row 3 then forbids every outside read not allowed by that section (lines 106–110), while spec.md:144–146 requires the leak check on every brief and merge. An agent must therefore violate the new restriction or prevent the required check from using its documented inputs; this is a planning contradiction, not an observed runtime regression. **Fix:** Explicitly allow the mandatory leak check to read its existing private-list and project-folder-name inputs solely for that check.
4. **L1-4** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:145` — New workflow gap: the issue route is placed after 'Checks on the phase branch', then commits backlog entries or issue drafts before approval (lines 150–156), without requiring another check pass. Whenever notes are selected, the approval can therefore cover a different tree from the checked tree, leaving new backlog and potentially sensitive draft content outside the required backlog and leak checks (spec.md:89 and :141–146). The supplied plan provides no revalidation guarantee; no runtime regression is claimed. **Fix:** Complete the issue route's phase-branch edits before the final merge checks and require those checks to rerun after any subsequent edit before approval.
5. **L1-5** **MINOR** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:183` — New plan instruction contradicts the existing leftover-check definition: docs/GLOSSARY.md:32 explicitly includes codex/, but the prescribed search excludes it. The earlier lookup cannot establish that references remain absent after implementation, so stale cross-edition references could escape this check. No resulting breakage is established, making this minor. **Fix:** Include codex/ in each brief's leftover search and explicitly list any intentional surviving references.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0003-public-ci-and-marketplace/supporting/phase-1-spec-change.md:8–19 retains only the meter-definition change, while phase-1/plan.md:188–201 adds an explicit project-only designer brief.
2. **RESOLVED** — docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:264–271 places the test-temp repair alone in wave 1 and the usage change afterward.
3. **RESOLVED** — docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:68–70 explicitly permits the leak check's private-list and project-folder-name reads solely for that check.
4. **RESOLVED** — docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:149–152 moves issue-route commits before merge checks and requires rerunning checks after subsequent phase-branch commits.
5. **RESOLVED** — docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:203–217 includes codex/ in leftover searches and identifies intentional surviving references.

### Findings

1. **MINOR** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md:23` — Incomplete revision of the review inputs, not a confirmed runtime regression: the risk report still describes withdrawn spec-change Changes 2–3 and requires an Artifact probe before approval (lines 23–24 and 47–48), whereas plan.md:188–201 prohibits scratchpad writes and :249–253 proposes accepting explicitly unprobed behavior because the tool is unavailable. Following the stale mitigation can send the next reviewer back to a prerequisite the revised plan cannot satisfy, creating avoidable review loops. MINOR because the operative boundary is clear; Artifact prompt handling and recovery remain untested. **Fix:** Update the risk report to assess row 10's project-only workflow and proposed acceptance of its untested Artifact behavior, removing the withdrawn exception and reconciling the preapproval probe requirement.

**Verdict:** ready with edits

## Open findings

1. **L2-1** **MINOR** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md:23` — Incomplete revision of the review inputs, not a confirmed runtime regression: the risk report still describes withdrawn spec-change Changes 2–3 and requires an Artifact probe before approval (lines 23–24 and 47–48), whereas plan.md:188–201 prohibits scratchpad writes and :249–253 proposes accepting explicitly unprobed behavior because the tool is unavailable. Following the stale mitigation can send the next reviewer back to a prerequisite the revised plan cannot satisfy, creating avoidable review loops. MINOR because the operative boundary is clear; Artifact prompt handling and recovery remain untested. **Fix:** Update the risk report to assess row 10's project-only workflow and proposed acceptance of its untested Artifact behavior, removing the withdrawn exception and reconciling the preapproval probe requirement.

## Outcome

2026-12-06
- L2-1 [minor]: fixed in the risk report (gate 2 on phase-1/risks, then its notes to gate 4, 329bdb0). Checker-verified; lap 3 reviews it.
- Also changed in this revision, for lap 3: the plan's rows codex-brief-step (candidate C2, the user's decision) and issue-route-at-merge's rerun of the checks on main (candidate C3), the risk report's section 4 mitigation applied to row test-temp-folder-in-project, and the reads list's tool build (G6-1). Plan gates 5-7, last cd919e2.
- Laps used: 2 of 5; left: 3.
- Reviewed commit: 07fec45. Fixed commits: up to cd919e2.
- follow-up review: due
