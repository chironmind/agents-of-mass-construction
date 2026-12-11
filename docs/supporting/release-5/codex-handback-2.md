---
type: supporting
summary: Release 5 step 6 publishes the first signed Codex package and verifies the public marketplace install.
---

# Release 5 · Codex package handback

On 2026-12-11, Codex published `amc@amc-codex` version `0.2.0` at
`c5cecd178259dc4a1e870337189834dc97d786e2`. All 101 installed package files match that commit.

## Start and destination

The [session handoff](codex-session-2.md) authorizes step 6. The source checks returned:

```text
git status --porcelain                                  (empty)
git branch --show-current                               main
git rev-parse HEAD                                      19873f384f32a8dcf3f469b80d4b1b2113b31cd4
git merge-base --is-ancestor a7a6b30efd286b1a321c21d342b397410fd6a0c4 HEAD    exit 0
git ls-remote origin refs/heads/codex-package           (empty, exit 0)
```

The maintainer answered **“Create the bare repository”**. Both commands exited 0:

```sh
git init --bare codex/.package/release.git
git -C codex/.package/release.git remote add origin https://github.com/chironmind/agents-of-mass-construction.git
```

In that destination, `git rev-parse --is-bare-repository` printed `true` and
`git remote get-url origin` printed `https://github.com/chironmind/agents-of-mass-construction.git`.
It inherited the normal identity and signing settings. There was no fetch.

## Signed package

```sh
python3 codex/scripts/amc_package_release.py --from a7a6b30efd286b1a321c21d342b397410fd6a0c4 --destination codex/.package/release.git
```

The sandbox denied access to the signing agent on the first attempt (exit 1). The same build
with host signing access exited 0 and printed:

```text
{"commit": "c5cecd178259dc4a1e870337189834dc97d786e2", "source": "a7a6b30efd286b1a321c21d342b397410fd6a0c4", "tree": "87a4d53814d561afe98c249723f93a900eb9f3b7"}
Owner publication from destination: git push origin codex-package
```

In the destination, `git rev-parse refs/heads/codex-package` printed
`c5cecd178259dc4a1e870337189834dc97d786e2`.
`git log -1 --format='%H %G? [%P]' codex-package` printed:

```text
c5cecd178259dc4a1e870337189834dc97d786e2 G []
```

The signature verified and the commit has no parent. Its top level is:

```text
AGENTS.md    CHARTER.md        GLOSSARY.md   LICENSE       PROPOSALS.md  README.md
agents/      amc-package.json  assets/       codex-defaults.json        common/
defaults.json  origin.json    plugin.json   reference/    scripts/     skills/    templates/
```

- Compared the package paths, Git blob IDs and modes to the release commit. The 100 inputs
  included the host runtime, 31 shared files under `common/`, the MIT `LICENSE` and the
  owner's PNG icon at `assets/amc.png`. The logo and composer icon both resolve to that PNG.
- The generated `amc-package.json` is file 101. All 100 SHA-256 values and the format-1
  aggregate digest recomputed correctly. The digest is
  `dc72f6572d031d6d1fd2633c84cd5fac7972e8a7a52ab73c5cc5dce469f94c43`.
  The plugin manifest `plugin.json` gives version `0.2.0`.
- Every package entry is a regular Git blob of mode `100644` or `100755`. The tree contains
  no tests, caches, symlinks or submodules.
- After the build, `git status --porcelain` was empty and `git rev-parse HEAD` printed
  `19873f384f32a8dcf3f469b80d4b1b2113b31cd4`. The complete `git for-each-ref` output
  matched byte for byte before and after (11 lines, SHA-256
  `df7837bbfd818e73161d01a9f1bbf67fdcfa46a100a33fd3d51bf683f09614be`).

## Publication

Before the push, `bash tools/leak-check.sh` exited 0:

```text
leak check: 0 hits; run-time names: read
```

The maintainer answered **“Push codex-package”**.
`git -C codex/.package/release.git push origin codex-package` exited 0:

```text
remote:
remote: Create a pull request for 'codex-package' on GitHub by visiting:
remote:      https://github.com/chironmind/agents-of-mass-construction/pull/new/codex-package
remote:
To https://github.com/chironmind/agents-of-mass-construction.git
 * [new branch]      codex-package -> codex-package
```

`git ls-remote origin refs/heads/codex-package refs/heads/main` then returned:

```text
c5cecd178259dc4a1e870337189834dc97d786e2	refs/heads/codex-package
a7a6b30efd286b1a321c21d342b397410fd6a0c4	refs/heads/main
```

## Isolated marketplace trial

Codex CLI `0.175.0`, 2026-12-11. The trial created a fresh
`~/Projects/amc-probes/release-5/codex-home` and set `CODEX_HOME` to it for all three
commands. `TMPDIR` pointed to the repository temporary directory issued by
`python3 common/scripts/amc_check.py temp --label release-5`.

