---
type: plan
summary: Release 5 by hand - release what d0003 and Codex's three Codex briefs put on main, publish both package branches for the first time (claude-package, then codex-package) and close the one entry needed for the release (B134) - Codex's "once published" lines before the release, the gate, the PR text listing what the release removed by path, the release commands each at the owner's word, each package with a trial install, then the root README's Codex install lines and the guide's release step. Holds the interview word for word, the rules for every step and the progress.
backlog: B134
status: approved
---

# Release 5, by hand: the marketplace, with both packages published

## Context

d0003 ("Public CI and the marketplace") is merged on local `main`, Codex has built its three
Codex briefs, and both rounds of Codex follow-ups are checked and passed
(`docs/supporting/after-d0003/codex-check-2.md`). Local `main` is 446 commits ahead of the
public `main`; nothing is pushed. One backlog entry is marked as needed for this release:
B134, publishing the Codex package. This plan releases `main`, publishes both package
branches for the first time, and closes B134. Saved as `docs/supporting/release-5/`
(`plan.md`, `summary.md`, the interview, the review laps), as `AGENTS.md` → "By hand,
outside a run" asks.

The request, as typed (2026-12-11):

> Codex's second follow-ups are checked and passed (docs/supporting/after-d0003/codex-check-2.md). Plan the next release from local main: reread AGENTS.md → "Branches and releases" and the release traps in memory, check the release conditions, and ask me the open questions of the first roadmap item, publishing the Codex package (B134). Plan it first; nothing is pushed.

## What was measured (2026-12-11, `main` at `e96ebfa`, tree clean)

- **Suites.** Common 154, Claude 96, Codex 373, tools 39, all OK on 2026-12-10 at `d404f4a`
  (`codex-check-2.md`). `e96ebfa`, the one commit since, changes only `docs/BACKLOG.md`,
  `docs/ROADMAP.md` and the check record. Not rerun in plan mode; step 3 reruns them.
- **No deliverable part-way.** `python3 tools/backlog.py check`: 96 entries, 0 errors; no
  entry is `planned`, `approved` or `built`. The release's `status` gives stage `done` for
  d0003. One worktree, no stash.
- **Known issues.** 7 lines, each with a recorded decision. One bears on the release: nothing
  runs the leak check before a push (B118), so every push in this plan is preceded by it.
  `bash tools/leak-check.sh` today: 0 hits.
- **Git.** `origin/release` (`9295d76`) and `origin/main` (`e831518`) are ancestors of `main`.
  The head of the open PR #1 (`d0003-intake-and-spec`) is an ancestor of `main` too, so
  pushing `main` closes it as merged.
- **GitHub.** Branches: `main`, `release`, `d0003-intake-and-spec`. No `claude-package`, no
  `codex-package`, no tag. Two active rulesets on `main` and `release`.
- **Packages.** `claude/.claude-plugin/plugin.json` is `0.1.0` (the same on `origin/release`);
  `codex/plugin.json` is `0.2.0`. `.claude-plugin/marketplace.json` points at `claude-package`;
  `.agents/plugins/marketplace.json` (name `amc-codex`) at `codex-package`.
  `tools/test_marketplace.py` pins the root README's lines above `## Codex edition` only.
- **Projects on this machine (the release traps).** Two Claude projects are on a phase
  branch with a commit today: one loads `~/Projects/amc-release/claude`, the other loads
  this checkout's `claude/`. Five Codex projects name the installed copy
  `~/.codex/plugins/cache/amc-local/amc/0.2.0` (installed from `~/Projects/amc-release/codex`);
  three are on a phase branch.
- **Tools.** Claude Code 2.1.345, Codex CLI 0.175.0 here; CI pins 2.1.337 and 0.174.0, the
  versions of d0003's release re-check (2026-12-07).

## Your decisions (2026-12-11; word for word under "The interview")

1. The Codex package: "Both, Claude's first (Recommended)".
2. The two texts: "In the release's plan (Recommended)", committed on `main` once an install
   from the published package has worked.
3. Codex's README line: "Codex drops it before the release".
4. Versions: "Keep both (Recommended)": `0.1.0` and `0.2.0`, no bump.
5. Review of this plan: "Both": the Opus 5.5 reviewer and Codex.
6. The tool-facts re-check at the new tool versions, asked in step 1 on the reviewer's
   finding: "Backlog entry, Next (Recommended)". It is B137.

## Decisions this plan makes without you. You can overturn any of them.

1. Review order: Opus 5.5 first, its findings fixed, then Codex, so Codex's laps read the
   fixed plan.
2. Codex's package is built in a Codex session, not by me: its destination,
   `codex/.package/release.git`, is in Codex's area. Codex also creates that bare repository,
   at your word in that session: `codex/README.md` → "Prepare a release package" gives
   creating and configuring it to the owner, so the session shows its commands and asks
   before it runs them (step 6).
3. Each install is tried in a config folder of its own under `~/Projects/amc-probes/release-5/`,
   so your installed plugins and the projects mid-run are untouched.
4. B134 stays `open` through the merge (the release itself resolves it) and is removed with
   its roadmap item when the texts are committed (step 7). It is not set to `approved`, the
   guide's status for an entry whose by-hand plan is approved (`AGENTS.md` → "Backlog",
   "Statuses"): that status would fail the release condition "no entry going in is
   `planned`, `approved` or `built`" for the entry the release itself closes. Release 3 kept
   its own entry `open` the same way (`docs/supporting/release-3/review/plan-lap-1.md`, L1-2).
5. The tool-facts re-check is d0003's, of 2026-12-07; it is not repeated at 2.1.345 and
   0.175.0, and CI's pins stay. For this release that sets aside `claude/AGENTS.md` → "At
   each new Claude Code or Codex release": the risk questions' version fields, a re-check of
   every fact in "Verified tool facts", and a read of the skills for steps a new capability
   makes unnecessary. By your answer in step 1 the re-check is a backlog entry at Next
   (B137), beside the entry on CI's pins (B129).
6. Codex's pre-release session covers the whole class in its area, not only the quoted
   line: `codex/README.md:9` and the same condition in `codex/reference/offerings.md:14`.
   `codex/README.md:18` stays: it is true after publishing too.
7. PR title "Release 5: the marketplace"; tag `release-<the merge's date>`.

## Rules for every step

