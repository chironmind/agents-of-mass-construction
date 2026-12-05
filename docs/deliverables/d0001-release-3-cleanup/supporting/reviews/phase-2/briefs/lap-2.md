---
type: review
summary: Codex's review lap 2 of d0001's phase 2 brief set, after lap 1's six blocking fixes
phase: 2
lap: 2
verdict: not ready
reviewer: codex
codex_session: 01a20a4a-ea95-7ad2-a8cb-efcaf2148bd2
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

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

This is lap 2; the briefs have changed since lap 1. Read everything the
first paragraph lists, in full. These findings were open after lap 1; `resolved` uses
their numbers:
1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-rule-citations-from-the-guides.md:10` — New brief defect: the final unnegated grep returns failure when cleanup is complete and success when citations remain, also discarding the suites' status; shell-only reproduction confirmed both outcomes. This blocks correctly completed wave-1 work and accepts incomplete work, contrary to line 35's required empty search. **Fix:** Preserve the suites' exit status through cleanup and require the leftover search to return no matches.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:38` — New handoff contradiction: this boundary requires the Codex suite to pass before adaptation, while line 28 and plan lines 239–264 explicitly place adaptation after brief 5 introduces a known Codex failure. The prerequisite therefore prevents the adaptation needed to unblock wave 3. **Fix:** Require recording the expected pre-adaptation failure and require the full Codex suite to pass after adaptation.
3. **L1-3** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:10` — New brief defect: the test changes directory to ~/Projects/amc instead of checking the current build worktree. Under the plan's worktree workflow, it checks another checkout's handoff, so the newly written deliverable cannot reliably satisfy its gate. **Fix:** Remove the fixed-directory cd and validate the handoff relative to the current build worktree.
4. **L1-4** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-the-rule-citation-tests.md:10` — New acceptance-test defect: rc is captured before the leftover search and returned regardless of its result, so unchanged citation-test classes pass this command whenever the suites pass; shell-only reproduction confirmed this. Their removal is a prerequisite for brief 5 (plan lines 229–230), so this test does not establish readiness for the next wave. **Fix:** Make success require both passing suites and an empty leftover search, preserving that combined result through cleanup.
5. **L1-5** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-2/write-the-lean-charter-and-its-claude-addendum.md:10` — New gate defect: the final rm supplies the command's exit status, reporting success even when a preceding suite or backlog check fails; shell-only reproduction confirmed a failing suite produces exit 0. This violates the required passing checks for the charter change. **Fix:** Capture the validation chain's status before cleanup and return it afterward.
6. **L1-6** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md:10` — New gate defect: the tools suite's output is suppressed and its failure excluded from rc, explicitly reinforced at line 31; shell-only reproduction confirmed that a tools failure still passes. The spec frontmatter requires this suite, so ignoring every failure bypasses an essential check rather than isolating the plan's simulation limitation. **Fix:** Expose the tools-suite output, include its exit status in the result, and remove the instruction to ignore its failures.
Standing decisions and committed triage for this subject (docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-2/briefs/triage.md):
L1-1 to L1-6 are all recorded as blocking, the reviewer's severity unchanged, and all six were fixed, each by a fresh writer
whose fix then passed the brief's own gate. L1-1: wave-1/remove-rule-citations-from-the-guides.md (commit da8eff03). L1-2 and L1-3:
wave-1/write-codex-handoff-1.md (commit c212f3b8). L1-4: wave-1/remove-the-rule-citation-tests.md (commit 3194fbba). L1-5:
wave-2/write-the-lean-charter-and-its-claude-addendum.md (commit bda51b0f). L1-6: wave-3/remove-rule-citations-from-commons-reference-texts.md
(commit 2ad9fab5); the test its old line 31 named, `StatusCommand.test_revision_tracks_head_independently_of_working_tree`, is in
common/tests/test_amc_check.py and fails only outside a git checkout, which the plan's simulations were; a build worktree is a git
checkout. No finding of this subject is deferred or accepted. On this deliverable the owner's standing decision is that every
finding, minor ones included, is fixed now.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-rule-citations-from-the-guides.md:10 preserves suite failure and requires an empty leftover search; shell-only probes confirmed both failure paths.
2. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:38 requires recording the expected pre-adaptation failure and passing the full Codex suite after adaptation.
3. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:10 now checks the handoff relative to the current worktree without changing directory.
4. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-the-rule-citation-tests.md:10 now fails when either suites fail or leftovers remain, as confirmed by shell-only probes.
5. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-2/wave-2/write-the-lean-charter-and-its-claude-addendum.md:10 captures the validation status before cleanup and returns it afterward.
6. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md:10 exposes tools-suite output and propagates failure, while line 31 removes the instruction to ignore it.

