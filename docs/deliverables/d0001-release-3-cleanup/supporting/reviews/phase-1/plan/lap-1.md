---
type: review
summary: Codex's review lap 1 of d0001's phase 1 plan (unused-code) and its spec-change proposal
phase: 1
lap: 1
verdict: ready
reviewer: codex
codex_session: 01a20538-bf73-7471-82c7-e21dbc1cc60e
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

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

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Findings

1. **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:49` — S12 removes acceptance of older triage fields, but brief 5 leaves common/reference/readiness.md:88–90 promising those fields remain valid, so an agent following that guidance could reuse a row the revised validator rejects. This is a planned documentation omission of unknown origin, not a confirmed regression; it is MINOR because the prescribed small-row workflow remains usable. **Fix:** Add common/reference/readiness.md to brief 5 and remove its older-field compatibility promise when OLDER is removed.

**Verdict:** ready

## Open findings

1. **L1-1** **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md:49` — S12 removes acceptance of older triage fields, but brief 5 leaves common/reference/readiness.md:88–90 promising those fields remain valid, so an agent following that guidance could reuse a row the revised validator rejects. This is a planned documentation omission of unknown origin, not a confirmed regression; it is MINOR because the prescribed small-row workflow remains usable. **Fix:** Add common/reference/readiness.md to brief 5 and remove its older-field compatibility promise when OLDER is removed.

## Outcome (2026-11-22)

- Raw verdict: ready, unchanged. Effective readiness: ready (`readiness`: `gate_complete` true, nothing open, L1-1 under `not_re_reviewed`).
- Laps: 1 used of 5, 4 left. No extra lap was asked for.
- Reviewed revision: the plan as committed at c788a0f7 and its spec-change proposal as committed at e03bf33e (the lap file was added in e8dc7deb). Fixed revision: dda01fc0, with one sentence made exact in e2574be2.
- L1-1 (MINOR): checked against the files by the session before it was acted on, then fixed by a fresh writer in dda01fc0, not deferred, on the owner's standing answer that every minor finding on this deliverable is fixed now (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`, intake Q7). The plan's fifth brief now lists `common/reference/readiness.md` and removes its promise that older triage fields stay valid, in the same brief that drops their acceptance, with the three test spots that depend on it. No known-issues line. Checks: frontmatter and caps pass; gate round 7 (recheck) found it resolved; round 8 passed after one wording note of round 7 (G7-1) was fixed. Review coverage: not re-reviewed as this outcome is written.
- Also in the fixed revision, not a finding of this lap: the plan states under the same item what this repository's own known-issues check refuses once the older fields are no longer accepted (`docs/deliverables/d0001-release-3-cleanup/supporting/issue-candidates.md`, C5). It is the approved spec's decision that old record shapes go, and it is disclosed in the plan's approval question.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-1/plan/triage.md`. No finding is deferred or accepted.
- Follow-up: due, lap 2 on the changed plan. Release 2's procedure does not require it: the gate is complete with L1-1 fixed in place. It runs on the same reading of the owner's answer to intake Q18 that the spec's review used and the spec's approval question disclosed ("every fix gets another lap while laps remain"), which the approved spec records as release 3's lap rule.
