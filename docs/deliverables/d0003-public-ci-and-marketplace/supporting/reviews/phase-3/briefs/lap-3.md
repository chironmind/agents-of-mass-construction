---
type: review
summary: Phase 3 brief set, lap 3: ready; the Codex brief now creates the root marketplace file and the tool-facts test runs a new method
phase: 3
lap: 3
verdict: ready
reviewer: codex
codex_session: 01a2511f-f4f0-7313-bf46-31d3b576afcb
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 3

## Prompt

You are the adversarial reviewer of the brief set for phase 3 of the project in
this repository. Read only: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, every brief under docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-*/, the phase's Codex brief docs/deliverables/d0003-public-ci-and-marketplace/phase-3/codex-brief.md (Codex's matching change in its own area, outside the plan's table as the plan's `### Codex brief` says; Codex builds it itself once the phase merges, and its frontmatter names a Codex model by the user's decision),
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
1. **L1-3** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/codex-brief.md:26` — Missing necessary context for new functionality: the required owner/repo install command must discover the marketplace, but line 9 permits only codex/.agents/plugins/marketplace.json while lines 27–28 leave its location and ref/--sparse usage to a future plan. The supplied lookup at lines 58–59 establishes accepted arguments, not discovery of that nested file, and lines 72–78 test source fields rather than discovery. Discovery remains unverified: the next builder cannot establish that the mandatory install outcome fits the allowed files or that the proposed test proves it, making this blocking. **Fix:** Supply a verified Codex discovery layout and install command in the handoff, align the allowed files with that layout, and require a fixture test proving marketplace discovery.
2. **L2-1** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/tool-facts-recheck.md:10` — The completion test must reject an unimplemented re-check, but this command invokes an existing test method. Lines 45–49 and 56 explain that its phase-3 assertions will be added by extending that method; if the whole task is skipped, the command can still pass its previous assertions without any re-check marks or new facts. This blocks reliable advancement because the advertised proof accepts unfinished work. This is an existing completion-gate gap first reported now, not an established regression; the command was not executed during this bounded review. **Fix:** Put the phase-3 assertions in a newly named test method and explicitly invoke it in the frontmatter command alongside the existing test, so an absent implementation fails.
An incomplete fix keeps its ID.
Instead of the first paragraph's list, read only the relevant findings' files (a finding
that names a document by its role means its path in the first paragraph's list) and the
fix's diff, `git diff 7be6b7bd -- docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-* docs/deliverables/d0003-public-ci-and-marketplace/phase-3/codex-brief.md`, and the named affected-boundary evidence: the plan's `### Codex brief` section (docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md lines 244-272), which the user changed after lap 2 so that the Codex brief's files hold the repo-root `.agents/plugins/marketplace.json` besides `codex/` (`git diff ea7e18f~1 ea7e18f -- docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md`). In
`resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems in that diff, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — codex-brief.md:9 authorizes the root marketplace file, lines 67–88 supply discovery evidence and explicit verification limits, and lines 108–117 require actual-file discovery and nested-only rejection tests, matching plan.md:247–260.
2. **RESOLVED** — wave-3/tool-facts-recheck.md:10 explicitly invokes the new phase-3 test method alongside the existing method, and line 45 assigns all phase-3 assertions to it, so skipping implementation fails test selection.

### Findings

None.

**Verdict:** ready

## Open findings

None.
