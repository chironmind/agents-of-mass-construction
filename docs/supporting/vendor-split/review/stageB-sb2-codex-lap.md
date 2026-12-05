---
type: review
summary: Codex's review of Claude's fix of SB-L1-2 (2038353f): ready.
lap: 2
verdict: ready
codex_session: 01a1b236-53ea-7442-9ed3-fcd250fba53f
reviewer: codex
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 2038353f
---

# Codex review of the SB-L1-2 fix

## Prompt

You are the adversarial reviewer (RULE-3) of one small change in the AMC repository in the current directory: Claude's fix of finding SB-L1-2, made in codex/ under the maintainer's one-time permission. Read only: docs/supporting/vendor-split/codex-followup.md, docs/supporting/vendor-split/review/stageB-claude-lap-1.md (the finding), the fix `git show 2038353f`, codex/scripts/amc_package.py and codex/scripts/amc_paths.py as they now stand, and anything in codex/ that reads the package's file list.

The finding, verbatim: SB-L1-2 MINOR codex/demo/rough-idea.md — An identical copy of common/demo/rough-idea.md; Q8 put the demo's rough idea in common/, and a copy can drift. Fix: Codex removes it and its runbook names the common file.

Say whether the finding is RESOLVED or NOT RESOLVED, with evidence (as `resolved`, finding 1). Report a new finding only if this change breaks the Codex package (its build, manifest, install or anything that reads demo/rough-idea.md from the package) or changes behaviour. Suggest no speculative edge cases.

A finding is BLOCKING only if it would change behaviour; anything else is MINOR (RULE-12). Report at most 3 findings, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — Commit 2038353f deletes codex/demo/rough-idea.md, codex/scripts/amc_package.py:14 and :21 bundle the shared source as common/demo/rough-idea.md, and docs/supporting/codex-plugin/demo-runbook.md:44 names that common file; no inspected package consumer requires the removed path.

### Findings

None.

**Verdict:** ready
## Outcome

2026-11-06. SB-L1-2 resolved (this review). Both findings of Claude's stage B review are
resolved; follow-up review: complete. Stage B is accepted; the branch is ready for a PR.
