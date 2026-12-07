---
type: review
summary: Phase 3 brief set, lap 2: the Codex brief still cannot create the root marketplace file its install needs; the tool-facts test runs an existing method that already passes
phase: 3
lap: 2
verdict: not ready
reviewer: codex
codex_session: 01a25100-6b00-77b0-bbd9-dd3c26bc5b2b
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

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

This is lap 2; the briefs have changed since lap 1. Read everything the first paragraph lists, in full. These findings were open after lap 1; `resolved` uses
their numbers:
1. **L1-1** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-2/install-route-texts.md:49` — New release functionality: lines 49–52 place the version bump after the release merge, then build from origin/release. However, release-script.md:39–43 explicitly packages the committed source tree, excluding working-tree edits. Following this sequence omits the bump from the package; plan.md:129–132 says users receive updates only when the version changes. This blocks the required update workflow; it is not an established regression. **Fix:** Require the version bump to be committed into the release candidate before its merge, then build from the fetched origin/release containing that bump.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-1/marketplace-file.md:10` — New completion-gate defect: this discovery command succeeds with zero tests when the new test file is absent. The same problem affects release-script.md:10 and the new-class filters in plugin-manifest-readme.md:10 and install-route-texts.md:10. Each brief explicitly describes its file or class as new, so its unchanged pre-build state can pass the advertised completion command. This blocks reliable advancement because the required proof accepts an entirely unimplemented task; no prior regression is established. **Fix:** Invoke the required test classes explicitly in all four frontmatter commands, assigning the release-script test class a fixed name, so missing files or classes fail.
3. **L1-3** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/codex-brief.md:26` — Missing necessary context for new functionality: the required owner/repo install command must discover the marketplace, but line 9 permits only codex/.agents/plugins/marketplace.json while lines 27–28 leave its location and ref/--sparse usage to a future plan. The supplied lookup at lines 58–59 establishes accepted arguments, not discovery of that nested file, and lines 72–78 test source fields rather than discovery. Discovery remains unverified: the next builder cannot establish that the mandatory install outcome fits the allowed files or that the proposed test proves it, making this blocking. **Fix:** Supply a verified Codex discovery layout and install command in the handoff, align the allowed files with that layout, and require a fixture test proving marketplace discovery.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — phase-3/wave-2/install-route-texts.md:49–54 now requires committing the version bump before the release merge and packaging the fetched origin/release containing it.
2. **RESOLVED** — The commands at phase-3/wave-1/marketplace-file.md:10, wave-1/plugin-manifest-readme.md:10, wave-2/release-script.md:10 and wave-2/install-route-texts.md:10 explicitly invoke the required new classes, so missing classes fail.
3. **NOT RESOLVED** — phase-3/codex-brief.md:26–31 identifies the required root marketplace file but still forbids creating it and permits reporting inability instead, while lines 107–114 test a fixture containing that otherwise unimplemented file.

### Findings

1. **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/tool-facts-recheck.md:10` — The completion test must reject an unimplemented re-check, but this command invokes an existing test method. Lines 45–49 and 56 explain that its phase-3 assertions will be added by extending that method; if the whole task is skipped, the command can still pass its previous assertions without any re-check marks or new facts. This blocks reliable advancement because the advertised proof accepts unfinished work. This is an existing completion-gate gap first reported now, not an established regression; the command was not executed during this bounded review. **Fix:** Put the phase-3 assertions in a newly named test method and explicitly invoke it in the frontmatter command alongside the existing test, so an absent implementation fails.

**Verdict:** not ready

## Open findings

1. **L1-3** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/codex-brief.md:26` — Missing necessary context for new functionality: the required owner/repo install command must discover the marketplace, but line 9 permits only codex/.agents/plugins/marketplace.json while lines 27–28 leave its location and ref/--sparse usage to a future plan. The supplied lookup at lines 58–59 establishes accepted arguments, not discovery of that nested file, and lines 72–78 test source fields rather than discovery. Discovery remains unverified: the next builder cannot establish that the mandatory install outcome fits the allowed files or that the proposed test proves it, making this blocking. **Fix:** Supply a verified Codex discovery layout and install command in the handoff, align the allowed files with that layout, and require a fixture test proving marketplace discovery.
2. **L2-1** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/tool-facts-recheck.md:10` — The completion test must reject an unimplemented re-check, but this command invokes an existing test method. Lines 45–49 and 56 explain that its phase-3 assertions will be added by extending that method; if the whole task is skipped, the command can still pass its previous assertions without any re-check marks or new facts. This blocks reliable advancement because the advertised proof accepts unfinished work. This is an existing completion-gate gap first reported now, not an established regression; the command was not executed during this bounded review. **Fix:** Put the phase-3 assertions in a newly named test method and explicitly invoke it in the frontmatter command alongside the existing test, so an absent implementation fails.

## Outcome

2026-12-07. Fix after lap 2 (two blocking findings): a fresh writer per brief took its finding; each fix passed its gate as a recheck. Checker-verified, not yet reviewed: lap 3 reviews them.

- L1-3: put to the user, since the approved plan kept the Codex brief inside `codex/`. The user's answer, "Codex creates it (Recommended)" (decision 20261207T152427Z-briefs-phase-3-codex-root-marketplace-file.md, fbbe847), changed the plan's `### Codex brief` to `codex/` plus the repo-root `.agents/plugins/marketplace.json` (ea7e18f, gate 7 on phase-3/plan). The Codex brief now lists that file, has Codex create it with its `source` on the package branch, drops the "cannot be met" route, and `CodexMarketplaceDiscovery` checks the real root file by the discovery order (5657d37, gate 3 on phase-3/brief/codex-brief). Candidate C11 is decided by the same answer (66ef893).
- L2-1: tool-facts-recheck's phase-3 assertions move to a new method, `ReviewLapFallback.test_the_tool_facts_are_rechecked_at_phase_3`, run by dotted name beside the existing one, so a skipped re-check fails (ef00135, gate 3 on phase-3/brief/tool-facts-recheck).
- Gate minor notes: none open.
- Still open: none.
- Laps: 2 of 5 used, 3 left. Reviewed: c030e52. Fixed: ef00135 to 5657d37.
- follow-up review: due (lap 3).
