---
type: review
summary: Phase 1 brief set, lap 2: lap 1's four findings resolved; the designer brief's negative asserts against its leftover check, and the meter brief's test can pass with the meters kept
phase: 1
lap: 2
verdict: not ready
reviewer: codex
codex_session: 01a24bf5-4ed0-7333-af1d-5e6e799efa6c
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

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

This is lap 2; the briefs have changed since lap 1. Read everything the
first paragraph lists, in full. These findings were open after lap 1; `resolved` uses
their numbers:
1. **L1-1** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/run-boundary-procedures.md:36` — The proposed read rules conflict with required operations. This allowlist omits the host settings read explicitly permitted by plan.md:66–68, while claude-usage-windows-text.md:26 requires reading the statusLine key. Additionally, plugin-glossary-terms.md:26 limits external reads to three sources, excluding reviewer sessions and leak-check inputs allowed here. Agents following the resulting instructions cannot perform required usage setup and checks without violating another rule. This is a blocking inconsistency in new functionality, not a confirmed regression. **Fix:** Include the plan's complete read allowlist, including the host Usage settings exception, and make the glossary defer to that authoritative list.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/claude-usage-windows-unknown.md:66` — The required tests and leftover check cannot both pass as specified. Lines 59–60 require test_usage.py to contain AMC_CLAUDE_USAGE, amc-usage.json and amc_statusline.py, but this survivor list excludes those tests and directs the builder to remove other owned hits; claude-usage-windows-text.md:35 repeats the exclusion. Likewise, progress-page-codex-meter.md:26 requires negative assertions containing the removed labels, while line 29 directs removal of those hits from its owned test file. This new acceptance conflict blocks faithful completion. **Fix:** Add the required negative-test literals to the plan's Lines that stay and every affected brief's leftover-check exceptions.
3. **L1-3** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/run-boundary-procedures.md:10` — The completion command can succeed without the task being implemented: lines 18–19 introduce RunBoundary, but unittest discovery with -k RunBoundary exits successfully when that class is absent and zero tests are selected. The same gap affects the new classes selected in codex-brief.md:10 and issue-route-at-merge.md:10; designer-files-in-project.md:10 and intake-resemble-question.md:10 can run existing tests without requiring their new classes. This is a blocking validation gap in new functionality because the frontmatter tests do not establish completion. **Fix:** Require each new test class explicitly in its frontmatter command, using named unittest targets or a discovery-count assertion that fails when it is missing.
4. **L1-4** **MINOR** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/progress-page-codex-meter.md:30` — For the new meter change, this instruction limits validation to the Claude suite, whereas plan.md:203 requires every brief to run the spec's checks and spec.md:6 lists six commands. A builder following it supplies incomplete validation evidence, omitting common/tools tests, backlog validation, plugin validation and the leak check. This is minor because the gate can supply the missing checks; no functional regression is established. **Fix:** Require all six spec checks after the proving test, with TMPDIR set to the project test temp folder.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — wave-2/run-boundary-procedures.md:36–42 includes the host settings exception, and wave-2/plugin-glossary-terms.md:26 defers to that authoritative list.
2. **RESOLVED** — The originally cited negative-test literals are preserved by plan.md:213–215, wave-2/claude-usage-windows-unknown.md:68, wave-2/progress-page-codex-meter.md:29 and wave-3/claude-usage-windows-text.md:35.
3. **RESOLVED** — Line 10 of run-boundary-procedures.md, issue-route-at-merge.md, designer-files-in-project.md, intake-resemble-question.md and codex-brief.md now requires the new test classes or successful-test counts.
4. **RESOLVED** — wave-2/progress-page-codex-meter.md:30 explicitly requires all six spec checks with the project test TMPDIR.

### Findings

1. **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/designer-files-in-project.md:84` — The designer brief contains another conflict between required tests and its leftover check. Lines 74–80 require negative assertions containing all three phrases searched at lines 84–86, but that check requires zero hits in owned files, including claude/tests/test_host_layer.py. Implementing the required tests therefore makes acceptance fail. This blocks faithful completion of new functionality; its revision origin is unknown, and no regression is established. **Fix:** Explicitly exempt the required DesignerFilesInProject negative-test literals in claude/tests/test_host_layer.py from this brief's leftover check.
2. **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/progress-page-codex-meter.md:10` — The completion command can pass without removing either Claude meter: it runs only the existing test, which lines 24–26 describe as asserting that the existing Claude labels are present. Leaving both the page and test unchanged therefore satisfies this command. The instruction to rewrite the assertions does not make the command enforce that rewrite. This is a blocking completion-proof gap in new functionality, newly identified rather than a confirmed regression. **Fix:** Add a direct assertion to the frontmatter command that WINDOWS contains only the Codex weekly entry, so the unchanged page fails.

**Verdict:** not ready

## Open findings

1. **L2-1** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/designer-files-in-project.md:84` — The designer brief contains another conflict between required tests and its leftover check. Lines 74–80 require negative assertions containing all three phrases searched at lines 84–86, but that check requires zero hits in owned files, including claude/tests/test_host_layer.py. Implementing the required tests therefore makes acceptance fail. This blocks faithful completion of new functionality; its revision origin is unknown, and no regression is established. **Fix:** Explicitly exempt the required DesignerFilesInProject negative-test literals in claude/tests/test_host_layer.py from this brief's leftover check.
2. **L2-2** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/progress-page-codex-meter.md:10` — The completion command can pass without removing either Claude meter: it runs only the existing test, which lines 24–26 describe as asserting that the existing Claude labels are present. Leaving both the page and test unchanged therefore satisfies this command. The instruction to rewrite the assertions does not make the command enforce that rewrite. This is a blocking completion-proof gap in new functionality, newly identified rather than a confirmed regression. **Fix:** Add a direct assertion to the frontmatter command that WINDOWS contains only the Codex weekly entry, so the unchanged page fails.

## Outcome

2026-12-06. Fix round after lap 2: a fresh writer per brief took its lap 2 finding and its gate's open minor note; each fix passed its gate as a recheck. Checker-verified, not yet reviewed: lap 3 reviews them.

- L2-1: designer-files-in-project's leftover check exempts only the three `assertNotIn` literals of its new `DesignerFilesInProject` class, under the plan's `### Lines that stay` rule "A row's own tests asserting a removed name is gone keep that name" (eb08055, gate 3 on phase-1/brief/designer-files-in-project).
- L2-2: progress-page-codex-meter's `test` adds a direct check of the page's `WINDOWS` line and the absence of both Claude labels (01b66bf, gate 3).
- Gate minor note fixed in the same round and resolved: claude-usage-windows-unknown G1-1, a Claude-role record's `readings` holds only the windows read (ad170e7, gate 3). No gate note is open.
- Laps: 2 of 5 used, 3 left. Reviewed: 67337fc. Fixed: ad170e7 to eb08055.
- follow-up review: due (lap 3).
