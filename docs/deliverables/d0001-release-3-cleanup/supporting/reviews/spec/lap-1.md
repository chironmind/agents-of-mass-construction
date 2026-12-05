---
type: review
summary: Codex's review lap 1 of the d0001 spec (release 3: a clean and lean AMC)
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a204ae-c4b4-7e82-b21a-59154df7b37d
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of docs/deliverables/d0001-release-3-cleanup/spec.md for the project in this
repository. Read only: docs/deliverables/d0001-release-3-cleanup/spec.md, docs/GLOSSARY.md, and its inputs:
docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (the intake record; the owner's answers Q1 to Q28, word for word);
the seven exploration reports the owner made inputs of the spec (intake Q23), in
docs/deliverables/d0001-release-3-cleanup/supporting/exploration/: backlog-and-known-issues.md, charter.md,
core-check-scripts.md, demo-and-backlog-tools.md, host-and-context-scripts.md, practices-and-guides.md and
procedures-and-texts.md (where a report differs from the intake record, the intake record decides; Q26 to Q28 came after
the reports and override two of their assumptions);
docs/deliverables/d0001-release-3-cleanup/risks.md (the risk report);
docs/deliverables/d0001-release-3-cleanup/supporting/gates/spec.md (the gate record);
AGENTS.md (the project guide: its "How changes are made" and "Commands", from which the spec's check commands come);
docs/supporting/review-policy.md and
docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md
(the recorded review-policy choice and the owner's decision on minor findings for this deliverable).
Do not look anywhere else.

When the host identifies this as a continued reviewer session, use the verified retained
baseline together with every supplied delta. Check the stated lap scope; continuation
does not change it. Report missing necessary context instead of guessing. Do not request
another lap solely to remain active or to consume an allowance (RULE-3, RULE-12).

What this document must do: goals, non-goals, constraints, phases, the commands that check the
code and, optionally, the commands that check documents, and the decisions from intake, each
pointing to the intake question it came from (RULE-6).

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

1. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/spec.md:61` — The handoff must wait until every Claude brief has merged, but lines 69–75 require shared-code removal to wait for Codex; exploration/core-check-scripts.md:51–53 identifies actual dependencies, including status.review_policy and REVIEW_ROOT. Scheduling those removals therefore creates circular prerequisites, blocking an executable phase plan; this is a new scheduling contradiction introduced by the risk mitigation, not a demonstrated runtime regression. **Fix:** Allow the phase plan to schedule sequential Codex handoffs before dependent Claude removal briefs, while retaining exclusive working-tree access and passing all suites before merging to main.
2. **MINOR** — `docs/deliverables/d0001-release-3-cleanup/spec.md:264` — Intake Q20 sends script-based barriers to the backlog, including the decision-record check described under G7 at intake.md:408–413, but the enumerated allocation covers only G2–G6, allowing the backlog writer to overlook G7. This is an omission in planned functionality, not an evidenced regression; it is MINOR because the general requirement to backlog script work remains and the next stage can proceed. **Fix:** Explicitly assign G7’s check that every User decision links a decision record to a backlog entry created in phase backlog-and-records.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/spec.md:61` — The handoff must wait until every Claude brief has merged, but lines 69–75 require shared-code removal to wait for Codex; exploration/core-check-scripts.md:51–53 identifies actual dependencies, including status.review_policy and REVIEW_ROOT. Scheduling those removals therefore creates circular prerequisites, blocking an executable phase plan; this is a new scheduling contradiction introduced by the risk mitigation, not a demonstrated runtime regression. **Fix:** Allow the phase plan to schedule sequential Codex handoffs before dependent Claude removal briefs, while retaining exclusive working-tree access and passing all suites before merging to main.
2. **L1-2** **MINOR** — `docs/deliverables/d0001-release-3-cleanup/spec.md:264` — Intake Q20 sends script-based barriers to the backlog, including the decision-record check described under G7 at intake.md:408–413, but the enumerated allocation covers only G2–G6, allowing the backlog writer to overlook G7. This is an omission in planned functionality, not an evidenced regression; it is MINOR because the general requirement to backlog script work remains and the next stage can proceed. **Fix:** Explicitly assign G7’s check that every User decision links a decision record to a backlog entry created in phase backlog-and-records.

## Outcome (2026-11-22)

- Raw verdict: not ready, unchanged. Effective readiness: not ready until lap 2 reviews the fix of L1-1 (`readiness`: `gate_complete` false, L1-1 open, L1-2 under `not_re_reviewed`).
- Laps: 1 used of 5, 4 left. No extra lap was asked for.
- Reviewed revision: the spec as committed at 4b217f78 (the lap file was added in 10c88b80). Fixed revision: a42dc2c6.
- L1-1 (BLOCKING): fixed by a fresh writer in a29f38b1. The constraint now lets a phase's plan order sequential Codex handoffs among the Claude briefs, so the brief that removes shared code comes after the handoff that stops Codex calling it; Claude's briefs and Codex's work still never share the working tree, and every suite passes before the merge. Checks: frontmatter and caps pass; gate round 4 (recheck) found it resolved. Review coverage: not yet reviewed; lap 2 is due and reads the whole document.
- L1-2 (MINOR): fixed in a29f38b1, not deferred, on the owner's standing answer that every minor finding on this deliverable is fixed now (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`, intake Q7). The Barriers decision now names the decision-record check as a backlog entry added in phase `backlog-and-records`. No known-issues line. Gate round 4 found it resolved. Review coverage: not re-reviewed until lap 2 covers it.
- A checker note raised on the fix, G4-1 (minor: the spec and the risk report gave two start conditions for Codex), was fixed in a42dc2c6 by one clause in the spec; gate round 5 passed.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/spec/triage.md`. No finding is deferred or accepted.
- Follow-up: due. Lap 2 reviews the fix and, as the second lap, the complete document.
