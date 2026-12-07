---
type: brief
summary: Builds tools/release_package.py (git plumbing; commits the Claude edition plus common/ to local branch claude-package, never pushes) and its offline tests, incl. a real-content run that passes claude plugin validate --profile directory.
phase: 3
wave: 2
model: opus
effort: high
depends_on: [wave-1/plugin-manifest-readme, wave-1/marketplace-file]
files: [tools/release_package.py, tools/test_release_package.py]
test: "cd tools && python3 -m unittest test_release_package.ReleasePackageTests"
status: approved
---

# release-script

## Task

Create `tools/release_package.py` and `tools/test_release_package.py`: the release script that
builds the package branch, and tests proving it on local bare repos plus one run on the real
tracked content. Nothing else changes (install texts and `AGENTS.md` are `wave-2/install-route-texts`).

## Context

Plan: `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md` → `### The package and its
branch`, `### Tests that prove it` (rows 2, 3), `### Lookups` (2, 4, 8), `## Waves` (wave 2). Risk
report: `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/risks.md` → `## 4. Missing tools`
(medium: identity). Glossary: `docs/GLOSSARY.md` "release script", "package branch".

**Stop and report** if `claude --version` is not 2.1.337 (the plan's expected validator outputs are
for that version), or `git` or `python3` is missing. Standard library only.

### The script (`tools/release_package.py`)

- CLI: `python3 tools/release_package.py --from <ref>`, run in the repo it is run in (a bare clone
  included: use `git rev-parse --git-dir`, no work tree needed). Constant `BRANCH = "claude-package"`
  (equal to the marketplace file's `ref`, plan row 2). Prints to stdout: line 1 the new commit's full
  sha, line 2 `git push origin claude-package`. It never pushes, fetches or tags. `--from` missing, unresolvable,
  or a source with no `claude/` → non-zero exit, a message on stderr, no ref written.
- Tree: read `git ls-tree -r -z <from>` (the commit's tree, never the working tree). Keep every entry
  under `claude/` at the package root (`claude/x` → `x`) and under `common/` as `common/…`
  (`common/x` → `common/x`), except paths under `claude/tests/` and `common/tests/`; add `LICENSE`
  from the source's root. Nothing else (root `README.md`, `codex/`, `docs/`, `tools/` stay out).
  The package's `README.md` is therefore `claude/README.md`. Modes kept (`100644`, `100755`); no
  guard code for `120000`/`160000` (none exist, lookup 5).
- One rewrite: in files named `SKILL.md` directly under `skills/<name>/` only, every
  `${CLAUDE_PLUGIN_ROOT}/../common` becomes `${CLAUDE_PLUGIN_ROOT}/common` (8 files now:
  `claude/skills/*/SKILL.md`; the lines vary by file, within 7-14, e.g. `claude/skills/intake/SKILL.md:8,13,14`).
  Every other blob is reused by sha, byte-identical (also `claude/reference/host-claude.md:12`, which
  keeps `../common`).
- Commit by plumbing: `hash-object -w --stdin` for rewritten blobs; `GIT_INDEX_FILE` a temp file inside
  the git dir, `update-index --index-info`, `write-tree`, removed in a `finally`; `commit-tree` with
  `-p <tip of refs/heads/claude-package>` when it exists (none → root commit); `-S` added when
  `git config --bool commit.gpgsign` prints `true` (lookup 4: `commit-tree` does not sign by config);
  message exactly `package: <from> <full source sha>` (`<from>` as given); then
  `update-ref refs/heads/claude-package <new> <old tip, or "" when none>`.
- Identity is whatever git resolves from the repo's config. When `commit-tree` exits non-zero (no
  identity, signing fails) the script exits non-zero, prints git's stderr, and writes no ref (lookup 8:
  `*** Please tell me who you are.`, `fatal: no email was given and auto-detection is disabled`).
- No version check, no other options (plan → `### Not in this phase`).

### Wave-1 files the real-content test reads (merged before this brief)

`claude/.claude-plugin/plugin.json` (`author`), `claude/README.md` (40 words or more, install line),
`claude/.claude-plugin/icon.png`, `.claude-plugin/marketplace.json` (`source.ref` `claude-package`),
`LICENSE`, root `README.md`. Tests read them from the working tree's tracked files.

### Test file layout

Follow `tools/test_backlog.py:1-12` and `tools/test_leak_grep.py`: module docstring, `unittest`,
script path `Path(__file__).resolve().parent / "release_package.py"` run with `sys.executable`; run by
`python3 -m unittest discover -s tools` (CI step "Tools tests", `.github/workflows/ci.yml:37-38`), with
`TMPDIR` set by the build stage to the project's temp folder (use `tempfile`; no `rm`, no `/tmp`).
Fixture repos as `claude/tests/test_usage.py:51-62` makes them: `git init -q -b main`, repo-local
`user.name`, `user.email`, `commit.gpgsign false`; nothing parses porcelain or relies on
`init.defaultBranch`.

**Every script run** (here and in the real-content test) gets an env built from `os.environ` with
`HOME` an empty folder inside the test's temp folder, `GIT_CONFIG_GLOBAL=/dev/null`,
`GIT_CONFIG_NOSYSTEM=1`, `LC_ALL=C`, and `EMAIL`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*` removed, so the
identity can only come from the repo (risk report → `## 4. Missing tools`; CI's runner has no global
identity). Other git calls in tests may use the plain env.

