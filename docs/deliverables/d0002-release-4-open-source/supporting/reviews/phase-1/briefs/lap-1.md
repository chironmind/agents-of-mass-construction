---
type: review
summary: Codex lap 1 on phase 1's nine briefs
phase: 1
lap: 1
verdict: ready with edits
reviewer: codex
codex_session: 01a235d5-3e30-7251-92d1-253b84e914a6
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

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

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **MINOR** — `docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-plugin-records.md:10` — New validation gap, also present in the other cleanup tests: link preservation is checked by rerunning the rewrite after the scan reports no hits. Brief 2 rewrites only flagged files, and brief 3 checks links only in files it would change or rename, so this rerun examines no links. It can pass if an original home-path link was changed to ~/… instead of the required relative target. MINOR because the initial rewrite has a preflight check; no actual broken link or regression is established here. **Fix:** Make the cleanup tests compare link resolution in the completed files against the brief's starting Git tree.
2. **MINOR** — `docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md:10` — New validation defect: the backlog-change assertion compares the merge base with HEAD, excluding staged and unstaged cleanup edits. Completed but uncommitted work therefore fails before the scan runs, imposing a commit-before-test requirement that the brief does not state. MINOR because committed work can pass; the allowed documents do not establish the builder's commit timing, and no runtime regression is claimed. **Fix:** Remove the second HEAD argument so git diff compares the merge base with the current working tree.

**Verdict:** ready with edits

## Open findings

1. **L1-1** **MINOR** — `docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-plugin-records.md:10` — New validation gap, also present in the other cleanup tests: link preservation is checked by rerunning the rewrite after the scan reports no hits. Brief 2 rewrites only flagged files, and brief 3 checks links only in files it would change or rename, so this rerun examines no links. It can pass if an original home-path link was changed to ~/… instead of the required relative target. MINOR because the initial rewrite has a preflight check; no actual broken link or regression is established here. **Fix:** Make the cleanup tests compare link resolution in the completed files against the brief's starting Git tree.
2. **L1-2** **MINOR** — `docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md:10` — New validation defect: the backlog-change assertion compares the merge base with HEAD, excluding staged and unstaged cleanup edits. Completed but uncommitted work therefore fails before the scan runs, imposing a commit-before-test requirement that the brief does not state. MINOR because committed work can pass; the allowed documents do not establish the builder's commit timing, and no runtime regression is claimed. **Fix:** Remove the second HEAD argument so git diff compares the merge base with the current working tree.

## Outcome

2026-12-02
- L1-1: fixed in every cleanup brief's `test` by a read-only link comparison against the base tree (`git merge-base main HEAD`), per file, with the plan's one rule-6 rename paired in the two rows that hold it, and new records allowed in brief 9's row; gate rounds resolving it: `phase-1/brief/clean-the-codex-plugin-records` round 3 (`52094249`) and round 4 (`00e3a44f`), `clean-the-d0001-records` round 3 (`d3ceb4b0`), `clean-the-codex-review-and-feedback-records` round 3 (`396e18ae`), `clean-the-other-supporting-records-and-the-backlog` round 2 (`5ee19826`), `clean-the-four-claude-edition-lines` round 2 (`cf6afe3c`), `clean-this-deliverables-records-and-check-the-whole-repo` round 2 (`08a06440`). The orchestrator ran each brief's comparison on throwaway git repos (a link left as a home path, turned into `~/…` or into a wrong relative target fails; the correct target passes).
- L1-2: fixed by dropping the backlog diff step (the plan names no such check; the clean scan already fails before the build); `clean-the-other-supporting-records-and-the-backlog` round 2 (`5ee19826`), resolved.
- The gates' open minor notes, fixed in the same minor fix: `add-the-rewrites-labels-file-and-link-check` G1-1, G1-2 (round 2, `109c8888`); `clean-the-other-supporting-records-and-the-backlog` G1-1, G1-2 (round 2); `clean-the-four-claude-edition-lines` G1-1 (round 2); `clean-this-deliverables-records-and-check-the-whole-repo` O1-1 (round 2); all resolved. Candidates C7, C8 and C9 fixed within scope (`supporting/issue-candidates.md`).
- Laps used: 1 of 5; 4 left.
- Reviewed: `6909a276` (the briefs as committed with lap 1). Fixed: `109c8888`, `52094249`, `00e3a44f`, `d3ceb4b0`, `396e18ae`, `5ee19826`, `cf6afe3c`, `08a06440`.
- follow-up review: due (lap 2)
