---
type: review
summary: Codex lap 1 on spec revision 1 (phase 3): not ready, 1 blocking 1 minor
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a23aff-cf23-7432-97d4-a5d43ad7b43b
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer of docs/deliverables/d0002-release-4-open-source/spec.md for the project in this
repository. Read only: docs/deliverables/d0002-release-4-open-source/spec.md, docs/GLOSSARY.md, docs/deliverables/d0002-release-4-open-source/supporting/intake.md, docs/deliverables/d0002-release-4-open-source/risks.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/spec/revision-1.md, docs/KNOWN-ISSUES.md, docs/BACKLOG.md (entries B116 and B117 only), and these decision records under docs/deliverables/d0002-release-4-open-source/supporting/decisions/: 20261203T051146Z-merge-phase-1-new-phase-3-for-phase-1-code-quality.md, 20261203T051651Z-merge-phase-1-phase-3-takes-new-backlog-and-known-issues.md, 20261203T051934Z-merge-phase-1-marketplace-stays-separate.md, 20261203T053645Z-merge-phase-1-candidate-c4-phase-3-adds-sandbox-probe.md, 20261203T054653Z-merge-phase-1-candidate-c18-phase-3-fixes-hand-in-paths.md, 20261203T062850Z-merge-phase-1-spec-change-first-after-merge.md, 20261203T080835Z-spec-c6-agents-line-covers-it.md, 20261203T081239Z-spec-grep-script-one-test-file.md. You may also read the approved revision this one changes: `git diff 0606d430 -- docs/deliverables/d0002-release-4-open-source/spec.md docs/GLOSSARY.md`. Do not look anywhere else.

Report missing necessary context instead of guessing.

What this document must do: goals, non-goals, constraints, phases, the commands that check the code and, optionally, the commands that check documents, and the decisions from intake, each pointing to the intake question it came from. This is a revision of the approved spec, requested by the user word for word: "Add a phase 3 that fixes the bad quality code phase 1 introduced and takes everything new this deliverable added to the backlog and known issues, as decided in docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051146Z-merge-phase-1-new-phase-3-for-phase-1-code-quality.md, 20261203T051651Z-merge-phase-1-phase-3-takes-new-backlog-and-known-issues.md and 20261203T051934Z-merge-phase-1-marketplace-stays-separate.md; phase 2 stays as it is
fix AMC's hand-ins passing absolute paths too". It adds phase 3 and keeps phase 2 as approved; each decision the revision adds points to the decision record it came from, and the risk report's medium mitigations are applied.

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

1. **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/spec.md:202` — Incomplete mitigation introduced by this revision: cleanup must occur as a brief step, but the phase's closeout and subsequent review records can be written after the briefs finish. The spec explicitly says the running release still supplies absolute paths; supporting/gates/spec/revision-1.md:12 records an actual occurrence requiring cleanup. If a later record repeats this, the brief's cleanup cannot cover it, and the mandatory leak check blocks the merge or prompts another cleanup/review cycle. This leaves the medium risk in risks.md:87–98 incompletely addressed. This is a sequencing gap, not a confirmed code regression; phase-3 recovery was not tested. **Fix:** Require the plan to assign the session ongoing sanitation of every gate, review and closeout record before committing it or running checks, including records produced after the last brief.
2. **MINOR** — `docs/deliverables/d0002-release-4-open-source/spec.md:160` — New functionality is underspecified: B117 requires matching a short name joined into a compound, while lines 87 and 102 retain whole-word matching and explicitly require EXFIL not to match EXF. Neither the spec nor the permitted B117 entry supplies a positive compound example or defines the distinguishing boundary. A planner could retain the existing gap or broaden matching enough to break the negative example. No runtime regression is established; this is minor because the plan can settle the boundary within the agreed scope. **Fix:** Require phase 3's plan to define compound boundaries and supply a flagged synthetic compound alongside the existing EXFIL nonmatch, explicitly qualifying the whole-word rule.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/spec.md:202` — Incomplete mitigation introduced by this revision: cleanup must occur as a brief step, but the phase's closeout and subsequent review records can be written after the briefs finish. The spec explicitly says the running release still supplies absolute paths; supporting/gates/spec/revision-1.md:12 records an actual occurrence requiring cleanup. If a later record repeats this, the brief's cleanup cannot cover it, and the mandatory leak check blocks the merge or prompts another cleanup/review cycle. This leaves the medium risk in risks.md:87–98 incompletely addressed. This is a sequencing gap, not a confirmed code regression; phase-3 recovery was not tested. **Fix:** Require the plan to assign the session ongoing sanitation of every gate, review and closeout record before committing it or running checks, including records produced after the last brief.
2. **L1-2** **MINOR** — `docs/deliverables/d0002-release-4-open-source/spec.md:160` — New functionality is underspecified: B117 requires matching a short name joined into a compound, while lines 87 and 102 retain whole-word matching and explicitly require EXFIL not to match EXF. Neither the spec nor the permitted B117 entry supplies a positive compound example or defines the distinguishing boundary. A planner could retain the existing gap or broaden matching enough to break the negative example. No runtime regression is established; this is minor because the plan can settle the boundary within the agreed scope. **Fix:** Require phase 3's plan to define compound boundaries and supply a flagged synthetic compound alongside the existing EXFIL nonmatch, explicitly qualifying the whole-word rule.

## Outcome

2026-12-03
- L1-1 (blocking): fixed in `0798d85d`, gate round 4 of `supporting/gates/spec/revision-1.md` (resolved); lap 2 checks it.
- L1-2 (minor): fixed in `0798d85d`, gate round 4 (resolved); lap 2 checks it.
- Laps used: 1 of 5; left: 4.
- Reviewed: `4f912acc`. Fixed: `0798d85d`.
- follow-up review: due
