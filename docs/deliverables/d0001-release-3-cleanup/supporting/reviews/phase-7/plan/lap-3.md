---
type: review
summary: Codex lap 3 on the phase 7 plan and its spec-change proposal: ready, no finding
phase: 7
lap: 3
verdict: ready
reviewer: codex
codex_session: 01a2284d-3186-7c42-a100-5f853ed5efdf
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 3

## Prompt

You are the adversarial reviewer (RULE-3) of docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md and
docs/deliverables/d0001-release-3-cleanup/supporting/phase-7-spec-change.md for the project in this repository.
Read only: docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md,
docs/deliverables/d0001-release-3-cleanup/supporting/phase-7-spec-change.md (the plan's proposed changes to the
approved spec, applied only if the owner approves the plan at the plan stop), docs/GLOSSARY.md, and its inputs:
docs/deliverables/d0001-release-3-cleanup/spec.md (the approved spec; phase 7 is the `procedures` line of its Phases,
and its Goals, Non-goals, Constraints on Codex handoffs, shared code Codex calls, the Codex suite and planning within
the plan cap, its `## Checks`, and its Decisions "Inputs", "No compatibility with earlier releases", "Minor findings
always fixed (release 3)", "Lap rule (release 3)", "This deliverable's review policy", "Codex in step", "Reviewer",
"Demo logic removed" (its `procedures` item), "Backlog entries in release 3", "Practices to the backlog", "Barriers"
and "Kept as they are" govern it; its Constraints say an owner question the spec puts at a plan stop "is asked there,
not worked out in the plan"; the spec is 401 lines and its cap is 401);
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261129T165238Z-plan-phase-7-missing-tools-question-stays-with-versions.md
and
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261129T170206Z-plan-phase-7-second-worktree-closed-first.md
(the owner's two answers at the plan stop, word for word, given after lap 2: the risk question on missing tools stays
and also checks tool versions against CI's; the second Codex worktree is closed before Codex's part);
docs/deliverables/d0001-release-3-cleanup/phase-7/risks.md (the risk report: the plan applies its one medium
mitigation, `## 7. Shared resources`);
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
B27 and B29) and docs/supporting/risk-check-data.md (the `Source:` of B32, which the plan also edits; where an entry
or its source differs from the spec, the spec decides);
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
so it has no User interface section. With the spec-change proposal: each change gives its
document, section heading, current text word for word and proposed text, and none changes
goals, non-goals or phases (RULE-16). Under "For the owner at the plan stop" the plan no longer
carries an open question: the owner answered both after lap 2, and the plan states each answer
with its decision record.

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
None.
Standing dispositions: lap 2 reported lap 1's L1-1 RESOLVED and no new finding, and the orchestrator's triage
(docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-7/plan/triage.md, `## Lap 2`) records no open,
deferred or accepted finding. There is no finding to carry, so `resolved` is an empty list. What changed since lap 2
is not a fix of a finding: the owner answered the plan's two questions at the plan stop, fresh writers applied each
answer as the plan's own "Yes" line (the first question) and "No" line (the second) had said, wrote the spec changes
the first answer needs into the new spec-change proposal, and made row 2's test require the new sentence. Lap 2
reviewed the plan at fc11b12d; the changes are committed at f1b9283e. Under this deliverable's review policy every
finding, minor ones included, is fixed before approval.
Under release-readiness-v1 assess only the unresolved blocking findings, the fix diff and
necessary affected-boundary evidence. Preserve the complete numbered carried list: for a
deferred or accepted finding report NOT RESOLVED with its standing disposition, without
reopening it unless changed evidence, impact, requirements or owner direction warrants it.
An incomplete fix keeps its ID.
Instead of the first paragraph's list, read only the relevant findings' files (a finding
that names a document by its role means its path in the first paragraph's list) and the
fix's diff, `git diff b3085b889d5c01d05051780d99c3eb5f7abc63ef -- docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md docs/deliverables/d0001-release-3-cleanup/supporting/phase-7-spec-change.md docs/GLOSSARY.md`
(the proposal is new, so the diff holds all of it), and the named affected-boundary evidence: the two decision records
of 2026-11-29 named above (what the owner chose, to check the plan and the proposal claim no more and no less);
docs/deliverables/d0001-release-3-cleanup/spec.md (each change's current text must be in its named section word for
word, the three proposed texts must not contradict each other or any sentence of the spec that stays, and the spec
must stay within its 401-line cap once they are applied); common/reference/risk-questions.md at HEAD (the nine
questions today, to check the plan's six, their numbering and where the new sentence goes);
docs/supporting/risk-check-data.md (the legend and sentences row 2 edits); the plan's row 2, its "Approach" bullet on
B32, its leftover search S4, its "For the owner at the plan stop" bullet, its "Codex in step" bullet with the start
condition, and row 9; and docs/deliverables/d0001-release-3-cleanup/phase-6/codex-handoff-1.md (phase 6's start
condition, which the second answer keeps). In `resolved`, give each number with RESOLVED or NOT RESOLVED and one
sentence of evidence. Then report new problems in that diff, at most 5.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome (2026-11-29)

- Raw verdict: ready, unchanged. Effective readiness: ready (`readiness`: `gate_complete` true, no open, deferred or accepted finding).
- Laps: 3 used of 5, 2 left. No extra lap was asked for.
- Reviewed revision: the plan and `supporting/phase-7-spec-change.md` as committed at f1b9283e (the lap file was added in a8117b61); the lap read the changes since lap 2's commit b3085b88. No fix follows this lap.
- What this lap covered: the owner's two answers at the plan stop applied to the plan (the missing-tools risk question stays, as question 4 of six, with a sentence checking tool versions against CI's; Codex starts only with the main checkout as the only worktree), the three spec changes of the proposal, and row 2's test requiring the new sentence. Gate round 8 of `phase-7/plan` and rounds 1 and 2 of `phase-7/spec-change` passed them first.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-7/plan/triage.md`. No finding is deferred or accepted.
- Follow-up: complete. Every fix and every change to the plan since its draft has been reviewed by the reviewer: lap 2 reviewed lap 1's fix, and lap 3 the owner's answers.
