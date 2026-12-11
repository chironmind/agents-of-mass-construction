---
type: supporting
summary: The prompt for Codex's second session of release 5 (plan.md, step 6) - after the release merge, build the Codex package from the merge commit into a bare repository Codex creates at the maintainer's word (codex/.package/release.git), push the branch codex-package at the maintainer's word, try the marketplace install in a CODEX_HOME of its own, reinstall the local copy only at the maintainer's word, and hand back; no change to codex/ sources, no backlog change, nothing pushed from this checkout. The maintainer starts this session.
---

# Codex's session for release 5: your package

You are Codex, working in `~/Projects/amc` on the branch `main`, the work line. Release 5 is
out, and Claude's package is published. This session publishes yours for the first time.

This is step 6 of `docs/supporting/release-5/plan.md`. Read `AGENTS.md`, your guide
(`codex/AGENTS.md`), `codex/README.md` → "Prepare a release package" and "Install locally",
then that plan's "Rules for every step" and "Step 6". While you work, no Claude session
edits this repository. When you stop, Claude checks what you did (step 7).

Where this prompt and `plan.md` differ, this prompt holds. `plan.md` is Claude's record: do
not edit it. Your record of this step is the handback.

## What is true now (read 2026-12-11, after step 5)

- **The release.** The merge commit is `a7a6b30efd286b1a321c21d342b397410fd6a0c4`. On GitHub
  `main` and `release` are both at it, and the signed tag `release-2026-12-11` (tag object
  `6d06fea36d8b1bbb57cbc7cf33f1055ad04c1a23`) names it. Local `main` is ahead of
  `origin/main` by Claude's record commits of steps 4 and 5 only; they are not pushed.
- **Claude's package.** `claude-package` is on GitHub at
  `813c3ccbbb9c5af7829fa636bbfb9be3e79e0727`, and an install from the marketplace worked in
  a config folder of its own, `~/Projects/amc-probes/release-5/claude-config`. Leave that
  folder alone.
- **Your package.** `git ls-remote origin refs/heads/codex-package` prints nothing: the
  branch has never been published. This checkout has no `codex/.package/` folder.
  `codex/plugin.json` is `0.2.0` at the merge commit. `.agents/plugins/marketplace.json`
  (name `amc-codex`), on the public `main`, points at `codex-package`.
- **The release checkout.** `~/Projects/amc-release` is clean, on `release`, at the merge
  commit, which `git describe --tags --exact-match` names `release-2026-12-11`. Its pull is
  not owed.
- **The Codex projects on this machine.** Five projects' guide files name the installed copy
  `~/.codex/plugins/cache/amc-local/amc/0.2.0`. Three of them are on a phase branch, and one
  of those three had a commit in the minute before this was read.
- **Tools.** Codex CLI 0.175.0, Claude Code 2.1.345.

## The steps

Follow `codex/README.md` → "Prepare a release package". Three commands below wait for the
maintainer's word in this session: creating the bare repository, the push, the reinstall.
Ask each on its own, saying first what it does.

1. **The bare repository, at the maintainer's word.** Your README gives creating and
   configuring it to the owner; the plan's decision is that you create it once the
   maintainer has said yes in this session. Show these two commands and ask before you run
   them:

   ```sh
   git init --bare codex/.package/release.git
   git -C codex/.package/release.git remote add origin https://github.com/chironmind/agents-of-mass-construction.git
   ```

   Identity and signing come from the maintainer's global git config; set neither in the
   new repository. Fetch nothing into it: `codex-package` has never been published. If
   `git ls-remote origin refs/heads/codex-package` prints a line when you start, stop: the
   branch exists, and the destination would need its history first.
2. **The build,** from the merge commit by its full id, never a branch name:

   ```sh
   python3 codex/scripts/amc_package_release.py --from a7a6b30efd286b1a321c21d342b397410fd6a0c4 --destination codex/.package/release.git
   ```

   Check the package commit before anything is pushed: it is signed, it has no parent, and
   its tree is what your README says a package holds (the runtime, the shared files under
   `common/`, the MIT notice, the owner's icon, the hash manifest; no tests, caches,
   symlinks or submodules), with the manifest's version `0.2.0`.
3. **The leak check, then the push at the maintainer's word.** `bash tools/leak-check.sh`
   must print 0 hits with the private list read ("run-time names: read"); otherwise stop.
   Then ask, and at the maintainer's yes:

   ```sh
   git -C codex/.package/release.git push origin codex-package
   ```

   Never a forced push, never a tag. Nothing is pushed from this checkout.
4. **A trial install** in a `CODEX_HOME` of its own, `~/Projects/amc-probes/release-5/codex-home`:

   ```sh
   codex plugin marketplace add chironmind/agents-of-mass-construction
   codex plugin add amc@amc-codex
   codex plugin list --json
   ```

   The list shows `amc@amc-codex` at `0.2.0`, and the installed copy's files are the package
   commit's files, `common/` included. The maintainer's own `~/.codex` is not touched by the
   trial. If that folder cannot be used for a reason that is not the package (a login, say),
   stop and ask; never fall back to `~/.codex`. If the install fails because of the package,
   stop and record it: no second push to mend it in this session. The texts of step 7 then
   wait, and the maintainer decides.
