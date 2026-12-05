---
description: AMC stage 1, intake. Interviews the user one question at a time and records every question and answer word for word, then offers a Claude Design artifact when the project has a user interface. Run first, at the root of the project's repository, and again with a new idea once a deliverable is complete, to start the next one.
argument-hint: "[rough idea]"
disable-model-invocation: true
---

Plugin root: ${CLAUDE_PLUGIN_ROOT}
Common root: ${CLAUDE_PLUGIN_ROOT}/../common
Host file: ${CLAUDE_PLUGIN_ROOT}/reference/host-claude.md

# /amc:intake

Read `${CLAUDE_PLUGIN_ROOT}/../common/reference/session.md`, then follow
`${CLAUDE_PLUGIN_ROOT}/../common/reference/stages/intake.md`.

Once every phase of a deliverable is done, this command with a new idea starts the next
deliverable (`stages/intake.md` → "Before the first question", steps 3 and 4); the finished
one is never reopened, and its approvals do not carry over.

The command's argument, for `stages/intake.md` → "Before the first question" step 5:
$ARGUMENTS
