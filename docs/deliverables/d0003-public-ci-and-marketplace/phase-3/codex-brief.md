---
type: brief
summary: Codex's half of phase 3 (marketplace): a Codex package a remote marketplace fetches from its own branch of the public repo, found by `codex plugin marketplace add chironmind/agents-of-mass-construction` through a repo-root `.agents/plugins/marketplace.json` that Codex creates (the user's decision, 2026-12-07) with a discovery test on the real file; a read-only look-up of OpenAI's plugin directory and what it requires, met in `codex/plugin.json` or recorded as none; and "Project files" naming the roots by how to find them when the installed copy sits in a folder an update removes.
phase: 3
wave: 1
model: gpt-6.1-sol
effort: high
depends_on: []
files: [.agents/plugins/marketplace.json, codex/scripts/amc_package.py, codex/scripts/amc_package_*.py, codex/.agents/plugins/marketplace.json, codex/plugin.json, codex/README.md, codex/reference/host-codex.md, codex/templates/project-agents.md, codex/tests/test_shared_runtime.py, codex/tests/test_host_layer.py]
test: "T=\"$(python3 common/scripts/amc_check.py temp --label brief-test)\" && cd codex/tests && TMPDIR=\"$T\" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_shared_runtime.CodexMarketplacePackage test_shared_runtime.CodexMarketplaceDiscovery test_host_layer.CodexProjectRoots test_shared_runtime.Bundle test_host_layer.References"
status: approved
---

# codex-marketplace-package

## Task

Codex's matching change for phase 3, built by Codex itself once phase 3 has merged to main, in
the files above only (the root file named there, otherwise `codex/`). Write the new test classes first and see them fail, then make them pass.
Delete what the edits leave without a caller. Do not edit `common/`, `claude/`, `tools/`, the root
`.claude-plugin/` or any charter, and do not touch `codex/CHARTER.md`: wording for it, and root
`AGENTS.md` or `README.md` wording this needs, goes to the maintainer (list it in your final message).

1. **A remote package.** A package that a remote marketplace fetches, committed where the public
   repo serves it, on a branch of its own that is never `claude-package`, and a marketplace file
   so `codex plugin marketplace add chironmind/agents-of-mass-construction` (no `--ref`) finds it.
   Discovery is fixed by Context "Discovery layout": Codex looks for the file at the repo root of
   the default branch, `.agents/plugins/marketplace.json`. Codex creates that root file (the one
   entry of `files` outside `codex/`; the user's decision, 2026-12-07), its plugin entry's `source`
   pointing at Codex's package branch, so the install command is met; being first in the discovery
   order it also stops Codex falling back to the Claude side's `.claude-plugin/marketplace.json`.
   Root `AGENTS.md`/`README.md` wording stays the maintainer's (list it in the final message).
   Still Codex's to settle in its plan: the branch's name, the script, and the marketplace file's plugin `source` (`url`
   or `git-subdir`, its `ref`). The release step never pushes, fetches or tags (the owner pushes;
   spec → `## Non-goals`), and the package holds no symbolic link or submodule.
2. **The directory.** Look up, with read-only commands (`codex plugin --help`, `codex plugin
   marketplace --help`, docs read, no write, no login), whether OpenAI's plugin directory exists
   and what it requires. If it exists, meet its requirements in `codex/plugin.json` (and the
   package); if not, record that there is none, with the commands and date, in the plan.
3. **Roots after an update.** `common/reference/session.md` → "Project setup" step 5 now says the
   roots are written "as `<host>` → "Project files" says". Make `codex/reference/host-codex.md` →
   "Project files" say how. Where Codex's installed copy sits in a folder an update removes (its
   lookup), name `<plugin-root>` and `<common-root>` by how to find them, in
   `codex/templates/project-agents.md` too; otherwise the absolute roots stay, and the host text
   says why. Keep the heading "Project files" (`References` resolves it).

## Context

- Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `### Phases and Codex's
  half`, `## Constraints` (editions differ by one phase; breakage is not deferred), `## Checks`.
  Plan: `phase-3/plan.md` → `### Codex brief`, `### The package and its branch`, `### Project
  files after an update`, `### Lookups` 1, 5 and 6.
- Claude side to match (shape, not code): a package branch built by a release script from a
  commit's tree with git plumbing, a marketplace file whose source points at that branch, a
  package passing its host's validation; its install lines in the root README; its roots after
  an update by how to find them. All Claude's; do not edit them.
- In place, kept: `codex/scripts/amc_package.py:10-14` (the file lists), `:18-29` (`inputs`,
  refuses symlinks and escapes), `:32-35` (`manifest`), `:43-62` (`build` into `--out`,
  default `codex/.package/amc`, git-ignored; a marker file `amc-package.json`), `:65-70` (CLI).
  `codex/.agents/plugins/marketplace.json:1-17` (`amc-local`, local source `./.package/amc`).
  `codex/plugin.json:1-6` (`$schema`, `name`, `version`, `description`). Install from a clone:
  `codex/README.md:7-20` ("Install locally").
- Fact: codex-cli 0.174.0 `codex plugin marketplace add` takes "a local path, owner/repo[@ref],
  HTTPS Git URL, or SSH Git URL", with `--ref` ("Git ref to fetch for Git marketplace sources") and
  `--sparse <PATH>` ("Sparse checkout path for Git marketplace sources", repeatable) (`--help`,
  2026-12-07).
