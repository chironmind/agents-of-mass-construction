---
name: status
description: Explain an AMC project's saved progress, decisions, next action or native usage from its documentation and ledger. Use for status or repository handoff questions, including $amc:status, without starting another stage.
---

# AMC status

Plugin root: resolve from this installed SKILL.md, three parents up.
Common root: `<plugin-root>/common` in the built package, otherwise the sibling
`<plugin-root>/../common` in a source checkout. Confirm its `scripts/amc_check.py` exists;
if neither exists, stop with the build/reinstall instruction in the host guide.
Host file: `<plugin-root>/reference/host-codex.md`. Resolve all shared references against
Common root; all host agents/scripts and host-only templates against Plugin root.

Read `reference/host-codex.md`. This is a read-only command: do not initialize AMC,
start a stage, call a reviewer, take a stage lock or change the ledger.

Run `python3 <common-root>/scripts/amc_check.py --host <plugin-root> status --root <project> --compact`.
Use `deliverable` for the active ID and title (null before intake) and `deliverables` for
IDs, titles and completion. Look up paths with `<check> context`. For cached account
windows, run full `status` and read `usage.windows`.
Read the handoff and relevant document summaries, then only the records needed to answer
the user's question. Cite their paths. Distinguish documented intent, committed completed
work, pending reviews and actual owner decisions; don't infer approval from a passing test.
If documentation cannot answer, state the gap and inspect only the relevant code as needed.

For usage/audit questions run `python3 <plugin-root>/scripts/amc_audit.py --root <project>`.
The report refreshes native data in memory only. Summarize stage/role totals, missing
counters and observed versions. Codex input includes cache reads; Claude's input doesn't.
Use `--from <UTC timestamp> --to <UTC timestamp>` only to discover unregistered sessions in
that explicit window. They remain separate from registered AMC totals. Never count observer
or guardian activity as a project worker, or infer cost/image usage from text counters.
Save a report under supporting/ only when requested or as part of an authorized audit.

Deliverable scope: use the shared `context` result supplied by the
controller/session. Resolve `<deliverable-root>`, `<branch-root>` and `<worktree-root>`
as `<common-root>/reference/session.md` defines them. Include the deliverable ID in the
hand-in and use its resolved paths throughout the stage. Never select an older spec
merely because its status is approved. Prior delivery records are read-only context.