**Fixture A** (source repo): `claude/skills/s/SKILL.md` with `Common root: ${CLAUDE_PLUGIN_ROOT}/../common`
and a body line `${CLAUDE_PLUGIN_ROOT}/../common/reference/x.md`; `claude/reference/r.md` mentioning
`../common` (must not change); `claude/README.md`; `claude/.claude-plugin/plugin.json`;
`claude/scripts/run.sh` mode `100755`; `claude/tests/t.py`; `common/reference/x.md`; `common/tests/t.py`;
`LICENSE`; `README.md`; `codex/c.txt`; `docs/d.md`. Committed on `main`. Bare clone of it
(`git clone --bare`), repo-local `user.name`/`user.email`/`commit.gpgsign false` set in the bare clone
(a bare clone copies none, lookup 8), plus `origin` (the clone already has it) repointed with `git remote set-url origin <path>` to a second
`git init --bare` repo.

### Tests (each fails before the build: the script file does not exist, so every script run errors)

Expected values are written out by hand from the plan, not from the script's output.

1. **Tree**: after `--from main`, `git ls-tree -r --name-only claude-package` equals the hand-written
   list: `.claude-plugin/plugin.json`, `README.md`, `reference/r.md`, `scripts/run.sh`, `skills/s/SKILL.md`,
   `common/reference/x.md`, `LICENSE`. Tests files, root `README.md`, `codex/`, `docs/` absent.
2. **Modes**: `scripts/run.sh` is `100755`, all others `100644`; no `120000` or `160000` entry.
3. **Rewrite only**: the package's `skills/s/SKILL.md` equals the source's with every
   `${CLAUDE_PLUGIN_ROOT}/../common` replaced by `${CLAUDE_PLUGIN_ROOT}/common` and nothing else; every
   other package blob equals its source blob byte for byte (`reference/r.md` keeps `../common`).
4. **Root then child**: first run → `git rev-list --parents` shows a root commit (no parent); a source
   change (committed in the source repo, pushed to the bare clone's `main` by path) and a second run → a commit whose one parent is the first; the branch tip is the second;
   the printed first line is that commit's sha and the push line is
   `git push origin claude-package`.
5. **Message**: `git log -1 --format=%s` is `package: main <full sha of main>`; with `--from <that
   sha>` it is `package: <sha> <sha>`.
6. **`origin` untouched**: `git for-each-ref` in the second bare repo is identical (empty) before and
   after; the bare clone gains only `refs/heads/claude-package` and no `refs/remotes`, no tag.
7. **Signing fails**: with `commit.gpgsign=true` and `gpg.program=false` set in the bare clone the
   script exits non-zero and `refs/heads/claude-package` is unchanged (absent on a first run; equal
   to the old tip on a second).
8. **No identity**: a bare clone without `user.name`/`user.email`, with repo-local
   `user.useConfigOnly=true` (lookup 8: 128 on any host): non-zero exit, stderr contains
   `auto-detection is disabled`, `git for-each-ref` lists no `claude-package`.
9. **Real content**: copy the working tree's tracked `claude/`, `common/`, `README.md`, `LICENSE`
   (from `git ls-files` at the repo root, `git ls-files -z`) into a fresh fixture repo, commit, bare
   clone, set the same repo-local identity, run the script; `git clone --branch claude-package
   <bare> <temp>/pkg`; then in that clone (its own `.git` is the repo root the validator reads,
   lookup 2):
   - `claude plugin validate <pkg> --profile directory --json` exits 0; manifest errors and warnings
     empty, advice empty, `directory.findings` empty (the icon is present, lookup 7), `directory.notes`
     empty; `provides.skills` 8 and `provides.agents` 6 (hand-counted from `claude/skills/*` and
     `claude/agents/*`). Read the JSON shape with one run; the key paths are lookup 2's.
   - `claude plugin validate <pkg> --profile directory --strict` exits 0.
   - package tree has no `120000`/`160000` entry, no path under `tests/`, and `README.md` equals the
     tracked `claude/README.md`; the SKILL files hold no `/../common`.
   - `python3 <pkg>/common/scripts/amc_check.py --host <pkg> settings --raw`, run from the clone,
     exits 0 (lookup 2).
   - the branch the script made equals `source.ref` in the tracked `.claude-plugin/marketplace.json`.
   `claude` must be on `PATH`; no network (the validator ran offline, risk report → `## 2`). If the
   validator cannot run in the sandbox (it may write under Claude Code's own folder), report it, do
   not skip the test.

## Tests that pin this behaviour

none. `git grep` for `release_package`, `claude-package`, `SKILL.md` rewrites in `tools/` and the
suites finds only: `claude/tests/test_host_layer.py:21,85` pins `../common` on main (unchanged here;
the script reads main, never edits it); no test reads `tools/` outside `tools/test_*.py`.

## New names

- `tools/release_package.py`: the release script (`--from <ref>`; builds and commits the package to
  `claude-package`; module constant `BRANCH`).
- `tools/test_release_package.py`: its tests (one class, `ReleasePackageTests`, holding the nine tests above; the `test` command names it, so a
  missing file or class fails).