1. **One step per session.** A step ends with its checks passed, its lines in "Progress" and
   its commit. Then I stop and print the next prompt in full, in a code block:

   ```
   Continue release 5. Read `AGENTS.md`, `claude/AGENTS.md`, then
   `docs/supporting/release-5/plan.md`: "Rules for every step", "Progress", and under
   "Steps" the step that "Progress" names as next. Do that step, and only that step.
   ```

   A step that stops half-way records in "Progress" what ran and what is owed, commits
   that, and its prompt names the next owed command, except where rule 7 says.
2. **One vendor in the repo at a time.** I never write under `codex/`, by any tool. You start
   and end Codex's sessions, each from a prompt file.
3. **Outward commands** (push, PR, merge, tag, the release-checkout pull) are each asked on
   their own, with a chat line first. Approving this plan is your word for the local signed
   commits a step names, and for nothing outward.
4. **The leak check before every push**, private list included: 0 hits, or stop.
5. **Stop and ask** at a suite failure, a git state the step does not expect, a refused
   command or a usage stop. Never work around one.
6. **Suites:** each in its own process, `TMPDIR` from `<check> temp --label release-5`,
   `PYTHONDONTWRITEBYTECODE=1`, stderr to a file there. Nothing under `/tmp`. From the repo
   root, `<check>` is `python3 common/scripts/amc_check.py --host claude`, this checkout's
   copy, and `<common-root>` is `common/`.
7. **From step 4's first push (command 1) until command 4 has fast-forwarded `main` to
   `origin/release`,** nothing is committed on `main`, a failed command 4 included: a commit
   made then would not be in the PR, and `main` could no longer fast-forward to the merge.
   One exception: when the push's CI run fails, a fix at your word is committed with the
   "Progress" lines written so far and pushed on `main`, and command 1's wait starts again,
   all before command 2 opens the PR (step 4, command 1). At a stop in between, the
   printed prompt names what ran, with the PR's number and URL once command 2 has run, and
   the next owed command. "Progress" lines the stopped session wrote stay uncommitted and
   go into the first commit after command 4, with what that session ran.
8. **Every commit** names its source and carries `Backlog: B134`. No project name, home path
   or user name in any record, question or commit; each new record is leak-checked after its
   commit.

## Steps

| # | Who | Step |
|---|---|---|
| 0 | Claude, on approval | Save the plan, its summary and Codex's first prompt |
| 1 | Claude | The plan's reviews: Opus 5.5, then Codex |
| 2 | Codex, a session you start | Its "once published" lines |
| 3 | Claude | Check Codex's commits; the gate; the PR text |
| 4 | You and Claude | The release: push, PR, merge, tag, the release checkout |
| 5 | You and Claude | Claude's package: build, push, a trial install |
| 6 | Codex, a session you start | Its package: build, push, a trial install |
| 7 | Claude | The two texts, B134 closed, the release record |

### Step 0: save

- `docs/supporting/release-5/plan.md`: this plan with "The interview, word for word" and an
  empty "Progress". `summary.md` from `docs/templates/plan-summary.md` (40 lines at most,
  `backlog: B134`, `status: approved`).
- `docs/supporting/release-5/codex-session-1.md`, shaped like
  `docs/supporting/release-3/codex-session-2.md`: what to change (decision 6 above, with the
  lines quoted and the tests that pin them, `codex/tests/test_host_layer.py`), your answer
  word for word, Codex's own reviewed plan as its guide asks, the handback
  `codex-handback-1.md`, commits with `Backlog: B134`, nothing pushed.
- Leak check on the new files; `python3 tools/backlog.py check`. Commit. Stop.

### Step 1: the plan's reviews

- **Opus 5.5:** a fresh reviewer subagent reads `plan.md` and the files it cites; request and
  reply kept as `review/plan-lap-<n>-request.md` and `plan-lap-<n>.md`. Every finding is
  checked, then fixed in `plan.md`; laps repeat until "ready".
- **Codex:** `<check> budget --codex-laps 1` first; on `stop:` I ask you. Then a read-only
  `codex exec` lap with the flags and schema of `claude/reference/host-claude.md` (the
  review-lap command; `<dir>` is the repo root), run in the foreground from a `<check> temp`
  folder; its request names the plan's own commits. Each lap keeps two files:
  `review/codex-plan-lap-<n>-request.md`, the prompt as sent, and
  `review/codex-plan-lap-<n>.md`, the reply word for word with the session id, the model and
  effort that `<check> codex-meta` reads, and what was done with each finding. Scratch paths
  read `<review-dir>`. Findings fixed; laps repeat until "ready".
- A fix that would change one of your decisions comes back to you first. Commit. Stop.

### Step 2: Codex's session (`codex-session-1.md`)

You start it. Codex edits only `codex/` and its record folder, commits on `main`, writes
`codex-handback-1.md`, pushes nothing.

### Step 3: the check, the gate, the PR text

- **Check Codex's commits** against the prompt: files touched, signatures, `Backlog:` lines;
  `git grep` for the class of line; its changed tests fail on its code from before the fix.
