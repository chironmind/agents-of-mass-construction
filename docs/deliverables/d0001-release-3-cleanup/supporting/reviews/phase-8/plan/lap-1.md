---
type: review
summary: Codex lap 1 on the phase 8 plan: not ready, three blocking findings
phase: 8
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a22bab-1127-76c1-af3e-e4f17bcea2c9
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md for the
project in this repository.
Read only: docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md, docs/GLOSSARY.md, and its inputs:
docs/deliverables/d0001-release-3-cleanup/spec.md (the approved spec; phase 8 is the `backlog-and-records` line of its
Phases, the last phase, and its Goals, Non-goals, Constraints on Codex handoffs, shared code Codex calls, the Codex
suite, release 2's reads of this repo and planning within the plan cap, its `## Checks`, and its Decisions "Inputs",
"No compatibility with earlier releases", "Minor findings always fixed (release 3)", "Lap rule (release 3)", "This
deliverable's review policy", "Codex in step", "Backlog tool", "Finished entries", "Backlog entries in release 3",
"Backlog ideas", "Entries the intake did not name", "Practices to the backlog", "Barriers" (its G7), "Records", "Known
issues" and "Memory" govern it; its Constraints say an owner question the spec puts at a plan stop "is asked there,
not worked out in the plan");
docs/deliverables/d0001-release-3-cleanup/phase-8/risks.md (the risk report: no high or medium answer, so no
mitigation was applied to the plan; it names two optional plan edits that are not applied);
docs/deliverables/d0001-release-3-cleanup/phase-7/closeout.md (the previous phase's closeout);
docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md and
docs/deliverables/d0001-release-3-cleanup/phase-7/codex-handoff-1.md (the shape phase 7 used for its leftover
searches, its Codex handoff and its start condition; they decide nothing about phase 8);
AGENTS.md, CLAUDE.md and claude/AGENTS.md (the project guides: areas and who edits them, how changes are made, the
backlog, commands);
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/backlog-and-known-issues.md,
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/demo-and-backlog-tools.md,
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/practices-and-guides.md,
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/core-check-scripts.md,
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/charter.md,
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/host-and-context-scripts.md and
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/procedures-and-texts.md (the exploration reports
the spec's "Inputs" makes inputs to each plan; they describe the repo at intake, before phases 1-7 merged; where they
differ from the intake record, the intake record decides);
docs/deliverables/d0001-release-3-cleanup/supporting/intake.md, only its `## Gaps in AMC's texts and checks, at
release 2` (the gap G7, for which the plan adds a backlog entry) and its `## Q2`, `## Q6`, `## Q8`, `## Q9`,
`## Q13`, `## Q14`, `## Q21`, `## Q22`, `## Q24`, `## Q25`, `## Q26`, `## Q27` and `## Q28` (the owner's answers the
spec cites for this phase; the plan's new backlog entries quote Q22 and the owner's note word for word);
docs/BACKLOG.md (the backlog the phase cuts and adds to) and docs/templates/ (the entry and plan-summary templates);
docs/KNOWN-ISSUES.md (the list the phase sweeps: the plan sorts its 64 lines into stale, fixed and put to the owner)
and, for any line whose own text you need, the record its `decision:` part names (for example
docs/supporting/review-readiness/plan-triage.md and docs/supporting/review-readiness/implementation-triage.md) and
the review that record names for that finding;
docs/supporting/codex-work-review/findings.md, only its "Order of the work" step 8 and D5 (the `Source:` of backlog
entry B28), and docs/supporting/backlog/amc-notes-triage.md, only its E6, E10 and E15 (the `Source:` of B44, B48 and
B53); where an entry or its source differs from the spec, the spec decides;
docs/deliverables/d0001-release-3-cleanup/supporting/issue-candidates.md, only its `## C37` with the "Disposition
update for C37" that follows `## C38`, and the dispositions under `## C15` and `## C20` that name phase
`backlog-and-records` (work earlier stages pointed at this plan);
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261129T143935Z-plan-phase-7-lap-metadata-removal-goes-to-last-phase.md
(the owner's answer on C37: this plan takes the removal of `render_lap`'s no-metadata path);
docs/supporting/review-policy.md and
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md
(the recorded review-policy choice and the owner's decision on minor findings for this deliverable);
and, to check what the plan claims about them, the code, tests and texts the plan names, at HEAD and at the revisions
it cites (`git show <rev>:<path>`): tools/, common/ (its CHARTER.md, GLOSSARY.md, PROPOSALS.md, reference/, schemas/,
scripts/, templates/ and tests/), claude/ (its CHARTER.md, GLOSSARY.md, PROPOSALS.md, agents/, skills/, reference/,
scripts/, templates/ and tests/), docs/PROPOSALS.md, docs/deliverables.md, amc.json, codex/ (read, never changed),
the names of the files under docs/supporting/ (`git ls-files docs/supporting`, for the plan's list of record code and
its vendors, without reading those records), and, read-only and outside this repository, release 2's check script
~/Projects/amc-release/common/scripts/amc_check.py (the plan says what its `issues`, `status`, `caps`
and `diff` checks do with a removed or changed line; if you cannot read it, say so and do not guess).
Do not look anywhere else.

When the host identifies this as a continued reviewer session, use the verified retained
baseline together with every supplied delta. Check the stated lap scope; continuation
does not change it. Report missing necessary context instead of guessing. Do not request
another lap solely to remain active or to consume an allowance (RULE-3, RULE-12).

What this document must do: the plan splits phase 8 into waves of briefs, says which run in
parallel, and ends with a table, one line per brief, giving its wave, title and files, including
every existing test that pins the behaviour it changes (RULE-7). Its frontmatter says `ui: no`,
so it has no User interface section. It has no spec-change proposal. Under "For the owner at
the plan stop" it carries seven questions (O1 to O7) that are open by design, each with its
options and what each answer changes in the rows: the spec puts them at this plan's stop
(Decisions → "Entries the intake did not name": B28's end state, and the moot parts of B44, B48
and B53; "Records": a folder with record code whose vendor the inputs do not name; "Known
issues": every remaining line is fixed or put to the owner). That they are unanswered is not a
finding; that an answer could not be applied from the plan's words without replanning, that a
known-issues line the plan removes as stale is still true today, or that a line is in no group,
would be.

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

1. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md:80` — R4 L1-3 is not wholly stale: choosing Stop still saves state='running' (codex/scripts/amc_run.py:197), returns paused without resetting it (:768-770), and triggers a recovery question on resume (:368-372), matching the original review's separate Stop case. This is an existing limitation supported by code inspection, not a newly reproduced regression; deleting KI lines 50 and 68 without fixing or putting it to the owner violates the spec's known-issues sweep requirement. **Fix:** Move both lines into O4 and its Codex handoff dispositions, updating the classification totals.
2. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md:117` — O3's 'Leave them' option drops row 2 and leaves 82 record-code files, contradicting both the approved spec's no-record-code goal and row 6's mandatory S3=0 end condition. This new planning branch cannot complete as specified; acknowledging the unmet goal supplies neither a valid completion condition nor the required route for changing that goal. **Fix:** Make 'Leave them' stop the phase and route the goal change through the spec stage before approving revised execution instructions.
3. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md:241` — Choosing O2's 'Leave them as they are' preserves B44's Now line, which names both readiness.md and amc_readiness.py (docs/BACKLOG.md:1435), while row 5 unconditionally requires those references absent. This new planning contradiction makes a faithful implementation fail its required test, so the offered answer cannot proceed through the build gate as written. **Fix:** Condition row 5's reference-removal assertion on the rewrite options and require preservation of the retained entry text when O2 selects 'Leave them as they are'.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md:80` — R4 L1-3 is not wholly stale: choosing Stop still saves state='running' (codex/scripts/amc_run.py:197), returns paused without resetting it (:768-770), and triggers a recovery question on resume (:368-372), matching the original review's separate Stop case. This is an existing limitation supported by code inspection, not a newly reproduced regression; deleting KI lines 50 and 68 without fixing or putting it to the owner violates the spec's known-issues sweep requirement. **Fix:** Move both lines into O4 and its Codex handoff dispositions, updating the classification totals.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md:117` — O3's 'Leave them' option drops row 2 and leaves 82 record-code files, contradicting both the approved spec's no-record-code goal and row 6's mandatory S3=0 end condition. This new planning branch cannot complete as specified; acknowledging the unmet goal supplies neither a valid completion condition nor the required route for changing that goal. **Fix:** Make 'Leave them' stop the phase and route the goal change through the spec stage before approving revised execution instructions.
3. **L1-3** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md:241` — Choosing O2's 'Leave them as they are' preserves B44's Now line, which names both readiness.md and amc_readiness.py (docs/BACKLOG.md:1435), while row 5 unconditionally requires those references absent. This new planning contradiction makes a faithful implementation fail its required test, so the offered answer cannot proceed through the build gate as written. **Fix:** Condition row 5's reference-removal assertion on the rewrite options and require preservation of the retained entry text when O2 selects 'Leave them as they are'.

## Outcome (2026-11-30)

- Raw verdict: not ready, unchanged. Effective readiness: not yet ready; the gate completes only once a follow-up lap reviews the fixes (`readiness`: `gate_complete` false, L1-1, L1-2 and L1-3 open as blocking at triage, before the fixes).
- Laps: 1 used of 5, 4 left. No extra lap was asked for.
- Reviewed revision: the plan as committed at 6f2721eb (the lap file was added in d8174769). Fixed revision: c4f9b970a6ac34ed7407b0392606970b6a8e63ba (gate round 6, pass).
- L1-1 (BLOCKING): fixed by a fresh writer, with the reviewer's remedy. Known-issues lines 50 and 68 (a "stop" answer leaves Codex's controller state at `running`) left the plan's "stale" group and joined the owner's question about Codex's findings that are still live, with the reviewer's three code lines as the reason; every count that depends on them was changed. Gate round 4 read the code lines and recounted the list: addressed.
- L1-2 (BLOCKING): fixed by the same writer, with the reviewer's remedy. The third answer on the 82 record-code files in folders with no named vendor is now "Keep them", worded as a change to the spec's goal: the plan is not approved, no brief builds, and the change goes through `/amc:spec`. Gate round 4: addressed, and the "Codex removes them" answer is consistent with the handoff row and the record-code search.
- L1-3 (BLOCKING): fixed by the same writer, with the reviewer's remedy. The row that adds the new backlog entries rewrites only the "Now:" lines the owner's answer chooses, and its test follows the answer. The writer also walked every other answer the owner can give to the seven questions against the rows' tests and end conditions and changed four more places (the record-code search under "Codex removes them", the id search under "Remove them" for the owner's own four lines, the counts under the other answers on Codex's findings, and "Fix it now" for the progress-page line, which now sends the plan back with a user-interface section). Gate round 4: addressed.
- Found by the fixes' own sweep and the gate, not by the reviewer: known-issues line 72 (an unpinned saved controller blocks the next start) was also judged stale on evidence that answered one case. The first send-back's writer kept it stale and reported candidate C43 (`supporting/issue-candidates.md`); the orchestrator read the code (`codex/scripts/amc_state.py:173-175`, `amc_run.py:671-685`), disposed that the line is not stale, and gate round 5's checker agreed; a second send-back moved the line into the same owner question (20 lines). Gate round 6 recounted the list: 28 stale, 1 fixed, 35 put to the owner, 64 in all. Candidate C42 (a Claude-edition run on a project the Codex edition is running) was given to gate round 4 with known-issues lines 76 and 82, which stay stale; it is an AMC note, not a known issue.
- Checker rounds for this revision: 4 (one minor note, G4-1), 5 (G4-1 open, G5-1 minor) and 6 (pass); two send-backs of two. The fixes are locally checked, not yet independently reviewed.
- The plan is 286 of its 300 lines. The risk report (`phase-8/risks.md`) cites plan lines as they stood at 6f2721eb; it is a record of that revision and is not rewritten.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-8/plan/triage.md`. No finding is deferred or accepted.
- Follow-up: due, lap 2 on the fixed plan, to review the three blocking fixes, the line moved after them and the answers they touch.
