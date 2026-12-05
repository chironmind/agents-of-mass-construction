---
type: log
summary: plan-phase-7-approval: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Approve the plan for phase 7 (procedures) of release 3, with its three spec changes, or request changes?

**Readiness.** Codex reviewed the plan three times, 3 of 5 laps used, no extra lap asked for. Lap 1: not ready, one blocking finding. Lap 2: ready, that finding resolved. Lap 3: ready, no finding, on the changes from your two answers at this plan stop and on the spec-change proposal. Raw verdict: ready. Effective readiness: ready; nothing is open, deferred or accepted. The one fix was reviewed by Codex itself, not only passed by the checker, and every change to the plan since its draft has been reviewed by Codex.

**Risk fix applied (one; you may drop it).** Risk: an unmerged Codex fix branch edits the same Codex host file this phase hands to Codex. Evidence: `fix/codex-review-approval-handoff` is 2 commits ahead of `main` and 973 behind, with two 16-line insertions in `codex/reference/host-codex.md`; no line the plan names overlaps today. Change: the Codex handoff tells Codex to diff against that branch before editing, keep those paragraphs intact, and report any it must move; the handoff brief's test requires that command. Nothing could not be applied. The risk report's three low answers changed nothing: a probe folder outside the worktrees, the first brief's size, and tools newer than the recorded tool facts.

