---
type: review
summary: Codex lap 1 on the phase 5 plan: not ready, three blocking findings (Controller.recover scope, wave 3 worktree check, ApproveCommand fixture paths)
phase: 5
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a210d2-92ca-73c3-9a0f-f413851b299f
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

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

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Findings

1. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:184` — Row 3 requires removing Controller.recover at every call site, but that method also preserves ordinary interrupted-run answers and handles workers, locks and dirty work (codex/scripts/amc_run.py:330–403), independently of the start journal. This proposes a regression of required audit/resume behavior—specifically pinned by codex/tests/test_questions.py:320–329—not merely the approved start/takeover removal; the proposed deletion has not been runtime-tested. **Fix:** Require the Codex handoff to distinguish removable start/takeover recovery from ordinary run and saved-answer recovery, preserving the latter behavior and its existing behavioral tests.
2. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:196` — Wave 3 runs rows 4 and 5 in parallel, yet each builder must stop unless git worktree list contains only the main checkout and its own worktree. This new prerequisite contradicts parallel execution: creating both prescribed worktrees makes each reject its sibling, blocking the build under common/reference/stages/build.md:40–47. **Fix:** Check the absence of leftover worktrees before spawning wave 3, then allow both designated wave-3 worktrees in each builder's check.
3. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:159` — Row 2 adds an index to every GitRepo fixture but specifies migration through S5, which misses ApproveCommand's root-level plan.md, draft.md, glossary.md and a.md paths (common/tests/test_amc_check.py:954–1007). This new fixture-migration gap prevents the required common suite passing: a read-only replay confirmed that the indexed approval guard at common/scripts/amc_check.py:1228 rejects these paths before their intended assertions. **Fix:** Extend row 2 explicitly to migrate every ApproveCommand document and companion path, including paths S5 misses, and update path expectations while preserving each test's behavioral assertions.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:184` — Row 3 requires removing Controller.recover at every call site, but that method also preserves ordinary interrupted-run answers and handles workers, locks and dirty work (codex/scripts/amc_run.py:330–403), independently of the start journal. This proposes a regression of required audit/resume behavior—specifically pinned by codex/tests/test_questions.py:320–329—not merely the approved start/takeover removal; the proposed deletion has not been runtime-tested. **Fix:** Require the Codex handoff to distinguish removable start/takeover recovery from ordinary run and saved-answer recovery, preserving the latter behavior and its existing behavioral tests.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:196` — Wave 3 runs rows 4 and 5 in parallel, yet each builder must stop unless git worktree list contains only the main checkout and its own worktree. This new prerequisite contradicts parallel execution: creating both prescribed worktrees makes each reject its sibling, blocking the build under common/reference/stages/build.md:40–47. **Fix:** Check the absence of leftover worktrees before spawning wave 3, then allow both designated wave-3 worktrees in each builder's check.
3. **L1-3** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md:159` — Row 2 adds an index to every GitRepo fixture but specifies migration through S5, which misses ApproveCommand's root-level plan.md, draft.md, glossary.md and a.md paths (common/tests/test_amc_check.py:954–1007). This new fixture-migration gap prevents the required common suite passing: a read-only replay confirmed that the indexed approval guard at common/scripts/amc_check.py:1228 rejects these paths before their intended assertions. **Fix:** Extend row 2 explicitly to migrate every ApproveCommand document and companion path, including paths S5 misses, and update path expectations while preserving each test's behavioral assertions.

## Outcome (2026-11-25)

- Raw verdict: not ready, unchanged. Effective readiness: not yet ready; the gate completes only once a follow-up lap reviews the fixes (`readiness`: `gate_complete` false, L1-1 to L1-3 open as blocking at triage, before the fix).
- Laps: 1 used of 5, 4 left. No extra lap was asked for.
- Reviewed revision: the plan, `supporting/phase-5-spec-change.md` and `docs/GLOSSARY.md` as committed at e11e7e6c (the lap file was added in ab6684da). Fixed revision: 9dffa85a75b0e84125b664b1f9f85cf11018ba6a (gate round 4, pass).
- L1-1 (BLOCKING): fixed by a fresh writer. Row 3's handoff has Codex remove from `Controller.recover` (`codex/scripts/amc_run.py:330-403`) only `require_transition_finished` (`:331`; `amc_state.py:230-237`, which reads only `amc-transition.json`, the host transition), and keep the rest of `recover`, its call at `:753` and its tests, with `codex/tests/test_questions.py:320-329` named as the pin. Gate round 4 checked the definition and the counts: settled.
- L1-2 (BLOCKING): fixed by the same writer. Wave 3's check, in each of rows 4 and 5's briefs, allows the main checkout and exactly the two wave-3 brief worktrees, named by path under `<git-common-dir>/amc-worktrees/d0001`; no check is left to the session. Gate round 4 matched the names to the closing table and the build stage's worktree step: settled.
- L1-3 (BLOCKING): fixed by the same writer. Row 2 lists the root-level `ApproveCommand` paths S5 misses (`common/tests/test_amc_check.py:954-1007`) and the three admission results (`:819, 844, 886`) that gain `"deliverable": "d0001"`, keeping each test's assertions; the writer's in-process replay of the 46 `GitRepo` tests (26 failures with the index alone, 3 after S5's and these paths moved, those three being the admissions) is not re-run by the checker. Settled at gate round 4.
- The plan is at its cap, 300 of 300 lines; to make room the writer removed the blank lines after each `### Wave N` heading and `## Briefs`, and tightened row 3's heading and `as_dict()` keys; gate round 4 found no words changed.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-5/plan/triage.md`. No finding is deferred or accepted.
- Follow-up: due, lap 2 on the fixed plan, to review the three blocking fixes and the rows they touch.
