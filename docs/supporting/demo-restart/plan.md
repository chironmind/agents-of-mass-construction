---
type: plan
summary: A reusable demo-restart script (demo/restart.py) that archives a finished AMC run in the demo repo and starts it fresh, plus the kept rough-idea file and /amc:intake reading it - then used for run 1.
status: approved
---

# Demo restart script (v1.2 step 11, made reusable)

## Context

v1.2 is merged (PR #226). Its plan's step 11 restarts the demo repo (`~/Projects/project-t`,
RULE-26) for demo run 2: tag run 1, rename its branches, archive it, start fresh history,
remove leftovers. Step 11 was written as hand-run commands for run 1 only. In run 1's
feedback the maintainer asked that "for every new test of AMC we need to delete everything to
start fresh and then compare what was produced from one run to the other", with "the prompt
in a file so that it is always the same thing". Asked how to do step 11, the maintainer chose
"Reusable script (Recommended)": one script, dry run by default, that repeats step 11
identically for run N, keeping the prompt file out of its reach.

Facts checked 2026-11-02 (read-only):
- project-t is local only (no remote), on `main` at `5e21a71` (tip 2026-11-02T10:49:00Z;
  root `ff2e372` "intake: record" 2026-11-01T11:17:33Z; run 1's intake began 10:14Z, so
  RUN.md needs an explicit start). Branches `amc/phase-{1,2,3}`; no tags; one worktree;
  `.git/amc-worktrees/` exists and is empty; no `.claude/` folder.
- Its `.gitignore`: `data/ site/ .venv/ __pycache__/ .pytest_cache/ .ruff_cache/
  .mypy_cache/`. Ignored now: those caches, `.venv/`, `data/` (only `store.sqlite`, 268K),
  `site/` (68K), `__pycache__` folders. The global ignore holds only editor/OS patterns and
  `**/.claude/settings.local.json`.
- Memory notes: `~/.claude/projects/-home-user-Projects-project-t/memory/` holds
  `MEMORY.md` and 3 notes.
- Run 1's rough idea is `docs/supporting/intake.md` line 13 in project-t, one paragraph.
  AMC has no `demo/` folder, and `/amc:intake` takes `$ARGUMENTS` as the idea's text, so a
  path would be recorded as text.
- Run 1's 12 project-t proposals are in AMC's
  `docs/supporting/v1.2-build/run1-project-t-proposals.md`.
- `amc_check.py usage --root R --from T --to T [--json]` measures a run (step 7);
  `--claude-projects`/`--codex-sessions` override the data folders.
- This machine signs commits and tags (`commit.gpgsign`, `tag.gpgsign` true). With
  `tag.gpgSign`, a tag needs a message, so the script always uses `git tag -a -m`. It never
  adds or removes signing flags. Tests set `commit.gpgsign`/`tag.gpgsign false` in their own
  temp repos, as `tests/test_amc_check.py` does.

## Changes in AMC (branch `demo-restart` from `main`, PR on the maintainer's word)

1. **`demo/rough-idea.md`**: run 1's rough idea, word for word, plain text with no
   frontmatter, so intake records exactly the idea. The restart script never reads or writes
   AMC's `demo/` except to run itself.
2. **`skills/intake/SKILL.md` step 5**: if `$ARGUMENTS` is the path of a readable file, the
   rough idea is that file's whole content, word for word, under `## Rough idea`, preceded
   by `Source: <path>`; otherwise `$ARGUMENTS` as now; empty → ask, as now (RULE-5).
