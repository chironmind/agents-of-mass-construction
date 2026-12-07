---
type: review
summary: Codex lap 1 on phase 3's plan: not ready, one blocking finding (row 6's Re-checked marker on every older fact contradicts the owner's tool-facts decision)
phase: 3
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a250d9-41dd-7dd2-82f7-5ff4c048a24d
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer of docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md for the project in this
repository. Read only: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/risks.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md, docs/BACKLOG.md (lines 2244-2274: entry B116, and lines 185-205: entry B30; both entries' Plan line names the intake record), docs/deliverables/d0003-public-ci-and-marketplace/supporting/intake.md (lines 10-33 and 88-105), and the owner's decision records the plan cites: docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T133000Z-plan-phase-3-candidate-c7-plugin-path-after-update.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T133122Z-plan-phase-3-candidate-c8-ci-codex-pin.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T134515Z-plan-phase-3-icon.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T135132Z-plan-phase-3-icon-path.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T134515Z-plan-phase-3-tool-facts.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T134516Z-plan-phase-3-install-texts.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T140002Z-plan-phase-3-gate-note-n1-2-ideas-route.md. Do not look anywhere else.

Report missing necessary context instead of guessing.

What this document must do: split phase 3 (marketplace) of the spec into waves of briefs, say which run in parallel, and end with a table, one line per brief, giving its wave, title and files, including every existing test that pins the behaviour it changes. Its `ui` is no, so it has no User interface section.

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

1. **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md:210` — The new release re-check instructions require every older Checked block to receive a Re-checked marker (lines 198–210), and require a test enforcing that. However, decision 2 (lines 222–227 and its cited owner record) explicitly leaves screen-dependent facts not re-checked; risks.md:94–95 also permits skipping the Codex probe when usage blocks it. When either authorized skip occurs, truthful reporting fails the prescribed test, or the builder adds a misleading verification claim. This blocks a consistent build gate; it is a contradiction in planned functionality, not a confirmed regression. **Fix:** Make the instructions and test distinguish successfully re-checked facts from skipped facts, requiring an explicit Not re-checked reason for each skipped check instead of an unconditional Re-checked marker.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md:210` — The new release re-check instructions require every older Checked block to receive a Re-checked marker (lines 198–210), and require a test enforcing that. However, decision 2 (lines 222–227 and its cited owner record) explicitly leaves screen-dependent facts not re-checked; risks.md:94–95 also permits skipping the Codex probe when usage blocks it. When either authorized skip occurs, truthful reporting fails the prescribed test, or the builder adds a misleading verification claim. This blocks a consistent build gate; it is a contradiction in planned functionality, not a confirmed regression. **Fix:** Make the instructions and test distinguish successfully re-checked facts from skipped facts, requiring an explicit Not re-checked reason for each skipped check instead of an unconditional Re-checked marker.

## Outcome

2026-12-07
- L1-1: fixed in 541e47a (row 6: each older `Checked …` line is followed by either a `Re-checked …` or a `Not re-checked at 2.1.337: <reason>` line, and its test accepts either; gate 5 on phase-3/plan, pass). Checker-verified; lap 2 reviews it.
- Gate notes: N5-1 (minor, where row 6's mark goes) open from round 5; it goes to a fresh writer before lap 2.
- Laps used: 1 of 5; left: 4.
- Reviewed commit: d9c09cf. Fixed commit: 541e47a.
- follow-up review: due
