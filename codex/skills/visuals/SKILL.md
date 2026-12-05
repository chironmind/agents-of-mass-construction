---
name: visuals
description: In an AMC project, create or edit bitmap assets, inspect supplied images, or record browser and screenshot checks with an audit trail. Use for an AMC visual asset or UI inspection request, including $amc:visuals; availability depends on the actual host tools.
---

# AMC visuals

Plugin root: resolve from this installed SKILL.md, three parents up.
Common root: `<plugin-root>/common` in the built package, otherwise the sibling
`<plugin-root>/../common` in a source checkout. Confirm its `scripts/amc_check.py` exists;
if neither exists, stop with the build/reinstall instruction in the host guide.
Host file: `<plugin-root>/reference/host-codex.md`. Resolve all shared references against
Common root; all host agents/scripts and host-only templates against Plugin root.

Read `reference/host-codex.md` and
`reference/visuals.md`, then follow the relevant procedure. Read the applicable native
image/browser skill when exposed. Use supplied text after the invocation as the request.

Keep the work inside the named project's approved scope. Discover actual tools in this
surface and role; never assume an app feature is available in a CLI/controller worker.
Automatic selection supplies this guidance, not authority to act. Outside a stage,
create or edit assets only for the user's explicit visual-work request, whether expressed
in ordinary language or as `$amc:visuals`. If there is no such request, do not write,
generate, initialize or acquire a lock. Inside a stage, act only as the scoped worker
assigned that visual task; an orchestrator delegates it and does not generate assets itself.
Save prompts before calls and retain failures. Inspect outputs and copy selected assets
into the project. Record candidates, selected assets, written review and owner acceptance
separately. Do not launch a phase chain or overwrite an existing asset implicitly.

For a read-only inspection, do not initialize or mutate project state unnecessarily.
For writes, initialize the evidence layout at a clean checkpoint using amc_manage if
needed, then take/release the stage lock. An existing live lock is a blocker. During a
stage, use its existing owner and scoped worker task; never start a nested controller.

Deliverable scope: use the shared `context` result supplied by the
controller/session. Resolve `<deliverable-root>`, `<branch-root>` and `<worktree-root>`
as `<common-root>/reference/session.md` defines them. Include the deliverable ID in the
hand-in and use its resolved paths throughout the stage. Never select an older spec
merely because its status is approved. Prior delivery records are read-only context.

For portable design selection or local progress export also read
`<plugin-root>/reference/sites.md`. Use the native or local workflow. A one-shot grant
covers the named phases and local merges. Hosting requires separate qualification and authority.