3. **`demo/restart.py`** (stdlib only, RULE-21; maintainer tooling, not a plugin script):
   `python3 demo/restart.py --repo DIR --run N --amc LABEL [--output PATH]... [--discard PATTERN]... [--add SRC:NAME]... [--usage-from ISO] [--usage-to ISO] [--claude-projects DIR] [--codex-sessions DIR] [--apply | --clean]`.
   - **Leftovers.** These are every path `git status --porcelain --ignored` reports as `!!`
     or `??` at `--apply` time. Each must be either an `--output` (archived, then compared
     before deletion) or match a `--discard` fnmatch pattern (rebuildable, deleted without a
     copy: run 1's `.venv/`, `.pytest_cache/`, `.ruff_cache/`, `.mypy_cache/`,
     `*__pycache__/`). Any other leftover fails the precondition.
   - **Manifest, per file.** `--apply` expands every leftover directory into its files and
     symlinks, recorded at that moment.
     - The committed `archive/amc-<LABEL>/git-state/manifest.json` lists each archived
       leftover file with its archive path, and each AMC state file copied from `.git/`.
     - The discard list can run to thousands of `.venv/` files, so it goes in a local
       `.git/amc-restart-<N>.json` rather than the committed archive.
     - `--clean` deletes exactly the recorded files, with `os.unlink` and never following a
       symlink, then removes a directory only if it is empty. There is no `git clean`. A
       file added after `--apply`, even inside a recorded directory, stays.
   - **Names:** tag `run-<N>/amc-<LABEL>`; archive folder `archive/amc-<LABEL>/` (one per AMC
     release, plan step 11); fresh commit `archive: demo run <N> (AMC <LABEL>)`.
   - **Dry run (default):** check the preconditions, print every action in order, change
     nothing. Exit 1 on a failed precondition.
   - **Preconditions (all modes check theirs before changing anything):**
     - `--repo` is a git repo on `main`; `git status --porcelain` (non-ignored) is empty;
       one worktree; no `.git/amc-run.lock`.
     - The tag does not exist; no branch `run-<N>/…` exists; `archive/amc-<LABEL>` is not in
       `main`'s tree; each `--output` exists; each `--add` source exists; every leftover is
       an `--output` or matches a `--discard`.
     - Every comparison with the old `main` uses `refs/tags/run-<N>/amc-<LABEL>^{commit}`:
       `git tag -a` makes an annotated tag, so the bare name resolves to the tag object.
   - **`--apply`** (steps 1–3 of plan step 11; nothing is deleted, the old `main` survives as
     the tag):
     1. `old = git rev-parse main`; `git tag -a run-<N>/amc-<LABEL> -m "demo run <N> (AMC <LABEL>)" main`.
     2. Each `refs/heads/amc/<x>` → `git branch -m amc/<x> run-<N>/amc-<x with / as ->`
        (`amc/phase-1` → `run-<N>/amc-phase-1`).
     3. Build the new folder in a temp dir outside the repo:
        - `git archive main` minus `archive/` (`:(exclude)archive`), extracted: run N's
          tracked files without earlier runs' archives;
        - each `--output` copied from the working tree (run 1: `site`, `data`);
        - the memory folder `<claude-projects>/<slug>/memory/` → `claude-memory/` (slug as
          `amc_check.py` computes it), if present;
        - each `--add SRC:NAME` → `NAME` (run 1: the 12 proposals → `PROPOSALS.md`);
        - `.git/amc-runs/` and `.git/amc-usage-log.jsonl`, if present, copied (not moved) →
          `git-state/`, so the next run starts with no stale markers or budget samples once
          `--clean` removes the originals;
        - `git-state/manifest.json`: each archived leftover file with its archive path, and
          each copied `.git/` state file with its archive path. The discard file list goes
          to `.git/amc-restart-<N>.json`;
        - `usage.json` from `amc_check.py usage --root <repo> --from F --to T --json`, and
          `RUN.md`: run N, AMC label, tag, old `main` sha, the window, and the plain `usage`
          output. F defaults to old `main`'s root commit time and T to its tip commit time;
          run 1 passes `--usage-from 2026-11-01T10:14Z`.
     4. `git switch --orphan amc-restart-fresh`. Tracked files leave the working tree;
        ignored leftovers stay. If old `main` had `archive/`, run
        `git checkout run-<N>/amc-<LABEL> -- archive` to keep earlier runs' folders. Move the
        temp folder to `archive/amc-<LABEL>/`. Write `archive/README.md` (one line per
        folder, from folder names) and `.claude/settings.json`
        `{"permissions": {"deny": ["Read(archive/**)", "Edit(archive/**)"]}}`.
        `git add -f archive .claude/settings.json`: `-f` because archived `.gitignore` files
        would otherwise hide `site/` and `data/` copies. Then commit.
     5. Verify that `refs/tags/run-<N>/amc-<LABEL>^{commit}` equals `old`, and that the new
        commit is a root commit holding `archive/amc-<LABEL>/RUN.md` and `manifest.json`.
        Only then run `git branch -M amc-restart-fresh main`. `--apply` deletes nothing.
   - **`--clean`** (step 4: deletions, run only after the maintainer confirms):
     - Preconditions: `main` is one root commit with the expected message; the tag exists;
       the manifest is read from `main`'s tree (`git show main:archive/amc-<LABEL>/git-state/manifest.json`).
     - Compare byte for byte, against the committed tree (`git show main:<path>` / `git
       ls-tree`, not the working copy):
       - every `archived` leftover;
       - every `.git/` state file;
       - every memory file against `claude-memory/`.

       On any difference or missing copy, delete nothing and exit 1.
     - Then delete exactly the recorded files: the archived leftovers, the discard list from
       `.git/amc-restart-<N>.json`, the `.git/` state files (`.git/amc-runs/…`,
       `.git/amc-usage-log.jsonl`) and the compared memory files. Then remove each directory
       they leave empty, up to the repo root, plus `.git/amc-worktrees/` if empty, and
       finally `.git/amc-restart-<N>.json`. Nothing unrecorded is touched, so `.claude/` and
       any file created since `--apply`, even inside `.venv/`, stay.
     - `--clean` needs `.git/amc-restart-<N>.json`; without it, it fails and deletes
       nothing.
   - Output: one line per action, prefixed `would:` (dry run) or `did:`.