- **The gate,** all on `main`, each output into "Progress":
  - the four suites, `claude plugin validate claude`, `python3 tools/backlog.py check`,
    `bash tools/leak-check.sh`
  - no entry `planned`, `approved` or `built`; `docs/KNOWN-ISSUES.md` holds no new line
    without a decision
  - `git status --short` empty; `git merge-base --is-ancestor origin/release HEAD`
  - `docs/supporting/amc-notes.md` read once: a note of lost work, a wrong approval or a run
    that cannot continue is shown to you
  - the history check. The first push publishes every commit of `origin/main..main` (448 at
    `01347d2`, during step 1), and the leak check reads only the tracked files at the tip.
    So the script itself, the private list read, runs in a scratch repository holding every
    blob new in that range, every path of every commit's tree, the commit messages without
    Claude's attribution lines, and the author and committer identities. A preparation
    command that fails stops it before the scan, as exit 2:

    ```
    R="$PWD"; T="$(python3 common/scripts/amc_check.py --host claude temp --label release-5-history)"; S="$T/scan"
    ( set -o pipefail; test -d "$T" && mkdir "$S" &&
      git rev-list origin/main..main | while read -r c; do git ls-tree -r --name-only "$c" || exit 2; done | sort -u > "$S/paths.txt" &&
      git log --format=%B origin/main..main | grep -v '^Co-Authored-By: Claude ' > "$S/messages.txt" &&
      git log --format='%an <%ae>%n%cn <%ce>' origin/main..main | sort -u > "$S/identities.txt" &&
      git rev-list --objects origin/main..main | cut -d' ' -f1 | git cat-file --batch-check='%(objecttype) %(objectname)' | awk '$1=="blob"{print $2}' > "$T/blobs.txt" &&
      while read -r b; do git cat-file blob "$b" > "$S/$b" || exit 2; done < "$T/blobs.txt" &&
      git -C "$S" init -q && git -C "$S" add -A &&
      test -s "$S/paths.txt" && test -s "$S/messages.txt" && test -s "$S/identities.txt" && test -s "$T/blobs.txt" &&
      n="$(git -C "$S" ls-files | wc -l)" && m="$(wc -l < "$T/blobs.txt")" && test "$n" -eq "$(( m + 3 ))" ); p=$?
    if [ "$p" -ne 0 ]; then echo "history check: preparation failed ($p)"; ( exit 2 ); else ( cd "$S" || exit 2; bash "$R/tools/leak-check.sh" ); fi; echo "exit $?"
    ```

    Expected, as on 2026-12-11 (`review/codex-plan-lap-2.md` → "The history check"): one
    hit, `ff8d16f9a35ae71820f18c46d8227286c3bd30ca:2960`, chance bytes in the first icon's
    image data, then "leak check: 1 hits; run-time names: read" and "exit 1". Any other
    hit, "skipped" in that line, or "exit 2" (a preparation step or the scan failed) is
    shown to you
- **The PR text,** `docs/supporting/release-5/pr.md`, shaped like
  `docs/supporting/release-3/pr.md`: what is in it by area; **what it removed, by path**
  (whole files from `git diff --no-renames --diff-filter=D --name-only origin/release main`,
  2 today; parts of kept files from d0003's three closeouts and Codex's records, each path
  checked with git); what breaks; how it was reviewed; the suites; the known gaps; the two
  attribution lines. Under 65,536 characters. Commit. Stop.

### Step 4: the release (each command at your word)

