---
description: AMC stage 5, build. Runs the active phase's approved briefs wave by wave, each in its own worktree, then gates, Codex-reviews and merges each change into the phase branch. Runs only this stage; /amc:pbbm runs plan, briefs, build and merge in order.
disable-model-invocation: true
---

Plugin root: ${CLAUDE_PLUGIN_ROOT}
Common root: ${CLAUDE_PLUGIN_ROOT}/../common
Host file: ${CLAUDE_PLUGIN_ROOT}/reference/host-claude.md

# /amc:build

Read `${CLAUDE_PLUGIN_ROOT}/../common/reference/session.md` and run its "The loop" for the build
stage of the active phase.
