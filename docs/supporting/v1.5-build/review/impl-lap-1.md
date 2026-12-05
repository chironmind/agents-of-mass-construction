---
type: review
summary: Codex lap 1 on the v1.5 implementation (steps 1-6): not ready, 2 blocking, both fixed.
lap: 1
verdict: not ready
codex_session: 01a1aa12-a998-7f61-9ae5-20b00f8eef6e
---

# Codex lap 1 on the v1.5 implementation

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation in this repository: steps 1-6 of the approved plan docs/supporting/v1.5-build/plan.md (including its "Later decisions"), on branch v1.5-build. The change is `git diff 3968dcc8..HEAD -- . ':!docs/supporting'`; docs/supporting/v1.5-build/handoff.md says where the implementation departs from the plan's text and why. Read only: that diff, the files it touches, docs/supporting/v1.5-build/plan.md and handoff.md, CHARTER.md, GLOSSARY.md, AGENTS.md, everything under reference/, skills/ and agents/, scripts/amc_check.py and tests/. Do not look anywhere else, and change nothing. The plan's interview record is the maintainer's words; do not review it.

Review as an adversary, but only for what matters:
1. The stop's approval through the clear (host-claude.md "Clear", session.md "An approval with the clear", stage-common.md "Approval", merge.md): paths that would lose or misrecord the approval or its word-for-word record, leave the run lock held or taken twice, skip the spec-change proposal, merge without approval, start the next stage before the approval is committed, double-open the dialog, loop, or leave the run unable to continue (fresh context, an approval that keeps context, a change request, a decline, plan mode unavailable).
2. The checker change: a gate that could pass without the required reading, loop, or misrecord rounds; contradictions between agents/amc-checker.md and stage-common.md.
3. Contradictions between the changed files, or with the charter (Draft 8), the glossaries, AGENTS.md or the tests; a reference to a section that does not exist; gaps that leave the session unable to act.
4. Keys, tokens or other secrets (RULE-17).
Suggest no speculative edge cases: a failure that has not happened and is no different from today's is not a finding.

A finding is BLOCKING only if it would change behaviour (a broken stage, a lost record, a failing run); anything else is MINOR (RULE-12). No prose style. At most 8 findings, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `reference/stage-common.md:119` — A full code-check reply listing the brief, its inputs, project glossary and `diff` passes the completeness check even when it lists none of the touched source files. Those files are required by agents/amc-checker.md:17–18, but are absent from `Must read:`. Fix: Include the touched file paths in `Must read:` and require their entries in the checker's `read:` line.
2. **BLOCKING** — `reference/session.md:174` — The fresh-context handler jumps directly to Merge before the status step and without executing merge.md's Inputs section. The handoff supplies neither the `merge` mode nor the phase name, leaving the local/PR dispatch and PR title without their required values. Fix: Read the committed spec's frontmatter to recover the merge mode and phase name before invoking the Merge section.

**Verdict:** not ready
