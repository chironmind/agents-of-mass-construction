---
type: supporting
summary: The prompt for Codex's package session at release 3 (plan.md, step 5) - only once the four projects that were part-way under release 2 on the installed package have finished, by the maintainer's decision of 2026-12-01; then build the Codex package in the release checkout ~/Projects/amc-release at release 3, remove and re-add amc@amc-local, and check that the installed copy's hash is the build's; no tracked file changes but the handback; then a handback note on main and stop. The maintainer starts this session.
---

# Codex's session for release 3: your package from the release

You are Codex, working in `~/Projects/amc` on the branch `main`, the work line. Release 3 is
out. PR #236 merged `main` into `release` as the merge commit `05923abb` on 2026-12-01 at
00:54 UTC, tagged `release-2026-12-01`. `~/Projects/amc-release` is on `release` at that
commit, and nobody works in it. `main` holds the same commit, and the records committed
after it.

This is step 5 of `docs/supporting/release-3/plan.md`. Read `AGENTS.md`, your guide
(`codex/AGENTS.md`), then that plan's "Rules for every step" and "Step 5", and "What
breaks" in `docs/supporting/release-3/pr.md`. While you work, no Claude session edits this
repository. When you stop, Claude checks what you did and closes the release (the plan's
step 6).

Where this prompt and `plan.md` differ, this prompt holds. `plan.md` is Claude's record: do
not edit it. Your record of this step is the handback.

## Why

Your edition runs an installed copy, not a checkout, so each release needs its package built
and reinstalled (`AGENTS.md` → "Branches and releases"). Release 3 changes most of the files
your package holds, under `common/` and `codex/`. Read on 2026-12-01 at about 01:00 UTC,
with Codex CLI 0.172.0:

- **The installed copy** is `~/.codex/plugins/cache/amc-local/amc/0.2.0`, release 2's. Its
  `amc-package.json` lists 97 files with the hash
  `a57c28b185245bdd3dafb44ccb98cc4f49d4f7bb2c16984b4528cdf0a13a3b7c`.
- **The marketplace:** `~/.codex/config.toml` → `[marketplaces.amc-local]` has `source_type`
  `local` and `source` `~/Projects/amc-release/codex`. It needs no change.
- **The release checkout** is clean on `release` at `05923abb`. Its `codex/.package/` is
  release 2's build (the same 97 files and hash), which Git ignores there.
- **The version** in `codex/plugin.json` is still `0.2.0` at release 3, so the reinstall
  replaces the installed copy in the same folder.
- **Claude's prediction of the build,** not yours: `amc_package.manifest()`, imported from
  the release checkout's `codex/scripts/` with nothing written, gave 97 files and the hash
  `8e5b02ba5124013141089f1f8d2a90cc8096750167a01f2a0e2bc8f7df4cb768`. Against the installed
  copy: 77 files changed, 15 unchanged, 5 added (`common/reference/stage-documents.md`,
  `reference/host-approval.md`, `reference/host-review.md`,
  `scripts/amc_codex_review_policy.py`, `scripts/amc_review_records.py`) and 5 removed
  (`common/reference/readiness.md`, `common/scripts/amc_readiness.py`,
  `common/scripts/amc_review_policy.py`, `demo/permissions.toml`,
  `scripts/amc_policy_adoption.py`).

## The projects on the installed copy

Five projects name the installed copy in their `AGENTS.md` (read 2026-12-01):
`~/Projects/project-v`, `~/Projects/project-p`, `~/Projects/project-af`,
`~/Projects/project-ag` and `~/Projects/project-ah`. Four of them had a
deliverable part-way under release 2, each on a phase branch with a Codex session open:

| Project | Branch | Last commit |
|---|---|---|
| project-af | `amc/d0001/phase-1` | 2026-11-29, "amc: record review budget preflight (RULE-18)" |
| project-ag | `amc/phase-1` | 2026-11-29, "wip: build phase 1: wave 10 usage stop with checker decision pending" |
| project-ah | `amc/d0001/phase-2` | 2026-11-30, "wip: build phase 2: save Miner study at Codex usage stop" |
| project-v | `amc/phase-2` | 2026-11-30, "Check what draws the eye before detailing a Blender asset" |

project-p was on `main`, its phase 1 merged on 2026-11-11.

The reinstall replaces the copy all five load, in place. Release 3 says a deliverable
part-way under release 2 is finished with release 2 (`pr.md` → "What breaks"). The
maintainer decided on 2026-12-01 (`plan.md` → "The interview, word for word", batch 5):
"Hold until they finish". So the reinstall waits until none of the five has a deliverable
part-way.

