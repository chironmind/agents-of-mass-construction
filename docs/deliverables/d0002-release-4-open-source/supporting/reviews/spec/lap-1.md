---
type: review
summary: not ready: the leak check's exemption rule, its start during cleanup, and who sets up CodeQL
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a233d8-bead-7842-af82-10bb77dc2f78
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer of docs/deliverables/d0002-release-4-open-source/spec.md for the project in this
repository. Read only: docs/deliverables/d0002-release-4-open-source/spec.md, docs/GLOSSARY.md, docs/deliverables/d0002-release-4-open-source/supporting/intake.md, docs/deliverables/d0002-release-4-open-source/risks.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/spec.md. Do not look anywhere else.

Report missing necessary context instead of guessing.

What this document must do: goals, non-goals, constraints, phases, the commands that check the code and, optionally, the commands that check documents, and the decisions from intake, each pointing to the intake question it came from. The spec may cite the risk report and a gate's `## User decision`.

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

1. **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/spec.md:58` — Incomplete risk mitigation: the check must match folder names case-sensitively as whole words, yet 120 files contain matching ordinary words that must remain. The spec leaves their exemption undefined and prohibits a committed name list. Case sensitivity therefore does not resolve the documented collision. The next agent lacks a deterministic acceptance rule: enforcing the matcher prevents the required clean result, while exempting the entire name could retain actual project references. This blocks phase personal-data; it is not a demonstrated regression. **Fix:** Define a deterministic exemption rule that preserves ordinary prose, still rejects actual project references, and commits no private names, with synthetic acceptance examples for both cases.
2. **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/spec.md:115` — Incomplete earlier fix to gate G1-2: intake Q15 requires the leak check on every brief once added, but its command enters checks only at phase closeout. Lines 92–99 separately prescribe a checker brief and multiple cleanup briefs while 567 tracked files remain contaminated. Enforcing the whole-repository check immediately prevents those briefs from passing; delaying enforcement until closeout skips the agreed checks during cleanup. No bootstrap exception or staged acceptance rule resolves this conflict, which blocks the prescribed phase sequence. **Fix:** Record an owner-approved bootstrap sequence specifying each cleanup brief's leak-check requirement, when full-repository enforcement starts, and when its exact command enters checks.
3. **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/spec.md:87` — Incomplete earlier fix to gate G1-4: intake Q12 requires CodeQL to pass on outside PRs, but the spec assigns its setup neither to the CI phase nor to the by-hand release steps. Merely calling the route open leaves required functionality without an implementation owner or decision point; the gate recheck at line 36 acknowledges this omission. Following the enumerated work can leave outside PRs waiting for a required result nobody produces. Actual GitHub configuration is unverified; this is a blocking scope gap, not a confirmed regression. **Fix:** Record whether CodeQL is supplied by this deliverable's workflow or enabled during the by-hand release, and assign that setup explicitly to the corresponding step.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/spec.md:58` — Incomplete risk mitigation: the check must match folder names case-sensitively as whole words, yet 120 files contain matching ordinary words that must remain. The spec leaves their exemption undefined and prohibits a committed name list. Case sensitivity therefore does not resolve the documented collision. The next agent lacks a deterministic acceptance rule: enforcing the matcher prevents the required clean result, while exempting the entire name could retain actual project references. This blocks phase personal-data; it is not a demonstrated regression. **Fix:** Define a deterministic exemption rule that preserves ordinary prose, still rejects actual project references, and commits no private names, with synthetic acceptance examples for both cases.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/spec.md:115` — Incomplete earlier fix to gate G1-2: intake Q15 requires the leak check on every brief once added, but its command enters checks only at phase closeout. Lines 92–99 separately prescribe a checker brief and multiple cleanup briefs while 567 tracked files remain contaminated. Enforcing the whole-repository check immediately prevents those briefs from passing; delaying enforcement until closeout skips the agreed checks during cleanup. No bootstrap exception or staged acceptance rule resolves this conflict, which blocks the prescribed phase sequence. **Fix:** Record an owner-approved bootstrap sequence specifying each cleanup brief's leak-check requirement, when full-repository enforcement starts, and when its exact command enters checks.
3. **L1-3** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/spec.md:87` — Incomplete earlier fix to gate G1-4: intake Q12 requires CodeQL to pass on outside PRs, but the spec assigns its setup neither to the CI phase nor to the by-hand release steps. Merely calling the route open leaves required functionality without an implementation owner or decision point; the gate recheck at line 36 acknowledges this omission. Following the enumerated work can leave outside PRs waiting for a required result nobody produces. Actual GitHub configuration is unverified; this is a blocking scope gap, not a confirmed regression. **Fix:** Record whether CodeQL is supplied by this deliverable's workflow or enabled during the by-hand release, and assign that setup explicitly to the corresponding step.

## Outcome

2026-12-01. The reviewer's reply and the open findings above are unchanged.

- L1-1: fixed in 36caf5a8 with the owner's decision (`supporting/decisions/20261201T232058Z-spec-leak-check-private-list.md`); gate round 3 resolved it.
- L1-2: fixed in 36caf5a8 with the owner's decision (`supporting/decisions/20261201T232219Z-spec-leak-check-start.md`); gate round 3 resolved it.
- L1-3: fixed in 36caf5a8 with the owner's decision (`supporting/decisions/20261201T232241Z-spec-codeql-dropped.md`); gate round 3 resolved it.
- The same fix added a constraint the owner asked for (`supporting/decisions/20261201T232717Z-spec-codex-constraint-scoped.md`).
- Laps used: 1 of 5; 4 left. Reviewed commit: 422f93e4. Fixed commit: 36caf5a8.
- follow-up review: due
