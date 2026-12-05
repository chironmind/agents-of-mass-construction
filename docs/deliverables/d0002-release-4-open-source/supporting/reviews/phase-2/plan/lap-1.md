---
type: review
summary: Codex lap 1 on phase 2's plan
phase: 2
lap: 1
verdict: ready with edits
reviewer: codex
codex_session: 01a23b6a-b3f5-73c1-afb0-cf01f456440b
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer of docs/deliverables/d0002-release-4-open-source/phase-2/plan.md for the project in this
repository. Read only: docs/deliverables/d0002-release-4-open-source/phase-2/plan.md, docs/GLOSSARY.md, docs/deliverables/d0002-release-4-open-source/spec.md, docs/deliverables/d0002-release-4-open-source/phase-2/risks.md, docs/deliverables/d0002-release-4-open-source/phase-1/closeout.md, docs/deliverables/d0002-release-4-open-source/supporting/intake.md (the plan named by backlog entry B72, which this phase builds), docs/BACKLOG.md lines 1065-1114 (entry B72), AGENTS.md (the repository's own commands). Do not look anywhere else.

Report missing necessary context instead of guessing.

What this document must do: split phase 2 (`open-source-files`) of the spec into waves of briefs, say which run in parallel, and end with a table, one line per brief, giving its wave, title and files, including every existing test that pins the behaviour it changes.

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

1. **MINOR** — `docs/deliverables/d0002-release-4-open-source/phase-2/plan.md:148` — New contributor-facing policy: the PR checkbox requires 'no file in the other edition’s area', but AGENTS.md:33-35 explicitly allows the other vendor’s necessary adaptation on the same branch. For a common-layer change requiring that adaptation, an agent could interpret this as forbidding a legitimate combined PR; the repository restricts who edits each area, not whether both areas appear in one PR. MINOR because this ambiguity does not stop the planned briefs. **Fix:** Make the checkbox require that each edition’s files were edited by its permitted vendor, allowing necessary adaptations from both vendors in one PR.
2. **MINOR** — `docs/deliverables/d0002-release-4-open-source/phase-2/plan.md:225` — New CI functionality, with hosted execution explicitly unverified: risks.md:31-38 calls for a draft PR and inspection of the first checks run before branch protection requires it. The release handoff names the required check but omits that ordering, so a release agent following it can require an unverified workflow. MINOR because local phase work can proceed; this is a missing release mitigation, not a confirmed regression. **Fix:** Add a release handoff item requiring a draft PR and a successful hosted checks run before making that status check mandatory.

**Verdict:** ready with edits

## Open findings

1. **L1-1** **MINOR** — `docs/deliverables/d0002-release-4-open-source/phase-2/plan.md:148` — New contributor-facing policy: the PR checkbox requires 'no file in the other edition’s area', but AGENTS.md:33-35 explicitly allows the other vendor’s necessary adaptation on the same branch. For a common-layer change requiring that adaptation, an agent could interpret this as forbidding a legitimate combined PR; the repository restricts who edits each area, not whether both areas appear in one PR. MINOR because this ambiguity does not stop the planned briefs. **Fix:** Make the checkbox require that each edition’s files were edited by its permitted vendor, allowing necessary adaptations from both vendors in one PR.
2. **L1-2** **MINOR** — `docs/deliverables/d0002-release-4-open-source/phase-2/plan.md:225` — New CI functionality, with hosted execution explicitly unverified: risks.md:31-38 calls for a draft PR and inspection of the first checks run before branch protection requires it. The release handoff names the required check but omits that ordering, so a release agent following it can require an unverified workflow. MINOR because local phase work can proceed; this is a missing release mitigation, not a confirmed regression. **Fix:** Add a release handoff item requiring a draft PR and a successful hosted checks run before making that status check mandatory.

## Outcome

2026-12-03
- L1-1 (minor): fixed in `eef9e683`, gate round 2 of `supporting/gates/phase-2/plan.md` (resolved); lap 2 checks it.
- L1-2 (minor): fixed in `eef9e683`, gate round 2 (resolved); lap 2 checks it.
- Laps used: 1 of 5; left: 4.
- Reviewed: `a539b020` (the plan as of `af0cbbb4`). Fixed: `eef9e683`.
- follow-up review: due
