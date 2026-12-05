---
description: AMC stage 6, merge. Writes the active phase's closeout, runs the project's checks on the phase branch, and merges the phase into main (with the user at the merge stop). Runs only this stage; /amc:pbbm runs plan, briefs, build and merge in order.
disable-model-invocation: true
---

Plugin root: ${CLAUDE_PLUGIN_ROOT}
Common root: ${CLAUDE_PLUGIN_ROOT}/../common
Host file: ${CLAUDE_PLUGIN_ROOT}/reference/host-claude.md

# /amc:merge

Read `${CLAUDE_PLUGIN_ROOT}/../common/reference/session.md` and run its "The loop" for the merge
stage of the active phase.