5. **The local reinstall of `amc@amc-local`, only at the maintainer's word.** It is the
   guide's existing step (`AGENTS.md` → "Branches and releases": the Codex edition rebuilds
   its package in the release checkout and reinstalls it; `codex/README.md` → "Install
   locally"). It replaces `~/.codex/plugins/cache/amc-local/amc/0.2.0` in place, the copy
   five projects point at, three of them mid-deliverable. Before you ask:
   - read again that the release checkout is at the tag
     (`git -C ~/Projects/amc-release describe --tags --exact-match` prints
     `release-2026-12-11`); if it is not, the reinstall would install an older release
     again, so it is not offered
   - read again which Codex projects are on a phase branch and which are running: their
     guide files, each one's branch and last commit time, and the running Codex processes
     with their folders. A list of processes alone misses a paused run; the guide files
     alone miss a session started from another copy
   - say both in the question, in counts. A "not yet" is recorded as owed in the handback.
6. **The handback,** `docs/supporting/release-5/codex-handback-2.md`, committed on `main`.

## Permissions

This repository's permission profile for Codex (`.codex/config.toml`) covers the workspace
only: it allows the writes under `codex/.package/`, but not the network (the marketplace
add, the install, the push) nor writes under `~/Projects/amc-probes/` and `~/.codex/`. For
each such command Codex asks you for the permission in the session, scoped to that command;
or it gives you the exact command to type in your own terminal and waits for its output.
The trial keeps its own `CODEX_HOME` either way, and a refusal is never worked around.

The reinstall's build runs in `~/Projects/amc-release`, which is outside the workspace too:
the same holds for it.

## Not in scope

- No change to any file under `codex/` that git tracks, so there is no plan or
  implementation of yours to send for review. A fault you find in the builder, the README
  or the package goes in the handback and becomes a backlog entry; do not mend it here.
- `codex/plugin.json` keeps version `0.2.0` (the maintainer: "Keep both (Recommended)").
- No change to `README.md` or `AGENTS.md` at the repo root (their new lines are step 7,
  Claude's, shown to the maintainer first), `.agents/plugins/marketplace.json`, `common/`,
  `claude/`, `tools/`, `docs/ROADMAP.md` or `docs/supporting/release-5/plan.md`.
- `docs/BACKLOG.md` is not edited: B134 stays open until step 7, where Claude removes it.
- No change to the `claude-package` branch, the tag, `main` or `release` on GitHub.
- No project name, home path or user name in the handback, a question or a commit: this
  repository is public. Projects are given in counts; a file outside the repository as `~/…`.
- A dated observation (what a Codex CLI version did) goes in the handback, never in a text
  under `codex/`.
- Nothing under `/tmp`: a temporary folder comes from
  `python3 common/scripts/amc_check.py temp --label release-5`.

## Done when

- At the start `git status --porcelain` was empty, `git branch --show-current` printed
  `main`, `git rev-parse HEAD` is recorded as `<start>`, and
  `git merge-base --is-ancestor a7a6b30efd286b1a321c21d342b397410fd6a0c4 HEAD` exited 0.
- `git -C codex/.package/release.git rev-parse --is-bare-repository` prints `true`, and
  `git -C codex/.package/release.git remote get-url origin` prints the URL above.
- The builder exited 0; its two output lines are in the handback.
  `git -C codex/.package/release.git rev-parse refs/heads/codex-package` is recorded as
  `<package>`, and `git -C codex/.package/release.git log -1 --format='%H %G? [%P]' codex-package`
  prints `<package> G []`.
- After the build, this checkout is as it was: `git status --porcelain` is empty,
  `git rev-parse HEAD` is `<start>`, and `git for-each-ref` prints what it printed before
  the build.
- After the push, `git ls-remote origin refs/heads/codex-package` prints `<package>`, and
  `git ls-remote origin refs/heads/main` still prints
  `a7a6b30efd286b1a321c21d342b397410fd6a0c4`.
- The three trial commands exited 0, and the list's `amc@amc-codex` entry is in the
  handback with its home path written as `~/…`.
- The reinstall ran at the maintainer's word, with its commands and their result lines in
  the handback; or it is recorded as owed, with the maintainer's answer.
- `python3 tools/backlog.py check` passes, `bash tools/leak-check.sh` gives 0 hits,
  `git diff --stat <start>..HEAD` names only `docs/supporting/release-5/codex-handback-2.md`
  (and a record folder of your own, if your guide asks for one), and `git status --porcelain`
  is empty.

Stop and say so in the handback if one of these cannot be met. Do not work around it.

## Handback

Write `docs/supporting/release-5/codex-handback-2.md` (`type: supporting`) with:
- `<start>`, and each commit you made on `main`
- the maintainer's answer to each of the three questions, word for word
- the package commit `<package>`, its signature result, that it has no parent, and its
  tree: the top level, the file count, the manifest's version, and each thing your README
  says a package holds or leaves out, checked
- the leak check's result line, read before the push
- the push's output and the `git ls-remote` lines after it
- the trial install: each command with its exit code and result, the Codex CLI version, the
  installed version, and how you checked the installed files against `<package>` and that
  `~/.codex` was not touched
- the reinstall: done, with its result; or owed, and why
- the output of each "Done when" command
- anything you did not do, and why; any fault you found; what is still owed and whose it is

Commit it on `main` with a `Backlog: B134` line. Commits are signed automatically. Push
nothing from this checkout. Then stop: the handback committed and a clean tree are what
tell Claude you have finished.
