---
description: AMC stage 4, briefs. Writes one brief per row of the active phase's approved plan, has Codex review them as one set, and approves the set (with the user at the briefs stop). Runs only this stage; /amc:pbbm runs plan, briefs, build and merge in order.
disable-model-invocation: true
---

Plugin root: ${CLAUDE_PLUGIN_ROOT}
Common root: ${CLAUDE_PLUGIN_ROOT}/../common
Host file: ${CLAUDE_PLUGIN_ROOT}/reference/host-claude.md

# /amc:briefs

Read `${CLAUDE_PLUGIN_ROOT}/../common/reference/session.md` and run its "The loop" for the briefs
stage of the active phase.
