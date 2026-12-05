---
type: review
summary: Codex's review lap 3 of d0001's phase 1 plan (unused-code) and its spec-change proposal
phase: 1
lap: 3
verdict: ready
reviewer: codex
codex_session: 01a20595-8805-7441-a274-6ee4bbefe9a8
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 3

## Prompt

You are the adversarial reviewer (RULE-3) of docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md and
docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md (the plan's spec-change proposal) for the
project in this repository. Read only: docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md,
docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md, docs/GLOSSARY.md, and their inputs:
docs/deliverables/d0001-release-3-cleanup/spec.md (the approved spec; phase 1 is the `unused-code` line of its Phases);
docs/deliverables/d0001-release-3-cleanup/phase-1/risks.md (the risk report, which the plan cites);
AGENTS.md (the project guide: its "Areas and who edits them", "How changes are made" and "Commands");
docs/supporting/consistency-audit/pass-2-scripts.md (where the item ids the plan uses, S1 to S35, are defined);
docs/BACKLOG.md, at the entries the plan names (B3, B4, B20, B21, B22, B23, B24, B44), and tools/backlog.py (its check);
docs/supporting/review-policy.md and
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md
(the recorded review-policy choice and the owner's decision on minor findings for this deliverable);
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T203939Z-plan-phase-1-two-tidy-ups-first-answer.md and
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T204539Z-plan-phase-1-two-tidy-ups-second-answer.md
(the owner's two answers on S22 and S35, after which the plan builds both in this phase as the spec says);
and, to check what the plan claims about them, the code, tests and texts the plan names: common/scripts/, common/tests/,
common/reference/readiness.md, claude/ (its scripts, tests, demo, reference and AGENTS.md), codex/ (its scripts, tests
and README.md; read, never changed), docs/KNOWN-ISSUES.md, amc.json, and the two procedure files of the running release
that the plan cites, ~/Projects/amc-release/common/reference/stages/build.md and
~/Projects/amc-release/common/reference/stage-common.md.
Do not look anywhere else.

When the host identifies this as a continued reviewer session, use the verified retained
baseline together with every supplied delta. Check the stated lap scope; continuation
does not change it. Report missing necessary context instead of guessing. Do not request
another lap solely to remain active or to consume an allowance (RULE-3, RULE-12).

What this document must do: the plan splits phase 1 into waves of briefs, says which run in
parallel, and ends with a table, one line per brief, giving its wave, title and files, including
every existing test that pins the behaviour it changes (RULE-7). The spec-change proposal gives,
for each change, its document, section heading, current text word for word and proposed text,
and none changes goals, non-goals or phases (RULE-16).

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

This is lap 3. These findings were open after lap 2; `resolved` uses their numbers:
1. **L2-1** **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:138` — S12 requires a test rejecting the old 13-field row (line 49), but brief 5's leftover check forbids those field names even in that fixture, and lines 142–146 direct builders to remove unexpected hits. This planning contradiction has unknown origin, not a confirmed regression; it is MINOR because it risks unnecessary send-backs or weakened rejection coverage without establishing a required runtime failure. **Fix:** Allow the old field names in the explicit rejection fixture while continuing to forbid them in production code and valid-row fixtures.
Standing decisions and committed triage for this subject (docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-1/plan/triage.md):
L2-1 is recorded as fixed, not deferred, in commit 1f955e67, on the owner's standing decision that every minor finding on this
deliverable is fixed now (docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md).
Its severity is the reviewer's, unchanged. Lap 2 reported L1-1 RESOLVED. No finding of this subject is deferred or accepted.
Under release-readiness-v1 assess only the unresolved blocking findings, the fix diff and
necessary affected-boundary evidence. Preserve the complete numbered carried list: for a
deferred or accepted finding report NOT RESOLVED with its standing disposition, without
reopening it unless changed evidence, impact, requirements or owner direction warrants it.
An incomplete fix keeps its ID.
Instead of the first paragraph's list, read only the relevant findings' files (a finding
that names a document by its role means its path in the first paragraph's list) and the
fix's diff, `git diff 0e4cb5c1d67c712105fa0202d22234247fd570f3 -- docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md docs/deliverables/d0001-release-3-cleanup/supporting/phase-1-spec-change.md docs/GLOSSARY.md`,
and the named affected-boundary evidence. The diff holds more than the fix of L2-1, because the owner gave three
decisions after lap 2 and two gaps were closed; all of it is in scope as new text of the documents:
(a) the fix of L2-1; (b) for each item Codex must change, a search over codex/ with its result today and after Codex's
change, reported in Codex's commit before wave 2 and run first by the briefs that remove that code; (c) the owner's
decision that the build stops after every wave (docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T222618Z-plan-phase-1-stop-after-every-wave.md; amc.json);
(d) Change 4 of the spec-change proposal, on the owner's word that release 3 removes all demo logic and keeps the notes
that cite a past demo run as the incident behind a rule (docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T220911Z-plan-phase-1-early-answers-on-spec-changes.md,
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T224735Z-plan-phase-1-steering-remove-all-demo-logic.md and
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T224735Z-plan-phase-1-demo-incident-notes-stay.md).
Affected-boundary evidence you may read to check that new text: docs/deliverables/d0001-release-3-cleanup/spec.md (its Phases, Constraints and Decisions, where
Change 4's current texts must be word for word); common/CHARTER.md and claude/CHARTER.md (the demo passages Change 4 names);
common/GLOSSARY.md; the lines the diff cites in claude/AGENTS.md, common/reference/, claude/reference/host-claude.md,
claude/agents/, common/scripts/, common/tests/, claude/tests/ and tools/backlog.py; codex/ (read, never changed), to run the
searches the plan gives and check what the diff says Codex calls, tests and packages; docs/BACKLOG.md at the entries the diff
names; and ~/Projects/amc-release/common/reference/stages/build.md and ~/Projects/amc-release/common/reference/stage-common.md
(how a wave stop and a spec-change proposal work in the running release).
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems in that diff, at most 5.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:136 explicitly permits the old field names in the rejection fixture while forbidding them in production code and valid-row fixtures.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome (2026-11-22)

- Raw verdict: ready, unchanged. Effective readiness: ready (`readiness`: `gate_complete` true, nothing open, nothing deferred, accepted or left not re-reviewed).
- Laps: 3 used of 5, 2 left. No extra lap was asked for.
- Reviewed revision: the plan as committed at 20f70276 and its spec-change proposal as committed at b6a09af4 (the lap file was added in 1c3d318f). Nothing changed after it: no fix followed this lap.
- L2-1 (MINOR): the reviewer reports it RESOLVED in this lap, so lap 2's fix (1f955e67) is reviewed. L1-1 was reported resolved at lap 2.
- This lap read the diff since lap 2 and reports no problem in it. That diff holds, beside the fix: the searches for Codex's handoff (`supporting/issue-candidates.md`, C6 and C7), the owner's decision that the build stops after every wave, and the fourth proposed spec change that removes all demo logic. So every revision of the plan and of the proposal put to the owner has been reviewed, not only checked.
- Triage: none is due for this lap, which has no open finding; `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-1/plan/triage.md` binds lap 2. No finding of this subject is deferred or accepted, and `docs/KNOWN-ISSUES.md` gained nothing.
- Follow-up: complete. A lap found nothing, which ends the laps under the lap rule the review ran on.
