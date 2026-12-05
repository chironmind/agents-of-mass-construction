---
name: merge
description: Explicit AMC command. Check and close out the phase, then merge as authorized. Use only when the user invokes $amc:merge or explicitly requests this AMC stage.
---

# AMC merge

Plugin root: resolve from this installed SKILL.md, three parents up.
Common root: `<plugin-root>/common` in the built package, otherwise the sibling
`<plugin-root>/../common` in a source checkout. Confirm its `scripts/amc_check.py` exists;
if neither exists, stop with the build/reinstall instruction in the host guide.
Host file: `<plugin-root>/reference/host-codex.md`. Resolve all shared references against
Common root; all host agents/scripts and host-only templates against Plugin root.

Read `reference/host-codex.md` and `<common-root>/reference/session.md` first.
Command: `merge`. Arguments are the user's invocation text after the command; never
assume Claude's `$ARGUMENTS` expansion exists. Follow `<common-root>/reference/settings.md` for settings;
otherwise follow the saved stage through the session procedure. `pbbm` is the one phase
chain, not a separate set of procedures. Explicitly delegate all writing, checking,
scouting and building to fresh native subagents using the role hand-ins in `agents/`.
In guided chat, run exactly one stage and stop for a new session. For an authorized phase chain with automatic
transitions, use `$amc:pbbm` and its chat relay from the host guide. A single-stage request
does not authorize launching the chain. Never
start nested controllers inside a stage, or simulate a fresh stage inside this chat.

Deliverable scope: use the shared `context` result supplied by the
controller/session. Resolve `<deliverable-root>`, `<branch-root>` and `<worktree-root>`
as `<common-root>/reference/session.md` defines them. Include the deliverable ID in the
hand-in and use its resolved paths throughout the stage. Never select an older spec
merely because its status is approved. Prior delivery records are read-only context.
