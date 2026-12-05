---
type: review
summary: Codex's review lap 1 of d0001's phase 3 plan (minors-fixed)
phase: 3
lap: 1
verdict: ready with edits
reviewer: codex
codex_session: 01a20c1b-1a05-7a80-89a6-d6d22e14ebb9
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md for the
project in this repository. Read only: docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, docs/GLOSSARY.md,
and its inputs:
docs/deliverables/d0001-release-3-cleanup/spec.md (the approved spec; phase 3 is the `minors-fixed` line of its Phases,
and its Constraints on Codex handoffs and its Decisions "Inputs", "Minor findings always fixed (release 3)", "Lap rule
(release 3)", "This deliverable's review policy" and "Codex in step" govern it);
docs/deliverables/d0001-release-3-cleanup/phase-3/risks.md (the risk report, whose medium mitigations the plan applies);
docs/deliverables/d0001-release-3-cleanup/phase-2/closeout.md (the previous phase's closeout);
AGENTS.md and claude/AGENTS.md (the project guides: areas and who edits them, how changes are made, commands);
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/core-check-scripts.md,
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/procedures-and-texts.md,
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/charter.md and
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/backlog-and-known-issues.md (the exploration reports the
spec's "Inputs" makes inputs to each plan and this plan cites);
docs/deliverables/d0001-release-3-cleanup/supporting/intake.md, only its `## Q2`, `## Q3`, `## Q7`, `## Q18`, `## Q23`
and `## Q24` (the owner's answers the spec cites for these decisions);
docs/supporting/review-policy.md and
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md
(the recorded review-policy choice and the owner's decision on minor findings for this deliverable);
and, to check what the plan claims about them, the code, tests and texts the plan names, at HEAD and at the revisions
it cites (`git show f7e6c6cb^:<path>`, `git show 1ed9fae8:<path>`): common/ (its CHARTER.md, GLOSSARY.md, reference/,
schemas/, scripts/, templates/ and tests/), claude/ (its CHARTER.md, GLOSSARY.md, AGENTS.md, agents/, skills/,
reference/, scripts/, templates/ and tests/), tools/, CLAUDE.md, docs/KNOWN-ISSUES.md, docs/BACKLOG.md,
docs/deliverables.md, docs/templates/, amc.json, and codex/ (read, never changed).
Do not look anywhere else.

When the host identifies this as a continued reviewer session, use the verified retained
baseline together with every supplied delta. Check the stated lap scope; continuation
does not change it. Report missing necessary context instead of guessing. Do not request
another lap solely to remain active or to consume an allowance (RULE-3, RULE-12).

What this document must do: the plan splits phase 3 into waves of briefs, says which run in
parallel, and ends with a table, one line per brief, giving its wave, title and files, including
every existing test that pins the behaviour it changes (RULE-7).

Review as an adversary, but only for what matters:
1. Contradictions within the document, or with its inputs or the glossary.
2. Gaps that would leave a later stage or an agent unable to act.
3. Wording an agent would plausibly misread in a way that changes what it does.
4. Anything likely to cause bloat or review loops that never end.
5. Keys, tokens or other secrets in any file you read (RULE-17).
Suggest no speculative edge cases.

Project policy: release-readiness-v1.
Under release-readiness-v1 a finding is BLOCKING only when evidenced impact prevents the
agreed deliverable or next authorized stage, violates an essential release constraint,
or is an unintended regression of previously working required behaviour. Other defects
and defensive improvements are MINOR and are recorded for later; they require no fix or
extra lap. A defensive safeguard against credible serious harm can still block.

No style or formatting findings. Report at most 10 findings, most important first, each
with its file, line (null if none), and one concrete remedy in `fix`. In `problem`, state
workflow/requirement, trigger, impact, evidence and reason for severity; distinguish a
confirmed regression (before revision and changed behaviour), an incomplete earlier fix,
an existing limitation, new functionality, or unknown origin. Label untested recovery and
uncertainty. First reported now does not establish a regression. The orchestrator records
the final disposition; do not rewrite raw history or claim a deferred issue is fixed.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Findings

1. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md:103` — New verification contradiction, established by inspection rather than a runtime regression: S1 permits only its listed retained matches and added assertNotIn assertions, but row 8 (lines 263–268) requires old-policy/triage fixtures and invoking readiness to verify exit 2, which also match S1. Consequently, implementing the required tests makes row 8's leftover check and row 10's final sweep fail their stated completion criteria. **Fix:** Extend S1's allowed matches to the specific fixture and removed-command test sites required by row 8, while continuing to reject production references to the removed machinery.

**Verdict:** ready with edits

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md:103` — New verification contradiction, established by inspection rather than a runtime regression: S1 permits only its listed retained matches and added assertNotIn assertions, but row 8 (lines 263–268) requires old-policy/triage fixtures and invoking readiness to verify exit 2, which also match S1. Consequently, implementing the required tests makes row 8's leftover check and row 10's final sweep fail their stated completion criteria. **Fix:** Extend S1's allowed matches to the specific fixture and removed-command test sites required by row 8, while continuing to reject production references to the removed machinery.

## Outcome (2026-11-24)

- Raw verdict: ready with edits, unchanged. Effective readiness: not yet ready; the gate completes only once a follow-up lap reviews the fix (`readiness`: `gate_complete` false, L1-1 open as blocking at triage, before the fix).
- Laps: 1 used of 5, 4 left. No extra lap was asked for.
- Reviewed revision: the plan and `docs/GLOSSARY.md` as committed at f2d3c91c (the lap file was added in 9db05fda). Fixed revision: 633c23c9a701f9ab3055cd75646139ecebff9946 (gate round 6, pass).
- L1-1 (BLOCKING): fixed by a fresh writer. Row 8's required new tests go in one new class `MachineryGone(GitRepo)` of `common/tests/test_amc_check.py` (plan line 268), and S1's stay list allows that class and no other line (plan line 103); production code and texts still allow nothing new. Gate round 5 re-checked S1, S2 and S4 against a correct build of rows 8 and 10: L1-1 resolved.
- Also in the fixed revision, of the same kind and not a finding of this lap: gate round 5's minor note G5-1, row 3 renames `test_the_checker_tags_each_note_under_the_one_policy` to `test_the_checker_tags_each_note_by_severity` so its own leftover check cannot fail after a correct change (plan lines 169-172); fixed now by the owner's standing answer and resolved at gate round 6.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-3/plan/triage.md`. No finding is deferred or accepted.
- Follow-up: due, lap 2 on the fixed plan, to review the blocking fix and the affected leftover rows (`readiness.md` → "Act once and protect working behaviour").