**Spec changes, applied on approval** (`docs/deliverables/d0001-release-3-cleanup/supporting/phase-7-spec-change.md`; all in `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions`; the spec stays at 401 lines; the proposal's gate has no open note):
1. "Backlog entries in release 3". Current: "B32 drops three questions and merges two, without its new version check." Proposed: "B32 drops two questions and merges two, without its new version check; "Missing tools" stays and checks tool versions against CI's." The rest of that passage is the same words, re-wrapped.
2. "Barriers", the gap on checks matching CI. Current: "Whether risk question 5 (`common/reference/risk-questions.md`) also checks tool versions against CI's is open: Q19 keeps the risk check and Q14 leaves out B32's new version check. It is put to the owner at phase `procedures`' plan stop." Proposed: "Risk question "Missing tools" (`common/reference/risk-questions.md`) stays and also checks tool versions against CI's: the owner's answer at phase `procedures`' plan stop (2026-11-29, "Keep it, with versions"). Q19 keeps the risk check; Q14 leaves out B32's new version check."
3. "Kept as they are". Current: "one exception is B32's trim of the risk questions, three dropped and two merged, without its new version check, in phase `procedures` (intake Q14); G6's question 5 is open (Decisions → Barriers)." Proposed: "one exception is B32's trim of the risk questions, two dropped and two merged, without its new version check, in phase `procedures` (intake Q14); "Missing tools" also checks tool versions against CI's (Decisions → Barriers)."

**One record left as it was.** The risk report (`phase-7/risks.md`) describes the plan as it stood before your worktree answer: it still says the start condition allows the second worktree. It is the record of that check and was not revised; the plan now holds your answer.

**For a full reading:** `docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md` (292 of 300 lines) and the proposal above. Both are on the progress page: https://claude.ai/artifact/DBHhpqsK1Egj6HxRxfN6ia

## The approval brief, word for word

BRIEF (paths are under ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/; "plan" = phase-7/plan.md, "gates" = supporting/gates/phase-7/)

1. Goals and non-goals
Delivers (spec.md → `## Phases` → procedures): the two big procedure files are split by when they are read, so an agent loads less; the risk questions go from nine to six; small text fixes; the barrier sentences and two habits are written into the agent and stage texts; setup steps for older projects go; the guides are cut to instruction. Text moves only, behaviour unchanged (plan:28).
Does not: touch any script (phase is texts only); remove the review-record code's old no-metadata path; build the scripts for the barriers (two backlog entries instead); change the review policy, deliverables guide, handoff guide or the known-issues list (plan:77-79); add any guard, recovery path or fallback (plan:125).

2. The work approved: nine briefs, four waves (plan:130-292)
Wave 1, three in parallel, sharing no file:
- Split the shared stage procedures: Risk check, Approval and Spec-change proposal move out of `stage-common.md` into a new `stage-documents.md`, read only by the spec, plan, briefs and merge stages; about 110 lines moved, 25 references repointed.
- Trim the risk questions to six; add a legend note to the risk-check data.
- Add two backlog entries for the script halves of two barriers (priority Later).
Wave 2, two in parallel, after wave 1:
- Split the Claude host file: the stop and approval parts go to a new `host-claude-stops.md`, the design and progress-page parts to a new `host-claude-intake.md`; the host file keeps pointers. Dead lines removed.
- Remove leftovers and older-project setup steps from shared texts (old `known issue:` wording, execution-store mentions, reviewer glossary line, schema description); reword the intake lock sentence.
Wave 3, three in parallel, after wave 2:
- Barrier sentences into the plan, briefs and spec stage procedures and two templates.
- Barrier sentences into the builder, checker and writer agents (delete orphaned code; each lint suppression needs its own reason; writer adds glossary terms only when its task allows).
- Cut the guides (`AGENTS.md`, `claude/AGENTS.md`, `CLAUDE.md`, both PROPOSALS pointer files) to instruction; add the "release record lists what it removed" habit.
Wave 4, alone, after waves 1-3 merge: write the one Codex handoff and sweep the phase with five leftover searches.
Codex's part comes after that handoff is merged: it starts only when waves 1-3 are merged, no brief is building, the main checkout is the only worktree and the tree is clean (plan:96-98). No Claude brief follows Codex's change.

3. Decisions
Owner's three answers, 2026-11-29:
- Removal of the review-record code's no-metadata path: "Last phase takes it". This plan dropped that row and stays texts-only; the last phase's plan (backlog and records) takes it with its own Codex handoff (decisions/20261129T143935Z-…; plan:72-76).
- Risk question on missing tools: "Keep it, with versions". Six questions, not five; it also checks this machine's tool versions against CI's. This changed the plan's trim brief and needs the three spec changes below (decisions/20261129T165238Z-…; plan:62-65).
- Second Codex worktree: "Close it first". Phase 6's rule holds; before Codex starts, the fix branch is merged or `~/Projects/amc-review-handoff` removed (decisions/20261129T170206Z-…; plan:66-70).
The plan chose beyond the spec's words (plan:71-76): the new file names; keeping "Verified tool facts" whole; adding the two backlog entries as Later; moving no-metadata removal as above; keeping two setup fallbacks (plan:25-27); rewording the intake lock sentence rather than deleting it (plan:211-214). It also records that the first wave's merge breaks one Codex test (part 4).
Spec changes (supporting/phase-7-spec-change.md; all under `## Decisions`, spec stays at 401 lines):
- "Backlog entries in release 3": now "B32 drops three questions and merges two"; would say it drops two, merges two, and "Missing tools" stays and checks tool versions against CI's.
- "Barriers", G6: now says whether question 5 also checks versions "is open", to be put to the owner; would say it stays and does, per the owner's answer.
- "Kept as they are": now "three dropped and two merged" and "question 5 is open"; would say two dropped, two merged, and "Missing tools" also checks versions against CI's.

4. Exact checks
Every brief and every merge runs the spec's `checks` (spec.md → `## Checks`): `python3 -m unittest discover -s common/tests`; `python3 -m unittest discover -s claude/tests`; `python3 -m unittest discover -s tools`; `claude plugin validate claude`; `python3 tools/backlog.py check`. Each uses its own scratch folder under `~/Projects/amc-probes/` (plan:120).
Codex suite (`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests`) is not in `checks`. The first brief runs it in its own test, and Codex's commit must leave it passing (plan:122, 274).
Expected failure: from the first brief's merge until Codex's commit, one Codex test fails, `test_every_section_reference_resolves`, on its host file line 37, which cites the moved Approval section (plan:93-95).

5. Mitigation
Medium risk: shared resources (phase-7/risks.md:82-112). Evidence: the unmerged Codex fix branch (2 commits ahead of main, 973 behind) adds two 16-line insertions to the same Codex host file this phase hands to Codex; no named line overlaps today, but a split of that file could move them. Changed (commit 12760f58, plan:91): the handoff tells Codex to run the diff against that branch before editing, keep those paragraphs intact, and report any it must move; and the worktree question went to the owner (answered "Close it first").

6. Limitations and accepted risks
None deferred or accepted: the plan, its three Codex laps and its triage record no deferred or accepted finding (lap-3 Outcome; triage.md).
(a) Not done by this phase: the old no-metadata path in the review-record code stays until the last phase's plan, by the owner's answer (plan:72-76; issue-candidates.md → `## C37`, whose update says "Until that plan is approved this is not done work").
(b) For you to weigh: the trim drops the questions on shared resources and on terms and licences. The risk-check data (docs/supporting/risk-check-data.md:16-29, 12 reports, one project) shows shared resources led to an applied change in 2 reports and terms and licences in 2; in a third report for each, existing controls were only "retained". The shared-resources question is also the one that produced this plan's only medium risk today. Missing tools led to a change in none of the 12 (it was kept by your answer).

7. Review coverage
Plan gate: eight rounds, all passed. It caught six minor notes (round 1), two (round 2, one sent to you), one stale line each in rounds 4 and 5; rounds 3, 6, 7, 8 raised nothing (gates/phase-7/plan.md). Risk report: two rounds; the checker caught that the first rating was wrong and wrongly "none needed", making it medium. Spec-change: two rounds, one minor (question numbers), fixed.
Codex: lap 1 not ready, one blocking finding (a `;` in a backlog Source line breaks the tool's parse), fixed, plus a second same-kind gap (an empty field) found and fixed; lap 2 ready; lap 3 ready on the plan and the spec-change proposal with no finding. Three of five laps used. Every change since the draft was reviewed (lap 3 Outcome).

8. What approval permits
It applies the three spec changes and marks the plan approved. The briefs stage for this phase starts next. Nothing is built or merged by this approval. Outside the run, before Codex's part, you or Codex must merge `fix/codex-review-approval-handoff` or remove `~/Projects/amc-review-handoff`; until then Codex does not start and says so (plan:66-70).

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** User has approved your plan
