---
type: brief
summary: Install texts for both routes (marketplace install and local --plugin-dir copy), project files that never name a versioned plugin folder (C7), and the release steps in AGENTS.md; text only, one new test class.
phase: 3
wave: 2
model: sonnet
effort: medium
depends_on: [wave-1/plugin-manifest-readme, wave-1/marketplace-file]
files: [AGENTS.md, claude/reference/host-claude.md, claude/reference/host-claude-stops.md, claude/templates/project-claude.md, claude/GLOSSARY.md, common/reference/session.md, claude/tests/test_host_layer.py]
test: "cd claude/tests && python3 -m unittest test_host_layer.InstallRouteTexts"
status: approved
---

# install-route-texts

## Task

Text only, no code. Reword the plugin's install and restart texts to name both routes, make
setup write no versioned plugin folder into a project's files, and say in `AGENTS.md` how the
package branch is released. Add the test class `InstallRouteTexts` to
`claude/tests/test_host_layer.py`. Another wave-2 brief creates `tools/release_package.py`
and `tools/test_release_package.py`: create neither.

## Context

Plan: `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md` → `### The package
and its branch`, `### Project files after an update`, `### Tests that prove it`,
`### Decisions (the owner, 2026-12-07)` (decisions 3 and 4). Reason (C7): a marketplace
install's root is versioned, its old folder deleted 14 days after an update, and setup never
rewrites an AMC section. Facts fixed by the plan, to use as written:
- branch `claude-package`; marketplace `amc`; repo `chironmind/agents-of-mass-construction`.
  Marketplace route: `/plugin marketplace add chironmind/agents-of-mass-construction`, then
  `/plugin install amc@amc` (or one step: `/plugin install amc --marketplace
  chironmind/agents-of-mass-construction`), then plain `claude`. Local route: `claude
  --plugin-dir <plugin root>` on a local `claude/` folder.
- the package has `common/` inside the plugin root, so the entry points' `${CLAUDE_PLUGIN_ROOT}/../common`
  becomes `${CLAUDE_PLUGIN_ROOT}/common` there (the script rewrites it); main keeps `../common`.
- script: `python3 tools/release_package.py --from <ref>` writes the local branch only; it
  never pushes, fetches or tags.

