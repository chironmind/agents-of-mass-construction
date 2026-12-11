---
type: plan
summary: d0003 phase 3 Codex companion: committed-tree remote bundle, default-branch discovery, portable directory metadata and roots resolved after updates.
phase: 3
status: reviewed candidate
ui: no
---

# Phase 3 plan: Codex marketplace companion

## Approach

Authority: `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/codex-brief.md` → `## Task`, `## Context`, `## Tests that pin this behaviour`; its approved plan → `### Codex brief`, `### The package and its branch`, `### Project files after an
update`; spec → `## Constraints`, `## Non-goals`, `## Checks`. Verified clean `main` baseline: `eae26a73500ffdcd563cbecbcd3269524acb9118`; active ID `d0003`; `docs/deliverables.md` SHA256 `dc30e826e610aa04f642061c526934168e563a8ef7a01f5d79f8d168f7631b83`.
Recheck before implementation. Follow root and Codex `AGENTS.md`; source citations below refer to this baseline. This by-hand companion follows `common/templates/plan.md`; it does not start another phase run.

### Read-only findings (2026-12-10)

- Discovery order remains `.agents/plugins/marketplace.json`, `.agents/plugins/api_marketplace.json`, `.claude-plugin/marketplace.json`, `.cursor-plugin/marketplace.json` at the fetched repository root. Nested `codex/.agents/` cannot satisfy owner/repo
  discovery. A symlinked manifest or parent is refused.
- Public `openai/codex` sources at exact release tags `rust-v0.174.0` and `rust-v0.175.0`, `codex-rs/core-plugins/src/marketplace.rs`, `marketplace_add/source.rs`, `plugin_namespace.rs` and `store.rs` confirm the transport/layout decisions below. Root
  `plugin.json` is recognized with AMC's existing Agent Plugins `$schema`; no compatibility-only hidden manifest is needed. A URL source's root path must be omitted: `.` and `./` are rejected. `sha` overrides `ref`; omit `sha` to follow the package
  branch.
- The cache is under `<CODEX_HOME>/plugins/cache/<marketplace>/<plugin>/<version>` (`store.rs`); an installed root is not a permanent project pointer. `codex plugin list --json` has no installed-root field; `codex plugin add --json` reports
  `installedPath`. Resolve the active installed skill again in a fresh session after update, never choose a version by sorting cache folders. Exact cache cleanup behavior and a public end-to-end install were not exercised.
- OpenAI's public directory exists: [submission](https://developers.openai.com/plugins/deploy/submission#manifest-fields), [plugin structure](https://developers.openai.com/plugins/build/plugins#plugin-structure), [portable
  schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json). Portable root format requires `$schema` and `name`; explicit `version` is recommended. Compatibility `.codex-plugin` requirements for author/interface/capabilities/composerIcon are not
  portable requirements. Public listing needs displayName ≤30, shortDescription ≤30, longDescription ≤4000, developerName ≤80 and category. Portable uploads can omit icons, but submission needs a primary icon, supplied in package or dashboard. Dashboard
  verification, checks, review and publication remain owner actions.
- Ran `codex --version` (codex-cli 0.175.0), `codex plugin --help`, `codex plugin marketplace --help`, `codex plugin marketplace add --help`, `codex plugin add --help`: all exited 0. Add accepts local path, owner/repo[@ref], HTTPS/SSH Git URL, `--ref`,
  repeated `--sparse`, `--json`; install accepts `PLUGIN@MARKETPLACE` or `--marketplace`. CLI warned that PATH aliases could not be created on its read-only filesystem. No install, login or config mutation was performed. The brief's 0.174.0 observation
  remains dated 2026-12-07.

