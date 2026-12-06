---
type: review
summary: Phase 1 brief set, lap 1: the run-boundary reads list, the usage leftover check and a RunBoundary test that can pass empty
phase: 1
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a24bd9-f746-71b2-8fcc-83a49ef2d864
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer of the brief set for phase 1 of the project in
this repository. Read only: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, every brief under docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-*/, the phase's Codex brief docs/deliverables/d0003-public-ci-and-marketplace/phase-1/codex-brief.md (Codex's matching change in its own area, outside the plan's table as the plan's `### Codex brief` says; Codex builds it itself once the phase merges, and its frontmatter names a Codex model by the user's decision),
the frontmatter of docs/deliverables/d0003-public-ci-and-marketplace/spec.md, and docs/GLOSSARY.md. Do not look anywhere else. Review the
briefs together, as one set.

Report missing necessary context instead of guessing.

Each brief is one short task whose frontmatter states its model, effort, wave, dependencies,
the files it may change, the test that proves it is done, and its status.

Review as an adversary, but only for what matters:
1. A brief that does not match its row in the plan's table (wave, title, files).
2. Briefs in the same wave that change the same file, or a dependency on a brief in the
   same or a later wave.
3. A `test` that would pass without the task being done, or a task the `files` cannot hold.
4. A brief an agent could not carry out from its text alone, or one that does too much.
5. Keys, tokens or other secrets in any file you read.
Suggest no speculative edge cases.

A finding is BLOCKING when it stops the deliverable or its next stage (the next agent unable to act included), breaks a constraint of the spec, or breaks behaviour that worked; any other finding is MINOR.