- Discovery layout (verified read-only, 2026-12-07): `owner/repo[@ref]` becomes
  `https://github.com/owner/repo.git` cloned at `ref` (default branch when none); the manifest is
  looked for at the clone's root, in order `.agents/plugins/marketplace.json`,
  `.agents/plugins/api_marketplace.json`, `.claude-plugin/marketplace.json`,
  `.cursor-plugin/marketplace.json`; none found: "marketplace root does not contain a supported
  manifest"; a symlinked manifest or parent is refused. Sources: strings over the installed
  native `codex` binary (the four relative paths, "failed to read marketplace file"); the public
  openai/codex `codex-rs/core-plugins/src/marketplace.rs` (`MARKETPLACE_MANIFEST_RELATIVE_PATHS`,
  `find_marketplace_manifest_path`) and `marketplace_add/source.rs` (`parse_marketplace_source`,
  `stage_marketplace_source`), read with `curl -s` GET on main, not the 0.174.0 tag. So the
  existing `codex/.agents/plugins/marketplace.json` is found only by a local-path add of `codex/`
  (`codex/README.md:13`), never by `owner/repo`. A root `.claude-plugin/marketplace.json` (the
  Claude side's) is found only when no root `.agents/plugins/marketplace.json` exists; Codex's root file is that one.
  A plugin entry's `source` is an object `local` (`path`), `url` (`url`, `path`, `ref`, `sha`) or
  `git-subdir` (`url`, `path`, `ref`, `sha`), or `npm`; a git source needs a fetch from the
  public remote. `--sparse` limits the checkout to its paths, so the manifest's directory must be
  among them. Not verified, as no read-only command shows it: that a real `add` against the
  public repo installs the package end to end, and the `ref`/`sha` behaviour at 0.174.0. Codex's
  first step is to confirm these in its plan from the same sources; it may run `codex --version`
  and the `--help` commands and read public pages with `curl -s` GET; it may not run
  `codex plugin marketplace add` against any path or url outside a test's temporary
  `CODEX_HOME`, `codex exec`, or anything that writes Codex's config or state.
- The roots today: `codex/reference/host-codex.md:8-16` ("Plugin root": `<common-root>` is
  `common/` in the bundle or `../common` in the checkout); `:380-395` ("Project files");
  `codex/templates/project-agents.md:15-16` (status line uses `<common-root>` and
  `<plugin-root>`); `common/reference/session.md:87-89` (step 5).
- `codex/.package/` is a git-ignored stale copy: never read it as a source.
- Run `python3 -m unittest discover -s codex/tests` once, with `TMPDIR` set to a
  `python3 common/scripts/amc_check.py temp --label brief-test` folder and `PYTHONDONTWRITEBYTECODE=1`;
  nothing under `/tmp`. Fixture repos as `claude/tests/test_usage.py` makes them (repo-local
  identity, `commit.gpgsign false`, no reliance on `init.defaultBranch`); tests avoid git
  behaviour that differs between 2.43.0 and 2.56.1; nothing pushed.
- Test classes (expected values from the plan and spec, not from the code under test; each fails
  before the change; whitespace collapsed when reading text):
  - `CodexMarketplacePackage` in `codex/tests/test_shared_runtime.py`: the package branch is
    built in a fixture bare repo from a fixture source tree, its branch name is not
    `claude-package`, its tree holds the shared runtime and the manifest, no mode `120000` or
    `160000`, no `tests/`; the marketplace file's plugin source names `chironmind/agents-of-mass-construction`
    and that branch; the script leaves the source repo's and `origin`'s refs unchanged; the
    directory finding's outcome (a requirement met in `plugin.json`, or the record that there is
    none) as Codex's plan fixes it.
  - `CodexMarketplaceDiscovery` in `codex/tests/test_shared_runtime.py`: offline, temporary folder
    only for anything it writes. It reads the real repo-root `.agents/plugins/marketplace.json`
    and applies the discovery rule (the four paths in the order above, from the repo root): that
    file is the one found, ahead of `.claude-plugin/marketplace.json`; it parses, names the plugin,
    and its `source` points at the package branch (as Codex's plan settles it) and not at
    `claude-package`; it is no symlink. A fixture only where the real file cannot show it: a temporary
    root holding `codex/.agents/plugins/marketplace.json` alone finds no manifest. If the test runs
    `codex`, `CODEX_HOME` is set under the temporary folder and a local fixture path is used,
    never the public remote; its exact form is Codex's to choose in its plan. Expected values
    come from the plan, the spec or the decision, never from running the code under test.
  - `CodexProjectRoots` in `codex/tests/test_host_layer.py`: "Project files" says how the roots
    are named and, if the installed copy sits in a removable folder, the template names no
    absolute root; `References` still passes.

## Tests that pin this behaviour

- `codex/tests/test_shared_runtime.py`: `Bundle` (:123-157) pins `amc_package.build`, `manifest`,
  identity and refusal of an unmarked or source destination.
- `codex/tests/test_host_layer.py`: imports `inputs` (:17); `References` (:51) needs each `<host>` →
  heading, "Project files" included.
- `codex/tests/test_review_budget.py:156` patches `amc_package.identity`;
  `codex/tests/test_review_migration.py:306` calls `build`: keep both signatures.

## New names

- `CodexMarketplacePackage` (class, `codex/tests/test_shared_runtime.py`): package branch and marketplace tests.
- `CodexMarketplaceDiscovery` (class, `codex/tests/test_shared_runtime.py`): marketplace discovery test.
- `CodexProjectRoots` (class, `codex/tests/test_host_layer.py`): roots text tests.
- The branch's name, the release script or function, and the plugin `source` in the marketplace file: Codex's to
  choose in its plan, none named here (any script as `codex/scripts/amc_package_*.py`, or in
  `amc_package.py`).
