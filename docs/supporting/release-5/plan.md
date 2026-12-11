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

## Decisions this plan makes without you. You can overturn any of them.

1. Review order: Opus 5.5 first, its findings fixed, then Codex, so Codex's laps read the
   fixed plan.
2. Codex's package is built in a Codex session, not by me: its destination,
   `codex/.package/release.git`, is in Codex's area.
3. Each install is tried in a config folder of its own under `~/Projects/amc-probes/release-5/`,
   so your installed plugins and the projects mid-run are untouched.
4. B134 stays `open` through the merge (the release itself resolves it) and is removed with
   its roadmap item when the texts are committed (step 7).
5. The tool-facts re-check is d0003's, of 2026-12-07; it is not repeated at 2.1.345 and
   0.175.0, and CI's pins stay.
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
2. **One vendor in the repo at a time.** I never write under `codex/`, by any tool. You start
   and end Codex's sessions, each from a prompt file.
3. **Outward commands** (push, PR, merge, tag, the release-checkout pull) are each asked on
   their own, with a chat line first. Approving this plan is your word for the local signed
   commits a step names, and for nothing outward.
4. **The leak check before every push**, private list included: 0 hits, or stop.
5. **Stop and ask** at a suite failure, a git state the step does not expect, a refused
   command or a usage stop. Never work around one.
6. **Suites:** each in its own process, `TMPDIR` from `<check> temp --label release-5`,
   `PYTHONDONTWRITEBYTECODE=1`, stderr to a file there. Nothing under `/tmp`.
7. **From step 4's first push until `main` is fast-forwarded to `origin/release`,** nothing
   is committed on `main`. A stop in between prints what ran, the PR's number and the next
   owed command.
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
  review-lap command), run in the foreground; its request names the plan's own commits.
  Kept as `review/codex-plan-lap-<n>*.md`. Findings fixed; laps repeat until "ready".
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
- **The PR text,** `docs/supporting/release-5/pr.md`, shaped like
  `docs/supporting/release-3/pr.md`: what is in it by area; **what it removed, by path**
  (whole files from `git diff --no-renames --diff-filter=D --name-only origin/release main`,
  2 today; parts of kept files from d0003's three closeouts and Codex's records, each path
  checked with git); what breaks; how it was reviewed; the suites; the known gaps; the two
  attribution lines. Under 65,536 characters. Commit. Stop.

### Step 4: the release (each command at your word)

1. `git push origin main`. I then read whether CI started on the push (never seen yet) and
   that PR #1 shows merged. Reminder to you: the social preview upload in GitHub's settings.
2. `gh pr create --base release --head main --title "Release 5: the marketplace" --body-file docs/supporting/release-5/pr.md`
3. `gh pr checks <n> --watch`: `checks` must pass. Then `gh pr merge <n> --merge`, a merge
   commit. If GitHub refuses for the missing approval, I stop and show you its message; no
   `--admin` unasked.
4. `git fetch origin`; `git merge --ff-only origin/release` on `main`. Local.
5. `git tag -m "Release 5" release-<date> origin/release`; `git tag -v`; `git push origin release-<date>`.
6. `git push origin main`.
7. `git -C ~/Projects/amc-release pull --ff-only`. The question says one Claude project on a
   phase branch loads that checkout. A "not yet" is recorded as owed.
8. Read-only: `git ls-remote origin` for `main`, `release` and the tag;
   `~/Projects/amc-release` clean on `release`. "Progress", commit. Stop.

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
4. Write `codex-session-2.md` with the values read now (the merge commit, the tag, which
   Codex projects are on a phase branch). "Progress", commit. Stop.

### Step 6: Codex's session (`codex-session-2.md`)

You start it. Codex follows `codex/README.md` → "Prepare a release package":
- creates the bare `codex/.package/release.git` with the public repo as its remote, then
  `python3 codex/scripts/amc_package_release.py --from <the merge commit> --destination codex/.package/release.git`
- `git -C codex/.package/release.git push origin codex-package`, at your word in that session
- a trial install with `CODEX_HOME` under `~/Projects/amc-probes/release-5/`:
  `codex plugin marketplace add chironmind/agents-of-mass-construction`,
  `codex plugin add amc@amc-codex`, `codex plugin list --json`
- the local reinstall of `amc@amc-local` from the release checkout (the guide's existing
  step) only at your word: it replaces the copy five projects point at, three mid-deliverable
- `codex-handback-2.md` on `main`: the package commit, its tree, the install's result.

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
  >   `codex/.package/release.git` (ignored); on a machine without it, create it and fetch the
  >   published `codex-package` into it first. Run `python3 codex/scripts/amc_package_release.py
  >   --from <the release merge commit> --destination codex/.package/release.git`, then
  >   `git -C codex/.package/release.git push origin codex-package`; the maintainer pushes. The
  >   script writes that repository's branch only: it never pushes, fetches or tags.

  Where steps 5 and 6 showed a command to be wrong, I show you the corrected line in chat
  and ask before it goes in.
- B134 and roadmap item 1 are removed; `python3 tools/backlog.py check`.
- Check `codex-handback-2.md`; the four suites; the leak check.
- "Released" in `plan.md` (the PR, the merge commit, the tag, both package commits, both
  installs); `summary.md` gains "**Released.**" and says what comes next. Commit.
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

## Progress

- **Step 0, 2026-12-11** (`main` at `e96ebfa` before it). The plan was approved in plan
  mode's dialog, context kept. Saved: this file, `summary.md` and `codex-session-1.md`.
  `python3 tools/backlog.py check`: 96 entries, 0 errors. `bash tools/leak-check.sh
  docs/supporting/release-5`: 0 hits. Nothing pushed. No usage reading was taken.
- **Next: step 1,** the plan's reviews.
