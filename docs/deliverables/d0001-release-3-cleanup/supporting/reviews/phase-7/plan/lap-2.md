---
type: review
summary: Codex lap 2 on the phase 7 plan: ready, L1-1 resolved, no new finding
phase: 7
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a227dc-6ea2-74b1-8dd3-c5bd6fa2f19b
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

## Prompt

You are the adversarial reviewer (RULE-3) of docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md for the
project in this repository.
Read only: docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md, docs/GLOSSARY.md, and its inputs:
docs/deliverables/d0001-release-3-cleanup/spec.md (the approved spec; phase 7 is the `procedures` line of its Phases,
and its Goals, Non-goals, Constraints on Codex handoffs, shared code Codex calls, the Codex suite and planning within
the plan cap, its `## Checks`, and its Decisions "Inputs", "No compatibility with earlier releases", "Minor findings
always fixed (release 3)", "Lap rule (release 3)", "This deliverable's review policy", "Codex in step", "Reviewer",
"Demo logic removed" (its `procedures` item), "Backlog entries in release 3", "Practices to the backlog", "Barriers"
and "Kept as they are" govern it; its Constraints say an owner question the spec puts at a plan stop "is asked there,
not worked out in the plan");
docs/deliverables/d0001-release-3-cleanup/phase-7/risks.md (the risk report: the plan applies its one medium
mitigation, `## 7. Shared resources`, in two parts: a row in the Codex handoff table, and a question for the owner at
the plan stop);
docs/deliverables/d0001-release-3-cleanup/phase-6/closeout.md (the previous phase's closeout);
docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md and
docs/deliverables/d0001-release-3-cleanup/phase-6/codex-handoff-1.md (the shape phase 6 used for its leftover
searches, its Codex handoff and its start condition);
AGENTS.md and claude/AGENTS.md (the project guides: areas and who edits them, how changes are made, commands);
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/procedures-and-texts.md,
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/practices-and-guides.md,
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/backlog-and-known-issues.md,
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/charter.md,
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/core-check-scripts.md,
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/demo-and-backlog-tools.md and
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/host-and-context-scripts.md (the exploration reports
the spec's "Inputs" makes inputs to each plan; they describe the repo at intake, before phases 1-6 merged; where they
differ from the intake record, the intake record decides);
docs/deliverables/d0001-release-3-cleanup/supporting/intake.md, only its `## Gaps in AMC's texts and checks, at
release 2` (the gaps G1 to G7, whose split the spec's "Barriers" reads from that text) and its `## Q14`, `## Q19`,
`## Q20`, `## Q22` and `## Q27` (the owner's answers the spec cites for this phase);
docs/BACKLOG.md, only its `## B27`, `## B29` and `## B32` (the backlog entries this phase builds; each has
`Plan: none`) and its last entry (the plan adds two entries after it);
docs/supporting/consistency-audit/pass-2-texts.md and docs/supporting/consistency-audit/pass-3.md (the `Source:` of
B27 and B29: the text fixes T5 to T31 and the "Reading weight" part) and docs/supporting/risk-check-data.md (the
`Source:` of B32, which the plan also edits; where an entry or its source differs from the spec, the spec decides);
docs/deliverables/d0001-release-3-cleanup/supporting/issue-candidates.md, only its `## C35`, `## C36`, `## C37` and
`## C38` (four candidate issues the plan's writers reported; C35, C36 and C38 were settled in this plan, C37 was not);
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261129T143935Z-plan-phase-7-lap-metadata-removal-goes-to-last-phase.md
(the owner's answer on C37: the removal of `render_lap`'s no-metadata path is left to the plan of phase
`backlog-and-records`);
docs/supporting/review-policy.md and
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md
(the recorded review-policy choice and the owner's decision on minor findings for this deliverable);
and, to check what the plan claims about them, the code, tests and texts the plan names, at HEAD and at the revisions
it cites (`git show <rev>:<path>`): common/ (its CHARTER.md, GLOSSARY.md, PROPOSALS.md, defaults.json, reference/,
schemas/, scripts/, templates/ and tests/), claude/ (its CHARTER.md, GLOSSARY.md, PROPOSALS.md, AGENTS.md, agents/,
skills/, reference/, scripts/, templates/ and tests/), tools/, CLAUDE.md, docs/KNOWN-ISSUES.md, docs/PROPOSALS.md,
docs/deliverables.md, amc.json, codex/ (read, never changed), and the unmerged branch
`fix/codex-review-approval-handoff` by read-only git commands only (`git diff main...fix/codex-review-approval-handoff`,
`git worktree list`), since the plan and the risk report cite it.
Do not look anywhere else.

When the host identifies this as a continued reviewer session, use the verified retained
baseline together with every supplied delta. Check the stated lap scope; continuation
does not change it. Report missing necessary context instead of guessing. Do not request
another lap solely to remain active or to consume an allowance (RULE-3, RULE-12).

What this document must do: the plan splits phase 7 into waves of briefs, says which run in
parallel, and ends with a table, one line per brief, giving its wave, title and files, including
every existing test that pins the behaviour it changes (RULE-7). Its frontmatter says `ui: no`,
so it has no User interface section. It has no spec-change proposal. Under "For the owner at
the plan stop" it carries two questions that are open by design, each with what either answer
changes: the spec's own (Decisions → "Barriers", G6: whether risk question 5 also checks tool
versions against CI's) and the risk report's (whether the worktree `~/Projects/amc-review-handoff`
may stay open while Codex works). That they are unanswered is not a finding; that an answer
could not be applied from the plan's words without replanning would be.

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
1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:178` — New plan defect: B63 and B64's proposed Source annotation `(Q20; gaps G3, G5)` is split by `tools/backlog.py:348–351` on `; `, making `gaps G3, G5)` a separate, invalid source path. This parsing was reproduced read-only; building the entries as specified would fail the mandatory backlog check and block brief completion. **Fix:** Replace `(Q20; gaps G3, G5)` with `(Q20, gaps G3, G5)` in row 3's Source instruction.
Standing dispositions: the orchestrator's triage of lap 1 (docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-7/plan/triage.md)
kept L1-1 BLOCKING, as given, and sent it to a fresh writer of the plan; it is not deferred or accepted, and there is
no owner decision on it. The fix is in the plan as committed at fc11b12d (lap 1 reviewed 12760f58): row 3's Source
text, and in the same row a second gap of the same kind that the fix's writer found (the entries' "What is still
missing" section is now named). Under this deliverable's review policy every finding, minor ones included, is fixed
before approval.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md:178 now uses `(Q20, gaps G3, G5)`, which tools/backlog.py:348–351 parses as one existing source path.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome (2026-11-29)

- Raw verdict: ready, unchanged. Effective readiness: ready (`readiness`: `gate_complete` true, no open, deferred or accepted finding).
- Laps: 2 used of 5, 3 left. No extra lap was asked for.
- Reviewed revision: the plan as committed at fc11b12d801166af6dc2a0138e3c8977b2c12eb2 (the lap file was added in b3085b88). No fix follows this lap.
- L1-1 (BLOCKING, from lap 1): RESOLVED by the reviewer, on row 3's Source text.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-7/plan/triage.md`. No finding is deferred or accepted.
- Follow-up: complete for lap 1's fix. The plan's two questions for the owner are asked next, at the plan stop; an answer that changes the plan's text is applied by a fresh writer and gated, and reviewed by a further lap while laps remain.
