---
type: review
summary: Codex lap 3 on the phase 5 plan: ready; lap 2's two blocking fixture findings resolved, no new finding
phase: 5
lap: 3
verdict: ready
reviewer: codex
codex_session: 01a210f4-53c6-7b81-aa76-2755ff54b72e
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 3

## Prompt

You are the adversarial reviewer (RULE-3) of docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md and
docs/deliverables/d0001-release-3-cleanup/supporting/phase-5-spec-change.md for the project in this repository.
Read only: docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md,
docs/deliverables/d0001-release-3-cleanup/supporting/phase-5-spec-change.md (the plan's proposed change to the
approved spec, applied only if the owner approves it at the plan stop), docs/GLOSSARY.md, and its inputs:
docs/deliverables/d0001-release-3-cleanup/spec.md (the approved spec; phase 5 is the `deliverables` line of its
Phases, and its Constraints on Codex handoffs and the Codex suite, its `## Checks`, and its Decisions "Inputs", "No
compatibility with earlier releases", "Minor findings always fixed (release 3)", "Lap rule (release 3)", "This
deliverable's review policy", "Codex in step", "Reviewer", "Phase order" and "Phase split" govern it);
docs/deliverables/d0001-release-3-cleanup/phase-5/risks.md (the risk report, whose medium mitigations the plan applies);
docs/deliverables/d0001-release-3-cleanup/phase-4/closeout.md (the previous phase's closeout);
docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md and
docs/deliverables/d0001-release-3-cleanup/phase-4/codex-handoff-1.md (the shape phase 4 used for its leftover searches
and Codex handoff, and what phase 4 said phase 5 takes: plan lines 50-62, handoff `## 5. What stays`);
AGENTS.md and claude/AGENTS.md (the project guides: areas and who edits them, how changes are made, commands);
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/host-and-context-scripts.md,
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/core-check-scripts.md and
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/procedures-and-texts.md (the exploration reports the
spec's "Inputs" makes inputs to each plan; they describe the repo at intake, before phases 1-4 merged);
docs/deliverables/d0001-release-3-cleanup/supporting/intake.md, only its lines 231-257 ("Step 6 · One deliverable at
a time") and its `## Q2`, `## Q3`, `## Q7`, `## Q10`, `## Q18`, `## Q23`, `## Q24`, `## Q27` and `## Q28` (the owner's
answers the spec cites for these decisions);
docs/deliverables/d0001-release-3-cleanup/supporting/issue-candidates.md, only its `## C24` (the Codex texts that say
"index hash", which this phase removes) and `## C27` (the intake procedure's `state: recorded` sentence), both sent
to this plan;
docs/supporting/review-policy.md and
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md
(the recorded review-policy choice and the owner's decision on minor findings for this deliverable);
and, to check what the plan claims about them, the code, tests and texts the plan names, at HEAD and at the revisions
it cites (`git show <rev>:<path>`): common/ (its CHARTER.md, GLOSSARY.md, defaults.json, reference/, schemas/,
scripts/, templates/ and tests/), claude/ (its CHARTER.md, GLOSSARY.md, AGENTS.md, agents/, skills/, reference/,
scripts/, templates/ and tests/), tools/, CLAUDE.md, docs/KNOWN-ISSUES.md, docs/BACKLOG.md, docs/deliverables.md,
amc.json, and codex/ (read, never changed).
Do not look anywhere else.

When the host identifies this as a continued reviewer session, use the verified retained
baseline together with every supplied delta. Check the stated lap scope; continuation
does not change it. Report missing necessary context instead of guessing. Do not request
another lap solely to remain active or to consume an allowance (RULE-3, RULE-12).

What this document must do: the plan splits phase 5 into waves of briefs, says which run in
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
1. **L2-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:164` — Row 2 initializes StatusCommand's index only in its walk and compact tests, leaving the migrated open-intake fixture without an index (common/tests/test_amc_check.py:681–693); it also leaves the compact handoff's path and expectation outside D1 (:704–706), since S5 excludes handoff paths. A read-only resolver replay confirmed both records become invisible to their consumers, preventing the required common suite from passing wave 1; this is an incomplete proposed fixture migration, not a demonstrated shipped regression. **Fix:** Initialize the indexed fixture in the open-intake test and move the compact handoff and its expected path under D1, preserving both tests' behavioral assertions.
2. **L2-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:167` — Row 2 converts DeliverableAttribution's first entry to nested layout and moves its lap, but omits its intake: claude/tests/test_usage.py:628–631 creates an intake only for d0002, while common/scripts/amc_context.py:143–145 requires one for every nested entry until wave 4. A read-only resolver replay raises 'Indexed intake is missing', causing the usage reader's fallback to miss the relocated laps and blocking the required Claude suite in wave 1; this is a proposed fixture-migration gap, not a shipped regression. **Fix:** Require row 2 to create docs/deliverables/d0001-first/supporting/intake.md in that fixture before running its unchanged attribution assertions.
Standing dispositions: the orchestrator's triage of lap 2 (docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-5/plan/triage.md,
`## Lap 2`) kept both findings BLOCKING, as given, and sent them to a fresh writer of the plan; neither is deferred or
accepted, and there is no owner decision on either. Lap 2 reported lap 1's L1-1 to L1-3 RESOLVED. The fix is in the plan as
committed at 5700449d (lap 2 reviewed 9dffa85a). Under this deliverable's review policy every finding, minor ones
included, is fixed before approval.
Under release-readiness-v1 assess only the unresolved blocking findings, the fix diff and
necessary affected-boundary evidence. Preserve the complete numbered carried list: for a
deferred or accepted finding report NOT RESOLVED with its standing disposition, without
reopening it unless changed evidence, impact, requirements or owner direction warrants it.
An incomplete fix keeps its ID.
Instead of the first paragraph's list, read only the relevant findings' files (a finding
that names a document by its role means its path in the first paragraph's list) and the
fix's diff, `git diff b7a3e08de9a2dd0ac21c9598c983e945742b5910 -- docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md docs/deliverables/d0001-release-3-cleanup/supporting/phase-5-spec-change.md docs/GLOSSARY.md`,
and the named affected-boundary evidence: common/tests/test_amc_check.py, claude/tests/test_usage.py,
common/scripts/amc_check.py and common/scripts/amc_context.py at HEAD (the fixtures row 2 migrates and the code that
reads them). In `resolved`, give each number with RESOLVED or NOT RESOLVED and one
sentence of evidence. Then report new problems in that diff, at most 5.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:159–162 now requires index initialization for the open-intake test and moves both the compact handoff and its expected path under D1, preserving behavioral assertions.
2. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:164–166 now requires d0001-first/supporting/intake.md alongside the relocated lap, satisfying common/scripts/amc_context.py:143–145 while preserving attribution expectations.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome (2026-11-25)

- Raw verdict: ready, unchanged. Effective readiness: ready (`readiness`: `gate_complete` true, no open, deferred or accepted finding).
- Laps: 3 used of 5, 2 left. No extra lap was asked for.
- Reviewed revision: the plan as fixed at 5700449d (gate round 5, pass), lap 2's fix diff from b7a3e08d and the affected fixture files and code at HEAD.
- L2-1 and L2-2 (BLOCKING): RESOLVED by lap 3. Every blocking fix of this subject (L1-1 to L1-3, L2-1, L2-2) has been reviewed by a later lap; none is reported as not re-reviewed.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-5/plan/triage.md` → `## Lap 3`. No finding is deferred or accepted; `docs/KNOWN-ISSUES.md` gains nothing.
- Follow-up: complete.
