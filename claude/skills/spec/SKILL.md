---
description: AMC stage 2, spec. Drafts the project's spec and glossary from the intake record, has Codex review them, and gets the user's approval. Also the route back for a change to goals, non-goals or phases.
argument-hint: "[change to goals, non-goals or phases, when revising an approved spec]"
disable-model-invocation: true
---

Plugin root: ${CLAUDE_PLUGIN_ROOT}
Common root: ${CLAUDE_PLUGIN_ROOT}/../common
Host file: ${CLAUDE_PLUGIN_ROOT}/reference/host-claude.md

# /amc:spec

Read `${CLAUDE_PLUGIN_ROOT}/../common/reference/session.md` and run its "The loop" for the spec stage.

Revision request: $ARGUMENTS
- Not empty: the loop also runs when `stage` is past `spec`, and the request, word for
  word, is the spec stage's revision request (`stages/spec.md` → "Inputs").
- Not empty while `stage` is `done`: the deliverable is complete and is not reopened.
  `stages/spec.md` keeps the request, word for word, as recorded project input and names
  `/amc:intake` for the next deliverable.
- Empty while `stage` is past `spec`: name `next` as the loop says, and add that revising
  the approved spec takes the change as the argument: `/amc:spec <change>`.
