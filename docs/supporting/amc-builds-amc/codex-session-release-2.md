---
type: supporting
summary: The prompt for Codex's package session at release 2 (plan.md, design 11, command 8) - build the Codex package in the release checkout ~/Projects/amc-release at release 2, remove and re-add amc@amc-local, and check that the installed copy's hash is the release's; the marketplace already points there; no tracked file changes and nothing runs in project-p; then a handback note and stop. The maintainer starts this session.
---

# Codex's session for release 2: your package from the release

You are Codex, working in `~/Projects/amc` on the branch `main`, the work line. Release 2 is
out. PR #235 merged `main` into `release` as the merge commit `11c7ac85` on 2026-11-22,
tagged `release-2026-11-22`. `~/Projects/amc-release` is on `release` at that commit, and
nobody works in it. `main` holds the same commit, and the records committed after it.

This is command 8 of design 11 in `docs/supporting/amc-builds-amc/plan.md`. Read its "Rules
for every step" first, then `docs/supporting/amc-builds-amc/codex-handover.md`, which says
what the release changed; its section 9 is this session. While you work, no Claude session
edits this repository. When you stop, Claude checks what you did and closes the release
(the plan's step 6).

## Why

Your edition runs an installed copy, not a checkout, so each release needs its package built
and reinstalled (`AGENTS.md` → "Branches and releases"). Release 2 changes two files your
package holds, `common/CHARTER.md` (RULE-25) and `common/reference/stage-common.md` (the
size check's line), and nothing under `codex/`. Read on 2026-11-22 at 11:30 UTC, with Codex
CLI 0.167.2:

- **The installed copy** is `~/.codex/plugins/cache/amc-local/amc/0.2.0`, release 1's. Its
  `amc-package.json` lists 97 files, both changed files among them, with the hash
  `136d96e82071923aac386ea82fe7360df61c0e681a121de4f19bcce21bb21c1f`.
- **The marketplace:** `~/.codex/config.toml` → `[marketplaces.amc-local]` already has
  `source` `~/Projects/amc-release/codex`. It needs no change.
- **The release checkout** is clean on `release` at `11c7ac85`. Its `codex/.package/` is
  release 1's build, which Git ignores there.

## Scope

Three things, in this order, as `codex/README.md` → "Install locally" and your own record
of release 1 say (`docs/supporting/release-1/codex-handback-5.md` → "Reinstall record"):

1. **Build the package from the release.** In `~/Projects/amc-release`, run
   `PYTHONDONTWRITEBYTECODE=1 python3 codex/scripts/amc_package.py`. Keep the `hash` it
   prints and its count of files. Two packaged files changed, so the hash differs from
   release 1's.
2. **Remove and re-add `amc@amc-local`**, with the native `codex plugin` commands.
3. **Check that the installed copy is the release's.** Both of these equal the hash from 1:
   - the `hash` in the installed `amc-package.json`
   - `python3 <installed root>/scripts/amc_package.py --identity`, which hashes the
     installed bytes (`codex/reference/host-codex.md`)

   `codex plugin list --json` shows `amc@amc-local` installed and enabled.

Stop there and say so in the handback if a command fails, if a hash differs in 3, or if the
build's hash is still release 1's. Do not repair the install another way.

**Writes outside this repository.** 1 writes `~/Projects/amc-release/codex/.package/`, which
Git ignores there. 2 writes under `~/.codex/`. This repository's permission profile
(`.codex/config.toml`) covers this workspace only.
- If a write is refused, ask the maintainer for the permission in the session.
- If a command has to be typed by the maintainer in their own terminal, give the exact
  command and wait for its output.
- Never work around a refusal.

**Other Codex sessions.** No other Codex session should be using the installed plugin while
you do 2: a run in project-p could lose its files in the middle of a stage. If you can see
one, stop and tell the maintainer.

## Not in scope

- **No change to a tracked file, in either checkout,** apart from the handback note: nothing
  under `codex/`, `common/` or `claude/`, and none to `docs/BACKLOG.md` or
  `docs/KNOWN-ISSUES.md`. What the handover note leaves to you (your guide's line on where
  records go, anything your guide or README should say about the switch) is your own plan,
  at the maintainer's word, not this session. If the build or the install shows a fault in
  your edition, describe it in the handback. It becomes a backlog entry.
- **No Git change in `~/Projects/amc-release`:** no commit, branch, pull or stash. After the
  build, `git -C ~/Projects/amc-release status --short` is still empty and its `HEAD` is
  still `11c7ac85`.
- **Nothing runs in project-p,** and no `$amc:` command runs in any project.
- `~/Projects/amc/codex/.package/` stays as it is.
- No edit to `~/.codex/config.toml`.

## Done when

- 1 to 3 hold.
- `python3 tools/backlog.py check` passes. The suites are not asked for: the handback note
  is the only tracked change, and no test reads it.

## Handback

Write `docs/supporting/amc-builds-amc/codex-handback-release-2.md` with:
- every command that was run for 1 to 3, in order, and who ran it (you or the maintainer)
- what differed from release 1's reinstall record, if anything
- the hash and the count of files from the build, and the two values of 3
- `[marketplaces.amc-local]` as it reads now
- the `amc@amc-local` entry of `codex plugin list --json`
- `git -C ~/Projects/amc-release status --short` and `log -1 --format='%h %d'`
- what a project's next Codex session needs for the new copy to load, if anything
- anything you did not do, and why, and any fault you found

Commit the handback note on `main` with `Backlog: B8`. Commits are signed automatically.
Push nothing. Then stop.
