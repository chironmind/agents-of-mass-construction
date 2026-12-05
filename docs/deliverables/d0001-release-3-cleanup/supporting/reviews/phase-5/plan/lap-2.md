---
type: review
summary: Codex lap 2 on the phase 5 plan: lap 1's three findings resolved; not ready, two new blocking fixture-migration gaps in row 2 (StatusCommand open-intake and compact handoff; DeliverableAttribution's d0001 intake)
phase: 5
lap: 2
verdict: not ready
reviewer: codex
codex_session: 01a210e2-c3b4-7c42-be8c-f8f5a7892d88
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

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

This is lap 2; the document has changed since lap 1. Read everything the
first paragraph lists, in full. These findings were open after lap 1; `resolved` uses
their numbers:
1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:184` — Row 3 requires removing Controller.recover at every call site, but that method also preserves ordinary interrupted-run answers and handles workers, locks and dirty work (codex/scripts/amc_run.py:330–403), independently of the start journal. This proposes a regression of required audit/resume behavior—specifically pinned by codex/tests/test_questions.py:320–329—not merely the approved start/takeover removal; the proposed deletion has not been runtime-tested. **Fix:** Require the Codex handoff to distinguish removable start/takeover recovery from ordinary run and saved-answer recovery, preserving the latter behavior and its existing behavioral tests.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:196` — Wave 3 runs rows 4 and 5 in parallel, yet each builder must stop unless git worktree list contains only the main checkout and its own worktree. This new prerequisite contradicts parallel execution: creating both prescribed worktrees makes each reject its sibling, blocking the build under common/reference/stages/build.md:40–47. **Fix:** Check the absence of leftover worktrees before spawning wave 3, then allow both designated wave-3 worktrees in each builder's check.
3. **L1-3** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:159` — Row 2 adds an index to every GitRepo fixture but specifies migration through S5, which misses ApproveCommand's root-level plan.md, draft.md, glossary.md and a.md paths (common/tests/test_amc_check.py:954–1007). This new fixture-migration gap prevents the required common suite passing: a read-only replay confirmed that the indexed approval guard at common/scripts/amc_check.py:1228 rejects these paths before their intended assertions. **Fix:** Extend row 2 explicitly to migrate every ApproveCommand document and companion path, including paths S5 misses, and update path expectations while preserving each test's behavioral assertions.
Standing dispositions: the orchestrator's triage of lap 1 (docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-5/plan/triage.md)
kept all three findings BLOCKING, as given, and sent them to a fresh writer of the plan; none is deferred or accepted,
and there is no owner decision on any. The fix is in the plan as committed at 9dffa85a (lap 1 reviewed e11e7e6c).
Under this deliverable's review policy every finding, minor ones included, is fixed before approval.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Earlier findings

1. **RESOLVED** — phase-5/plan.md:184–188 limits the removal to transition recovery and explicitly preserves ordinary run recovery, saved-answer replay and their tests.
2. **RESOLVED** — phase-5/plan.md:196–201 permits both designated wave-3 worktrees while excluding unrelated worktrees.
3. **RESOLVED** — phase-5/plan.md:160–164 explicitly migrates ApproveCommand's previously missed paths and expectations while preserving behavioral assertions.

### Findings

1. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:164` — Row 2 initializes StatusCommand's index only in its walk and compact tests, leaving the migrated open-intake fixture without an index (common/tests/test_amc_check.py:681–693); it also leaves the compact handoff's path and expectation outside D1 (:704–706), since S5 excludes handoff paths. A read-only resolver replay confirmed both records become invisible to their consumers, preventing the required common suite from passing wave 1; this is an incomplete proposed fixture migration, not a demonstrated shipped regression. **Fix:** Initialize the indexed fixture in the open-intake test and move the compact handoff and its expected path under D1, preserving both tests' behavioral assertions.
2. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:167` — Row 2 converts DeliverableAttribution's first entry to nested layout and moves its lap, but omits its intake: claude/tests/test_usage.py:628–631 creates an intake only for d0002, while common/scripts/amc_context.py:143–145 requires one for every nested entry until wave 4. A read-only resolver replay raises 'Indexed intake is missing', causing the usage reader's fallback to miss the relocated laps and blocking the required Claude suite in wave 1; this is a proposed fixture-migration gap, not a shipped regression. **Fix:** Require row 2 to create docs/deliverables/d0001-first/supporting/intake.md in that fixture before running its unchanged attribution assertions.

**Verdict:** not ready

## Open findings

1. **L2-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:164` — Row 2 initializes StatusCommand's index only in its walk and compact tests, leaving the migrated open-intake fixture without an index (common/tests/test_amc_check.py:681–693); it also leaves the compact handoff's path and expectation outside D1 (:704–706), since S5 excludes handoff paths. A read-only resolver replay confirmed both records become invisible to their consumers, preventing the required common suite from passing wave 1; this is an incomplete proposed fixture migration, not a demonstrated shipped regression. **Fix:** Initialize the indexed fixture in the open-intake test and move the compact handoff and its expected path under D1, preserving both tests' behavioral assertions.
2. **L2-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:167` — Row 2 converts DeliverableAttribution's first entry to nested layout and moves its lap, but omits its intake: claude/tests/test_usage.py:628–631 creates an intake only for d0002, while common/scripts/amc_context.py:143–145 requires one for every nested entry until wave 4. A read-only resolver replay raises 'Indexed intake is missing', causing the usage reader's fallback to miss the relocated laps and blocking the required Claude suite in wave 1; this is a proposed fixture-migration gap, not a shipped regression. **Fix:** Require row 2 to create docs/deliverables/d0001-first/supporting/intake.md in that fixture before running its unchanged attribution assertions.

## Outcome (2026-11-25)

- Raw verdict: not ready, unchanged. Effective readiness: not yet ready; the gate completes only once a follow-up lap reviews the fixes (`readiness`: `gate_complete` false, L2-1 and L2-2 open as blocking at triage, before the fix). Lap 2 reports L1-1 to L1-3 RESOLVED.
- Laps: 2 used of 5, 3 left. No extra lap was asked for.
- Reviewed revision: the plan, `supporting/phase-5-spec-change.md` and `docs/GLOSSARY.md` as committed at 9dffa85a (the lap file was added in b7a3e08d). Fixed revision: 5700449dcb164b101f586b35a772353ed41b7c83 (gate round 5, pass).
- L2-1 (BLOCKING): fixed by a fresh writer. Row 2 has `StatusCommand`'s walk, open-intake and compact tests (`common/tests/test_amc_check.py:631, 684, 704`) call the index helper before their first record, and moves the compact test's handoff and expected path to `D1/supporting/handoff.md`, where status reads it (`common/scripts/amc_check.py:1192`). Settled at gate round 5.
- L2-2 (BLOCKING): fixed by the same writer. Row 2 adds `docs/deliverables/d0001-first/supporting/intake.md` to `DeliverableAttribution` (`claude/tests/test_usage.py:624-646`), which `common/scripts/amc_context.py:143-145` requires. Settled at gate round 5.
- Further gap found by the writer's replay and fixed in the same revision: `UsageCommand`'s lap (`claude/tests/test_usage.py:166-167`) writes the index helper's two files in `self.root`. The writer replayed row 2's whole change over every test in its two files (98 common, 27 Claude): failures 29 and 2 with the index alone, 2 and 1 with row 2 as lap 2 reviewed it, 0 and 0 as now planned; the checker did not re-run it and found nothing contradicting it.
- The plan is at its cap, 300 of 300 lines; three more blank lines were removed (after `## Approach`, after `## Waves`, before row 1); gate round 5 found no meaning changed.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-5/plan/triage.md` → `## Lap 2`. No finding is deferred or accepted.
- Follow-up: due, lap 3 on the fixed plan, to review the two blocking fixes and row 2's fixture migration.
