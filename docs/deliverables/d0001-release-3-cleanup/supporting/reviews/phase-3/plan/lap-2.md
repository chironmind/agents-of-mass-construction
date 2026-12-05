---
type: review
summary: Codex's review lap 2 of d0001's phase 3 plan (minors-fixed)
phase: 3
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a20c24-5b9d-7602-865c-fb6b2c252ee8
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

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

This is lap 2; the document has changed since lap 1. Read everything the
first paragraph lists, in full. These findings were open after lap 1; `resolved` uses
their numbers:
1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md:103` — New verification contradiction, established by inspection rather than a runtime regression: S1 permits only its listed retained matches and added assertNotIn assertions, but row 8 (lines 263–268) requires old-policy/triage fixtures and invoking readiness to verify exit 2, which also match S1. Consequently, implementing the required tests makes row 8's leftover check and row 10's final sweep fail their stated completion criteria. **Fix:** Extend S1's allowed matches to the specific fixture and removed-command test sites required by row 8, while continuing to reject production references to the removed machinery.
Committed triage for this subject (docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-3/plan/triage.md):
L1-1 kept BLOCKING, as the reviewer rated it, and sent to a fresh writer; no finding is deferred or accepted.
The owner's standing decision for this deliverable is that every finding, minor included, is fixed now
(docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md).
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md:103 exempts MachineryGone from S1, and line 268 places all required removal tests in that class.

### Findings

1. **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md:57` — Existing deferral wording is explicitly retained: the preserved first paragraph of common/reference/stage-common.md says “unresolved-blocker/fix scope” at line 258, contradicting the spec’s lap rule and row 4’s requirement to review every earlier finding. At lap 3 onward this gives the orchestrator conflicting evidence-scope instructions; MINOR because the planned reviewer templates require every finding, and no actual missed review is demonstrated. **Fix:** Make row 1 replace that paragraph’s blockers-only scope sentence with the earlier-findings-and-fix-diff rule, while preserving its continuation mechanics.

**Verdict:** ready

## Open findings

1. **L2-1** **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md:57` — Existing deferral wording is explicitly retained: the preserved first paragraph of common/reference/stage-common.md says “unresolved-blocker/fix scope” at line 258, contradicting the spec’s lap rule and row 4’s requirement to review every earlier finding. At lap 3 onward this gives the orchestrator conflicting evidence-scope instructions; MINOR because the planned reviewer templates require every finding, and no actual missed review is demonstrated. **Fix:** Make row 1 replace that paragraph’s blockers-only scope sentence with the earlier-findings-and-fix-diff rule, while preserving its continuation mechanics.

## Outcome (2026-11-24)

- Raw verdict: ready, unchanged. Effective readiness: ready on this lap's record (`readiness`: `gate_complete` true; nothing open, deferred or accepted; L2-1 not re-reviewed, fixed in place), but a follow-up lap is due (below).
- Laps: 2 used of 5, 3 left. No extra lap was asked for.
- Reviewed revision: the plan and `docs/GLOSSARY.md` as committed at 633c23c9 (the lap file was added in bc657f11). Fixed revision: 3d36919d82445334111d23ca56b192b0c2ae886d (gate round 7, pass).
- L1-1 (BLOCKING, lap 1): reported RESOLVED by this lap, which reviewed the fix commit 633c23c9; G5-1's rename in the same commit is covered too.
- L2-1 (MINOR): fixed now by the owner's standing answer at intake (`supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`), by a fresh writer in 3d36919d: row 1 replaces `stage-common.md` → "Review lap"'s lap-3 scope sentence (`:257-258`) with the lap rule's scope, and the Approach no longer keeps it. Gate round 7: resolved.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-3/plan/triage.md` binds lap 2. No finding is deferred or accepted, and `docs/KNOWN-ISSUES.md` gains nothing.
- Follow-up: due, lap 3 on the fixed plan, to review L2-1's fix: by the owner's word, every fix gets another lap while laps remain.
