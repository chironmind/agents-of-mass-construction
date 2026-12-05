---
type: review
summary: Codex's review lap 2 of d0001's phase 1 plan (unused-code) and its spec-change proposal
phase: 1
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a20549-ed19-7ad2-b91c-aef2337a76ce
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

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

This is lap 2; the document has changed since lap 1. Read everything the first paragraph lists, in full. These findings were open after lap 1; `resolved` uses
their numbers:
1. **L1-1** **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:49` — S12 removes acceptance of older triage fields, but brief 5 leaves common/reference/readiness.md:88–90 promising those fields remain valid, so an agent following that guidance could reuse a row the revised validator rejects. This is a planned documentation omission of unknown origin, not a confirmed regression; it is MINOR because the prescribed small-row workflow remains usable. **Fix:** Add common/reference/readiness.md to brief 5 and remove its older-field compatibility promise when OLDER is removed.
Standing decisions and committed triage for this subject (docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-1/plan/triage.md):
L1-1 is recorded as fixed, not deferred, in commit dda01fc0, on the owner's standing decision that every minor finding on this
deliverable is fixed now (docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md).
Its severity is the reviewer's, unchanged. No finding of this subject is deferred or accepted. The same revision also added, under the
plan's S12 item, a statement of what this repository's own known-issues check refuses once the older triage fields are no longer accepted.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:49 explicitly assigns removal of the older-field compatibility promise to brief 5, whose files at line 298 now include common/reference/readiness.md.

### Findings

1. **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:138` — S12 requires a test rejecting the old 13-field row (line 49), but brief 5's leftover check forbids those field names even in that fixture, and lines 142–146 direct builders to remove unexpected hits. This planning contradiction has unknown origin, not a confirmed regression; it is MINOR because it risks unnecessary send-backs or weakened rejection coverage without establishing a required runtime failure. **Fix:** Allow the old field names in the explicit rejection fixture while continuing to forbid them in production code and valid-row fixtures.

**Verdict:** ready

## Open findings

1. **L2-1** **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:138` — S12 requires a test rejecting the old 13-field row (line 49), but brief 5's leftover check forbids those field names even in that fixture, and lines 142–146 direct builders to remove unexpected hits. This planning contradiction has unknown origin, not a confirmed regression; it is MINOR because it risks unnecessary send-backs or weakened rejection coverage without establishing a required runtime failure. **Fix:** Allow the old field names in the explicit rejection fixture while continuing to forbid them in production code and valid-row fixtures.

## Outcome (2026-11-22)

- Raw verdict: ready, unchanged. Effective readiness: ready (`readiness`: `gate_complete` true, nothing open, L2-1 under `not_re_reviewed`).
- Laps: 2 used of 5, 3 left. No extra lap was asked for.
- Reviewed revision: the plan as committed at e2574be2 (the lap file was added in 0e4cb5c1). Fixed revision: 1f955e67 for L2-1; the plan and its proposal changed further up to b6a09af4, as below.
- L1-1 (MINOR): the reviewer reports it RESOLVED in this lap, so lap 1's fix (dda01fc0) is reviewed.
- L2-1 (MINOR): checked against the plan's own lines by the session before it was acted on, then fixed by a fresh writer in 1f955e67, not deferred, on the owner's standing answer that every minor finding on this deliverable is fixed now (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`, intake Q7). The older field names may remain in one place only, the row that the named test asserts is refused. No known-issues line. Checks: frontmatter and caps pass; gate round 9 (recheck) found it resolved. Review coverage: not re-reviewed as this outcome is written.
- Changed since this lap and not findings of it (the plan's gate rounds 9 to 12, the proposal's rounds 5 to 7, all passing):
  - each item Codex must change has a search with its result today and after Codex's change, reported in Codex's commit before wave 2 and run first by the briefs that remove that code (`supporting/issue-candidates.md`, C6 and C7);
  - the owner's decision that the build stops after every wave, with `wave` in `stops` of `amc.json` from 732f2db1 (`supporting/decisions/20261122T222618Z-plan-phase-1-stop-after-every-wave.md`);
  - a fourth change in the spec-change proposal, on the owner's word that release 3 removes all demo logic and keeps the notes that cite a past demo run as the incident behind a rule (`supporting/decisions/20261122T224735Z-plan-phase-1-steering-remove-all-demo-logic.md`, `supporting/decisions/20261122T224735Z-plan-phase-1-demo-incident-notes-stay.md`); phase 1's briefs do not change, and the demo rough-idea file waits for a change to a phase's wording, the owner's spec command.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-1/plan/triage.md`. No finding is deferred or accepted.
- Follow-up: due, lap 3 on the diff since this lap, which holds the fix and everything listed above. Release 2's procedure does not require it: the gate is complete with L2-1 fixed in place. It runs on the same reading of the owner's answer to intake Q18 that the spec's review used ("every fix gets another lap while laps remain"), and because the documents changed on the owner's words after this lap read them.
