---
type: review
summary: Codex's review lap 1 of d0001's phase 2 brief set (twelve briefs, three waves)
phase: 2
lap: 1
verdict: ready with edits
reviewer: codex
codex_session: 01a20a43-94b5-72a3-914e-2af91abe82db
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of the brief set for phase 2 of the project in
this repository. Read only: docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, every brief under docs/deliverables/d0001-release-3-cleanup/phase-2/wave-*/,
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

1. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-rule-citations-from-the-guides.md:10` — New brief defect: the final unnegated grep returns failure when cleanup is complete and success when citations remain, also discarding the suites' status; shell-only reproduction confirmed both outcomes. This blocks correctly completed wave-1 work and accepts incomplete work, contrary to line 35's required empty search. **Fix:** Preserve the suites' exit status through cleanup and require the leftover search to return no matches.
2. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:38` — New handoff contradiction: this boundary requires the Codex suite to pass before adaptation, while line 28 and plan lines 239–264 explicitly place adaptation after brief 5 introduces a known Codex failure. The prerequisite therefore prevents the adaptation needed to unblock wave 3. **Fix:** Require recording the expected pre-adaptation failure and require the full Codex suite to pass after adaptation.
3. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:10` — New brief defect: the test changes directory to ~/Projects/amc instead of checking the current build worktree. Under the plan's worktree workflow, it checks another checkout's handoff, so the newly written deliverable cannot reliably satisfy its gate. **Fix:** Remove the fixed-directory cd and validate the handoff relative to the current build worktree.
4. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-the-rule-citation-tests.md:10` — New acceptance-test defect: rc is captured before the leftover search and returned regardless of its result, so unchanged citation-test classes pass this command whenever the suites pass; shell-only reproduction confirmed this. Their removal is a prerequisite for brief 5 (plan lines 229–230), so this test does not establish readiness for the next wave. **Fix:** Make success require both passing suites and an empty leftover search, preserving that combined result through cleanup.
5. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-2/write-the-lean-charter-and-its-claude-addendum.md:10` — New gate defect: the final rm supplies the command's exit status, reporting success even when a preceding suite or backlog check fails; shell-only reproduction confirmed a failing suite produces exit 0. This violates the required passing checks for the charter change. **Fix:** Capture the validation chain's status before cleanup and return it afterward.
6. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md:10` — New gate defect: the tools suite's output is suppressed and its failure excluded from rc, explicitly reinforced at line 31; shell-only reproduction confirmed that a tools failure still passes. The spec frontmatter requires this suite, so ignoring every failure bypasses an essential check rather than isolating the plan's simulation limitation. **Fix:** Expose the tools-suite output, include its exit status in the result, and remove the instruction to ignore its failures.

**Verdict:** ready with edits

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-rule-citations-from-the-guides.md:10` — New brief defect: the final unnegated grep returns failure when cleanup is complete and success when citations remain, also discarding the suites' status; shell-only reproduction confirmed both outcomes. This blocks correctly completed wave-1 work and accepts incomplete work, contrary to line 35's required empty search. **Fix:** Preserve the suites' exit status through cleanup and require the leftover search to return no matches.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:38` — New handoff contradiction: this boundary requires the Codex suite to pass before adaptation, while line 28 and plan lines 239–264 explicitly place adaptation after brief 5 introduces a known Codex failure. The prerequisite therefore prevents the adaptation needed to unblock wave 3. **Fix:** Require recording the expected pre-adaptation failure and require the full Codex suite to pass after adaptation.
3. **L1-3** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:10` — New brief defect: the test changes directory to ~/Projects/amc instead of checking the current build worktree. Under the plan's worktree workflow, it checks another checkout's handoff, so the newly written deliverable cannot reliably satisfy its gate. **Fix:** Remove the fixed-directory cd and validate the handoff relative to the current build worktree.
4. **L1-4** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-the-rule-citation-tests.md:10` — New acceptance-test defect: rc is captured before the leftover search and returned regardless of its result, so unchanged citation-test classes pass this command whenever the suites pass; shell-only reproduction confirmed this. Their removal is a prerequisite for brief 5 (plan lines 229–230), so this test does not establish readiness for the next wave. **Fix:** Make success require both passing suites and an empty leftover search, preserving that combined result through cleanup.
5. **L1-5** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-2/write-the-lean-charter-and-its-claude-addendum.md:10` — New gate defect: the final rm supplies the command's exit status, reporting success even when a preceding suite or backlog check fails; shell-only reproduction confirmed a failing suite produces exit 0. This violates the required passing checks for the charter change. **Fix:** Capture the validation chain's status before cleanup and return it afterward.
6. **L1-6** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md:10` — New gate defect: the tools suite's output is suppressed and its failure excluded from rc, explicitly reinforced at line 31; shell-only reproduction confirmed that a tools failure still passes. The spec frontmatter requires this suite, so ignoring every failure bypasses an essential check rather than isolating the plan's simulation limitation. **Fix:** Expose the tools-suite output, include its exit status in the result, and remove the instruction to ignore its failures.

## Outcome (2026-11-23)

- Raw verdict: ready with edits, unchanged. Effective readiness: not ready as this outcome is written (`readiness`: `gate_complete` false, L1-1 to L1-6 open as `blocking` rows of the triage); all six are fixed and the follow-up lap is due.
- Laps: 1 used of 5, 4 left. No extra lap was asked for.
- Reviewed revision: the brief set and the plan as committed at 5c710fb9 (the lap file was added in 360e5bed). Fixed revision: 2ad9fab5.
- L1-1 (BLOCKING): `phase-2/wave-1/remove-rule-citations-from-the-guides.md`, fixed by a fresh writer in da8eff03: its `test` saves the suites' status before the clean-up and ends with that status and a negated leftover search. Gate round 3 found it resolved.
- L1-2 and L1-3 (BLOCKING): `phase-2/wave-1/write-codex-handoff-1.md`, fixed by a fresh writer in c212f3b8: the boundary names the one expected Codex failure before Codex's commit, recorded in its commit message, and the full Codex suite passing after it; the `test` no longer changes to the main checkout. Gate round 3 found both resolved.
- L1-4 (BLOCKING): `phase-2/wave-1/remove-the-rule-citation-tests.md`, fixed by a fresh writer in 3194fbba: a leftover hit now sets the returned status. Gate round 3 found it resolved.
- L1-5 (BLOCKING): `phase-2/wave-2/write-the-lean-charter-and-its-claude-addendum.md`, fixed by a fresh writer in bda51b0f: the chain's status is saved before the clean-up and returned after it. Gate round 3 found it resolved.
- L1-6 (BLOCKING): `phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md`, fixed by a fresh writer in 2ad9fab5: the tools suite counts in the result with its output shown, and the line telling the builder to ignore a failure is gone (the test it named is in the common suite and passes in a git checkout). Gate round 3 found it resolved.
- Checks: frontmatter and caps pass on all five; each writer proved its new `test` shape with `true`/`false` stand-ins for each step (the real `rm -rf` clean-up was not exercised in two of the proofs, briefs 1 and 3). Review coverage: not re-reviewed as this outcome is written.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-2/briefs/triage.md`. No finding is deferred or accepted, and `docs/KNOWN-ISSUES.md` gains nothing.
- Follow-up: due, lap 2 on the changed brief set, a review of the six blocking corrections while laps remain.
