---
type: review
summary: Codex's review lap 1 of d0001's phase 1 brief set (seven briefs, five waves)
phase: 1
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a2061b-99a4-7c43-b283-555f09b76767
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of the brief set for phase 1 of the project in
this repository. Read only: docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, every brief under docs/deliverables/d0001-release-3-cleanup/phase-1/wave-*/,
the frontmatter of docs/deliverables/d0001-release-3-cleanup/spec.md, and docs/GLOSSARY.md. Do not look anywhere else. Review the
briefs together, as one set (RULE-8).

When the host identifies this as a continued reviewer session, use the verified retained
baseline together with every supplied delta. Check the stated lap scope; continuation
does not change it. Report missing necessary context instead of guessing. Do not request
another lap solely to remain active or to consume an allowance (RULE-3, RULE-12).

Each brief is one short task whose frontmatter states its model, effort, wave, dependencies,
the files it may change, the test that proves it is done, and its status (RULE-8).

Review as an adversary, but only for what matters:
1. A brief that does not match its row in the plan's table (wave, title, files).
2. Briefs in the same wave that change the same file, or a dependency on a brief in the
   same or a later wave (RULE-9).
3. A `test` that would pass without the task being done, or a task the `files` cannot hold.
4. A brief an agent could not carry out from its text alone, or one that does too much.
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

1. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-1/wave-3/remove-readiness-and-status-leftovers.md:10` — This test command and wave-4/merge-the-committed-checks-into-one.md:10 end with unconditional cleanup, so failed tests or backlog validation return success whenever cleanup succeeds. Origin is unknown; this blocks readiness because a required gate can report failed checks as passed. **Fix:** In both commands, capture the test chain's exit status before cleanup and exit with that status afterward.
2. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/remove-unused-host-code.md:68` — Lines 38 and 42 require rejection tests containing the removed option names and the missing-hook error, but this exhaustive leftover allowlist excludes those occurrences and line 76 requires removing them. Origin is unknown; this blocks execution because the builder cannot preserve the required assertions and satisfy the mandatory leftover check. **Fix:** Allow those specific rejection-test literals and the takeover missing-hook assertion in both this allowlist and plan.md's brief-3 leftover row.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-1/wave-3/remove-readiness-and-status-leftovers.md:10` — This test command and wave-4/merge-the-committed-checks-into-one.md:10 end with unconditional cleanup, so failed tests or backlog validation return success whenever cleanup succeeds. Origin is unknown; this blocks readiness because a required gate can report failed checks as passed. **Fix:** In both commands, capture the test chain's exit status before cleanup and exit with that status afterward.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/remove-unused-host-code.md:68` — Lines 38 and 42 require rejection tests containing the removed option names and the missing-hook error, but this exhaustive leftover allowlist excludes those occurrences and line 76 requires removing them. Origin is unknown; this blocks execution because the builder cannot preserve the required assertions and satisfy the mandatory leftover check. **Fix:** Allow those specific rejection-test literals and the takeover missing-hook assertion in both this allowlist and plan.md's brief-3 leftover row.

## Outcome (2026-11-23)

- Raw verdict: not ready, unchanged. Effective readiness: not ready as this outcome is written (`readiness`: `gate_complete` false, L1-1 and L1-2 open as `blocking` rows of the triage); both are fixed and the follow-up lap is due.
- Laps: 1 used of 5, 4 left. No extra lap was asked for.
- Reviewed revision: the brief set and the plan as committed at b09ce86d (the lap file was added in ca1887c9). Fixed revision: 039953de.
- L1-1 (BLOCKING): read in the two briefs' `test` lines by the session before it was acted on, then fixed by one fresh writer per brief. `phase-1/wave-3/remove-readiness-and-status-leftovers.md` in 67b4b1d8: its `test` saves the chain's status, removes the probe folder and returns the saved status from a subshell. `phase-1/wave-4/merge-the-committed-checks-into-one.md` in 853da188: its `test` runs the suites and the backlog check in a subshell, saves the status, removes the probe folder and ends with a test of the saved status. Checks: frontmatter and caps pass; each writer proved its shape with a failing and a passing chain; gate round 3 and gate round 5 of the two briefs found the finding resolved. The other five briefs' `test` commands have no clean-up after the chain. Review coverage: not re-reviewed as this outcome is written.
- L1-2 (BLOCKING): read in the brief by the session before it was acted on. The plan's `### Leftover checks` row for brief 3 had the same omission and was corrected by a fresh plan writer, a small correction that keeps the plan's meaning (7eeb5867, reworded in 70c39301 after a checker's wording note; gate rounds 14 and 15 of `phase-1/plan`). `phase-1/wave-2/remove-unused-host-code.md` was then fixed by a fresh writer in 039953de: its leftover check lets the lines of the two tests that pin S9 and S15 stay and no longer has them removed. Checks: frontmatter and caps pass; gate round 3 of the brief found the finding resolved. Review coverage: not re-reviewed as this outcome is written.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-1/briefs/triage.md`. No finding is deferred or accepted, and `docs/KNOWN-ISSUES.md` gains nothing.
- Follow-up: due, lap 2 on the changed brief set, a review of both blocking corrections while laps remain.
