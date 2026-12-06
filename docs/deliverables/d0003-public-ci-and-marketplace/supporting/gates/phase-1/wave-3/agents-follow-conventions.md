---
type: log
summary: "Pre-review gate of phase-1/wave-3/agents-follow-conventions: each round's checker notes, word for word."
---

## Round 1 (full)

- Checked: 0f9d2b5
- Send-backs: 0 of 2, revision: draft
- Commands before the checker, in the worktree: the brief's `test`, the spec's six `checks` and `amc_check.py diff` against `amc/d0003/phase-1`, all ok; suites ran with `TMPDIR` set to a `temp --root <worktree>` folder inside the worktree (git-ignored) and `PYTHONDONTWRITEBYTECODE=1`.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/agents-follow-conventions.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/GLOSSARY.md, diff, .git/amc-worktrees/d0003/phase-1-agents-follow-conventions/claude/agents/amc-builder.md, .git/amc-worktrees/d0003/phase-1-agents-follow-conventions/claude/agents/amc-scout.md, .git/amc-worktrees/d0003/phase-1-agents-follow-conventions/claude/agents/amc-writer.md, .git/amc-worktrees/d0003/phase-1-agents-follow-conventions/claude/tests/test_host_layer.py, .git/amc-worktrees/d0003/phase-1-agents-follow-conventions/common/reference/stages/build.md

I found nothing to note. The diff matches the brief's task in the builder, writer, scout, `build.md` and the new `AgentConventions` tests.

- Builder: step 1 uses `TMPDIR` as the test temp folder the task gives, and step 3 holds the conventions rule. The report block has `proposal:` between `unsettled:` and `candidate issue:`, with its closing sentence.
- Writer and scout: both match the brief's wording.
- `build.md`: the `proposal:` text sits after "Without them", so the required-lines test is unaffected. It stays host-neutral.
- Tests: `AgentConventions` has seven tests, each asserting a phrase the brief fixed, and none would pass without the change.
- Kept behaviour: the `/tmp` and scratchpad lines, the `pwd` sentence and the candidate-issue wording are all still in the agent files.
- Suppressions: the diff adds none, which matches the builder's `suppression: none`.

pass