Tagged references: [source object, 0.175](https://github.com/openai/codex/blob/rust-v0.175.0/codex-rs/core-plugins/src/marketplace.rs#L612), [selectors](https://github.com/openai/codex/blob/rust-v0.175.0/codex-rs/core-plugins/src/loader.rs#L1895),
[portable namespace, 0.175](https://github.com/openai/codex/blob/rust-v0.175.0/codex-rs/utils/plugins/src/plugin_namespace.rs#L38), [0.174](https://github.com/openai/codex/blob/rust-v0.174.0/codex-rs/utils/plugins/src/plugin_namespace.rs#L38),
[cache](https://github.com/openai/codex/blob/rust-v0.175.0/codex-rs/core-plugins/src/store.rs#L112), [list JSON](https://github.com/openai/codex/blob/rust-v0.175.0/codex-rs/cli/src/plugin_cmd.rs#L499).
The submission documentation above uses plugin-root-relative `./assets/` icon paths; pin that form in metadata and package tests.

### Package and discovery decisions

1. Branch `codex-package`; marketplace `amc-codex`; plugin `amc`. Create the actual repo-root `.agents/plugins/marketplace.json`, preserving the local `amc-local` marketplace. Its source is exactly
  `{"source":"url","url":"https://github.com/chironmind/agents-of-mass-construction.git","ref":"codex-package"}`: neither `path` nor `sha`. Keep the existing entry policy/category shape. Remote commands: `codex plugin marketplace add
  chironmind/agents-of-mass-construction`, then `codex plugin add amc@amc-codex`. Discovery requires the root manifest on the public default branch and the package branch published by the owner; local changes alone do not provide public installation.
2. Preserve `amc_package.inputs(host, common)`, `manifest(host, common)`, `identity()` and `build(output, host, common)` signatures and current local `--out`/`--identity` behavior (`codex/scripts/amc_package.py:10-70`). Use one shared runtime path
  selection and canonical manifest helper for local and release builders; keep host/common labels and the existing sorted-file-map SHA256 algorithm and format-1 marker. Hash every emitted payload file, exclude the marker itself; no circular marker hash.
  Local rebuilding still rejects unmarked/source destinations.
3. Keep the runtime allowlists, shared runtime under `common/`, no tests, `.package`, bytecode or cache. Add distributed `LICENSE` and `assets/amc.png`, read from root `LICENSE` and the owner's committed `claude/.claude-plugin/icon.png` without edits. In
  an installed bundle resolve these extras from its own root, never from repository siblings. In checkout mode resolve only these two approved external inputs; preserve existing escape/symlink guards. The remote builder maps the corresponding blobs from
  its selected commit. Do not depend on `codex/.package/` as source.
4. Retain root portable schema/name/version/description in `codex/plugin.json`; add `author.name: ChironMind`, `license: MIT`, and `extensions["com.openai"].interface` with `displayName: AMC`, `shortDescription: Auditable development`, `longDescription`
  describing AMC's actual Codex orchestration and independent review, `developerName: ChironMind`, `category: Productivity`, `logo: ./assets/amc.png`, `composerIcon: ./assets/amc.png`. These are supported portable presentation fields, not claims that
  compatibility fields are mandatory. The package carries the full MIT notice and the existing owner icon. Do not invent homepage, support, privacy or verification claims. Metadata preparation does not certify directory acceptance.
5. Add `codex/scripts/amc_package_release.py`, standard library only, importing reusable pure package-selection/manifest helpers from `amc_package.py` without executing local builds on import. CLI: `python3 codex/scripts/amc_package_release.py --from
  <ref> --destination <isolated-bare-repo>`, run from source checkout. Resolve `<ref>^{commit}` once. Read selected tree with NUL-delimited `ls-tree` and `cat-file`; no live-tree copying, staging, checkout, clone, fetch, push or tag. Resolve source repo
  explicitly from invocation. Canonicalize source top-level, `rev-parse --git-dir` and `rev-parse --git-common-dir`; reject a destination equal to the source top-level, equal to or inside either source Git directory, non-bare destinations and symlinked
  destination ancestry. An independent bare destination inside an ignored worktree folder is allowed; containment in the worktree alone is not rejection. Require an explicit existing isolated bare destination, initialized separately by owner/test.
6. Write blobs/temporary index/tree/commit only in that destination; copy source objects by reading bytes, never write objects or refs in source. Preserve Git `100644`/`100755`; reject selected symlinks (`120000`), submodules (`160000`), unsafe paths and
  destination collisions before updating a ref. Generated marker mode `100644`. Manifest contents/hash equal the portable bundle's own `manifest()` result. Source working-tree dirt and untracked files never affect output; missing required committed inputs
  fail.
7. Update only destination `refs/heads/codex-package`, using old-tip compare-and-swap. First commit has no parent; later changed trees append to the prior tip. Identical tree rerun returns the existing tip unchanged. Honor normal destination Git
  identity/signing settings; pass `-S` when signing is enabled and stop on signing/identity failure with no ref update. Clean temporary index on success/failure. Return source SHA, tree and resulting commit; print a later owner push instruction, never
  execute it. Preserve all source refs, all origin refs and other destination refs.
8. Release boundary: phase work proves the builder offline; no actual distribution branch advances now. At release, owner initializes/configures a dedicated bare destination under `codex/.package/`, supplies normal signing/identity and remote, and runs
  `--from <released-commit> --destination codex/.package/release.git`. Later releases reuse that destination/history; an existing published branch must first be available there through the owner's release preparation. No automatic fetch or forced push.
  Owner then publishes `codex-package` from the destination and the reviewed default-branch manifest through the authorized release route. A partial live-tree update is not a released package. Version metadata must be committed in the selected release
  tree before building.

### Project files after update

- Preserve `codex/reference/host-codex.md` → `## Project files`. Give setup and the template an observable rule matching `codex/scripts/amc_paths.py:7-15`: check for valid `common/` child first. If present, this is a built/installed bundle: retain literal
  symbolic `<plugin-root>`/`<common-root>` tokens in the project block with lookup instructions. Resolve `<plugin-root>` from the currently installed AMC skill's location (`skills/<stage>/SKILL.md`, ascend to plugin root), then `<common-root>` as its
  `common/`. Use the active skill, not a guessed cache version or previous session's root; resolve tokens before running status. This rule covers both remote and local-marketplace cached installs and wins even if a sibling common also exists.
- Only when no valid `common/` child exists and valid sibling `../common` exists, this is the source checkout: substitute the absolute plugin root and sibling common root, because updates do not delete that chosen checkout folder. With neither valid
  layout, stop as an incomplete package. State these branches in Project files and `codex/templates/project-agents.md`; no project-init code/global settings edits. Keep runtime root resolution unchanged.

## Waves

### Wave 1

One Codex companion implementation under the approved brief and the user's build request. Claude plan1 verdict was `ready with edits`; all four minor findings are incorporated here before implementation. No parallel briefs: package code, metadata and
tests share contracts. Product writes are exactly the paths below; records stay in this supporting folder. No `common/`, `claude/`, `tools/`, charters, root README or root AGENTS edits.

### Evidence sequence

1. Write all three new classes first: `CodexMarketplacePackage`, `CodexMarketplaceDiscovery` in `codex/tests/test_shared_runtime.py`; `CodexProjectRoots` in `codex/tests/test_host_layer.py`. Expected names/source/format/hash come from the approved brief
  and this plan, not implementation output. Separate missing-feature assertions from preservation checks. Run before product edits and retain actual failures for each class:
   `T="$(python3 common/scripts/amc_check.py temp --label marketplace-before)" && TMPDIR="$T" PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=codex/tests python3 -m unittest test_shared_runtime.CodexMarketplacePackage test_shared_runtime.CodexMarketplaceDiscovery test_host_layer.CodexProjectRoots`.
2. Package fixtures: explicit main branch, repo-local synthetic identity, `commit.gpgsign false`, source tree with every required host/shared input, owner icon/LICENSE, executable file, excluded tests/cache and unrelated files; separate bare destination
  and an origin fixture whose refs are snapshotted. Isolate global/system identity/signing in subprocess fixtures; remove `EMAIL`, `GIT_AUTHOR_*` and `GIT_COMMITTER_*` from their environment. The missing-identity bare destination has
  `user.useConfigOnly=true` and no configured name/email, so failure is independent of host identity/hostname. No network. Assert exact mapped paths/blobs/modes, portable manifest independently recomputed, installed manifest/identity/imports work with no
  checkout siblings, branch/source literals, first commit, changed-tree parent, unchanged-tree rerun and unchanged source/origin/unrelated destination refs.
3. Reject symlink/submodule entries, missing committed inputs, invalid destination/paths, missing identity and enabled-signing failure with unchanged package ref. Accept a bare destination nested inside an ignored source-worktree folder and assert
  unchanged source refs; separately reject source top-level, Git dir/common-dir and their descendants, including linked-worktree common-dir. Dirty/untracked source mutations do not enter output. Exercise portable metadata/listing limits and icon/license
  bytes; assert both manifest asset literals exactly `./assets/amc.png` and resolve them to the same mode-`100644` package-tree blob; preserve local build, local marketplace and installed helper imports. Existing `Bundle` and `References` still pass;
  preserve `identity` patch callers and migration `build` callers named in the brief.
4. Discovery reads the checked-in real root `.agents/plugins/marketplace.json`, rooted by the test file's repository ancestry, never only a generated fixture. Apply the four-path order independently; assert real root selected before Claude manifest, exact
  remote source/name/ref and no symlinked manifest/parent. A temporary negative-control root containing only `codex/.agents/plugins/marketplace.json` finds nothing. No live Codex add invocation is required.
5. Roots tests collapse whitespace and inspect Project files plus template instructions: current skill lookup, child-common-first precedence (including when sibling exists), symbolic roots for built/installed bundles, absolute roots only for
  sibling-common source checkouts, missing-layout stop and preserved heading. Do not weaken `References` or introduce unavailable script paths.
6. Run the approved brief command exactly, from repo root (its `cd` is command-local):
   `T="$(python3 common/scripts/amc_check.py temp --label brief-test)" && cd codex/tests && TMPDIR="$T" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_shared_runtime.CodexMarketplacePackage test_shared_runtime.CodexMarketplaceDiscovery test_host_layer.CodexProjectRoots test_shared_runtime.Bundle test_host_layer.References`.
7. From repo root, run the full Codex suite once: `T="$(python3 common/scripts/amc_check.py temp --label brief-test)" && TMPDIR="$T" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests`. Every suite/check uses its own repo-local temp
  allocation and bytecode disabled, no `/tmp`. Retain command/results/skips; rerun affected checks after fixes, repeat full suite only for demonstrated need.
8. Rehearse real committed source offline after reviewed product changes are committed locally: allocate `<check> temp`, initialize an isolated bare test destination there with normal signing/identity, run release CLI from that exact commit and verify
  tree/manifest/installed imports. Preserve source/origin refs; no real distribution ref changes. Fixture evidence and rehearsal are release-engineering evidence, not public-install or portal-acceptance evidence.
9. Independent Claude review covers full diff, red results, brief/full-suite results, malformed-input/ref preservation cases and rehearsal; resolve findings within scope. Check allowed paths, `git diff --check`, leak rules and removed-name search. Only
  remove newly orphaned code within allowed paths; no planned public API/name removal. Retain every lap and limitation here. Local signing/commit and review approval remain separate from release/publication authority.

## Briefs

| Wave | Title | Files |
|---|---|---|
| 1 | Codex marketplace package | `.agents/plugins/marketplace.json`, `codex/scripts/amc_package.py`, `codex/scripts/amc_package_*.py`, `codex/.agents/plugins/marketplace.json`, `codex/plugin.json`, `codex/README.md`, `codex/reference/host-codex.md`, `codex/templates/project-agents.md`, `codex/tests/test_shared_runtime.py`, `codex/tests/test_host_layer.py` |

### Maintainer wording and boundaries

`codex/README.md` documents both install routes, source format, committed-tree release invocation, persistent bare history and owner publication; retains local `amc-local` commands. Proposed root README addition: remote Codex add/install commands above
plus local-clone link. Proposed root AGENTS addition: Codex release builder/destination/history, commit-before-package rule and owner push boundary. Maintainer makes those root edits; no charter change is needed by this companion. Directory submission,
release checkout refresh and publication are not performed here. Any newly required outside-scope edit stops for a scope decision; the user's build request authorizes implementation of this approved brief's companion, while release/publication remains
separate.