Edits, each section by heading, the heading kept:
1. `AGENTS.md` (current lines are at the repo root):
   - Areas table, `tools/` row (line 27): add `release_package.py` (builds the package
     branch) and its test, and `test_marketplace.py` (wave 1: the marketplace file's test).
   - Areas, "How an edition reaches `common/`" (lines 40-45): the Claude edition loads in
     place (`--plugin-dir`, reads `../common`) or from the marketplace's package branch, where
     `common/` is inside the plugin root (`--host <plugin root>` as now). Keep the `register`
     hook sentences.
   - "Branches and releases" (lines 107-124): to publish the Claude package: bump `version` in
     `claude/.claude-plugin/plugin.json` by hand and commit it into the release candidate before
     its merge (users get a change only when `version` changes; the script packages the committed
     tree, so an uncommitted or later bump is left out); after the release merge, `git fetch`,
     `python3 tools/release_package.py --from origin/release` (the fetched `origin/release`
     holds the bump), `git push origin claude-package` (the maintainer pushes). Correct the last
     bullet: the Claude edition also installs from the marketplace.
   - "Commands" (lines 126-138): add one line for the release script.
   Keep line 10-13's reviewer sentence and the AMC section unchanged (pinned, see below).
2. `claude/reference/host-claude.md`:
   - "Plugin root" (lines 9-19): `${CLAUDE_PLUGIN_ROOT}/../common` is the common root in place
     (`--plugin-dir`); in the marketplace package it is `${CLAUDE_PLUGIN_ROOT}/common`.
   - "Clear" (lines 168-213): the restart hint at lines 193-194 names both routes: plain
     `claude` for the marketplace install (`amc@amc`), `claude --plugin-dir <plugin root>` for a
     local copy. Keep both `Deliverable:` lines and `check the Deliverable line` as they are.
   - "Project files" (lines 230-242), one new bullet: a root inside Claude Code's
     `plugins/cache/` (a marketplace install) never has its resolved path written into a project file:
     setup writes the literal descriptive text `<installPath of amc@amc in claude plugin list
     --json>` for `<plugin-root>` and `<that installPath>/common` for `<common-root>`, and the
     agent resolves it when it runs a command; a local copy's (`--plugin-dir`) roots are the
     absolute paths, as now. `project-agents.md` is unchanged. Keep the
     heading "Project files" (the Codex suite needs it in `host-codex.md`, and the References test).
3. `claude/reference/host-claude-stops.md` "Approve form" (lines 17-39): the restart hint at lines
   37-38 names both routes as in "Clear". Keep both counted `Deliverable` strings.
4. `claude/templates/project-claude.md`: no `<plugin-root>` anywhere; the frontmatter summary
   and the load line give both routes (decision 3): the marketplace's two commands, or
   `claude --plugin-dir` on a local `claude/` folder. Keep `<project>` and `/amc:<command>`.
5. `claude/GLOSSARY.md` row "plugin root" (line 14): `claude/`, loaded in place with `claude
   --plugin-dir <plugin root>`, or the marketplace install `amc@amc` (plain `claude`), whose
   folder Claude Code versions. Keep the table row on one line, the Codex and Claude reviewer rows
   and the `| **clear** |` order unchanged.
6. `common/reference/session.md` "Project setup" step 5 (lines 87-91): "`<plugin-root>` by the
   plugin root and `<common-root>` by the common root" becomes "`<plugin-root>` and `<common-root>` as
   `<host>` → "Project files" says". Same line count; keep the rest of the step.

Test, class `InstallRouteTexts` (whitespace collapsed with `re.sub(r"\s+", " ", …)`; sections cut
as `test_both_clear_forms_pin_the_deliverable` cuts them, from `## <heading>` to the next `\n## `).
Expected values are the plan's words, not read from the files:
- step 5: the collapsed text of `common/reference/session.md` contains `` `<plugin-root>` and
  `<common-root>` as `<host>` → "Project files" says`` and not `` `<plugin-root>` by the plugin root``.
- host "Project files" section contains `plugins/cache/`, `installPath` and
  `claude plugin list --json`.
- `claude/templates/project-claude.md` does not contain `<plugin-root>`.
- each of the four texts (host "Clear" section, stops "Approve form" section,
  `project-claude.md`, the `claude/GLOSSARY.md` line starting `| **plugin root** |`) contains `amc@amc`
  and `claude --plugin-dir`.
Each assertion fails on the current tree: step 5 still has the old words; "Project files" has none
of the three strings; `project-claude.md` has `<plugin-root>`; none of the four texts has `amc@amc`.
Add nothing else to the test file.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py` (in `files`): `HostFile`, `References` (every `<host>` → "…"
  and `host-claude.md` → "…" heading resolves, so "Project files" stays); `EntryPoints` (entry
  points keep `Common root: ${CLAUDE_PLUGIN_ROOT}/../common`, untouched here);
  `Deliverables.test_both_clear_forms_pin_the_deliverable` (two `Deliverable:` lines, two
  `check the Deliverable line`); `ReviewerWording` (the glossary's Codex and Claude reviewer rows,
  root `AGENTS.md` line 10-13 wording); `test_the_tool_facts_name_the_reviewer` (not touched here).
- `codex/tests/test_host_layer.py`: needs each `common/reference` `<host>` → heading in
  `host-codex.md`; "Project files" stays in `session.md`'s reference, so it passes. Not changed here.
- `common/tests/test_common_layer.py` and `common/tests/test_amc_check.py`: read shared reference
  files and `AGENTS.md`'s type; no assertion on step 5's words (searched 2026-12-07).

No other test pins the "Plugin root", "Clear", "Approve form", `project-claude.md` or glossary wording.

## New names

- `InstallRouteTexts`: test class in `claude/tests/test_host_layer.py`.
