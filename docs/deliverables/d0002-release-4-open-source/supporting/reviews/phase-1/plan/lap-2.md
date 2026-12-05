---
type: review
summary: ready: both lap 1 findings resolved; no new findings
phase: 1
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a23440-2b32-74d1-98ac-95658d4b194d
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

## Prompt

You are the adversarial reviewer of docs/deliverables/d0002-release-4-open-source/phase-1/plan.md and docs/deliverables/d0002-release-4-open-source/supporting/phase-1-spec-change.md for the project in this
repository. Read only: docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, docs/deliverables/d0002-release-4-open-source/supporting/phase-1-spec-change.md, docs/GLOSSARY.md, docs/deliverables/d0002-release-4-open-source/spec.md, docs/deliverables/d0002-release-4-open-source/phase-1/risks.md, docs/deliverables/d0002-release-4-open-source/risks.md, AGENTS.md, docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232058Z-spec-leak-check-private-list.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232219Z-spec-leak-check-start.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232241Z-spec-codeql-dropped.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232717Z-spec-codex-constraint-scoped.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T233339Z-spec-candidate-c1-path-form.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T005506Z-plan-phase-1-candidate-c6-leave-open.md. Do not look anywhere else.

Report missing necessary context instead of guessing.

What this document must do: split phase 1 (personal-data) into waves of briefs, say which run in parallel, and end with a table, one line per brief, giving its wave, title and files, including every existing test that pins the behaviour it changes. With the proposal: each change gives its document, section heading, current text word for word and proposed text, and none changes goals, non-goals or phases.

Review as an adversary, but only for what matters:
1. Contradictions within the document, or with its inputs or the glossary.
2. Gaps that would leave a later stage or an agent unable to act.
3. Wording an agent would plausibly misread in a way that changes what it does.
4. Anything likely to cause bloat or review loops that never end.
5. Keys, tokens or other secrets in any file you read.
Suggest no speculative edge cases.

A finding is BLOCKING when it stops the deliverable or its next stage (the next agent unable to act included), breaks a constraint of the spec, or breaks behaviour that worked; any other finding is MINOR.

No style or formatting findings. Report at most 10 findings, most important first, each
with its file, line (null if none), and one concrete remedy in `fix`. In `problem`, state
workflow/requirement, trigger, impact, evidence and reason for severity; distinguish a
confirmed regression (before revision and changed behaviour), an incomplete earlier fix,
an existing limitation, new functionality, or unknown origin. Label untested recovery and
uncertainty. First reported now does not establish a regression.

This is lap 2; the document has changed since lap 1. Read everything the first paragraph lists, in full. These findings were open after lap 1; `resolved` uses their numbers:

1. **L1-1** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-1/plan.md:145` — Existing leakage remains unhandled by the planned cleanup; this is not a confirmed regression. Rule 5 preserves the never-flag word in prose, including explicit disclosures that it names the owner's project. The supplied decision records contain six non-path mentions in 20261201T232058Z-spec-leak-check-private-list.md:6-8 and two in 20261201T233339Z-spec-candidate-c1-path-form.md:6-8. Those references survive the planned rewrite and remain invisible to its final scan. The approved scanner exemption therefore needs a separate cleanup action to satisfy spec.md:49-58 and 93-94, which prohibit committed private-list contents and personal data in this deliverable's documents. Blocking because the prescribed cleanup can pass while retaining that disclosure; rewrite execution and recovery remain untested. **Fix:** Add a targeted scripted rewrite to brief 9 that replaces the project-identifying prose in these two decision records with the project's neutral label while preserving the scanner's approved ordinary-prose exemption.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-1/plan.md:85` — New functionality: the email exception exceeds the proposed authorization. Change 1 in phase-1-spec-change.md:33-38 exempts reserved example domains, but this rule exempts any domain whose first label is example. An address at an ordinary domain's example subdomain would therefore pass, despite not belonging to a reserved example domain. The inventory at plan.md:30-33 establishes only example.invalid fixtures and truncated example.inval copies, not this unrestricted exemption. Blocking because implementing the rule as written violates the proposed constraint and weakens the lasting leak check. This is a plan-level contradiction, not an observed implementation regression. **Fix:** Replace the first-label exemption with an explicit finite domain list justified by the reserved domains and known synthetic fixtures, and align Change 1 and the acceptance tests with that list.

A standing decision of the owner, not a finding: candidate C6 (a new record naming the never-flag project in plain prose still passes the leak check) is left open on the known issues list by the owner's answer in docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T005506Z-plan-phase-1-candidate-c6-leave-open.md; do not report it as a finding.

In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0002-release-4-open-source/phase-1/plan.md:233–241 now specifies a scripted replacement of the existing project-identifying prose and a zero-match verification, preserving the scanner exemption; execution remains untested.
2. **RESOLVED** — docs/deliverables/d0002-release-4-open-source/phase-1/plan.md:87–89 specifies exact domain exceptions, lines 118–119 require rejection of extended domains, and supporting/phase-1-spec-change.md:36–43 authorizes the same finite list.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome

2026-12-02
- L1-1 and L1-2: RESOLVED at this lap (fixes `c699dec4` and `657934df`, gate round 4 on `phase-1/plan` and round 2 on `phase-1/spec-change`).
- No open findings; the gate records of `phase-1/plan` and `phase-1/spec-change` have no open note, so no minor fix is due.
- Laps used: 2 of 5; 3 left.
- Reviewed: `1644d172`. Fixed: none after this lap.
- follow-up review: complete
