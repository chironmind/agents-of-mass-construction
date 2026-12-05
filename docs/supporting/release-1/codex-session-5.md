---
type: supporting
summary: The prompt for Codex's fifth release-1 session (step 6 of plan.md) - build the Codex package in the release checkout ~/Projects/amc-release, point the amc-local marketplace at it, remove and re-add amc@amc-local, and check that the installed copy's hash is the release's; no tracked file changes and nothing runs in project-p; then a handback note and stop. The maintainer starts this session.
---

# Codex session 5 for release 1: your package from the release

You are Codex, working in `~/Projects/amc` on the branch `dev`. Release 1 is out. PR #234
merged to `main` as the merge commit `f3059783` on 2026-11-21, tagged `release-2026-11-21`.
`~/Projects/amc-release` is a clone of `main` at that commit, which nobody works in. `dev`
was created from it, and `codex/deliverable-plan` is retired.

This is step 6 of `docs/supporting/release-1/plan.md`. Read its "Rules for every step"
first. While you work, no Claude session edits this repository. When you stop, Claude checks
what you did and closes the release (step 7).

## Why

Your edition runs an installed copy, not a checkout, so each release needs its package built
and reinstalled (`AGENTS.md` → "Branches and releases";
`docs/supporting/backlog/codex-handover.md` → "Asked of you", point 1). Read on 2026-11-21
at 19:33 UTC, with Codex CLI 0.167.2:

- **The installed copy** is `~/.codex/plugins/cache/amc-local/amc/0.2.0`, built 2026-11-06.
  Its `amc-package.json` lists 85 files, with the hash
  `15931923cab57e0908ac2c122b68317a3b3a2ac6fe33da8b800fdef2d5d55e4b`.
- **The marketplace:** `~/.codex/config.toml` → `[marketplaces.amc-local]` has `source`
  `~/Projects/amc/codex`, the working checkout.
- **The release checkout** has no `codex/.package/` yet. Its `codex/plugin.json` is still
  version `0.2.0`.

## Scope

Four things, in this order, as `codex/README.md` → "Install locally" says:

1. **Build the package from the release.** In `~/Projects/amc-release`, run
   `python3 codex/scripts/amc_package.py`. Keep the `hash` it prints and its count of files.
2. **Point `amc-local` at the release.** The `source` of `[marketplaces.amc-local]` becomes
   `~/Projects/amc-release/codex`. Use the native
   `codex plugin marketplace` commands if they do it. Otherwise change that one line of
   `~/.codex/config.toml`, and nothing else in the file.
3. **Remove and re-add `amc@amc-local`**, with the native `codex plugin` commands.
4. **Check that the installed copy is the release's.** Both of these equal the hash from 1:
   - the `hash` in the installed `amc-package.json`
   - `python3 <installed root>/scripts/amc_package.py --identity`, which hashes the
     installed bytes (`codex/reference/host-codex.md`)

   `codex plugin list --json` shows `amc@amc-local` installed and enabled.

If a hash differs, or a command fails, stop there and say so in the handback. Do not repair
the install another way.

**Writes outside this repository.** 1 writes `~/Projects/amc-release/codex/.package/`, which
Git ignores there. 2 and 3 write under `~/.codex/`. This repository's permission profile
(`.codex/config.toml`) covers this workspace only.
- If a write is refused, ask the maintainer for the permission in the session.
- If a command has to be typed by the maintainer in their own terminal, give the exact
  command and wait for its output.
- Never work around a refusal.

**Other Codex sessions.** No other Codex session should be using the installed plugin while
you do 3: a run in project-p could lose its files in the middle of a stage. If you can see
one, stop and tell the maintainer.

## Not in scope

- **No change to a tracked file, in either checkout:** nothing under `codex/`, `common/` or
  `claude/`, and none to `docs/BACKLOG.md` or `docs/KNOWN-ISSUES.md`. If the build or the
  install shows a fault in your edition, describe it in the handback. It becomes a backlog
  entry.
- **No Git change in `~/Projects/amc-release`:** no commit, branch, pull or stash. After the
  build, `git -C ~/Projects/amc-release status --short` is still empty and its `HEAD` is
  still `f3059783`.
- **Nothing runs in project-p,** and no `$amc:` command runs in any project. Confirming that
  project-p runs from the release (the handover's point 1.5) is a later step, at the
  maintainer's word.
- `~/Projects/amc/codex/.package/` stays as it is.
- No other edit to `~/.codex/config.toml`.

## Done when

- 1 to 4 hold.
- **All four suites pass** on `dev`, from this repository's root, with `TMPDIR` set to a
  folder outside `/tmp` and outside this repository (for example
  `~/Projects/amc-probes/release-1/codex-session-5/`, removed after):
  - `python3 -m unittest discover -s common/tests`
  - `python3 -m unittest discover -s claude/tests`
  - `python3 -m unittest discover -s codex/tests`
  - `python3 -m unittest discover -s tools`
- `python3 tools/backlog.py check` passes.

## Handback

Write `docs/supporting/release-1/codex-handback-5.md` with:
- every command that was run for 1 to 4, in order, and who ran it (you or the maintainer)
- what the reinstall needed: each permission asked for, each command the maintainer had to
  type, and anything that had to be done twice. The next release follows this record.
- the hash and the count of files from the build, and the two values of 4
- `[marketplaces.amc-local]` as it reads now
- the `amc@amc-local` entry of `codex plugin list --json`
- `git -C ~/Projects/amc-release status --short` and `log -1 --format='%h %d'`
- what a project's next Codex session needs for the new copy to load, if anything
- the four suites' results by count
- anything you did not do, and why, and any fault you found

Commit the handback note on `dev` with `Backlog: B1, B2`. Commits are signed automatically.
Push nothing. Then stop.
