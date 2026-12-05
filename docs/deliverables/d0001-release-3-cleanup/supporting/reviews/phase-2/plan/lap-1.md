---
type: review
summary: Codex's review lap 1 of d0001's phase 2 plan (charter) and its spec-change proposal
phase: 2
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a209d8-6d05-7182-823c-0166402f9c86
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md and
docs/deliverables/d0001-release-3-cleanup/supporting/phase-2-spec-change.md (the plan's spec-change proposal) for the
project in this repository. Read only: docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md,
docs/deliverables/d0001-release-3-cleanup/supporting/phase-2-spec-change.md, docs/GLOSSARY.md, and their inputs:
docs/deliverables/d0001-release-3-cleanup/spec.md (the approved spec; phase 2 is the `charter` line of its Phases, and its
Decisions "Lean charter", "Rule ids" and "Demo logic removed" govern it);
docs/deliverables/d0001-release-3-cleanup/phase-2/risks.md (the risk report, which the plan cites);
docs/deliverables/d0001-release-3-cleanup/phase-1/closeout.md (the previous phase's closeout);
AGENTS.md and claude/AGENTS.md (the project guides: areas and who edits them, how changes are made, commands);
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/charter.md (the exploration the spec's "Rule ids" cites
at its `## 5.` and the plan cites at `## 1.` to `## 4.` and `## 7.`);
docs/deliverables/d0001-release-3-cleanup/supporting/intake.md, only its `## Q1`, `## Q2`, `## Q4`, `## Q10`, `## Q11`,
`## Q12`, `## Q15`, `## Q16`, `## Q17`, `## Q18`, `## Q26` and `## Q27` (the owner's answers the spec cites for this phase);
docs/supporting/review-policy.md and
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md
(the recorded review-policy choice and the owner's decision on minor findings for this deliverable);
docs/BACKLOG.md, tools/backlog.py and tools/test_backlog.py (the Touches decision the plan puts to the owner);
and, to check what the plan claims about them, the code, tests and texts the plan names: common/ (its CHARTER.md,
GLOSSARY.md, PROPOSALS.md, reference/, schemas/, scripts/, templates/ and tests/), claude/ (its CHARTER.md, GLOSSARY.md,
PROPOSALS.md, agents/, skills/, reference/, scripts/, templates/ and tests/), CLAUDE.md, docs/KNOWN-ISSUES.md,
docs/PROPOSALS.md, amc.json, codex/ and .codex/config.toml (read, never changed), and the procedure files of the running
release that the plan cites, ~/Projects/amc-release/common/reference/stages/build.md,
~/Projects/amc-release/common/reference/stages/merge.md and ~/Projects/amc-release/common/reference/stage-common.md.
Do not look anywhere else.

When the host identifies this as a continued reviewer session, use the verified retained
baseline together with every supplied delta. Check the stated lap scope; continuation
does not change it. Report missing necessary context instead of guessing. Do not request
another lap solely to remain active or to consume an allowance (RULE-3, RULE-12).

What this document must do: the plan splits phase 2 into waves of briefs, says which run in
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

1. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md:143` — Under option (b), brief 2 forbids `_check_touches` throughout the live areas, but docs/GLOSSARY.md:36 contains that identifier and brief 2 cannot edit that file. This proposed-workflow gap blocks wave 1 under lines 165–169 even after correct implementation; the conflict is statically verified, not an executed-build regression. **Fix:** Add an option-(b) glossary change to the spec-change proposal that describes the scheduled Touches-check removal without retaining `_check_touches`.
2. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md:145` — Brief 5's required demo search produces unallowed hits in common/GLOSSARY.md:21, whose removal waits for brief 11, and in unchanged docs/KNOWN-ISSUES.md:46 and other lines containing 'demonstrated'. This proposed-check defect blocks wave 2 under lines 165–169: those files are outside brief 5, and the exception covers only wave-3 siblings. **Fix:** Use word-aware demo matching and explicitly allow the common glossary's demo-project row until brief 11, requiring its absence at closeout.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md:143` — Under option (b), brief 2 forbids `_check_touches` throughout the live areas, but docs/GLOSSARY.md:36 contains that identifier and brief 2 cannot edit that file. This proposed-workflow gap blocks wave 1 under lines 165–169 even after correct implementation; the conflict is statically verified, not an executed-build regression. **Fix:** Add an option-(b) glossary change to the spec-change proposal that describes the scheduled Touches-check removal without retaining `_check_touches`.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md:145` — Brief 5's required demo search produces unallowed hits in common/GLOSSARY.md:21, whose removal waits for brief 11, and in unchanged docs/KNOWN-ISSUES.md:46 and other lines containing 'demonstrated'. This proposed-check defect blocks wave 2 under lines 165–169: those files are outside brief 5, and the exception covers only wave-3 siblings. **Fix:** Use word-aware demo matching and explicitly allow the common glossary's demo-project row until brief 11, requiring its absence at closeout.

## Outcome (2026-11-23)

- Raw verdict: not ready, unchanged. Effective readiness: not yet ready; the gate completes only once a follow-up lap reviews the fix (`readiness`: `gate_complete` false, L1-1 and L1-2 open as blocking at triage, before the fix).
- Laps: 1 used of 5, 4 left. No extra lap was asked for.
- Reviewed revision: the plan and `docs/GLOSSARY.md` as committed at 98e8e9f7, with the spec-change proposal as committed at 22935f2b (the lap file was added in 7a8f0a28). Fixed revision: 663ab27818390e696b752b0ecfe697bd6ca85712 (gate round 6, pass).
- L1-1 (BLOCKING): fixed by a fresh writer. The plan's own "Touches check" row in `docs/GLOSSARY.md` no longer names `_check_touches` and says the check is removed in release 3, in phase `charter` or with section tracking, as the owner decides at this plan's stop; brief 2's leftover row states its expected result (hits only in brief 2's own files). The spec-change proposal is unchanged. Gate round 6 re-ran brief 2's search: hits only in `tools/backlog.py` and `tools/test_backlog.py`.
- L1-2 (BLOCKING): fixed by the same writer. Brief 5's demo search is word-aware (`-iwE 'demos?'`), the plugin glossary's "demo project" row is allowed until brief 11 and required gone at closeout, and "demonstrat…" words no longer match. Gate round 6 re-ran the search: hits only on the lines the plan keeps, in brief 5's own files, and in `codex/` until handoff 1.
- Also in the fixed revision, of the same kind and not a finding of this lap: the `### Leftover checks` paragraph says briefs 1 to 5 search their row's scope, so brief 3's and brief 5's charter-only searches cannot fail after a correct change.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-2/plan/triage.md`. No finding is deferred or accepted.
- Follow-up: due, lap 2 on the fixed plan, to review the blocking fixes and the affected leftover rows (`readiness.md` → "Act once and protect working behaviour").