1. `git push origin main`, after the leak check (rule 4) and step 3's history check, both
   run again. The push starts CI's first run on a push (`.github/workflows/ci.yml`,
   `on: push`; none has run yet). I read it with
   `gh run list --branch main --event push --limit 1 --json databaseId,status,conclusion`
   and wait with `gh run watch <id> --exit-status`: command 2 comes only once its `checks`
   job has passed. If it fails, I stop and show you the failed step (rule 5); a fix you
   agree to is made by the vendor whose area it is, then committed and pushed on `main`,
   and its run awaited, before command 2 (rule 7's exception). I also read that PR #1 shows
   merged. Reminder to you: the social preview upload in GitHub's settings.
2. `gh pr create --base release --head main --title "Release 5: the marketplace" --body-file docs/supporting/release-5/pr.md`,
   once `git rev-parse main origin/main` prints the same commit twice, so the PR holds
   everything on `main`.
3. `gh pr checks <n> --watch`: `checks` must pass. The PR still reads blocked then: the
   ruleset asks for the code owner's approval, and you are the PR's author, who cannot give
   it (PR #1 shows the same today: `BLOCKED`, `REVIEW_REQUIRED`, with `checks` passed). So
   the merge I ask you about is `gh pr merge <n> --merge --admin`: a merge commit through the
   ruleset's bypass, which is yours (`docs/supporting/release-4-github-steps.md`, section 7).
   It has not been tried here; if GitHub refuses it, I stop and show you its message.
   "Progress" records that the merge used the bypass.
4. `git fetch origin`; `git merge --ff-only origin/release` on `main`. Local. From here a
   record can be committed on `main`.
5. `git tag -m "Release 5" release-<date> origin/release`; `git tag -v release-<date>`, which
   must verify the signature before the push is asked; `git push origin release-<date>`.
6. `git push origin main`.
7. `git -C ~/Projects/amc-release pull --ff-only`. The question says one Claude project on a
   phase branch loads that checkout. A "not yet" is recorded as owed in "Progress".
8. Read-only: `git ls-remote origin` for `main`, `release` and the tag;
   `~/Projects/amc-release` clean, on `release` and at the tag, or still at release 4 with
   the pull recorded as owed. "Progress", commit. Stop.

**If a command fails or is declined:**
- until command 1 has pushed, or once command 4 has fast-forwarded `main`: "Progress"
  records what ran and what is owed, it is committed, and the prompt names the next owed
  command (rule 1)
- from command 1's push until command 4's fast-forward, a failed command 4 included:
  nothing is committed (rule 7; its one exception is command 1's CI fix). The printed prompt
  names what ran, with the PR's number and URL once command 2 has run, and the next owed
  command. The resumed session first reads where GitHub stands:
  - with a PR number: `gh pr view <n> --json state,mergeCommit`; once the merge has run,
    command 4 comes first
  - while command 2 is owed:
    `gh pr list --base release --head main --state open --json number,url`; if a PR is
    open, it goes on from command 3 with that number

### Step 5: Claude's package

1. `git fetch`; `python3 tools/release_package.py --from origin/release` (writes the local
   branch `claude-package` only). Check the tree: `plugin.json` at `0.1.0`, `common/` inside,
   no `tests/`, `LICENSE`, each `skills/*/SKILL.md` free of `/../common`; the commit signed.
2. `git push origin claude-package`, at your word.
3. Trial install with `CLAUDE_CONFIG_DIR` under `~/Projects/amc-probes/release-5/`:
   `claude plugin marketplace add chironmind/agents-of-mass-construction`,
   `claude plugin install amc@amc`, `claude plugin list --json`; the install path holds
   `common/`, and `claude plugin validate <install path>` passes. If that folder cannot be
   used for a reason that is not the package (a login, say), I stop and ask; your own setup
   is not touched unasked.
4. Write `codex-session-2.md` with the values read now: the merge commit, the tag, which
   Codex projects are on a phase branch, and whether the release checkout is at the tag or
   its pull is still owed. It carries every line of step 6, since Codex follows its prompt
   where the two differ. "Progress", commit. Stop.

### Step 6: Codex's session (`codex-session-2.md`)

You start it. Codex follows `codex/README.md` → "Prepare a release package":
- creates the bare `codex/.package/release.git`, at your word in that session (its README
  gives this to the owner; decision 2): `git init --bare codex/.package/release.git`, then
  `git -C codex/.package/release.git remote add origin https://github.com/chironmind/agents-of-mass-construction.git`.
  Identity and signing come from your global git config. Nothing is fetched into it:
  `codex-package` has never been published
- `python3 codex/scripts/amc_package_release.py --from <the merge commit> --destination codex/.package/release.git`
- `bash tools/leak-check.sh`: 0 hits, the private list read (rule 4). Then
  `git -C codex/.package/release.git push origin codex-package`, at your word in that session
- a trial install with `CODEX_HOME` under `~/Projects/amc-probes/release-5/`:
  `codex plugin marketplace add chironmind/agents-of-mass-construction`,
  `codex plugin add amc@amc-codex`, `codex plugin list --json`
- the local reinstall of `amc@amc-local` from the release checkout (the guide's existing
  step) only at your word: it replaces the copy five projects point at, three
  mid-deliverable. And only once that checkout is at the tag: while step 4's pull is owed,
  it would install release 4 again. A "not yet" is recorded as owed in the handback
- `codex-handback-2.md` on `main`: the package commit, its tree, the install's result, and
  what is still owed.

This repository's permission profile for Codex (`.codex/config.toml`) covers the workspace
only: it allows the writes under `codex/.package/`, but not the network (the marketplace
add, the install, the push) nor writes under `~/Projects/amc-probes/` and `~/.codex/`. For
each such command Codex asks you for the permission in the session, scoped to that command;
or it gives you the exact command to type in your own terminal and waits for its output.
The trial keeps its own `CODEX_HOME` either way, and a refusal is never worked around.
`codex-session-2.md` carries this paragraph.

### Step 7: the texts, B134, the record

Starts once `codex-handback-2.md` is on `main` and both trial installs worked. If one did
not, I stop: the texts wait, and you decide.

- **`README.md` → "Codex edition"**: the paragraph "From a clone's root…" and its three
  commands become:

  ````
  Install from the marketplace:

  ```sh
  codex plugin marketplace add chironmind/agents-of-mass-construction
  codex plugin add amc@amc-codex
  ```

  Or use a local copy: clone the repository and follow
  [codex/README.md](codex/README.md) → "Install locally".
  ````

  The heading and the paragraph "Start a fresh Codex session…" stay.
- **`AGENTS.md` → "Branches and releases"**: the bullet "At each release, the Codex edition
  rebuilds…" gains ", or installs from the marketplace" after its bracket. A new bullet
  follows the Claude package's:

  > - To publish the Codex package (branch `codex-package`): Codex does it, in a session the
  >   maintainer starts after the release merge (`codex/README.md` → "Prepare a release
  >   package"). Version and metadata changes are committed into the release candidate before
  >   its merge. The package is built into a bare repository kept between releases at
  >   `codex/.package/release.git` (ignored); on a machine without it, Codex creates it at the
  >   maintainer's word, with the public repository as its remote `origin`, and fetches the
  >   published branch into it first:
  >   `git -C codex/.package/release.git fetch origin refs/heads/codex-package:refs/heads/codex-package`.
  >   Run
  >   `python3 codex/scripts/amc_package_release.py --from <the release merge commit> --destination codex/.package/release.git`,
  >   then `git -C codex/.package/release.git push origin codex-package`; the maintainer pushes.
  >   The script writes that repository's branch only: it never pushes, fetches or tags.

  The bullet's sentence on who creates the bare repository, and how the published branch
  is fetched into it, changed in step 1's review laps from the text you approved. Before
  either text is committed, I show you in chat every line that differs from what you
  approved on 2026-12-11, and every line steps 5 and 6 showed to be wrong with its
  correction, and ask.
- B134 and roadmap item 1 are removed; `python3 tools/backlog.py check`.
- Check `codex-handback-2.md`; the four suites; the leak check.
- "Released" in `plan.md` (the PR, the merge commit, the tag, both package commits, both
  installs, and what is still owed: the release checkout's pull, Codex's reinstall).
  `summary.md` gains a "**Released.**" paragraph in place of "The steps", so it stays within
  40 lines, and says what comes next. Commit.
- `git push origin main`, at your word.

## Verification

Each check sits in its step: the reviews in 1, Codex's change and the gate in 3, the release
in 4 (command 8), each package and its trial install in 5 and 6, the texts and suites in 7.
End to end: `git ls-remote origin` shows `main`, `release`, the tag, `claude-package` and
`codex-package`; both marketplace installs worked from a clean config folder.

## Not in this plan (each at your word, after the release)

- Submitting to Anthropic's plugin directory and to OpenAI's: yours, by hand.
- Moving this machine's projects from the local copies to marketplace installs.
- A tag for release 4 on the public repo (it has none); deleting PR #1's branch and the
  local phase branches.
- CI's version pins (in the backlog, Next); trying release 5 on another project, as the
  guide asks of each release.
- Moving the release traps from memory into the guide.

## The interview, word for word (2026-12-11, this session)

Asked with AskUserQuestion. Each option is its label, then its description.

- Question: "Does this release publish the Codex package, and in what order with Claude's? Today neither package branch exists on GitHub. Local main already holds the Codex catalog file pointing at a `codex-package` branch, so pushing main makes that catalog public either way. The root README already tells Claude users to install from the marketplace; for Codex it still says to install from a clone."
  - Options: "Both, Claude's first (Recommended)" — "After the release merge I build Claude's package and you push it. Then a Codex session you start builds Codex's package from the same released commit (its build folder is in Codex's area, so I don't write there) and you push it. Claude's goes first because the README already promises it."; "Both, Codex's first" — "The same two packages, but the Codex session runs before I build Claude's. The README's Claude install line fails until Claude's package is pushed."; "Claude's only" — "Codex's package waits for a later release. The public catalog then points at a branch that does not exist, and Codex users keep installing from a clone."
  - Answer: "Both, Claude's first (Recommended)" (option you chose)
- Question: "Where do the two new texts get written: the root README's Codex install lines, and the release step in AGENTS.md? Today the guide says a change to AGENTS.md is a deliverable (a full AMC run, with Codex's review at each stage); the README is not under that rule. Codex suggested wording for both."
  - Options: "In the release's plan (Recommended)" — "Both texts are one step of the release plan, with the wording in the plan for you to approve, and the plan reviewed. They are committed on main once an install from the published package has worked, so the README never promises an install that fails. This sets the deliverable rule aside for these lines, recorded as your decision."; "A deliverable before the release" — "An AMC run writes both texts first: intake, spec, plan, briefs, build and merge, each reviewed by Codex. The release waits for it. This follows the guide as written."; "README now, AGENTS.md later" — "The release plan carries the README lines. The AGENTS.md step becomes the first deliverable after the release, and this release follows the steps in Codex's own README. The entry stays open through the release."
  - Answer: "In the release's plan (Recommended)" (option you chose)
- Question: "Codex's own README opens its marketplace install section with: "Once the owner publishes the default-branch catalog and `codex-package` branch:". After publishing, that line is out of date. It is Codex's file, so only Codex edits it. Does it change?"
  - Options: "Codex drops it after publishing (Recommended)" — "The Codex session that builds the package also removes the condition once the install has worked, and I check its commit. No extra session."; "Codex drops it before the release" — "A separate Codex session and my check before the release, so the released README already says it. The release waits again."; "Leave it" — "The line stays. After publishing it still reads as if the package were not out yet."
  - Answer: "Codex drops it before the release" (option you chose)
- Question: "Which version numbers do the first published packages carry? Claude's manifest says 0.1.0 and Codex's says 0.2.0. Neither has ever been published, so nobody holds an older copy that a bump would update. The guide's step says to bump Claude's version before each publish."
  - Options: "Keep both (Recommended)" — "Claude's stays 0.1.0 and Codex's 0.2.0; the first bump comes with the next release. Codex's installed folder on this machine is named after its version and five projects' guide files point at it, so it keeps working."; "Bump Claude's to 0.2.0" — "One commit in the release candidate, as the guide's step says. Both editions then carry the same number."
  - Answer: "Keep both (Recommended)" (option you chose)
- Question: "Who reviews the release plan before its first step? The guide asks for a by-hand release plan to be kept with its review laps. At release 3 you chose no Codex review and one by Opus 5.5. This release already needs two Codex sessions of its own: its README line before the release, and its package after the merge."
  - Options: "Opus 5.5 reviewer (Recommended)" — "A fresh Claude subagent on Opus 5.5 reads the saved plan, as at release 3. Every finding is fixed before the first step, and each lap is kept beside the plan. It uses none of Codex's allowance."; "Codex reviews" — "A fresh Codex session reviews the plan, as in an AMC run. It uses Codex's allowance, which I cannot read from this session."; "No review" — "The plan goes ahead on your approval alone, and its record says no review was made."
  - Answer: "Both" (typed by you)

Asked in step 1 (2026-12-11, a later session), after the Opus 5.5 reviewer's lap 1, on its
finding about decision 5 (`review/plan-lap-1.md`, L1-10):

- Question: "One review finding on the release 5 plan needs your answer. Now: the guide asks for every tool fact to be re-checked "At each new Claude Code or Codex release" (claude/AGENTS.md), and both tools have moved since the last re-check on 2026-12-07 (Claude Code 2.1.337 to 2.1.345, Codex CLI 0.174.0 to 0.175.0). The plan you approved says the re-check is not repeated for release 5, but nothing records it as owed. The reviewer suggests asking you: do it in this release, or make it a backlog entry. What happens to the re-check?"
  - Options: "Backlog entry, Next (Recommended)" — "Release 5 goes on with the facts checked on 2026-12-07. I add a backlog entry for the re-check at the installed versions, priority Next, with a roadmap line beside the entry on CI's version pins. The plan's decision names the guide's line it sets aside."; "Re-check before the release" — "An AMC run before Codex's first session re-probes every tool fact and updates the guide and the risk questions (the guide makes a change to those a deliverable). The release waits for it."; "No entry" — "The plan's decision stands as you approved it and now names the guide's line it sets aside. Nothing records the re-check as owed."
  - Answer: "Backlog entry, Next (Recommended)" (option you chose)

## Released (2026-12-11)

- **The PR.** #2, "Release 5: the marketplace",
  https://github.com/chironmind/agents-of-mass-construction/pull/2, merged with a merge
  commit through the ruleset bypass.
- **The merge commit.** `a7a6b30efd286b1a321c21d342b397410fd6a0c4`: `release` and `main` on
  GitHub when the release was made.
- **The tag.** `release-2026-12-11`, signed, on the merge commit.
- **Claude's package.** `claude-package` at `813c3ccbbb9c5af7829fa636bbfb9be3e79e0727`: 61
  files, version `0.1.0`. Installed from the marketplace as `amc@amc` with Claude Code
  2.1.345, in `~/Projects/amc-probes/release-5/claude-config`.
- **Codex's package.** `codex-package` at `c5cecd178259dc4a1e870337189834dc97d786e2`: 101
  files, version `0.2.0`. Installed from the marketplace as `amc@amc-codex` with Codex CLI
  0.175.0, in `~/Projects/amc-probes/release-5/codex-home`.
- **This machine.** `~/Projects/amc-release` was pulled to the tag in step 4. Codex's local
  copy, `~/.codex/plugins/cache/amc-local/amc/0.2.0`, was reinstalled from it in step 6.
  Neither is owed.
- **The texts.** `README.md` → "Codex edition" and `AGENTS.md` → "Branches and releases",
  committed in step 7 with B134 and its roadmap item removed.
- **Still owed.**
  - Yours: the social preview upload (step 4). Not read since.
  - A Claude session started before step 4's pull has five AMC agents; it gets the sixth
    when restarted.
  - Everything under "Not in this plan", each at your word.

## Progress

- **Step 0, 2026-12-11** (`main` at `e96ebfa` before it). The plan was approved in plan
  mode's dialog, context kept. Saved: this file, `summary.md` and `codex-session-1.md`.
  `python3 tools/backlog.py check`: 96 entries, 0 errors. `bash tools/leak-check.sh
  docs/supporting/release-5`: 0 hits. Nothing pushed. No usage reading was taken.
- **Step 1, 2026-12-11** (`main` at `765d313` before it; commits `01347d2`, `9628328`,
  `8291faf`, `48caefc` and this step's last).
  - **Opus 5.5, lap 1** (`review/plan-lap-1.md`): ready, 12 minor findings, each checked
    true and fixed in `01347d2`. One went to you: the tool-facts re-check at the new tool
    versions. Your answer, "Backlog entry, Next (Recommended)", is B137 with its roadmap line.
  - **Codex, four laps** (`review/codex-plan-lap-1.md` to `codex-plan-lap-4.md`), each a
    fresh read-only session on `gpt-6-astra` at `xhigh`. Lap 1 read the plan after lap 1's
    fixes: ready with edits, 4 minor. Laps 2 and 3 read the fixes: ready with edits, 2
    findings, then 1, all on the history check's commands. Lap 4: ready, nothing open.
    Every finding was checked true and fixed (`9628328`, `8291faf`, `48caefc`).
  - **What the reviews changed.** The merge is asked with `--admin`, your ruleset bypass,
    because the PR's author cannot approve it. CI's first run on a push is awaited before
    the PR. Rule 7 and step 4 say what a stop part-way leaves and how a resumed session
    reads GitHub. Step 3's gate and step 4's first command run the history check. Step 6
    says who creates Codex's package repository, checks for leaks before its push, says how
    Codex gets the permissions it lacks, and reinstalls only from a release checkout at the
    tag. The tag is verified by name. The summary lists every place touched.
  - **The history check**, run from the plan's text at `48caefc`: one hit, chance bytes in
    the first icon's image data; "leak check: 1 hits; run-time names: read"; "exit 1".
    With a failure injected it prints "exit 2" and does not scan.
  - **Two lines differ from the text you approved** for `AGENTS.md` (step 7's proposed
    bullet): who creates the package repository on a machine without it, and the fetch of
    the published branch with its refspec. Step 7 shows them to you before the commit.
  - `python3 tools/backlog.py check`: 97 entries, 0 errors. `bash tools/leak-check.sh`:
    0 hits, the private list read. The tools suite: "Ran 39 tests", OK. Nothing pushed.
    Codex's week read 51% before its first
    lap and 54% after its fourth. Claude's usage: no reading was taken.
- **Step 2, 2026-12-11** (Codex's session; `main` at `286373a` before it; commits `30eb55d`,
  `4357ef9`, `625e674`, `e45317d`). Its record is `codex-handback-1.md`; its plan and review
  laps are in `docs/supporting/codex-release-5-step-2/`.
- **Step 3, 2026-12-11** (`main` at `e45317d` before it; this step's one commit).
  - **Codex's commits, checked against `codex-session-1.md`: nothing to hand back.**
    - Four commits, each signed (`%G?` gives `G`) and carrying `Backlog: B134`.
    - Files: `codex/README.md`, `codex/reference/offerings.md`,
      `codex/tests/test_host_layer.py`, its three records and the handback; nothing else.
    - `codex/README.md:9` now reads "Add the marketplace, install AMC, and check the plugin
      list."; line 18 is unchanged. The offerings cell still names a local build,
      `.agents/plugins/marketplace.json` and `codex-package`.
    - `git grep -n -i "owner publishes" -- codex`: the test's two assertions of absence only.
    - The class: every line under `codex/` matching `marketplace` or `codex-package`, every
      line outside its tests matching `publish`, and every line of its texts matching "once",
      "until", "not yet" or "pending" was read. None makes the install wait.
    - The changed test, `test_marketplace_install_instructions`, run on scratch copies of
      `HEAD` in a `<check> temp` folder: OK on Codex's texts; "FAILED (failures=2)" with both
      texts as at `286373a`; one failure with the old README alone (its `README` subtest); one
      with the old offerings table alone (its `offerings` subtest). The test as it was fails
      on the new texts.
    - `git ls-remote origin`: `main` at `e831518`, `release` at `9295d76`, PR #1's branch; no
      package branch, no tag. Nothing was pushed.
  - **The gate,** on `main` at `e45317d`:
    - The suites, each in its own process and its own `<check> temp --label release-5`
      folder: common "Ran 154 tests", OK; Claude "Ran 96 tests", OK; Codex "Ran 373 tests in
      171.383s", OK; tools "Ran 39 tests", OK.
    - `claude plugin validate claude` (Claude Code 2.1.345): "These checks found nothing to
      report", "Validation passed", exit 0.
    - `python3 tools/backlog.py check`: "97 entries, 0 errors". All 97 entries are `open`:
      none is `planned`, `approved` or `built`.
    - `bash tools/leak-check.sh`: "leak check: 0 hits; run-time names: read".
    - `docs/KNOWN-ISSUES.md`: 7 lines, each with its decision record in place; unchanged
      since step 1.
    - `git status --short`: empty. `git merge-base --is-ancestor origin/release HEAD`: exit 0;
      the same for `origin/main` and PR #1's head. `origin/main..main`: 456 commits.
    - `docs/supporting/amc-notes.md`, read whole (128 lines of notes, 7 added since release
      4). The lines added since release 4 hold no lost work, no wrong approval and no run
      that cannot continue, and the last one reads every note into the backlog (2026-12-10).
      Among the older lines the nearest is the approval given on a faulty suggested wording
      for the release condition (2026-11-30, read into the backlog on 2026-12-01), corrected
      by a second question the same day. Nothing to show you.
    - The history check, its block taken from this file's text by script (11 lines) and run
      from the repo root: one hit, `ff8d16f9a35ae71820f18c46d8227286c3bd30ca:2960`, then
      "leak check: 1 hits; run-time names: read" and "exit 1". As expected.
  - **The PR text,** `pr.md`: 298 lines, 20,075 characters (the limit is 65,536). Whole
    files removed: the 2 that the plan's `git diff` gives. Parts of kept files: from the
    three closeouts and Codex's records, each path checked against
    `git diff origin/release main`. Release 4's suite counts are in no record found, so the
    text gives today's only. It ends with this session's two attribution lines.
    `bash tools/leak-check.sh docs/supporting/release-5`: 0 hits.
  - No Codex lap ran. No usage reading was taken, Codex's or Claude's. Nothing pushed.
- **Step 4, 2026-12-11** (`main` at `2b1f388` before it; this step's one commit). Release 5
  is out: `release` on GitHub is the merge commit `a7a6b30`, tagged `release-2026-12-11`.
  Each outward command was asked on its own; the answer is quoted with it.
  - **Before the first push.** `bash tools/leak-check.sh`: "leak check: 0 hits; run-time
    names: read". The history check, its block taken from this file's text by script (11
    lines): one hit, `ff8d16f9a35ae71820f18c46d8227286c3bd30ca:2960`, then "leak check: 1
    hits; run-time names: read" and "exit 1". As expected.
  - **Command 1** ("Push main"): `git push origin main`, `e831518..2b1f388`, 457 commits.
    GitHub printed "Bypassed rule violations" for the pull-request rule and the `checks`
    status: your bypass. A push to `main` does start a run, which was untested: CI's run
    48735855644 started within seconds and its `checks` job passed in 2m58s, every step.
    PR #1 shows `MERGED`. You were reminded of the social preview upload.
  - **Command 2** ("Open the PR"), once `git rev-parse main origin/main` printed `2b1f388`
    twice: PR #2, https://github.com/chironmind/agents-of-mass-construction/pull/2.
  - **Command 3.** `gh pr checks 2 --watch`: `checks` passed on the PR's run (48736917258,
    1m45s, every step) and on the push's. The PR read `BLOCKED`, `REVIEW_REQUIRED`,
    `MERGEABLE`, as the plan expected. "Merge with the bypass":
    `gh pr merge 2 --merge --admin`, exit 0. The merge used the bypass. The merge commit is
    `a7a6b30`, its parents `9295d76` and `2b1f388`, signed by GitHub (its key is not in the
    local keyring, so `%G?` gives `E`).
  - **Command 4,** local: `git fetch origin`; `git merge --ff-only origin/release`, a
    fast-forward of `main` from `2b1f388` to `a7a6b30`. `git diff --quiet 2b1f388 main`:
    no difference.
  - **Command 5.** `git tag -m "Release 5" release-2026-12-11 origin/release`.
    `git tag -v release-2026-12-11`: "Good signature", the key ending `4CA6811F18BF7078`,
    object `a7a6b30`. The leak check again: 0 hits. "Push the tag": pushed as a new tag.
  - **Command 6.** The leak check again: 0 hits. "Push main": `2b1f388..a7a6b30`, the
    bypass printed again. CI's run on that push, 48737650215: success.
  - **Command 7.** The release trap was read first, by the projects' guide files (as the
    plan measured) and by the running processes. Three Claude sessions were running from
    `--plugin-dir ../amc-release/`, the checkout's root: this one and two in projects on a
    phase branch, each holding a run lock (a merge stage, a plan stage) with a commit in
    the 20 minutes before. So two Claude projects on a phase branch ran from that
    checkout, where the plan counted one: the second project's guide names this checkout's
    `claude/`. `claude --plugin-dir <root> plugin details amc` (2.1.345) on the release
    checkout's root at release 4: 8 skills, 5 agents; on this checkout's root, release 5's
    tree: 8 skills, 6 agents. The question said both runs and recommended waiting for
    their stops. Your answer: "Pull now". `git -C ~/Projects/amc-release pull --ff-only`:
    exit 0, from `9295d76` to `a7a6b30`.
  - **Command 8,** read-only. `git ls-remote origin`: `main` and `release` at `a7a6b30`;
    `refs/tags/release-2026-12-11` (the tag object `6d06fea`) on `a7a6b30`; PR #1's branch;
    no package branch. `~/Projects/amc-release`: clean, on `release`, at `a7a6b30`, which
    `git describe --tags --exact-match` names `release-2026-12-11` after a `git fetch
    --tags` there; `plugin details` on its root: 8 skills, 6 agents. This checkout: clean,
    and `main`, `origin/main`, `origin/release` and the tag's commit are all `a7a6b30`.
  - **Owed, yours.** The social preview upload. A Claude session started before the pull
    has five AMC agents; it gets the sixth, the Claude reviewer, when restarted.
  - No Codex lap ran. No usage reading was taken, Codex's or Claude's.
- **Step 5, 2026-12-11** (`main` at `3238203` before it; this step's one commit). Claude's
  package is published: `claude-package` on GitHub is `813c3cc`, and an install from the
  marketplace worked in a config folder of its own.
  - **Command 1.** `git fetch`: `origin/release` at `a7a6b30`. `git ls-remote origin`: no
    package branch; no local `claude-package`.
    `python3 tools/release_package.py --from origin/release`: exit 0, the commit `813c3cc`
    on the local branch, "package: origin/release a7a6b30…". The tree, read with
    `git ls-tree` and `git grep`:
    - 61 files: the 60 of `claude/` and `common/` at `origin/release` outside their `tests/`
      folders (7 test files left out), and `LICENSE`, the release's blob. No path under a
      `tests/` folder.
    - `.claude-plugin/plugin.json` at `0.1.0`; `common/` inside.
    - No `skills/*/SKILL.md` holds `/../common`. Each of the 8 is the release's file with
      `${CLAUDE_PLUGIN_ROOT}/../common` swapped for `${CLAUDE_PLUGIN_ROOT}/common`; the
      other 53 files have the release's blob ids. `/../common` is left in two lines of
      prose that describe loading in place (`AGENTS.md:235`, `reference/host-claude.md:12`).
    - Signed: `%G?` gives `G`, the key ending `4CA6811F18BF7078`. No parent.
  - **Command 2.** `bash tools/leak-check.sh`: "leak check: 0 hits; run-time names: read".
    "Push claude-package": `git push origin claude-package`, a new branch.
    `git ls-remote origin refs/heads/claude-package`: `813c3cc`. No CI run started (the
    workflow's push trigger names `main` only; `gh run list` shows none after step 4's).
  - **Command 3,** the trial install, with `CLAUDE_CONFIG_DIR` at
    `~/Projects/amc-probes/release-5/claude-config`, Claude Code 2.1.345. No login was
    needed.
    - `claude plugin marketplace add chironmind/agents-of-mass-construction`: "Successfully
      added marketplace: amc"; its clone is `main` at `a7a6b30`.
    - `claude plugin install amc@amc`: "Successfully installed plugin: amc@amc (scope: user)".
    - `claude plugin list --json`: `amc@amc`, version `0.1.0`, enabled, its `installPath`
      the folder's `plugins/cache/amc/amc/0.1.0`. The folder's `installed_plugins.json`
      records `gitCommitSha` `813c3cc`.
    - The install path holds `common/`. Its 61 files are the package's, each with the
      package's blob id (`git hash-object` against `claude-package`); Claude Code adds an
      empty `.in_use` folder.
    - `claude plugin validate <install path>`: 8 skills, 6 agents, "These checks found
      nothing to report", "Validation passed", exit 0.
    - Your own setup: no file of `~/.claude/plugins/*.json` names the repository.
  - **Command 4.** `codex-session-2.md`, with the values read after the install: the merge
    commit `a7a6b30`; the tag `release-2026-12-11`; the release checkout clean, on `release`,
    at the tag, so its pull is not owed; five Codex projects' guide files name the installed
    copy `~/.codex/plugins/cache/amc-local/amc/0.2.0`, three on a phase branch, one of those
    with a commit in the minute before. No `codex/.package/` folder in this checkout; no
    `codex-package` on GitHub. The prompt carries step 6's lines and its permissions
    paragraph, and adds these, which Codex follows:
    - it stops if `codex-package` is already on GitHub when it starts
    - before the push it checks the package commit: signed, no parent, the tree its README
      describes, version `0.2.0`
    - a trial install that fails because of the package is recorded, with no second push to
      mend it in that session
    - before the reinstall question it reads again that the release checkout is at the tag,
      and which Codex projects are on a phase branch or running; the question gives counts
    - the reinstall's build writes in `~/Projects/amc-release`, outside the workspace
      profile, so it needs the same permission as the other outside writes
    - no file under `codex/` that git tracks changes, so the session has no plan or
      implementation to send for review; a fault found goes in the handback
    - no project name, home path or user name in the handback, a question or a commit
  - `bash tools/leak-check.sh docs/supporting/release-5`: 0 hits. No Codex lap ran. No
    usage reading was taken, Codex's or Claude's. Nothing was pushed but `claude-package`;
    `main` is 2 record commits ahead of `origin/main` once this step is committed.
- **Step 6, 2026-12-11** (Codex's session; `main` at `19873f3` before it; its one commit,
  `2c3b42d`). Its record is `codex-handback-2.md`: `codex-package` published at `c5cecd1`,
  the marketplace install tried, the local copy reinstalled.
- **Step 7, 2026-12-11** (`main` at `2c3b42d` before it; this step's one commit). It ran in
  step 5's session, not a fresh one: you carried on there ("Ok codex is done").
  - **Codex's handback, checked against `codex-session-2.md`: nothing to hand back.**
    - One commit, signed (`%G?` gives `G`), carrying `Backlog: B134`; it adds the handback
      and changes nothing else. The tree was clean.
    - `git ls-remote origin`: `codex-package` at `c5cecd1`, `claude-package` at `813c3cc`,
      `main` and `release` at `a7a6b30`, the tag on `a7a6b30`.
    - The package commit, fetched here as `origin/codex-package` and the same id in
      `codex/.package/release.git` (bare, its `origin` the public repository): `%G?` gives
      `G`, no parent. 101 files, 31 of them under `common/`, all of mode `100644`, as all 83
      files under `codex/` are at the merge commit. `plugin.json` at `0.2.0`; `LICENSE` the
      release's blob; `assets/amc.png`; no path under a `tests/` folder or a cache.
    - The trial install, `~/Projects/amc-probes/release-5/codex-home/plugins/cache/amc-codex/amc/0.2.0`:
      its clone's `HEAD` is the package commit, its 101 files have the package's blob ids
      (`git hash-object`), and it holds no other file outside `.git/`.
    - The reinstalled local copy, `~/.codex/plugins/cache/amc-local/amc/0.2.0`, written at
      12:19: the same 101 files, none extra.
    - `~/Projects/amc-release`: clean, on `release`, at the tag.
    - Your three answers in Codex's session, as the handback quotes them: "Create the bare
      repository", "Push codex-package", "Reinstall now".
    - Not checked here: that the trial left `~/.codex` as it was. The handback reports
      Codex's own comparison of snapshots.
    - Seen in Codex's session: the build's first attempt failed in its sandbox, which
      refused the signing agent (exit 1), and passed with that access. Step 6's permissions
      paragraph did not list it, and the guide's new bullet does not say it.
  - **The two texts,** as this plan's step 7 gives them: `README.md` → "Codex edition" and
    `AGENTS.md` → "Branches and releases" (", or installs from the marketplace", and the
    new bullet).
    - Shown to you in chat before the commit: the one sentence of the bullet that differs
      from the text approved on 2026-12-11, with the approved wording beside it.
    - Steps 5 and 6 showed no line wrong: both installs worked with the commands the texts
      give, and Codex created its repository at your word.
    - The bullet's fetch line was not used in this release. Tried in a scratch bare
      repository under `~/Projects/amc-probes/release-5/`: exit 0, `refs/heads/codex-package`
      at `c5cecd1`.
    - The question's options: "Commit as shown (Recommended)", "Add the signing note", "Not
      yet". Your answer: "Commit as shown (Recommended)".
  - **B134** is removed from `docs/BACKLOG.md` (26 lines) and the roadmap's first item with
    it, the other items renumbered. `python3 tools/backlog.py check`: "96 entries, 0 errors".
  - **Checks with the texts in place.** The suites, each in its own process and its own
    `<check> temp --label release-5` folder: common "Ran 154 tests", OK; Claude "Ran 96
    tests", OK; Codex "Ran 373 tests in 183.829s", OK; tools "Ran 39 tests", OK.
    `claude plugin validate claude`: "Validation passed", exit 0. `bash tools/leak-check.sh`:
    "leak check: 0 hits; run-time names: read".
  - "Released" above and the summary's "**Released.**" paragraph are written. No Codex lap
    ran. No usage reading was taken, Codex's or Claude's.
  - The push of `main` is asked after this commit, on its own; its result is not in this
    record. `git ls-remote origin refs/heads/main` shows whether it ran.
- **After step 7, 2026-12-11** (recorded in a later commit, at your word).
  - "Push main": `git push origin main`, `a7a6b30..4808fd9`, 4 commits, through the ruleset
    bypass. CI's run on that push, 48783775932: `checks` passed in 3m14s, every step.
    `git ls-remote origin`: `main` at `4808fd9`, `release` and the tag at `a7a6b30`, both
    package branches.
  - "delete the two trial install folders": `claude-config` and `codex-home` under
    `~/Projects/amc-probes/release-5/` were deleted, and the emptied folder with them. No
    running process had either as its config folder or its working folder. Your own
    `~/.claude/plugins` and Codex's reinstalled local copy were left in place.
- **Every step is done.** What is left is under "Released" → "Still owed".
