---
description: AMC pbbm - plan, briefs, build and merge in one command. Runs the active phase's next stage; each stage ends with Claude Code's plan approval, where 'Yes, clear context' starts the next stage in a fresh context, so the phases run on from one command. Pauses for approval at the stops the settings name. Each stage also has its own command.
disable-model-invocation: true
---

Plugin root: ${CLAUDE_PLUGIN_ROOT}
Common root: ${CLAUDE_PLUGIN_ROOT}/../common
Host file: ${CLAUDE_PLUGIN_ROOT}/reference/host-claude.md

# /amc:pbbm

Read `${CLAUDE_PLUGIN_ROOT}/../common/reference/session.md` and run its "The loop" for the active
phase's stages: plan, briefs, build and merge. The phase and its
records are the active deliverable's; when every phase is done, the host file's "Deliverable
boundary" says how the next deliverable starts.
