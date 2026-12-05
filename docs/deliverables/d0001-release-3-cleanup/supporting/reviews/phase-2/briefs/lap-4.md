---
type: review
summary: Codex's review lap 4 of d0001's phase 2 brief set, on lap 3's fixes in four briefs
phase: 2
lap: 4
verdict: ready
reviewer: codex
codex_session: 01a20a5c-be3f-7950-b5a4-ff27c3badf4b
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 4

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

This is lap 4. These findings were open after lap 3; `resolved` uses their numbers:
1. **L2-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:10` — Acceptance-test defect of unknown origin: a header-only `type: log` note passes because subsequent commands inspect other files, never the handoff contents required at lines 26–38; a shell-only stub confirmed exit 0, without running project checks. This blocks readiness because the mandatory handoff preceding Codex adaptation and wave 3 can pass without its scope, sequencing or validation instructions. **Fix:** Extend the test to require the handoff’s sequencing, boundaries, named expected failure and required search/result pairs, rejecting a header-only note.
2. **L2-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md:10` — Acceptance-test defect of unknown origin: the command omits the leftover check at lines 48–49, while line 53 confirms that its suites do not check the targeted wording, so unchanged citations can pass; shell-only probing confirmed that leftovers never affect its result. This blocks readiness because the test accepts omission of the brief’s entire required cleanup, leaving release-2 citations after charter renumbering. **Fix:** Include a failing leftover assertion in `test`, allowing only the specified Touches, done/closed-entry and B17-prose exceptions and requiring no rule ids in the two other files.
3. **L3-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:10` — L2-1 — Incomplete earlier fix: the new checks reject a header-only note but accept isolated phrases without the sequencing, validation requirements or search/result pairs required at lines 27–38. An in-memory partial handoff passed the shell-only probe with unrelated commands stubbed, so the mandatory handoff can still pass without instructions necessary for Codex adaptation and wave 3; this remains BLOCKING. **Fix:** Extend the content assertions to require the actual approval and sequencing conditions, complete edit boundaries, validation commands, and current/allowed results paired with each required search.
4. **L3-2** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md:10` — L2-2 — Incomplete fix introducing an incompatibility with the parser behavior documented at docs/BACKLOG.md:1797–1801: the new escaped double quotes reach awk unchanged when only the surrounding frontmatter quotes are stripped. Modeling that extraction produced awk exit 2 on correctly cleaned content, blocking the required gate under the documented behavior; the actual parser implementation was outside the permitted scope and remains unverified. **Fix:** Remove the embedded double quotes from the awk action, for example using `print FILENAME,FNR,$0`, and verify that the quote-stripped command rejects leftovers and accepts the specified cleanup.
Standing decisions and committed triage for this subject (docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-2/briefs/triage.md, which now binds lap 3):
All four are recorded as blocking, the reviewer's severity unchanged; they are two defects (L3-1 the incomplete fix of L2-1, L3-2 of
L2-2) and both were fixed, each by a fresh writer whose fix then passed the brief's own gate. L2-1 and L3-1:
wave-1/write-codex-handoff-1.md (commit e260f169): the brief gives the handoff's required lines word for word, and its `test` checks
each whole line and re-runs each search to check the stated count. L2-2 and L3-2: wave-3/remove-rule-ids-from-the-backlog.md (commit
555fd985): no escaped quote in its `test`. The parser behaviour L3-2 left unverified is verified: `parse_frontmatter_text` in
common/scripts/amc_check.py keeps everything between a value's outer quotes and unescapes nothing (docs/BACKLOG.md → B57). The
orchestrator found the same quoting defect in two more briefs and had them fixed under L3-2's id:
wave-1/stop-the-backlog-check-reading-touches.md (commit ec85ca8b) and
wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md (commit b552e464); they are in the diff below. No
finding of this subject is deferred or accepted. On this deliverable the owner's standing decision is that every finding, minor ones
included, is fixed now.
Under release-readiness-v1 assess only the unresolved blocking findings, the fix diff and
necessary affected-boundary evidence. Preserve the complete numbered carried list: for a
deferred or accepted finding report NOT RESOLVED with its standing disposition, without
reopening it unless changed evidence, impact, requirements or owner direction warrants it.
An incomplete fix keeps its ID.
Instead of the first paragraph's list, read only the relevant findings' files (a finding
that names a document by its role means its path in the first paragraph's list) and the
fix's diff, `git diff f8dc413cf894ee7caa0e80cb3796666347488649 -- docs/deliverables/d0001-release-3-cleanup/phase-2/wave-*`, and the named affected-boundary evidence. In
`resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems in that diff, at most 5.
Named affected-boundary evidence: common/scripts/amc_check.py, the function parse_frontmatter_text, to extract each `test` as AMC
runs it; for L2-1 and L3-1, the Codex handoff section of docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md and read-only
`git grep` over codex/ and .codex/ to compare the counts; for L2-2 and L3-2, docs/BACKLOG.md, docs/GLOSSARY.md and docs/PROPOSALS.md
as they are now.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:10 now rejects a header-only handoff and each missing required line in isolated probes with unrelated project checks stubbed.
2. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md:10 accepts an in-memory cleaned fixture with permitted exceptions and rejects every restored targeted backlog line and glossary/proposals leftovers.
3. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:10 checks complete sequencing, boundaries, validation instructions and six search/result pairs whose current counts independently match 51, 296, 14, 19, 19 and 2.
4. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md:10 contains no escaped quotes, and extraction through parse_frontmatter_text at common/scripts/amc_check.py:270 confirms all three affected cleanup commands accept valid fixtures and reject leftovers in isolated probes.

### Findings

1. **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:46` — New defect introduced by this fix: when Codex keeps exclude_archives, the required search/result line demands unchanged hits, although the mandatory demo cleanup removes four current hits (codex/README.md:35 and :39, codex/demo/permissions.toml:3, codex/reference/host-codex.md:546), reducing 19 to 15. This misstates the permitted keep option's validation result; it is MINOR because the required cleanup remains achievable. **Fix:** Update this required line and its line-10 assertion to allow the remaining non-demo hits when exclude_archives is kept, currently 15.

**Verdict:** ready

## Open findings

1. **L4-1** **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:46` — New defect introduced by this fix: when Codex keeps exclude_archives, the required search/result line demands unchanged hits, although the mandatory demo cleanup removes four current hits (codex/README.md:35 and :39, codex/demo/permissions.toml:3, codex/reference/host-codex.md:546), reducing 19 to 15. This misstates the permitted keep option's validation result; it is MINOR because the required cleanup remains achievable. **Fix:** Update this required line and its line-10 assertion to allow the remaining non-demo hits when exclude_archives is kept, currently 15.

## Outcome (2026-11-23)

- Raw verdict: ready, unchanged. Effective readiness: ready (`readiness`: `gate_complete` true; nothing open, deferred or accepted; L4-1 not re-reviewed, fixed in place).
- Laps: 4 used of 5, 1 left. No extra lap was asked for.
- Reviewed revision: lap 3's fixes in four briefs, as committed at 41af27d4 (the lap file was added in 4e2e2914). Fixed revision: 535ce40a.
- L2-1, L2-2, L3-1 and L3-2 (BLOCKING): the reviewer reports all four RESOLVED, so lap 3's corrections, the orchestrator's two quoting fixes included (they are in the reviewed diff), are independently reviewed in this lap.
- L4-1 (MINOR): `phase-2/wave-1/write-codex-handoff-1.md`, fixed now by the owner's standing answer at intake (`supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`), by a fresh writer in 535ce40a: the `exclude_archives` search line allows 15 kept hits, the ones outside the demo text the handoff removes, and the `test` checks the same whole line. Proved as parsed; gate round 6 found it settled. Review coverage: not re-reviewed (a `fixed` row, no further lap).
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-2/briefs/triage.md` binds lap 4. No finding is deferred or accepted, and `docs/KNOWN-ISSUES.md` gains nothing.
- Checks: `frontmatter` and `caps` pass on every brief at its last gate round; no brief's `test`, as AMC parses it, holds a double quote or a backslash. The spec's `checks` run on each brief at the build's gate and at the merge.
- Follow-up: complete. No correction is waiting for a lap.
