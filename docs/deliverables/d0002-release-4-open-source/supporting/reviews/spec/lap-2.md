---
type: review
summary: ready with edits: lap 1's three findings resolved; one example missing for the before-slash path rule
lap: 2
verdict: ready with edits
reviewer: codex
codex_session: 01a233f6-c719-73c1-855d-a9fd02326260
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

## Prompt

You are the adversarial reviewer of docs/deliverables/d0002-release-4-open-source/spec.md for the project in this
repository. Read only: docs/deliverables/d0002-release-4-open-source/spec.md, docs/GLOSSARY.md, docs/deliverables/d0002-release-4-open-source/supporting/intake.md, docs/deliverables/d0002-release-4-open-source/risks.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/spec.md, and the owner's decision records the spec cites: docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232058Z-spec-leak-check-private-list.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232219Z-spec-leak-check-start.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232241Z-spec-codeql-dropped.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232717Z-spec-codex-constraint-scoped.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T233339Z-spec-candidate-c1-path-form.md. Do not look anywhere else.

Report missing necessary context instead of guessing.

What this document must do: goals, non-goals, constraints, phases, the commands that check the code and, optionally, the commands that check documents, and the decisions from intake, each pointing to the intake question it came from. The spec may cite the risk report and a gate's `## User decision`; a decision the owner made after intake cites its decision record instead.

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

This is lap 2; the document has changed since lap 1. Read everything the first paragraph lists, in full. These findings were open after lap 1; `resolved` uses their numbers:

1. **L1-1** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/spec.md:58` — Incomplete risk mitigation: the check must match folder names case-sensitively as whole words, yet 120 files contain matching ordinary words that must remain. The spec leaves their exemption undefined and prohibits a committed name list. Case sensitivity therefore does not resolve the documented collision. The next agent lacks a deterministic acceptance rule: enforcing the matcher prevents the required clean result, while exempting the entire name could retain actual project references. This blocks phase personal-data; it is not a demonstrated regression. **Fix:** Define a deterministic exemption rule that preserves ordinary prose, still rejects actual project references, and commits no private names, with synthetic acceptance examples for both cases.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/spec.md:115` — Incomplete earlier fix to gate G1-2: intake Q15 requires the leak check on every brief once added, but its command enters checks only at phase closeout. Lines 92–99 separately prescribe a checker brief and multiple cleanup briefs while 567 tracked files remain contaminated. Enforcing the whole-repository check immediately prevents those briefs from passing; delaying enforcement until closeout skips the agreed checks during cleanup. No bootstrap exception or staged acceptance rule resolves this conflict, which blocks the prescribed phase sequence. **Fix:** Record an owner-approved bootstrap sequence specifying each cleanup brief's leak-check requirement, when full-repository enforcement starts, and when its exact command enters checks.
3. **L1-3** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/spec.md:87` — Incomplete earlier fix to gate G1-4: intake Q12 requires CodeQL to pass on outside PRs, but the spec assigns its setup neither to the CI phase nor to the by-hand release steps. Merely calling the route open leaves required functionality without an implementation owner or decision point; the gate recheck at line 36 acknowledges this omission. Following the enumerated work can leave outside PRs waiting for a required result nobody produces. Actual GitHub configuration is unverified; this is a blocking scope gap, not a confirmed regression. **Fix:** Record whether CodeQL is supplied by this deliverable's workflow or enabled during the by-hand release, and assign that setup explicitly to the corresponding step.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0002-release-4-open-source/spec.md:55–80 defines the owner-approved private list, deterministic prose exemption and path detection, with synthetic acceptance examples.
2. **RESOLVED** — docs/deliverables/d0002-release-4-open-source/spec.md:121–146 implements the owner-approved sequence of per-cleanup-file checks, whole-repository enforcement in the last brief, and addition to checks at phase closeout.
3. **RESOLVED** — docs/deliverables/d0002-release-4-open-source/spec.md:185–188 explicitly supersedes intake Q12’s CodeQL requirement and cites the owner’s decision to drop it.

### Findings

1. **MINOR** — `docs/deliverables/d0002-release-4-open-source/spec.md:80` — For the new leak-check functionality, lines 70–72 require detecting exempt names both after and before a slash, but the acceptance examples exercise only the after-slash case. An implementation that misses `Lantern/notes` could pass every listed example while allowing a required path-form reference through; the gate independently identifies this at supporting/gates/spec.md:99. This is a textual acceptance-coverage gap, not a demonstrated regression; it is MINOR because the requirement itself is explicit and planning can proceed. **Fix:** Add `see Lantern/notes` as a flagged synthetic acceptance example and require its coverage in the leak-check tests.

**Verdict:** ready with edits

## Open findings

1. **L2-1** **MINOR** — `docs/deliverables/d0002-release-4-open-source/spec.md:80` — For the new leak-check functionality, lines 70–72 require detecting exempt names both after and before a slash, but the acceptance examples exercise only the after-slash case. An implementation that misses `Lantern/notes` could pass every listed example while allowing a required path-form reference through; the gate independently identifies this at supporting/gates/spec.md:99. This is a textual acceptance-coverage gap, not a demonstrated regression; it is MINOR because the requirement itself is explicit and planning can proceed. **Fix:** Add `see Lantern/notes` as a flagged synthetic acceptance example and require its coverage in the leak-check tests.

## Outcome

2026-12-01. The reviewer's reply and the open findings above are unchanged.

- L1-1, L1-2, L1-3: RESOLVED at this lap.
- L2-1: fixed in 84b69c2f (the minor fix, with gate note G4-1); gate round 5 resolved it.
- Laps used: 2 of 5; 3 left. Fixed commit: 84b69c2f.
- follow-up review: due