| Command | Exit | Result |
| --- | --- | --- |
| `codex plugin marketplace add chironmind/agents-of-mass-construction` | 0 | Added marketplace `amc-codex` from the public repository. Installed marketplace root was `~/Projects/amc-probes/release-5/codex-home/.tmp/marketplaces/amc-codex`. |
| `codex plugin add amc@amc-codex` | 0 | Added plugin `amc` from marketplace `amc-codex`. Installed plugin root was `~/Projects/amc-probes/release-5/codex-home/plugins/cache/amc-codex/amc/0.2.0`. |
| `codex plugin list --json` | 0 | One installed entry, reproduced below. The available list was empty. |

```json
{
  "pluginId": "amc@amc-codex",
  "name": "amc",
  "marketplaceName": "amc-codex",
  "version": "0.2.0",
  "installed": true,
  "enabled": true,
  "source": {
    "source": "git",
    "url": "https://github.com/chironmind/agents-of-mass-construction.git",
    "ref": "codex-package"
  },
  "marketplaceSource": {
    "sourceType": "git",
    "source": "https://github.com/chironmind/agents-of-mass-construction.git"
  },
  "installPolicy": "AVAILABLE",
  "authPolicy": "ON_INSTALL"
}
```

The installed clone's HEAD equaled the package commit. Hashing the installed bytes as Git
blobs and comparing executable modes against `git ls-tree -rz` matched every package path,
including all 31 under `common/`. Codex retained 30 Git administrative files under `.git/`.
There were zero missing, modified or extra payload files, including ignored files.

To check isolation, the regular `~/.codex/config.toml`, `~/.codex/plugins/` (904 paths)
and `~/.codex/.tmp/marketplaces/` matched their pre-trial snapshots in names, types, modes,
modification times, file contents and symlink targets. Both roots reported by the installer
were inside the trial home. Concurrent sessions' ordinary activity logs were outside this check.

## Shared local installation

Immediately before the decision, `git -C ~/Projects/amc-release describe --tags --exact-match`
printed `release-2026-12-11`. That checkout was clean at
`a7a6b30efd286b1a321c21d342b397410fd6a0c4`. At 11:48 UTC five projects' guides pointed
to the installed local copy. A host process and folder check found one of those five running
Codex. It was on a phase branch and its last commit was at 11:41 UTC. The two other phase
projects had last committed on November 29. The two on main had last committed on November 11
and December 2. The only other repository with a running Codex process was this release session.

The maintainer answered **“Reinstall now”**. Immediately before the rebuild, the release
checkout still reported the tag above. The existing `amc-local` marketplace registration
already pointed to `~/Projects/amc-release/codex`, whose catalog selects `./.package/amc`.
The reinstall reused that registration.

| Command | Exit | Result |
| --- | --- | --- |
| `python3 codex/scripts/amc_package.py` from `~/Projects/amc-release` | 0 | Rebuilt `~/Projects/amc-release/codex/.package/amc`. The JSON result reported format 1, 100 file hashes and digest `dc72f6572d031d6d1fd2633c84cd5fac7972e8a7a52ab73c5cc5dce469f94c43`. |
| `codex plugin remove amc@amc-local` | 0 | Removed plugin `amc` from marketplace `amc-local`. |
| `codex plugin add amc@amc-local` | 0 | Added plugin `amc` from marketplace `amc-local`. Installed plugin root was `~/.codex/plugins/cache/amc-local/amc/0.2.0`. |
| `codex plugin list --json` | 0 | The `amc@amc-local` entry reported version `0.2.0`, installed and enabled. |

Before replacing the cache, all 101 files in the rebuilt bundle matched the published
commit by path, Git blob ID and executable mode. Repeating that comparison on the regular
installed cache also found 101 matches, including 31 files in `common/`, with no missing
or extra paths. The release checkout remained clean. The local reinstall is complete.

## Handback and checks

This handback is the session's only commit on local `main`. Its subject is
`Record release 5 Codex package publication and install checks` and its parent is the
starting commit above. To obtain its full ID from any later checkout containing it, run
`git log --diff-filter=A --format=%H -- docs/supporting/release-5/codex-handback-2.md`.

```text
python3 tools/backlog.py check
97 entries, 0 errors

bash tools/leak-check.sh
leak check: 0 hits; run-time names: read

git diff --stat 19873f384f32a8dcf3f469b80d4b1b2113b31cd4..HEAD
 docs/supporting/release-5/codex-handback-2.md | 202 ++++++++++++++++++++++++++
 1 file changed, 202 insertions(+)

git status --porcelain
(empty)
```

The diff stat above is the staged preview for comparison after commit. Closing checks are the
actual diff stat, signed commit, clean status and a fresh leak check of the committed record.
Only the bare destination pushed. B134 is open for Claude's step 7, which starts with checking
this handback. The package build and marketplace trial found no package fault.