No style or formatting findings. Report at most 10 findings, most important first, each
with its file, line (null if none), and one concrete remedy in `fix`. In `problem`, state
workflow/requirement, trigger, impact, evidence and reason for severity; distinguish a
confirmed regression (before revision and changed behaviour), an incomplete earlier fix,
an existing limitation, new functionality, or unknown origin. Label untested recovery and
uncertainty. First reported now does not establish a regression.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/run-boundary-procedures.md:36` — The proposed read rules conflict with required operations. This allowlist omits the host settings read explicitly permitted by plan.md:66–68, while claude-usage-windows-text.md:26 requires reading the statusLine key. Additionally, plugin-glossary-terms.md:26 limits external reads to three sources, excluding reviewer sessions and leak-check inputs allowed here. Agents following the resulting instructions cannot perform required usage setup and checks without violating another rule. This is a blocking inconsistency in new functionality, not a confirmed regression. **Fix:** Include the plan's complete read allowlist, including the host Usage settings exception, and make the glossary defer to that authoritative list.
2. **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/claude-usage-windows-unknown.md:66` — The required tests and leftover check cannot both pass as specified. Lines 59–60 require test_usage.py to contain AMC_CLAUDE_USAGE, amc-usage.json and amc_statusline.py, but this survivor list excludes those tests and directs the builder to remove other owned hits; claude-usage-windows-text.md:35 repeats the exclusion. Likewise, progress-page-codex-meter.md:26 requires negative assertions containing the removed labels, while line 29 directs removal of those hits from its owned test file. This new acceptance conflict blocks faithful completion. **Fix:** Add the required negative-test literals to the plan's Lines that stay and every affected brief's leftover-check exceptions.
3. **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/run-boundary-procedures.md:10` — The completion command can succeed without the task being implemented: lines 18–19 introduce RunBoundary, but unittest discovery with -k RunBoundary exits successfully when that class is absent and zero tests are selected. The same gap affects the new classes selected in codex-brief.md:10 and issue-route-at-merge.md:10; designer-files-in-project.md:10 and intake-resemble-question.md:10 can run existing tests without requiring their new classes. This is a blocking validation gap in new functionality because the frontmatter tests do not establish completion. **Fix:** Require each new test class explicitly in its frontmatter command, using named unittest targets or a discovery-count assertion that fails when it is missing.
4. **MINOR** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/progress-page-codex-meter.md:30` — For the new meter change, this instruction limits validation to the Claude suite, whereas plan.md:203 requires every brief to run the spec's checks and spec.md:6 lists six commands. A builder following it supplies incomplete validation evidence, omitting common/tools tests, backlog validation, plugin validation and the leak check. This is minor because the gate can supply the missing checks; no functional regression is established. **Fix:** Require all six spec checks after the proving test, with TMPDIR set to the project test temp folder.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/run-boundary-procedures.md:36` — The proposed read rules conflict with required operations. This allowlist omits the host settings read explicitly permitted by plan.md:66–68, while claude-usage-windows-text.md:26 requires reading the statusLine key. Additionally, plugin-glossary-terms.md:26 limits external reads to three sources, excluding reviewer sessions and leak-check inputs allowed here. Agents following the resulting instructions cannot perform required usage setup and checks without violating another rule. This is a blocking inconsistency in new functionality, not a confirmed regression. **Fix:** Include the plan's complete read allowlist, including the host Usage settings exception, and make the glossary defer to that authoritative list.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/claude-usage-windows-unknown.md:66` — The required tests and leftover check cannot both pass as specified. Lines 59–60 require test_usage.py to contain AMC_CLAUDE_USAGE, amc-usage.json and amc_statusline.py, but this survivor list excludes those tests and directs the builder to remove other owned hits; claude-usage-windows-text.md:35 repeats the exclusion. Likewise, progress-page-codex-meter.md:26 requires negative assertions containing the removed labels, while line 29 directs removal of those hits from its owned test file. This new acceptance conflict blocks faithful completion. **Fix:** Add the required negative-test literals to the plan's Lines that stay and every affected brief's leftover-check exceptions.
3. **L1-3** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/run-boundary-procedures.md:10` — The completion command can succeed without the task being implemented: lines 18–19 introduce RunBoundary, but unittest discovery with -k RunBoundary exits successfully when that class is absent and zero tests are selected. The same gap affects the new classes selected in codex-brief.md:10 and issue-route-at-merge.md:10; designer-files-in-project.md:10 and intake-resemble-question.md:10 can run existing tests without requiring their new classes. This is a blocking validation gap in new functionality because the frontmatter tests do not establish completion. **Fix:** Require each new test class explicitly in its frontmatter command, using named unittest targets or a discovery-count assertion that fails when it is missing.
4. **L1-4** **MINOR** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/progress-page-codex-meter.md:30` — For the new meter change, this instruction limits validation to the Claude suite, whereas plan.md:203 requires every brief to run the spec's checks and spec.md:6 lists six commands. A builder following it supplies incomplete validation evidence, omitting common/tools tests, backlog validation, plugin validation and the leak check. This is minor because the gate can supply the missing checks; no functional regression is established. **Fix:** Require all six spec checks after the proving test, with TMPDIR set to the project test temp folder.

## Outcome

2026-12-06. Fix round after lap 1: a fresh writer per brief took its lap 1 findings and its gate's open minor notes; each fix passed its gate as a recheck. Checker-verified, not yet reviewed: lap 2 reviews them.

- L1-1: run-boundary-procedures carries the plan's full reads list as the authoritative one (ff948e7, gate 2 on phase-1/brief/run-boundary-procedures); plugin-glossary-terms' "run boundary" row defers to it (e66f2a5, gate 2).
- L1-2: the plan's `### Lines that stay` lets a row's own tests keep the removed names they assert gone, as a small correction (9d32088, gate 9 on phase-1/plan, 907855d); the exception carried into claude-usage-windows-unknown (d0f0af6, gate 2), claude-usage-windows-text (d02dd3c, gate 3) and progress-page-codex-meter (8adb5f3, gate 2, its asserts brought back to plan row 2's two labels).
- L1-3: each `test` requires its new class by name: run-boundary-procedures (ff948e7), intake-resemble-question (6607120), issue-route-at-merge (6456657), designer-files-in-project (15f24d4), codex-brief (e735e48), each gate 2.
- L1-4: progress-page-codex-meter runs all six spec checks (8adb5f3, gate 2).
- Gate minor notes fixed in the same round and resolved: run-boundary-procedures G1-1, G1-2; plugin-glossary-terms G1-1; agents-follow-conventions G1-1 to G1-3 (dcf4c6c); intake-resemble-question G1-1 to G1-3; codex-brief-step G2-1 (002a56d, gate 3); issue-route-at-merge G1-1 to G1-5; designer-files-in-project G1-1, G1-2; codex-brief G1-1 to G1-4; progress-page-codex-meter G1-1; claude-usage-windows-unknown G1-2.
- Still open: claude-usage-windows-unknown G1-1 (minor, gate round 2: a Claude-role record's `readings` holds `codex_weekly` when a Codex session exists, not `{}`), for the next fixer.
- Laps: 1 of 5 used, 4 left. Reviewed: ead88aa. Fixed: 9d32088 to d0f0af6.
- follow-up review: due (lap 2).
