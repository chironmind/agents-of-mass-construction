---
type: review
summary: Codex lap 1 on phase 1's plan and spec-change proposal: not ready, 4 blocking, 1 minor
phase: 1
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a24b74-2016-7c83-b927-74506ff34ce4
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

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

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/supporting/phase-1-spec-change.md:25` — Proposed scope change: Changes 2–3 permit the designer, an AMC agent, to write under /tmp, contradicting spec.md's goal at lines 33–34 and docs/GLOSSARY.md's run-boundary definition at line 49. Keeping the goal's wording while instructing agents to reinterpret it changes its substance, contrary to this proposal's prohibition on changing goals. The Artifact alternative remains unprobed (plan.md:228–236); necessity of the exception is therefore unverified. **Fix:** Withdraw Changes 2–3 and resolve the designer's in-project workflow through an Artifact probe and an explicit brief before approval.
2. **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:256` — Existing limitation with an incorrectly sequenced repair: spec.md:78–86 requires in-project TMPDIR and records that the common suite fails there until repaired; plan.md:20–23 confirms that failure. Nevertheless, the repair follows claude-usage-windows-unknown in wave 2. Since every brief must pass the common suite (spec.md:137–146), wave 1 cannot clear its required checks to reach the repair. No interim workaround is specified. **Fix:** Put test-temp-folder-in-project in a prerequisite wave and schedule claude-usage-windows-unknown afterward to avoid their shared test file.
3. **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:62` — New restriction conflicts with existing required behaviour: the outside-read allowance omits the leak check's private list and project-folder-name inputs, which docs/GLOSSARY.md:30 and :41 explicitly describe. Row 3 then forbids every outside read not allowed by that section (lines 106–110), while spec.md:144–146 requires the leak check on every brief and merge. An agent must therefore violate the new restriction or prevent the required check from using its documented inputs; this is a planning contradiction, not an observed runtime regression. **Fix:** Explicitly allow the mandatory leak check to read its existing private-list and project-folder-name inputs solely for that check.
4. **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:145` — New workflow gap: the issue route is placed after 'Checks on the phase branch', then commits backlog entries or issue drafts before approval (lines 150–156), without requiring another check pass. Whenever notes are selected, the approval can therefore cover a different tree from the checked tree, leaving new backlog and potentially sensitive draft content outside the required backlog and leak checks (spec.md:89 and :141–146). The supplied plan provides no revalidation guarantee; no runtime regression is claimed. **Fix:** Complete the issue route's phase-branch edits before the final merge checks and require those checks to rerun after any subsequent edit before approval.
5. **MINOR** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:183` — New plan instruction contradicts the existing leftover-check definition: docs/GLOSSARY.md:32 explicitly includes codex/, but the prescribed search excludes it. The earlier lookup cannot establish that references remain absent after implementation, so stale cross-edition references could escape this check. No resulting breakage is established, making this minor. **Fix:** Include codex/ in each brief's leftover search and explicitly list any intentional surviving references.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/supporting/phase-1-spec-change.md:25` — Proposed scope change: Changes 2–3 permit the designer, an AMC agent, to write under /tmp, contradicting spec.md's goal at lines 33–34 and docs/GLOSSARY.md's run-boundary definition at line 49. Keeping the goal's wording while instructing agents to reinterpret it changes its substance, contrary to this proposal's prohibition on changing goals. The Artifact alternative remains unprobed (plan.md:228–236); necessity of the exception is therefore unverified. **Fix:** Withdraw Changes 2–3 and resolve the designer's in-project workflow through an Artifact probe and an explicit brief before approval.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:256` — Existing limitation with an incorrectly sequenced repair: spec.md:78–86 requires in-project TMPDIR and records that the common suite fails there until repaired; plan.md:20–23 confirms that failure. Nevertheless, the repair follows claude-usage-windows-unknown in wave 2. Since every brief must pass the common suite (spec.md:137–146), wave 1 cannot clear its required checks to reach the repair. No interim workaround is specified. **Fix:** Put test-temp-folder-in-project in a prerequisite wave and schedule claude-usage-windows-unknown afterward to avoid their shared test file.
3. **L1-3** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:62` — New restriction conflicts with existing required behaviour: the outside-read allowance omits the leak check's private list and project-folder-name inputs, which docs/GLOSSARY.md:30 and :41 explicitly describe. Row 3 then forbids every outside read not allowed by that section (lines 106–110), while spec.md:144–146 requires the leak check on every brief and merge. An agent must therefore violate the new restriction or prevent the required check from using its documented inputs; this is a planning contradiction, not an observed runtime regression. **Fix:** Explicitly allow the mandatory leak check to read its existing private-list and project-folder-name inputs solely for that check.
4. **L1-4** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:145` — New workflow gap: the issue route is placed after 'Checks on the phase branch', then commits backlog entries or issue drafts before approval (lines 150–156), without requiring another check pass. Whenever notes are selected, the approval can therefore cover a different tree from the checked tree, leaving new backlog and potentially sensitive draft content outside the required backlog and leak checks (spec.md:89 and :141–146). The supplied plan provides no revalidation guarantee; no runtime regression is claimed. **Fix:** Complete the issue route's phase-branch edits before the final merge checks and require those checks to rerun after any subsequent edit before approval.
5. **L1-5** **MINOR** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:183` — New plan instruction contradicts the existing leftover-check definition: docs/GLOSSARY.md:32 explicitly includes codex/, but the prescribed search excludes it. The earlier lookup cannot establish that references remain absent after implementation, so stale cross-edition references could escape this check. No resulting breakage is established, making this minor. **Fix:** Include codex/ in each brief's leftover search and explicitly list any intentional surviving references.

## Outcome

2026-12-06
- L1-1, L1-2, L1-3, L1-4, L1-5: fixed in 9737c17 (the plan; gate 4 on phase-1/plan, pass) and f0b31b2 (the proposal, Changes 2 and 3 withdrawn; gate 4 on phase-1/spec-change, pass). Checker-verified; lap 2 reviews them.
- Gate notes fixed in the same revision: G3-1 on phase-1/plan, G3-1 on phase-1/spec-change (resolved). Open: G4-1 [minor] on phase-1/spec-change, for lap 2 to confirm.
- Laps used: 1 of 5; left: 4.
- Reviewed commit: 67472ca. Fixed commits: f0b31b2, 9737c17.
- follow-up review: due