4. **`tests/test_restart.py`**: temp-dir fixtures only (a git repo with `main`,
   `.gitignore`, ignored `data/`/`site/`/`.venv/`, `amc/phase-1`, a fake memory folder, empty
   transcript and Codex folders). Tests:
   - a dry run changes nothing;
   - `--apply` gives the tag at old `main`, the renamed branch, a single root commit with the
     archive (tracked files, outputs, memory, the `--add` file, RUN.md, usage.json) and the
     deny rules, and no root `.gitignore`;
   - a second run (run 2 on run 1's result) keeps `archive/amc-<first>/` and lists both in
     the README;
   - preconditions: a dirty tree and an existing tag each fail with nothing changed;
   - a leftover that is neither `--output` nor `--discard` fails `--apply` with nothing
     changed;
   - `--clean` before `--apply` fails;
   - with an output changed after `--apply`, `--clean` deletes nothing;
   - otherwise `--clean` removes exactly the recorded files, the `.git/` state and the memory
     files, and keeps `.claude/` and a file created after `--apply`, including one inside a
     discarded directory (that directory then stays);
   - a symlink in a discarded directory is unlinked, and its target is untouched;
   - the tag check uses `^{commit}` (an annotated tag in the fixture).
5. **`AGENTS.md`**: a layout row `demo/` (the demo's rough idea and restart script, RULE-26),
   and the restart command in "Commands".

## Then, in project-t (after the PR merges)

1. Dry run with run 1's arguments:
   `python3 ~/Projects/amc/demo/restart.py --repo ~/Projects/project-t --run 1 --amc v1.1 --output site --output data --discard .venv/ --discard .pytest_cache/ --discard .ruff_cache/ --discard .mypy_cache/ --discard '*__pycache__/' --add ~/Projects/amc/docs/supporting/v1.2-build/run1-project-t-proposals.md:PROPOSALS.md --usage-from 2026-11-01T10:14Z`.
   Show the output to the maintainer.
2. `--apply`; show the new `main` and the tag.
3. **Ask the maintainer**, then `--clean` (plan step 11 sub-step 4: no backups).
4. Run 2 starts with `cd ~/Projects/project-t && claude --plugin-dir ~/Projects/amc`, then
   `/amc:intake ~/Projects/amc/demo/rough-idea.md`.

## Records

- `docs/supporting/demo-restart/plan.md`: this plan, with `status: approved`.
- `review/lap-{1,2,3}.md` in the same folder: each lap's prompt and reply, with scratch
  paths replaced by `<review-dir>` (AGENTS.md).

## Maintainer's answers (word for word)

- Q "Is there a script that does all the steps we need it to do? (Move, delete, but keep the
  prompt file?)": that was the maintainer's own question. The answer was no; step 11 was
  hand-run commands.
- Q "How should the project-t restart (plan step 11) be done? …" A: "Reusable script
  (Recommended)".
- At plan approval the maintainer asked: "Why are we changing the intake skill for this?"
  The answer: it is v1.2 plan step 11.5 ("`/amc:intake` accepts a file path as its
  argument"), which steps 1–10 never built. Without it, a path argument is recorded as the
  idea's text.
  - Q "…How should it be handled?" A: "Drop it", then: "I misclicked I meant do it now,
    intake cuts file is very important". The intake change stays in this plan (change 2).

## Codex review of this plan

- **Lap 1: "not ready", 4 blocking findings, all accepted and fixed.**
  1. `--clean` would delete every untracked path while verifying only `--output`. Now there
     is a per-run manifest, every leftover is classified, and nothing outside it is deleted.
  2. `--apply` deleted `.git/amc-runs/` before confirmation. That moved to `--clean`, after
     comparison.
  3. The usage log carried over into later runs. It is now archived, then removed in
     `--clean`.
  4. The annotated tag must be peeled with `^{commit}` in every comparison.
- **Lap 2 (full re-read): "not ready".** All 4 lap-1 findings were RESOLVED, plus 1 new
  blocking finding, fixed: discarded directories were deleted whole. The manifest is now
  per file, and a directory is removed only once empty.
- **Lap 3 (scoped to lap 2's finding and the changed passages): "ready".** RESOLVED, with
  no new findings.

## Verification

- `python3 -m unittest discover -s tests` and `claude plugin validate .` pass.
- The dry run on project-t prints the actions above and changes nothing (`git status`,
  refs and the memory folder are unchanged).
- After `--apply`:
  - `git -C ~/Projects/project-t log --oneline main` shows one commit;
  - `git rev-parse 'refs/tags/run-1/amc-v1.1^{commit}'` is `5e21a71…`;
  - `archive/amc-v1.1/RUN.md` reports about 163M session tokens, as step 7 measured.
- After `--clean`:
  - `git status --porcelain --ignored` is empty;
  - `.git/amc-runs/` and `.git/amc-usage-log.jsonl` are gone;
  - the memory folder holds no notes;
  - the archive copies exist.