### Findings

1. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:10` — Acceptance-test defect of unknown origin: a header-only `type: log` note passes because subsequent commands inspect other files, never the handoff contents required at lines 26–38; a shell-only stub confirmed exit 0, without running project checks. This blocks readiness because the mandatory handoff preceding Codex adaptation and wave 3 can pass without its scope, sequencing or validation instructions. **Fix:** Extend the test to require the handoff’s sequencing, boundaries, named expected failure and required search/result pairs, rejecting a header-only note.
2. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md:10` — Acceptance-test defect of unknown origin: the command omits the leftover check at lines 48–49, while line 53 confirms that its suites do not check the targeted wording, so unchanged citations can pass; shell-only probing confirmed that leftovers never affect its result. This blocks readiness because the test accepts omission of the brief’s entire required cleanup, leaving release-2 citations after charter renumbering. **Fix:** Include a failing leftover assertion in `test`, allowing only the specified Touches, done/closed-entry and B17-prose exceptions and requiring no rule ids in the two other files.

**Verdict:** not ready

## Open findings

1. **L2-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:10` — Acceptance-test defect of unknown origin: a header-only `type: log` note passes because subsequent commands inspect other files, never the handoff contents required at lines 26–38; a shell-only stub confirmed exit 0, without running project checks. This blocks readiness because the mandatory handoff preceding Codex adaptation and wave 3 can pass without its scope, sequencing or validation instructions. **Fix:** Extend the test to require the handoff’s sequencing, boundaries, named expected failure and required search/result pairs, rejecting a header-only note.
2. **L2-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md:10` — Acceptance-test defect of unknown origin: the command omits the leftover check at lines 48–49, while line 53 confirms that its suites do not check the targeted wording, so unchanged citations can pass; shell-only probing confirmed that leftovers never affect its result. This blocks readiness because the test accepts omission of the brief’s entire required cleanup, leaving release-2 citations after charter renumbering. **Fix:** Include a failing leftover assertion in `test`, allowing only the specified Touches, done/closed-entry and B17-prose exceptions and requiring no rule ids in the two other files.

## Outcome (2026-11-23)

- Raw verdict: not ready, unchanged. Lap 1's six findings are RESOLVED in this lap. Effective readiness: not ready as this outcome is written (`readiness`: `gate_complete` false, L2-1 and L2-2 open as `blocking` rows of the triage); both are fixed and the follow-up lap is due.
- Laps: 2 used of 5, 3 left. No extra lap was asked for.
- Reviewed revision: the brief set and the plan as committed at b89fd557 (the lap file was added in 30c0f7aa). Fixed revision: 545bb29e.
- L2-1 (BLOCKING): `phase-2/wave-1/write-codex-handoff-1.md`, fixed by a fresh writer in c7dc17c2: its `test` requires eight exact strings in the handoff (the branch, the wave-3 start, the boundary, the expected failing test and the searches), and step 2 tells the builder to write each one. The writer proved it with a header-only stub (exit 1) and a full stub (exit 0). Gate round 4 found it resolved.
- L2-2 (BLOCKING): `phase-2/wave-3/remove-rule-ids-from-the-backlog.md`, fixed by a fresh writer in 545bb29e: its `test` adds an assertion that allows a remaining id only under a `### Touches` heading or in entries B7, B8, B17 and B18 of `docs/BACKLOG.md`, and none in `docs/GLOSSARY.md` or `docs/PROPOSALS.md`; `### Leftover check` says the same. The writer proved it on scratch copies; the checker ran its search over today's file and saw only the ids the brief removes. Gate round 4 found it resolved.
- Checks: frontmatter and caps pass on both. Review coverage: not re-reviewed as this outcome is written.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-2/briefs/triage.md` (binds lap 2). No finding is deferred or accepted, and `docs/KNOWN-ISSUES.md` gains nothing.
- Follow-up: due, lap 3 on the two blocking corrections while laps remain.
