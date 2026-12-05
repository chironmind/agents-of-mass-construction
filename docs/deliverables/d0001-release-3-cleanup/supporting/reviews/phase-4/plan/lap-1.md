---
type: review
summary: Codex's review lap 1 of d0001's phase 4 plan (reviewer)
phase: 4
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a20ea5-da55-7bd3-8f3e-fee0dc1c9713
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md for the
project in this repository. Read only: docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md, docs/GLOSSARY.md,
and its inputs:
docs/deliverables/d0001-release-3-cleanup/spec.md (the approved spec; phase 4 is the `reviewer` line of its Phases,
and its Constraints on Codex handoffs and the Codex suite, its `## Checks`, and its Decisions "Inputs", "No
compatibility with earlier releases", "Minor findings always fixed (release 3)", "Lap rule (release 3)", "This
deliverable's review policy", "Codex in step", "Reviewer", "Phase order" and "Phase split" govern it);
docs/deliverables/d0001-release-3-cleanup/phase-4/risks.md (the risk report, whose medium mitigations the plan applies);
docs/deliverables/d0001-release-3-cleanup/phase-3/closeout.md (the previous phase's closeout);
AGENTS.md and claude/AGENTS.md (the project guides: areas and who edits them, how changes are made, commands);
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/core-check-scripts.md,
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/host-and-context-scripts.md,
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/procedures-and-texts.md,
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/charter.md and
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/backlog-and-known-issues.md (the exploration reports the
spec's "Inputs" makes inputs to each plan; they describe the repo at intake, before phases 1-3 merged);
docs/deliverables/d0001-release-3-cleanup/supporting/intake.md, only its lines 213-230 ("Step 5 · The reviewer's
provenance lives with the Codex edition", which the spec's phase 4 line cites as "intake step 5") and its `## Q2`,
`## Q3`, `## Q4`, `## Q7`, `## Q18`, `## Q23`, `## Q24` and `## Q27` (the owner's answers the spec cites for these
decisions);
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261124T162714Z-plan-phase-4-split-the-phase.md and
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261124T163653Z-spec-revision-1-request.md (the owner's
answers that split the former phase `reviewer-and-deliverables` into phases 4 and 5);
docs/deliverables/d0001-release-3-cleanup/supporting/issue-candidates.md, only its `## C24` (the Codex texts that say
"index hash", for whichever phase removes the index hash);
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

What this document must do: the plan splits phase 4 into waves of briefs, says which run in
parallel, and ends with a table, one line per brief, giving its wave, title and files, including
every existing test that pins the behaviour it changes (RULE-7).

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

1. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md:245` — The planned deletion of cmd_review:803-819 removes the previous-lap check present at 861aafe4, contradicting supporting/intake.md:226-229, which explicitly requires keeping that check unconditionally in common. Static inspection shows that review_admission checks destination numbering, not --previous: supplying another subject's or an older lap would carry the wrong findings, so this proposed regression violates the required review audit trail. **Fix:** Keep an unconditional check of the previous lap's resolved parent, filename and lap frontmatter in common, independent of Codex metadata, and include regression cases in row 4.
2. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md:126` — The per-brief leftover rule requires each brief's files to match the listed allowances, but row 1 includes common/tests/test_common_layer.py while its SessionMetadata class must remain until row 4. That unchanged class produces 17 S1 matches and four S2 matches at HEAD, none allowed for row 1; this current plan contradiction, whose origin is not established, blocks wave 1's stated check and therefore the Codex handoff. **Fix:** Explicitly allow the unchanged SessionMetadata matches in row 1's leftover checks until row 4 removes that class, retaining the final allowances for row 5.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md:245` — The planned deletion of cmd_review:803-819 removes the previous-lap check present at 861aafe4, contradicting supporting/intake.md:226-229, which explicitly requires keeping that check unconditionally in common. Static inspection shows that review_admission checks destination numbering, not --previous: supplying another subject's or an older lap would carry the wrong findings, so this proposed regression violates the required review audit trail. **Fix:** Keep an unconditional check of the previous lap's resolved parent, filename and lap frontmatter in common, independent of Codex metadata, and include regression cases in row 4.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md:126` — The per-brief leftover rule requires each brief's files to match the listed allowances, but row 1 includes common/tests/test_common_layer.py while its SessionMetadata class must remain until row 4. That unchanged class produces 17 S1 matches and four S2 matches at HEAD, none allowed for row 1; this current plan contradiction, whose origin is not established, blocks wave 1's stated check and therefore the Codex handoff. **Fix:** Explicitly allow the unchanged SessionMetadata matches in row 1's leftover checks until row 4 removes that class, retaining the final allowances for row 5.

## Outcome (2026-11-24)

- Raw verdict: not ready, unchanged. Effective readiness: not yet ready; the gate completes only once a follow-up lap reviews the fixes (`readiness`: `gate_complete` false, L1-1 and L1-2 open as blocking at triage, before the fix).
- Laps: 1 used of 5, 4 left. No extra lap was asked for.
- Reviewed revision: the plan and `docs/GLOSSARY.md` as committed at dd9ac002 (the lap file was added in bf09067c). Fixed revision: f23f411934134c552df7eb9e914b35987eae41d8 (gate round 4, pass).
- L1-1 (BLOCKING): fixed by a fresh writer. Row 4 keeps `cmd_review`'s previous-lap check (`common/scripts/amc_check.py:810-817`) and runs it for every lap, outside `if 'review_scope' in meta:`, comparing the previous lap's resolved folder with `--out`'s, its name `lap-<k-1>.md` and its frontmatter `lap`; the `review_subject` comparison goes with the key. Row 4 adds test (d), three refused cases; `test_amc_check.py:483-498` pins the check today and is in row 4's files; handoff 1 names the kept check. Gate round 4: settled.
- L1-2 (BLOCKING): fixed by the same writer. Row 1's leftover checks allow the 17 S1 and 4 S2 matches inside `SessionMetadata` (`common/tests/test_common_layer.py:109-167`) until row 4 removes the class; rows 4 and 5 allow none. Gate round 4 re-ran S1 and S2 over row 1's files: settled.
- The plan is at its cap, 300 of 300 lines, after re-wrapping; gate round 4 checked with `--word-diff` that only the fixes changed words.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-4/plan/triage.md`. No finding is deferred or accepted.
- Follow-up: due, lap 2 on the fixed plan, to review both blocking fixes and the affected rows and leftover allowances (`readiness.md` → "Act once and protect working behaviour").
