---
type: review
summary: Codex's review lap 3 of d0001's phase 2 brief set, on lap 2's two blocking fixes
phase: 2
lap: 3
verdict: not ready
reviewer: codex
codex_session: 01a20a51-8a2a-7841-9ebf-b6c45679d18c
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 3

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

This is lap 3. These findings were open after lap 2; `resolved` uses their numbers:
1. **L2-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:10` — Acceptance-test defect of unknown origin: a header-only `type: log` note passes because subsequent commands inspect other files, never the handoff contents required at lines 26–38; a shell-only stub confirmed exit 0, without running project checks. This blocks readiness because the mandatory handoff preceding Codex adaptation and wave 3 can pass without its scope, sequencing or validation instructions. **Fix:** Extend the test to require the handoff’s sequencing, boundaries, named expected failure and required search/result pairs, rejecting a header-only note.
2. **L2-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md:10` — Acceptance-test defect of unknown origin: the command omits the leftover check at lines 48–49, while line 53 confirms that its suites do not check the targeted wording, so unchanged citations can pass; shell-only probing confirmed that leftovers never affect its result. This blocks readiness because the test accepts omission of the brief’s entire required cleanup, leaving release-2 citations after charter renumbering. **Fix:** Include a failing leftover assertion in `test`, allowing only the specified Touches, done/closed-entry and B17-prose exceptions and requiring no rule ids in the two other files.
Standing decisions and committed triage for this subject (docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-2/briefs/triage.md, which now binds lap 2):
L2-1 and L2-2 are both recorded as blocking, the reviewer's severity unchanged, and both were fixed, each by a fresh writer whose fix
then passed the brief's own gate. L2-1: wave-1/write-codex-handoff-1.md (commit c7dc17c2). L2-2: wave-3/remove-rule-ids-from-the-backlog.md
(commit 545bb29e). Lap 1's six findings were RESOLVED in lap 2. No finding of this subject is deferred or accepted. On this deliverable
the owner's standing decision is that every finding, minor ones included, is fixed now.
Under release-readiness-v1 assess only the unresolved blocking findings, the fix diff and
necessary affected-boundary evidence. Preserve the complete numbered carried list: for a
deferred or accepted finding report NOT RESOLVED with its standing disposition, without
reopening it unless changed evidence, impact, requirements or owner direction warrants it.
An incomplete fix keeps its ID.
Instead of the first paragraph's list, read only the relevant findings' files (a finding
that names a document by its role means its path in the first paragraph's list) and the
fix's diff, `git diff 30c0f7aa92d410a7e02b4c117f0a8b2cf92ff9a7 -- docs/deliverables/d0001-release-3-cleanup/phase-2/wave-*`, and the named affected-boundary evidence. In
`resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems in that diff, at most 5.
Named affected-boundary evidence: for L2-2, docs/BACKLOG.md, docs/GLOSSARY.md and docs/PROPOSALS.md as they are now, to judge which
ids the new assertion lets remain.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Earlier findings

1. **NOT RESOLVED** — At docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:10, a shell-only probe still returned 0 for a note missing owner approval, suite requirements and search results; unrelated project commands were stubbed.
2. **NOT RESOLVED** — The assertion at docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md:10 detects every targeted leftover when decoded, but modeling the quote-stripping parser documented at docs/BACKLOG.md:1798 produces awk exit 2 even after the required cleanup.

### Findings

1. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:10` — L2-1 — Incomplete earlier fix: the new checks reject a header-only note but accept isolated phrases without the sequencing, validation requirements or search/result pairs required at lines 27–38. An in-memory partial handoff passed the shell-only probe with unrelated commands stubbed, so the mandatory handoff can still pass without instructions necessary for Codex adaptation and wave 3; this remains BLOCKING. **Fix:** Extend the content assertions to require the actual approval and sequencing conditions, complete edit boundaries, validation commands, and current/allowed results paired with each required search.
2. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md:10` — L2-2 — Incomplete fix introducing an incompatibility with the parser behavior documented at docs/BACKLOG.md:1797–1801: the new escaped double quotes reach awk unchanged when only the surrounding frontmatter quotes are stripped. Modeling that extraction produced awk exit 2 on correctly cleaned content, blocking the required gate under the documented behavior; the actual parser implementation was outside the permitted scope and remains unverified. **Fix:** Remove the embedded double quotes from the awk action, for example using `print FILENAME,FNR,$0`, and verify that the quote-stripped command rejects leftovers and accepts the specified cleanup.

**Verdict:** not ready

## Open findings

1. **L2-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:10` — Acceptance-test defect of unknown origin: a header-only `type: log` note passes because subsequent commands inspect other files, never the handoff contents required at lines 26–38; a shell-only stub confirmed exit 0, without running project checks. This blocks readiness because the mandatory handoff preceding Codex adaptation and wave 3 can pass without its scope, sequencing or validation instructions. **Fix:** Extend the test to require the handoff’s sequencing, boundaries, named expected failure and required search/result pairs, rejecting a header-only note.
2. **L2-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md:10` — Acceptance-test defect of unknown origin: the command omits the leftover check at lines 48–49, while line 53 confirms that its suites do not check the targeted wording, so unchanged citations can pass; shell-only probing confirmed that leftovers never affect its result. This blocks readiness because the test accepts omission of the brief’s entire required cleanup, leaving release-2 citations after charter renumbering. **Fix:** Include a failing leftover assertion in `test`, allowing only the specified Touches, done/closed-entry and B17-prose exceptions and requiring no rule ids in the two other files.
3. **L3-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:10` — L2-1 — Incomplete earlier fix: the new checks reject a header-only note but accept isolated phrases without the sequencing, validation requirements or search/result pairs required at lines 27–38. An in-memory partial handoff passed the shell-only probe with unrelated commands stubbed, so the mandatory handoff can still pass without instructions necessary for Codex adaptation and wave 3; this remains BLOCKING. **Fix:** Extend the content assertions to require the actual approval and sequencing conditions, complete edit boundaries, validation commands, and current/allowed results paired with each required search.
4. **L3-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md:10` — L2-2 — Incomplete fix introducing an incompatibility with the parser behavior documented at docs/BACKLOG.md:1797–1801: the new escaped double quotes reach awk unchanged when only the surrounding frontmatter quotes are stripped. Modeling that extraction produced awk exit 2 on correctly cleaned content, blocking the required gate under the documented behavior; the actual parser implementation was outside the permitted scope and remains unverified. **Fix:** Remove the embedded double quotes from the awk action, for example using `print FILENAME,FNR,$0`, and verify that the quote-stripped command rejects leftovers and accepts the specified cleanup.

## Outcome (2026-11-23)

- Raw verdict: not ready, unchanged. Effective readiness: not ready as this outcome is written (`readiness`: `gate_complete` false, L2-1, L2-2, L3-1 and L3-2 open as `blocking` rows of the triage); all are fixed and the follow-up lap is due.
- Laps: 3 used of 5, 2 left. No extra lap was asked for.
- Reviewed revision: the two fixes of lap 2, as committed at 26a50f29 (the lap file was added in f8dc413c). Fixed revision: e260f169.
- L2-1 and L3-1 (BLOCKING, one defect): `phase-2/wave-1/write-codex-handoff-1.md`, fixed by a fresh writer in e260f169: the brief gives the handoff's required lines word for word (start conditions, validation, boundary, expected failure, removals and allowed hits, and six search lines with current and allowed results), and its `test` checks each fixed line whole and re-runs each search to check the stated count. Proved as parsed with four stubs. Gate round 5 found both resolved and nothing the plan requires lost.
- L2-2 and L3-2 (BLOCKING, one defect): `phase-2/wave-3/remove-rule-ids-from-the-backlog.md`, fixed by a fresh writer in 555fd985: its awk program prints `FILENAME,FNR,$0`, so the `test` holds no escaped quote, which AMC's parser does not unescape (`common/scripts/amc_check.py`, `parse_frontmatter_text`; `docs/BACKLOG.md` → B57). Proved as parsed. Gate round 5 found both resolved.
- The same quoting defect, found by the orchestrator in two briefs outside lap 3's scope and fixed under L3-2's id: `phase-2/wave-1/stop-the-backlog-check-reading-touches.md` (ec85ca8b, gate round 3) and `phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md` (b552e464, gate round 3). After these fixes no brief's `test`, as parsed, holds a double quote or a backslash.
- Checks: frontmatter and caps pass on all four. One writer's proof made and removed a folder under `~/Projects/amc-probes/` (brief 2's own `p2b2`); nothing is left there. Review coverage: not re-reviewed as this outcome is written.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-2/briefs/triage.md` (binds lap 3). No finding is deferred or accepted, and `docs/KNOWN-ISSUES.md` gains nothing.
- Follow-up: due, lap 4 on the four corrected briefs while laps remain.
