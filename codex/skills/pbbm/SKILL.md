---
name: pbbm
description: Explicit AMC command. Run the plan, briefs, build and merge chain from the saved checkpoint in one invocation, with fresh stage threads and decisions in this chat. Use only when the user invokes $amc:pbbm or explicitly requests this chain.
---

# AMC pbbm

Plugin root: resolve from this installed SKILL.md, three parents up.
Common root: `<plugin-root>/common` in the built package, otherwise the sibling
`<plugin-root>/../common` in a source checkout. Confirm its `scripts/amc_check.py` exists;
if neither exists, stop with the build/reinstall instruction in the host guide.
Host file: `<plugin-root>/reference/host-codex.md`. Resolve all shared references against
Common root; all host agents/scripts and host-only templates against Plugin root.

Treat text after the invocation as the user's command argument. Before recording or
forwarding a spec-change request, replace any secret with `[SECRET:<name>]`,
preserving all other words. Pass that request as `--revision <request>` on the relay command. The controller runs
spec in a fresh stage thread, including independent review and actual user approval,
then continues the phase chain in the same invocation under current scope. A stop or
rejection preserves the checkpoint. Never run the chain against the superseded spec.
Clarify an unclear argument before dispatch; do not invent a revision.
For the phase chain, read `reference/host-codex.md` → "PBBM" and follow that transport procedure. This chat
relays one controller invocation; it does not run a product stage or take its run lock.
The controller's fresh stage threads read `<common-root>/reference/session.md`, delegate the writing,
checking and building, and use the same stage procedures as the individual commands.

Launch the packaged `scripts/amc_pbbm.py --root <project> --chat` in a persistent PTY
through the host's normal execution/permission tools. Relay progress and actual questions
here. Forward only the user's real reply, verbatim with its pending question ID; never
answer a workflow or permission question yourself. Keep the process and invocation alive
through ordinary questions and completed stages until its completed event. Do not tell
the user to invoke PBBM again between plan, briefs, build and merge.

Use the host procedure's saved session handle after relay interruption/compaction. Do not
launch a duplicate live controller or claim this conversation was cleared. Stage threads
must never invoke this entry point or nest another controller. The approved spec and
recorded execution scope control what runs; a genuine stop preserves its checkpoint.

Deliverable scope: use the shared `context` result supplied by the
controller/session. Resolve `<deliverable-root>`, `<branch-root>` and `<worktree-root>`
as `<common-root>/reference/session.md` defines them. Include the deliverable ID in the
hand-in and use its resolved paths throughout the stage. Never select an older spec
merely because its status is approved. Prior delivery records are read-only context.
