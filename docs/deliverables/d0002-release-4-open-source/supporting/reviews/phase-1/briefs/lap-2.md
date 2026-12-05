---
type: review
summary: Codex lap 2 on phase 1's nine briefs
phase: 1
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a235e4-46d3-79b1-85d6-ca8c948d4204
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

## Prompt

You are the adversarial reviewer of the brief set for phase 1 of the project in
this repository. Read only: docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, every brief under docs/deliverables/d0002-release-4-open-source/phase-1/wave-*/,
the frontmatter of docs/deliverables/d0002-release-4-open-source/spec.md, and docs/GLOSSARY.md. Do not look anywhere else. Review the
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
1. **L1-1** **MINOR** — `docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-plugin-records.md:10` — New validation gap, also present in the other cleanup tests: link preservation is checked by rerunning the rewrite after the scan reports no hits. Brief 2 rewrites only flagged files, and brief 3 checks links only in files it would change or rename, so this rerun examines no links. It can pass if an original home-path link was changed to ~/… instead of the required relative target. MINOR because the initial rewrite has a preflight check; no actual broken link or regression is established here. **Fix:** Make the cleanup tests compare link resolution in the completed files against the brief's starting Git tree.
2. **L1-2** **MINOR** — `docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md:10` — New validation defect: the backlog-change assertion compares the merge base with HEAD, excluding staged and unstaged cleanup edits. Completed but uncommitted work therefore fails before the scan runs, imposing a commit-before-test requirement that the brief does not state. MINOR because committed work can pass; the allowed documents do not establish the builder's commit timing, and no runtime regression is claimed. **Fix:** Remove the second HEAD argument so git diff compares the merge base with the current working tree.
No finding has a standing user decision.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-plugin-records.md:10 now compares completed-file link resolution against the Git baseline, including original absolute links, with corresponding checks in the other cleanup briefs.
2. **RESOLVED** — docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md:10 removes the HEAD-only backlog assertion and checks the working files directly.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome

2026-12-02
- L1-1 and L1-2: resolved at lap 2 (fixes recorded in lap 1's outcome).
- No new finding; no checker note open on any brief's gate record.
- Laps used: 2 of 5; 3 left.
- Reviewed: `c8147ce6`. Fixed: none after this lap.
- follow-up review: complete
