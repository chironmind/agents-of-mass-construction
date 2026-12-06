---
type: review
summary: Phase 1 brief set, lap 3: lap 2's two findings resolved, no new finding; ready
phase: 1
lap: 3
verdict: ready
reviewer: codex
codex_session: 01a24bfa-8a66-7a41-9b98-af9af774869b
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 3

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

This is lap 3. These findings were open after lap 2;
`resolved` uses their numbers:
1. **L2-1** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/designer-files-in-project.md:84` — The designer brief contains another conflict between required tests and its leftover check. Lines 74–80 require negative assertions containing all three phrases searched at lines 84–86, but that check requires zero hits in owned files, including claude/tests/test_host_layer.py. Implementing the required tests therefore makes acceptance fail. This blocks faithful completion of new functionality; its revision origin is unknown, and no regression is established. **Fix:** Explicitly exempt the required DesignerFilesInProject negative-test literals in claude/tests/test_host_layer.py from this brief's leftover check.
2. **L2-2** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/progress-page-codex-meter.md:10` — The completion command can pass without removing either Claude meter: it runs only the existing test, which lines 24–26 describe as asserting that the existing Claude labels are present. Leaving both the page and test unchanged therefore satisfies this command. The instruction to rewrite the assertions does not make the command enforce that rewrite. This is a blocking completion-proof gap in new functionality, newly identified rather than a confirmed regression. **Fix:** Add a direct assertion to the frontmatter command that WINDOWS contains only the Codex weekly entry, so the unchanged page fails.
An incomplete fix keeps its ID.
Instead of the first paragraph's list, read only the relevant findings' files (a finding
that names a document by its role means its path in the first paragraph's list) and the
fix's diff, `git diff a8743b9 -- docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-*`, and the named affected-boundary evidence: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md (`### Lines that stay`; `### Rows` entries 1, 2 and 10), claude/templates/progress.html (the `WINDOWS` line), claude/tests/test_host_layer.py, and claude/scripts/amc_host.py (`cmd_budget`). In
`resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems in that diff, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/designer-files-in-project.md:86 explicitly exempts the three required DesignerFilesInProject negative-test literals while retaining the check for other hits.
2. **RESOLVED** — docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/progress-page-codex-meter.md:10 now directly requires the Codex-only WINDOWS declaration and absence of both Claude labels, rejecting the unchanged declaration at claude/templates/progress.html:214.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome

2026-12-06. Review of the phase 1 brief set complete.

- L1-1 to L1-4: resolved in lap 2 (fixes in lap 1's outcome). L2-1 and L2-2: resolved in this lap (fixes in lap 2's outcome).
- No finding open, none accepted or left unfixed; no gate note open on any brief or on the plan.
- Laps: 3 of 5 used, 2 left. Reviewed: 07f6466. No fix after this lap.
- follow-up review: complete.