## Scope

Four things, in this order, as `codex/README.md` → "Install locally" and your record of
release 2 say (`docs/supporting/amc-builds-amc/codex-handback-release-2.md` → "Reinstall
record").

0. **Check that the reinstall may run.** Change nothing in any project for this.
   - `~/Projects/amc-release` is clean on `release` at `05923abb`, tagged
     `release-2026-12-01`, and the installed `amc-package.json` still has release 2's hash
     above.
   - List every project under `~/Projects` whose `AGENTS.md` names
     `~/.codex/plugins/cache/amc-local/amc/`: the five above, and any added since. For each,
     say from its own records whether a deliverable is part-way: its branch, its last
     commit, and its state as its `AGENTS.md` says to print it (`status --compact`, with
     `PYTHONDONTWRITEBYTECODE=1`).
   - No other Codex session is using the installed copy, as you checked at release 2.

   If any project has a deliverable part-way, or another session is using the copy, stop
   before 1 and say which in the handback.
1. **Build the package from the release.** In `~/Projects/amc-release`, run
   `PYTHONDONTWRITEBYTECODE=1 python3 codex/scripts/amc_package.py`. Keep the `hash` it
   prints and its count of files. Both should equal Claude's prediction above.
2. **Remove and re-add `amc@amc-local`**, with the native `codex plugin` commands.
3. **Check that the installed copy is the release's.** Both of these equal the hash from 1:
   - the `hash` in the installed `amc-package.json`
   - `PYTHONDONTWRITEBYTECODE=1 python3 <installed root>/scripts/amc_package.py --identity`,
     which hashes the installed bytes (`codex/reference/host-codex.md`)

   `codex plugin list --json` shows `amc@amc-local` installed and enabled.

Stop there and say so in the handback in these cases. Do not repair the install another way:
- a command fails
- the build's hash is still release 2's, or differs from Claude's prediction
- a hash differs in 3

**Writes outside this repository.** 1 writes `~/Projects/amc-release/codex/.package/`, which
Git ignores there. 2 writes under `~/.codex/`. This repository's permission profile
(`.codex/config.toml`) covers this workspace only.
- If a write is refused, ask the maintainer for the permission in the session.
- If a command has to be typed by the maintainer in their own terminal, give the exact
  command and wait for its output.
- Never work around a refusal.

## Not in scope

- **No change to a tracked file, in any checkout,** apart from the handback note: nothing
  under `codex/`, `common/` or `claude/`, and none to `docs/BACKLOG.md`,
  `docs/KNOWN-ISSUES.md` or `docs/supporting/release-3/plan.md`. If the build or the
  install shows a fault in your edition, describe it in the handback. It becomes a backlog
  entry.
- **No Git change in `~/Projects/amc-release`:** no commit, branch, pull or stash. After the
  build, `git -C ~/Projects/amc-release status --short` is still empty and its `HEAD` is
  still `05923abb`.
- **Nothing changes in the five projects,** and no `$amc:` command runs in any project.
  Moving a project to release 3's layout is not this session.
- `~/Projects/amc/codex/.package/` stays as it is.
- No edit to `~/.codex/config.toml`.
- Push nothing.

## Done when

- 0 to 3 hold.
- `git branch --show-current` prints `main`, and the handback is committed there.
- `python3 tools/backlog.py check` passes, and `git status --porcelain` is empty. The
  suites are not asked for: the handback note is the only tracked change, and no test reads
  it. Claude runs the four suites in step 6.

## Handback

Write `docs/supporting/release-3/codex-handback-2.md` (`type: supporting`) with:
- every command that was run for 0 to 3, in order, and who ran it (you or the maintainer)
- for each project of 0: its branch, last commit and whether a deliverable is part-way
- what differed from release 2's reinstall record, if anything
- the hash and the count of files from the build, and the two values of 3
- `[marketplaces.amc-local]` as it reads now
- the `amc@amc-local` entry of `codex plugin list --json`
- `git -C ~/Projects/amc-release status --short` and `log -1 --format='%h %d'`
- what a project's next Codex session needs for the new copy to load, and what release 3's
  "What breaks" asks of a project before its next run
- anything you did not do, and why, and any fault you found

Commit the handback note on `main` with a `Backlog: B62` line. Commits are signed
automatically. Push nothing. Then stop.
