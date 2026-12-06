---
type: log
summary: "Pre-review gate of phase-1/wave-3/codex-brief-step: each round's checker notes, word for word."
---

## Round 1 (full)

- Checked: 8b133c6
- Send-backs: 0 of 2, revision: draft
- Commands before the checker, in the worktree: the brief's `test`, the spec's six `checks` and `amc_check.py diff` against `amc/d0003/phase-1`, all ok; suites ran with `TMPDIR` set to a `temp --root <worktree>` folder inside the worktree (git-ignored) and `PYTHONDONTWRITEBYTECODE=1`.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/codex-brief-step.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/GLOSSARY.md, diff, .git/amc-worktrees/d0003/phase-1-codex-brief-step/common/reference/stages/briefs.md

I found two minor gaps. Both follow the brief's own wording, so the brief would need to change with them. The diff otherwise matches the brief.

notes:
G1-1 [minor] common/reference/stages/briefs.md:85 — Trigger: the stage runs in another project. Draft says "Other projects: no Codex brief", but step 4 says "Awaiting: every brief of the phase and its Codex brief" with no condition. Consequence: the approval question names a Codex brief that does not exist there. Evidence: code path, "Draft" last sentence against "Review and approval" step 4. Origin: new in this work. Change: add "in AMC's own repo" to the "and its Codex brief" clause, keeping the words "its Codex brief".
G1-2 [minor] common/reference/stages/briefs.md:68 — Trigger: the gate runs on the Codex brief in AMC's own repo. The gate is defined per subject `phase-<N>/brief/<slug>`, and its checker gets the brief's "row", but line 67 says the Codex brief has neither a row nor that subject. Consequence: the next agent cannot name the gate subject for the Codex brief's gate record, or tell the checker what to pass as its row. Evidence: code path, step 1 and the new bullet. Origin: new in this work. Change: say what subject the Codex brief's gate uses (for example `phase-<N>/codex-brief`) and that the plan's `### Codex brief` replaces the row as its input. Keep the required phrases.
