---
type: log
summary: "Pre-review gate of phase-3/wave-3/tool-facts-recheck: each round's checker notes, word for word."
---

## Round 1 (full)

- Checked: ed12cd4
- Send-backs: 0 of 2, revision: draft

I found no new notes. The change matches the brief. All 12 older blocks carry a mark paragraph in the required position. The new block holds lookups 1, 2, 4, 6 and 7. The 2026-11-06 "not in v1" sentence is rewritten. The new test pins the marks, the new block's tokens, phase 2's block start and the absence of the "not in v1" phrase. The `docs/PROPOSALS.md` line is dated and in the required form. The existing test is unchanged.

I checked the rewritten 2026-11-06 claim that a package build turns `${CLAUDE_PLUGIN_ROOT}/../common` into `${CLAUDE_PLUGIN_ROOT}/common`. `tools/release_package.py` does that rewrite.

I did not re-run any probe, so I did not re-check the 2.1.337 facts the builder wrote.

My `git grep` for "not in v1" matched files under `docs/supporting/`. That is outside the files I was told to read, and I did not open those files or use the matches.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/tool-facts-recheck.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, docs/GLOSSARY.md, diff, .git/amc-worktrees/d0003/phase-3-tool-facts-recheck/claude/AGENTS.md, .git/amc-worktrees/d0003/phase-3-tool-facts-recheck/claude/tests/test_host_layer.py, .git/amc-worktrees/d0003/phase-3-tool-facts-recheck/docs/PROPOSALS.md

pass
