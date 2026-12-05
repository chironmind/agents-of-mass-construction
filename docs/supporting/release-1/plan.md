---
type: plan
summary: Release 1, top to bottom - one fixed order, one step at a time, one vendor in the repo at a time: the step-0 baseline, Codex's adaptation to groups 4 and 5, Claude's review of it, Codex's four review laps one by one with fixes between, the release gate, the release (merge commit, signed tag, ~/Projects/amc-release, dev), Codex's package from the release, and the close. Approved by the owner 2026-11-21. The one-page version is summary.md.
backlog: B1, B2, B3, B4, B5, B6
status: approved
---

# Release 1, top to bottom

"You" is the maintainer. The one-page version is `summary.md` beside this file; the PR text
is `pr.md`; Codex's session prompts are `codex-session-<n>.md`. Approved by the owner on
2026-11-21 in plan mode. Each step's state is recorded under "Progress" at the end.

## Context

Release 1 = `codex/deliverable-plan` (385 commits past `main` at `f035770d`) merged to `main`,
as `docs/supporting/backlog/plan.md` design 5 and `AGENTS.md` → "Branches and releases" say.
What is left before it is Codex's adaptation to groups 4 and 5, Codex's four review laps
(B3 lap 4, B5 lap 1, B6 lap 1, B1/B2 lap 1), and the release steps. Codex's week and the
Fable week have reset (owner, 2026-11-21). The last Codex reading on disk (98%, 2026-11-19
16:50) predates the reset; step 1's session writes a fresh one before any lap runs.

The owner's words, 2026-11-21: "Ok so both codex and fable are restored, let's come up with a
solid plan where we go top to bottom and we don't need to be concerned about having to do
this again." To the question about the demo and project-a: "You're looking too big picture, I'm
talking about in this release, we need to keep things in a consistent order, not try to do
too much at once and get our wires crossed".

## Rules for every step (the "uncrossed" rules)

1. **One step at a time.** A step is finished when:
   - the four suites pass (`common/tests`, `claude/tests`, `codex/tests`, `tools`) with
     `TMPDIR` under `~/Projects/amc-probes/release-1/`, and Codex's failing set is compared
     by test id against the step-0 baseline until step 1 empties it
   - `tools/backlog.py check` is clean
   - its commits are signed and carry `Backlog:` lines
   - its record is written

   The next step starts only then.
2. **One vendor in the repo.** While a Codex session runs, Claude makes no edit and no commit.
   While Claude fixes, no Codex session runs. The owner starts and ends Codex's sessions.
   Claude never launches Codex as an author; it runs only read-only `codex exec` review laps.
3. **One lap at a time:**
   - Before each lap, `<check> budget --codex-laps 1` (the host's usage gate) runs, and its
     request is updated with every fix commit since it was written.
   - After each lap: the reply and metadata are recorded (`codex-meta`), triaged once, fixes
     are committed with tests, and the suites pass.
   - A subject with an open blocking finding gets its next lap before any other subject's lap.
4. **Every finding goes to exactly one place:**
   - fixed, in a commit that names it
   - deferred into a named backlog entry (its "What is known") or a `docs/KNOWN-ISSUES.md` line
   - or, for `codex/`, handed to Codex in the next session's prompt

   Minor findings are decided by context. Blocking findings are fixed.
5. **Stop and ask the owner** on any of these:
   - a subject at its lap limit (5)
   - a usage-gate stop
   - a suite failure not explained by the step
   - a finding that needs a decision of the owner's
   - a git state that is not what the step expects

   Never work around one.
6. **Order around shared sections** (`AGENTS.md` → "Backlog", rule 4). After each commit to
   B3, run `drift B4 --since <last>` and `drift B6 --since <last>`. A change found is read and
   noted before the next lap.
7. **A fresh context for each step.** The owner, 2026-11-21: "We need to clear context
   between each step to avoid it growing out of hand".
   - When a step is finished, the session stops. It does not start the next step. The owner
     types `/clear`; only the owner can.
   - Steps 3a, 3b, 3c and 3d each count as a step.
   - The next session starts from this prompt, the same for every step:

     > Continue release 1. Read `AGENTS.md`, `claude/AGENTS.md`, then
     > `docs/supporting/release-1/plan.md`: "Rules for every step" and "Progress". Do the
     > step that "Progress" names as next, and only that step.

   - **Usage, not dollars.** The owner, 2026-11-21: "I'm going to run usage at the start of
     each session so you can do a cost diff but dollar cost I don't care about. usage is
     what matters to me, also let's not waste any tokens on this kind of stuff." The session
     writes the `/usage` readings from its start into "Progress"; their difference from the
     previous step's is what that step used. No dollar cost is estimated, measured or
     recorded, and nothing is run to measure usage beyond rule 3's gate.
   - A session carries nothing the next one needs that is not in "Progress", a committed
     record or the memory. After every commit of a step, "Progress" says what comes next, so
     the owner can also clear in the middle of a long step, such as while Codex works.

## Step 0: baseline and records (Claude)

- **Baseline**, written into `docs/supporting/release-1/plan.md` → "Baseline":
  - the four suites, with Codex's failing test ids (58 expected)
  - `check`
  - `commits B1` to `B6`
  - `git status`, and that `origin/main` is an ancestor of `HEAD`
- **Files** (done at step 0):
  - Move `docs/supporting/backlog/release-1.md` to `docs/supporting/release-1/plan.md` and
    rewrite it as this plan's full version, keeping the old runbook's gate and release steps
    as sections.
  - Move `release-1-pr.md` to `docs/supporting/release-1/pr.md`.
  - Add `summary.md` (Part 1 above) and `codex-session-1.md` (the prompt below).
  - Update the paths that pointed at the old files: `backlog/plan.md` → "Build record", the
    memory, and the backlog handover note.
- Commit: `docs: release 1 - the plan, top to bottom`, with `Backlog: B2`.

## Step 1: Codex adapts its edition (a Codex session the owner starts)

The prompt, `docs/supporting/release-1/codex-session-1.md`. The owner starts Codex in
`~/Projects/amc` on `codex/deliverable-plan` and points it at this file.

> **Scope:** adapt the Codex edition to the shared changes of groups 4 and 5, on this branch,
> editing only `codex/`. Read, in order:
> 1. `docs/supporting/readiness-records/codex-handover.md`, including its last section
>    (2026-11-20). Classify `for-each-ref --contains` and `merge-base --is-ancestor` as reads
>    in your `git` hook. It carries group 3's receipt drop and group 1's three marker tests
>    (`reviewer-route-removal/codex-handover.md`).
> 2. `docs/supporting/one-policy/codex-handover.md`.
> 3. `docs/supporting/backlog/codex-handover.md`, points 2 and 3 only:
>    - record the owner's RC3 deferral (B37) in your own records
>    - correct the 2026-11-12 plan's state line
>
>    Point 1 (the package from the release) is a later session.
>
> **Not in scope:**
> - no change under `common/` or `claude/`; a change you find `common/` needs goes in your
>   handback note
> - no package install, no project-p run
> - no other work
>
> **Done when:**
> - All four suites pass with `TMPDIR` outside `/tmp` and outside this repo: `common/tests`,
>   `claude/tests`, `codex/tests` and `tools`, from the repo root.
> - Each commit is signed, names the handover note it follows, and carries `Backlog: B3` or
>   `Backlog: B4`.
> - `python3 tools/backlog.py check` passes.
>
> **Handback:** write `docs/supporting/release-1/codex-handback-1.md`:
> - your commits
> - the suites' results by count, with any remaining failing test ids and why
> - anything the notes asked that you did not do, and why
> - what a reviewer of your adaptation should read
>
> Then stop.

## Step 2: check and review Codex's adaptation (Claude)

1. Read the handback.
2. Run the four suites. Codex's suite should pass fully; any failure left must be explained
   in the handback, or the step stops.
3. Run `commits B3` and `commits B4`. Undeclared `codex/` sections are added to the entries;
   they are declared as whole files today.
4. Run `drift`.
5. Review the adaptation: one fresh read-only Opus subagent, given a request I write at
   `docs/supporting/release-1/review/codex-adaptation-lap-1-request.md`. Its reply and
   metadata go beside it, and its cost is measured from its transcript.
6. Triage:
   - a blocking finding in `codex/` goes into `codex-session-2.md` for the owner to start,
     then this step repeats
   - minor findings are decided by context
7. Commit the records with `Backlog: B3, B4`.

## Step 3: Codex's review laps, one at a time (Claude runs `codex exec`)

The command is `claude/reference/host-claude.md` → "Review lap". Outputs go in
`~/Projects/amc-probes/release-1/<lap>/`, deleted after recording. Each lap is recorded as
`implementation-lap-<k>.md` with its triage, in its group's `review/` folder.

- **3a.** B3, group 4's lap 4 (`readiness-records/review/implementation-lap-4-request.md`).
  Its request is first updated to name step 1's adaptation commits as context (Codex wrote
  them, so they are not under review here) and the pre-review fix `7b055e16`. Fix, then
  `drift B4` and `drift B6`. Follow-up laps until ready.
- **3b.** B5, group 11's lap 1.
- **3c.** B6, group 15's lap 1.
- **3d.** B1 and B2, the backlog build's lap 1.

After each lap, `<check> codex-meta` records Codex's model and effort.

## Step 4: the release gate (Claude)

Every item of the runbook's gate (the old `release-1.md` §1):
- Codex's adaptation is in and reviewed.
- The four laps are ready.
- B1 to B6 are set to `done`, committed with `Backlog: B1, B2, B3, B4, B5, B6`.
- `list` shows no Now entry still open, `check` is clean, and `commits B1` to `B6` pass.
- RC3 is deferred (B37).
- The four suites are green, with no failing Codex test left.
- `claude plugin validate claude` passes.
- The tree is clean, and `origin/main` is an ancestor of `HEAD`.

## Step 5: the release (each command at the owner's word)

The runbook's steps 2 to 7:
1. `git push -u origin codex/deliverable-plan`.
2. `gh pr create … --body-file docs/supporting/release-1/pr.md`. The PR text's placeholders
   are first filled from steps 3 and 4.
3. `gh pr merge <n> --merge` (a merge commit, never a squash).
4. A signed tag `release-YYYY-MM-DD`, pushed.
5. `git clone https://github.com/chironmind/agents-of-mass-construction ~/Projects/amc-release`.
6. `git switch -c dev origin/main` and `git push -u origin dev`.

## Step 6: Codex's package from the release (a Codex session the owner starts)

`codex-session-2.md` (or 3), from `backlog/codex-handover.md` point 1:
1. Build the package in `~/Projects/amc-release`.
2. Point `amc-local` at it.
3. Remove and re-add the plugin.
4. Compare the package hash.

It does not run project-p: that is a later step.

## Step 7: close (Claude, on `dev`)

1. Run `claude --plugin-dir ~/Projects/amc-release/claude plugin details amc`: 8 skills and
   5 agents.
2. Drop the "until the first release" text (the runbook's step 11).
3. Add a "Released" section to `docs/supporting/release-1/plan.md`: the PR, the merge and tag
   commits, the suites, the laps, and the costs.
4. Update the memory.
5. Commit with `Backlog: B1, B2`, and push `dev` at the owner's word.

Next, each as its own plan when the owner says: the demo run from the release, then project-a's
move (the runbook's step 9).

## Verification

- Each step's finish line is its own check (rule 1).
- Release 1 is done when all of these hold:
  - `main` holds the merge commit, and `release-YYYY-MM-DD` points at it.
  - `~/Projects/amc-release` is on it.
  - `dev` exists.
  - Codex's installed package hash equals the release's.
  - `plugin details` from the release lists 8 skills and 5 agents.
  - The release record is committed on `dev`.

## Baseline (step 0, 2026-11-21, at `e74de494`)

- **Suites**, run with `TMPDIR` under `~/Projects/amc-probes/release-1/`:
  - common: 150 tests, OK
  - Claude: 104 tests, OK
  - `tools`: 31 tests, OK
  - Codex: 290 tests, 2 failures and 56 errors. That is 58 failing, the same set by test id as on 2026-11-20 (listed at the end), all waiting on step 1.
- **Backlog:** `tools/backlog.py check`: 57 entries, 0 errors. `commits B1` to `B6`: every touched section declared. B3 and B4 only note that their `codex/` files are not touched yet.
- **Git:** the tree is clean, and `origin/main` (`f035770d`) is an ancestor of `HEAD`.

## The gate (step 4; all must hold)

Check from the repo root, on `codex/deliverable-plan`, with `TMPDIR` outside `/tmp` and
outside this repo (for example `~/Projects/amc-probes/release-1/`, removed after).

- [x] **Codex's adaptation** for groups 4 and 5 is committed on this branch. Its handover
      notes: `docs/supporting/readiness-records/codex-handover.md` (including the
      2026-11-20 section on `for-each-ref` and `merge-base` in its `git` hook) and
      `docs/supporting/one-policy/codex-handover.md`.
- [x] **Codex's laps are recorded ready:**
  - group 4's lap 4 (`readiness-records/review/implementation-lap-4-request.md`)
  - lap 1 of group 11 (`launches-and-usage/review/implementation-lap-1-request.md`)
  - lap 1 of group 15 (`small-claude-items/review/implementation-lap-1-request.md`)
  - lap 1 of the backlog build (`backlog/review/implementation-lap-1-request.md`)
  - group 5's lap 4 was already ready (`060c59e2`)

  Each lap's findings are triaged and any fix committed with its `Backlog:` line.
- [x] **The backlog:**
  - B1 to B6 are set to `done`. Before the first release, `done` means ready on this branch.
  - `python3 tools/backlog.py list` shows no Now entry other than `done` or `closed`.
  - `check` exits 0.
  - `commits B1` to `B6` show every touched section declared.
  - `drift` is read, and any change after approval is looked at; use `--since <rev>` for changes already looked at.
- [x] **Release conditions** in `docs/KNOWN-ISSUES.md` are met, or deferred by a recorded
      owner decision. Today the only one is RC3 (R7 L1-4), which is deferred (B37). Codex has
      recorded the deferral in its own records (handover point 2).
- [x] **The suites all pass:**
  - `python3 -m unittest discover -s common/tests`, `-s claude/tests`, `-s codex/tests`
    and `-s tools`. The Codex suite passes once its adaptation lands; today it has 58
    failures, all waiting on it.
  - `claude plugin validate claude` passes; the marketplace warnings are expected.
- [x] `git status --short` is empty, and `git merge-base --is-ancestor origin/main HEAD`
      holds, so the merge cannot conflict. It held on 2026-11-20: `main` was still
      `f035770d`.

## The release steps (steps 5 to 7 run these)

1. **Mark the release in the backlog.** Set B1 to B6 to `done` and run `check`. Commit:
   `backlog: release 1 - B1 to B6 done`, with `Backlog: B1, B2, B3, B4, B5, B6`.
2. **Push the branch** (owner's word): `git push -u origin codex/deliverable-plan`.
3. **Open the PR** (owner's word):

   ```
   gh pr create --base main --head codex/deliverable-plan \
     --title "Release 1: deliverables, one review policy, the backlog" \
     --body-file docs/supporting/release-1/pr.md
   ```

   Wait for the PR's checks if any run (`gh pr checks <n> --watch`), and merge only when
   they pass (the lesson of B45).
4. **Merge** (owner's word): `gh pr merge <n> --merge`. **Use a merge commit, never a
   squash or rebase.** The backlog's `Commits` and `Approved at` fields name commits on this
   branch, and `commits` and `drift` only work while those commits stay in `main`'s history.
   This merge is also the owner's acceptance and release decision, which Codex's
   2026-11-16 handoff keeps as "later, separate actions" (its `final-handoff.md`).
5. **Tag the release** (owner's word). Tags are signed automatically (`tag.gpgSign`):

   ```
   git fetch origin
   git tag -m "Release 1" release-YYYY-MM-DD origin/main
   git push origin release-YYYY-MM-DD
   ```

6. **The release checkout**, which nobody works in:

   ```
   git clone https://github.com/chironmind/agents-of-mass-construction ~/Projects/amc-release
   git -C ~/Projects/amc-release log -1 --format='%h %d'
   ```

   The last command should show `main` at the tagged merge.
7. **The dev branch** (owner's word for the push), in `~/Projects/amc`:

   ```
   git switch -c dev origin/main && git push -u origin dev
   ```

   `codex/deliverable-plan` retires. Delete it locally and on GitHub only at the owner's
   word, after `dev` is in use.
8. **The Claude edition from the release:**
   - Run `claude --plugin-dir ~/Projects/amc-release/claude plugin details amc`. It
     should list 8 skills and 5 `amc:amc-*` agents.
   - Run `python3 ~/Projects/amc-release/common/scripts/amc_check.py --host ~/Projects/amc-release/claude status`
     in project-a. This only reads.
9. **project-a moves** (in a project-a session at the owner's word, never from AMC; D2):
   - `CLAUDE.md`:34 becomes `claude --plugin-dir ~/Projects/amc-release/claude`.
   - `AGENTS.md`:77: both `~/Projects/amc/` paths become `~/Projects/amc-release/`.
   - Commit in project-a.
   - project-a's first AMC run re-points the user status line at the release copy by itself
     (`amc_statusline.py --install` prints `updated`); no manual edit. A trial from `dev`
     points it back until the next release run (known gap B38).
10. **Codex's side** (Codex, by its handover, `backlog/codex-handover.md` point 1), in
    `~/Projects/amc-release`:
    1. Build the package: `python3 codex/scripts/amc_package.py`.
    2. Point `~/.codex/config.toml`'s `amc-local` source at `~/Projects/amc-release/codex`.
    3. Remove and re-add `amc@amc-local`.
    4. Compare the installed `amc-package.json` hash with the release's.
    5. Confirm that project-p runs from it.
11. **Text that says "until the first release"**, on `dev`. A small commit with
    `Backlog: B1, B2` changes these lines:
    - `AGENTS.md` → "How changes are made": "Until the first release, that is
      `codex/deliverable-plan`; `dev` is created from the first released commit." Drop it.
    - `AGENTS.md` → "Backlog" (statuses) and `docs/supporting/backlog/plan.md` design 1:
      the "before the first release" clause of `done`. Drop it.
    - `claude/AGENTS.md` → Commands and "How changes are made": the "(until the first
      release …)" note and "(until the first release, `codex/deliverable-plan`)". Drop both.
    - `CLAUDE.md`: no change needed.
12. **Records.** Add a "Released" section at the end of this file: the PR number, the merge
    and tag commits, the date, the suite results and Codex's laps. B2 is already `done`: it
    was set at the gate with B1 and B3 to B6 (step 4).

## After the release

- Projects load `~/Projects/amc-release`. All work happens on `dev`. The next release goes
  through the same gate, by PR `dev` → `main`, with a merge commit.
- The Next entries are built with AMC itself (B8 first), which ends known gap B7 at the
  charter sitting (B17).

## Progress

- 2026-11-21, step 0: done. The baseline is above; the files are in this folder.
- 2026-11-21, step 1: done. Codex adapted its edition in `d8541ee4` (B3), `4435cb29` (B4) and
  `459498e2` (the RC3 deferral and the 2026-11-12 plan's state), and handed back in
  `d96ee850` (`codex-handback-1.md`). The handback gives Codex's weekly reading as 1% at
  13:07 UTC, with its reset on 2026-11-28 at 12:53 UTC; step 3 reads it again before each lap.
- 2026-11-21, step 2: done.
  - **Suites:** common 150, Claude 104, Codex 287 and `tools` 31, all OK. The step-0 failing
    set is empty.
  - **Backlog:** B3 and B4 declare the `codex/` sections the commits show. `check` is clean,
    and `commits B3` and `commits B4` find every touched section declared.
  - **Drift since `ccffab4b`:** B4 and B6, none. B3: `host-codex.md` → "Review lap" in
    `4435cb29`, which is B3's own handed-over change.
  - **Review:** ready, with no BLOCKING finding and 8 MINOR, all triaged in
    `review/codex-adaptation-lap-1.md`. One is settled in B3, three are known-issues lines
    ("Codex adaptation L1-1", "L1-2", "L1-5") and four are deferred into B13. No Codex
    session is needed before the release.
  - **Cost at list:** the reviewer $6.35 (Opus 5.5), measured.
- 2026-11-21, the owner on the 8 MINOR findings: "Let's ask codex to fix the minor issues
  this time". They go to Codex in `codex-session-2.md`, before the release. The known-issues
  lines and B13's bullet stay until each fix is checked.
- 2026-11-21, Codex's session 2: done. It fixed all eight in `045c8dd8` (B3: findings 3, 4, 6,
  7), `10389ce5` (B4: findings 1, 2, 5) and `228bcf49` (finding 8), and handed back in
  `b541acd3` (`codex-handback-2.md`).
- 2026-11-21, step 2 repeated: done.
  - **Suites:** common 150, Claude 104, Codex 295 and `tools` 31, all OK.
  - **Backlog:** B3 and B4 declare the newly touched sections. `check` is clean, and
    `commits B3` and `commits B4` find every touched section declared.
  - **Drift since `f0b2f313`:** B3 and B6, none. B4: one corrected sentence of
    `host-codex.md` → "Review lap" in `045c8dd8`, which finding 4 asked for.
  - **Review lap 2:** ready. All eight findings are RESOLVED. 2 new MINOR findings, both in
    the fixes, are known-issues lines "Codex adaptation L2-1" and "L2-2"
    (`review/codex-adaptation-lap-2.md`). "L1-1" and "L1-2" and B13's bullet are removed;
    "L1-5" stays as a difference between the editions.
  - **Cost at list:** the reviewer $3.45 (Opus 5.5), measured.
- 2026-11-21, the owner's choice on "L2-1" and "L2-2": "Codex fixes both (Recommended)".
  They go to Codex in `codex-session-3.md`. The two lines stay until each fix is checked.
- 2026-11-21, Codex's session 3: done. It fixed both in `c27464b8` (the lock) and `3e80c3e5`
  (the message), and handed back in `16ea6468` (`codex-handback-3.md`).
- 2026-11-21, step 2 repeated again: done.
  - **Suites:** common 150, Claude 104, Codex 297 and `tools` 31, all OK.
  - **Backlog:** B4 declares the newly touched sections. `check` is clean, and `commits B3`
    and `commits B4` find every touched section declared.
  - **Drift since `7993152c`:** B3, B4 and B6, none.
  - **Review lap 3:** ready. Both findings are RESOLVED, so "L2-1" and "L2-2" are removed.
    1 new MINOR finding, a narrowed sentence of the stage prompt, is the known-issues line
    "Codex adaptation L3-1" (`review/codex-adaptation-lap-3.md`).
  - **Cost at list:** the reviewer $1.98 (Opus 5.5), measured. The three laps: $11.78.
- 2026-11-21, the owner's choice on "L3-1": "Codex changes it, no new lap (Recommended)". It
  goes to Codex in `codex-session-4.md`: that one sentence only. The line stays until the
  change is checked.
- 2026-11-21, Codex's session 4: done. It changed the sentence in `f915dd04` and handed back
  in `c214a375` (`codex-handback-4.md`).
- 2026-11-21, step 2: finished.
  - **The change:** one line, the reviewer's sentence word for word, checked with no review
    lap. "L3-1" is removed.
  - **Suites:** common 150, Claude 104, Codex 297 and `tools` 31, all OK.
  - **Backlog:** `check` is clean, `commits B3` and `commits B4` find every touched section
    declared, and `drift` since `5389aaaa` shows none for B3, B4 or B6.
  - **The review in all:** three laps, eleven MINOR findings, no BLOCKING one, all fixed by
    Codex in its sessions 2 to 4. One known-issues line stays, "Codex adaptation L1-5".
  - **Codex's adaptation commits, for step 3's requests:** `d8541ee4`, `4435cb29`,
    `459498e2`, `045c8dd8`, `10389ce5`, `228bcf49`, `c27464b8`, `3e80c3e5`, `f915dd04`.
  - **Cost at list:** the three reviewers $11.78 (Opus 5.5), measured.
- 2026-11-21, step 3a: done. Group 4's lap 4 (B3) is ready.
  - **The request** was updated first (`15ede20c`). It names the change's own commits
    (`03e1d119` to `80bc8c1d`, and `7b055e16`) in place of a diff to `HEAD`, which has since
    taken in other work. As context it names Codex's nine adaptation commits and the later
    work on the same files.
  - **The lap** (`cef1396e`; `readiness-records/review/implementation-lap-4.md` and its
    triage): ready, with no BLOCKING finding. Plan findings L2-2, L3-1 and L3-2 are
    RESOLVED. L1-6 stays deferred, as triaged at plan lap 3. No follow-up lap.
  - **Its 2 new MINOR findings**, decided by context:
    - L4-2 is fixed in `cef1396e`, with a test: `status` now reports a lap whose metadata
      file is not valid JSON and carries on.
    - L4-1 is the known-issues line "Readiness records L4-1": `review` can write over a
      committed record outside the review ledger. It has not happened (RULE-20).
  - **Suites:** common 151, Claude 104, Codex 297 and `tools` 31, all OK.
  - **Backlog:** B3 declares `_saved_review_text`, which the fix touched. `check` is clean,
    and `commits B3` finds every touched section declared.
  - **Drift since `15ede20c`:** B3, B4 and B6, none.
  - **Codex's usage:** the gate said `ok`. The lap took 5 min 38 s and 2,436,836 tokens, 93%
    of them cached. Its weekly reading was 3% before and after.
  - **Cost at list:** the lap about $4.40, at rates for `gpt-6-astra` taken from secondary
    sources ($10, $1 and $50 per million of input, cached input and output). The session
    $8.06 (Fable 5.2), measured up to this record.
- 2026-11-21, step 3b: done. Group 11's lap 1 (B5) is ready.
  - **The request** was updated first (`ada94807`). It names the change's own commits
    (`ba4f3bd3` to `ba5f2a23`, and `c502585b`) in place of a diff to `HEAD`, and gives its
    line numbers as they are at `HEAD`: `71c55597` and `c502585b` had moved them. As context
    it names Codex's nine adaptation commits and `71c55597`, the one later commit on a file
    of the change. No fix had been made to the change since `c502585b`.
  - **The lap** (`a255e2ab`; `launches-and-usage/review/implementation-lap-1.md` and its
    disposition): ready, with no finding of either severity. Nothing was fixed or deferred,
    and no known-issues line was added. No follow-up lap.
  - **Suites:** common 151, Claude 104, Codex 297 and `tools` 31, all OK, before the request's
    commit and again with the lap's records in the working tree.
  - **Backlog:** `check` is clean, and `commits B5` finds every touched section declared.
    B5 shares two sections with B11, which is not built; this step changed neither.
  - **Codex's usage:** the gate said `ok`. The lap took 4 min 10 s and 1,138,827 tokens, 90%
    of them cached. Its weekly reading went from 3% to 4%.
  - **Cost at list:** the lap about $2.55, at the same secondary-source rates as 3a's. The
    session $5.24 (Fable 5.2), measured up to this record.
- 2026-11-21, step 3c: done. Group 15's lap 1 (B6) is ready.
  - **The request** was updated first (`940f6323`). It names the change's own commits
    (`f6a39536`, `71c55597` and `a7441a1b`, and `73b5c232`) in place of a diff to `HEAD`,
    and gives its line numbers as they are at `HEAD`: later commits had moved four of them.
    It words the build's first choice as `73b5c232` left the scratch test. As context it
    names Codex's nine adaptation commits and the later commits on three files of the
    change (`claude/AGENTS.md`, `docs/KNOWN-ISSUES.md` and `changes.md`), none of which
    changed the change's own text. No fix had been made to the change since `73b5c232`.
  - **The lap** (`98206a7c`; `small-claude-items/review/implementation-lap-1.md` and its
    triage): ready, with no BLOCKING finding. No follow-up lap.
  - **Its 2 MINOR findings**, decided by context: L1-1 (the builder's and writer's `TMPDIR`
    for test runs) and L1-2 (the "Scratch" section gives the session no rule for project
    commands) are the Claude pre-review's findings 1 and 2 again. Both stay deferred in
    B16, where `73b5c232` put them; B16's entry now names this lap. Nothing was fixed, and
    no known-issues line was added.
  - **Suites:** common 151, Claude 104, Codex 297 and `tools` 31, all OK, before the request's
    commit and again with the lap's records in the working tree.
  - **Backlog:** `check` is clean, and `commits B6` finds every touched section declared.
    `drift B6` shows no declared section changed after approval.
  - **Codex's usage:** the gate said `ok`. The lap took 4 min 19 s and 1,290,343 tokens, 91%
    of them cached. Its weekly reading was 4% before and after.
  - **Cost at list:** the lap about $2.69, at the same secondary-source rates as 3a's. The
    session $5.72 (Fable 5.2), measured up to this record: $1.10 for 5.52M re-read tokens,
    $2.92 for 182k newly cached and $1.70 for 42k of output.
  - **`/usage` at this session's start** (17:18 UTC): session 19%, week 7%, Fable week 10%.
    From here on, rule 7 records these readings in place of dollar costs.
- 2026-11-21, step 3d: done. The backlog build's lap 1 (B1 and B2) is ready.
  - **Before the lap,** the two planned pairs `overlaps` had marked were settled
    (`516f950c`). B1's plan and summary name B6 and B11, and their entries name B1. The
    overlap is on paper only: B1 declares `claude/AGENTS.md` whole, and its commits never
    changed "Verified tool facts". `overlaps` exits 0.
  - **The request** was updated next (`54985d0c`). It names every commit of the change
    (`384073ff`, `7b243764`, `d4612855`, `72dd2024`, `ae89e129`, `d2b3ef92` and
    `516f950c`); before, the pre-review's fix was not named. As context it names Codex's
    nine adaptation commits, the release runbook and the later commits on
    `docs/BACKLOG.md` and `docs/KNOWN-ISSUES.md`. It cites no line of code. No other fix
    had been made to the change since `d2b3ef92`.
  - **The lap** (`32fdad1a`; `backlog/review/implementation-lap-1.md` and its triage):
    ready, with no BLOCKING finding. No follow-up lap.
  - **Its 2 MINOR findings**, decided by context, both fixed in `32fdad1a`:
    - L1-1: B24 declared the class `Lifecycle`, which does not key its methods, so
      `overlaps` missed what B24 shares with B20, B21 and B22. B24 names the methods now. A
      scan found the same in B21 (`_Core`) and B10 (`Source`), fixed the same way.
      `AGENTS.md` → "Backlog" and the entry template now say that a class name alone keys
      only the lines outside its methods. `tools/backlog.py` is unchanged.
    - L1-2: the build record gave 27 `tools` tests at the build, and the committed suite
      has 28. Both counts are corrected, with a note.
  - **Suites:** common 151, Claude 104, Codex 297 and `tools` 31, all OK, before the step's
    first commit and again with the fixes and the lap's record in the working tree.
  - **Backlog:** `check` is clean, and `commits B1` to `B6` find every touched section
    declared. `overlaps` exits 0 with 11 planned pairs, each naming the other.
  - **Drift since `15ede20c`:** none, for every entry with a plan (B1 to B6, B10, B11).
  - **Codex's usage:** the gate said `ok`. The lap took 5 min 15 s and 2,503,810 tokens, 94%
    of them cached. Its weekly reading went from 4% to 5%.
  - **`/usage` at this session's start** (about 17:50 UTC): session 27%, week 8%, Fable
    week 12%. Against 3c's reading, step 3c's session used 8 points of the session window, 1 of
    the week and 2 of the Fable week.
- 2026-11-21, step 4: done. The release gate holds: all six items of "The gate" above are
  ticked.
  - **Codex's adaptation:** its nine commits (`d8541ee4` to `f915dd04`, listed at step 2)
    are on this branch, reviewed ready in three laps.
  - **The laps:** each record's `verdict` is `ready`: group 4's lap 4, and lap 1 of group
    11, of group 15 and of the backlog build. Group 5's lap 4 was ready at `060c59e2`. No
    finding is open.
  - **The backlog:** B1 to B6 are `done` (`ea35f9b7`).
    - `drift` was read before the change, because it reads only `approved` and `built`
      entries: none since `15ede20c` for B1 to B6, B10 and B11.
    - After the change: `check` is clean (57 entries), `list` shows no Now entry, and
      `commits B1` to `B6` find every touched section declared.
    - `overlaps` exits 0. No planned pair is left among the open entries: each of the 11
      pairs had one of B1 to B6 in it.
  - **Release conditions:** RC3 is the only one, and it is deferred (B37, the known-issues
    line of 2026-11-20). Codex's closeout records the deferral (`459498e2`).
  - **Suites,** with the change in the working tree: common 151, Claude 104, Codex 297 and
    `tools` 31, all OK. `claude plugin validate claude` passes with one marketplace warning
    (no icon), which is expected.
  - **Git:** the tree is clean. `origin/main` (`f035770d`) is an ancestor of `HEAD`, and
    GitHub's `main` is still `f035770d` (`git ls-remote`, 18:27 UTC). Every commit past
    `main` carries a good signature, and every commit since the plan's first (`e74de494`)
    carries a `Backlog:` line.
  - **One line of the runbook was behind:** its step 12 ended "Then B2 is `done`". B2 was
    set with the others here, as step 4 and the runbook's step 1 say. The step's first record
    only noted this. The owner then asked: "did work just get avoided and pushed somewhere
    else because something couldn't be bothered to do it?" Step 12 is corrected now.
  - **`/usage` at this session's start** (about 18:15 UTC): session 38%, week 9%, Fable
    week 15%. Against 3d's reading, step 3d's session used 11 points of the session window,
    1 of the week and 3 of the Fable week.
- 2026-11-21, step 5, before its first command: `pr.md` is ready.
  - **Its two placeholders are filled** from the records of steps 2 to 4:
    - Codex's five laps, each with its findings and where they went. Group 5's lap 4 is
      among them, with its one minor finding fixed at `060c59e2`.
    - The suites' counts.
    - One line the plan did not name: the three review laps of Codex's adaptation (step
      2). "How it was reviewed" said nothing of those nine commits.
  - **Suites,** with the change in the working tree: common 151, Claude 104, Codex 297 and
    `tools` 31, all OK. `check` is clean (57 entries). `claude plugin validate claude`
    passes with the expected warning.
  - **GitHub, read before the push:** the repository is private and has no workflow, so no
    check runs on the PR. Merge commits are allowed. `main` is still `f035770d`, an
    ancestor of `HEAD`.
  - **`/usage` at this session's start** (about 19:10 UTC): session 43%, week 10%, Fable
    week 17%. Against step 4's reading, step 4's session used 5 points of the session
    window, 1 of the week and 2 of the Fable week.
- 2026-11-21, step 5: done. Release 1 is out. This record is the first commit on `dev`:
  nothing could be committed on `codex/deliverable-plan` after its merge. Each command ran
  at the owner's word, asked one at a time; the owner's answer is quoted beside it.
  1. **The push** ("Push now (Recommended)"): `git push -u origin codex/deliverable-plan`
     sent the 426 commits past `main`, the last of them `685daa77`, the filled PR text.
  2. **The PR** ("Open the PR (Recommended)"): #234, "Release 1: deliverables, one review
     policy, the backlog". Its text is `pr.md` with the two attribution lines after it, as
     PR #233 had. GitHub reported it mergeable and clean, with no check to wait for.
  3. **The merge** ("Merge now (Recommended)"): `gh pr merge 234 --merge` made the merge
     commit `f3059783`, at 19:23 UTC. Its parents are `f035770d`, the old `main`, and
     `685daa77`. It is the owner's acceptance and release decision (the runbook's step 4).
  4. **The tag** ("Tag and push (Recommended)"): `release-2026-11-21` points at `f3059783`.
     It is signed, the signature verifies, and it is on GitHub.
  5. **The release checkout** ("Clone it (Recommended)"): `~/Projects/amc-release` is on
     `main` at `f3059783`, where the tag is.
  6. **`dev`** ("Create and push dev (Recommended)"): created from `origin/main` at
     `f3059783` and pushed. This checkout is on it.

  - `codex/deliverable-plan` is retired and still exists, here and on GitHub, at
    `685daa77`. It is deleted only at the owner's word, after `dev` is in use.
  - **Suites,** on `dev` with this record in the working tree: common 151, Claude 104,
    Codex 297 and `tools` 31, all OK. `check` is clean (57 entries).
  - This commit is on `dev` here and is not pushed. Step 7 pushes `dev` at the owner's word.
- 2026-11-21, step 6, before Codex's session: its prompt is written, `codex-session-5.md`.
  - **What it asks,** in order:
    1. Build the package in `~/Projects/amc-release`.
    2. Point `amc-local` at `~/Projects/amc-release/codex`.
    3. Remove and re-add `amc@amc-local`.
    4. Check the installed copy's hash against the build's, two ways: the installed
       `amc-package.json`, and `amc_package.py --identity` run from the installed copy.

    Then `codex-handback-5.md`, committed on `dev`, and stop.
  - **What it keeps out:** a change to any tracked file in either checkout, any Git change
    in the release checkout, and any run in project-p (step 6 above).
  - **Read on this machine before writing it** (19:33 UTC, Codex CLI 0.167.2):
    - The installed copy is `~/.codex/plugins/cache/amc-local/amc/0.2.0`, built 2026-11-06:
      85 files, hash `15931923…5e4b` (in full in the prompt).
    - `[marketplaces.amc-local]` still points at `~/Projects/amc/codex`.
    - The release checkout has no `codex/.package/` yet. Git ignores `.package/` and
      `__pycache__/` there, so the build leaves its tree clean.
    - A Codex app-server process is running. Whether a session is open on project-p cannot
      be read from here, so the prompt says no other session may use the plugin during the
      remove and re-add.
  - **Suites,** with the prompt and this record in the working tree: common 151, Claude 104,
    Codex 297 and `tools` 31, all OK. `check` is clean (57 entries).
  - **`/usage` at this session's start** (about 19:30 UTC): session 47%, week 11%, Fable
    week 18%. Against step 5's reading, step 5's session used 4 points of the session
    window, 1 of the week and 1 of the Fable week.
- 2026-11-21, Codex's session 5: done. It handed back in `ff71534d`
  (`codex-handback-5.md`), its one commit, which changes that file only.
  - **The build:** `python3 codex/scripts/amc_package.py` in `~/Projects/amc-release` gave
    97 files, with the hash
    `136d96e82071923aac386ea82fe7360df61c0e681a121de4f19bcce21bb21c1f`.
  - **The marketplace:** Codex CLI 0.167.2 cannot change a local marketplace's source
    without removing it. Codex changed the one `source` line of `~/.codex/config.toml`, as
    the prompt allowed.
  - **The reinstall:** `codex plugin remove amc@amc-local --json`, then
    `codex plugin add amc@amc-local --json`, each run once. Before the removal Codex looked
    for another session: neither app server showed a project-p session or an open file of
    the plugin's cache.
  - Codex ran every command itself, each at a host permission. The owner typed none.
- 2026-11-21, step 6: done. The installed package is the release's. The owner said "Done"
  in the session that wrote the prompt, so that session made the check; it was first
  written here as step 7's opening.
  - **Checked without Codex's script:** each of the 97 files has the same bytes in the
    installed copy, in the built package and at the tag `release-2026-11-21`, and those
    bytes match the hash listed for it. Neither folder holds a file the list does not name.
  - **With Codex's script:** `amc_package.py --identity` prints `136d96e8…1c1f` from the
    release checkout and from the installed copy.
  - **The marketplace:** `amc-local` has the `source`
    `~/Projects/amc-release/codex`. `codex plugin list --json` shows
    `amc@amc-local` 0.2.0 installed and enabled from there. The config file no longer names
    the working checkout's `codex/`.
  - **The release checkout** is clean at `f3059783`, with one branch and no stash. Its only
    new folder is `codex/.package/`, which Git ignores. `~/Projects/amc/codex/.package/` is
    left as it was.
  - **Nothing ran in project-p:** its tree is clean, and its last commit is of 2026-11-11.
  - **Not checked here:** the rest of `~/.codex/config.toml`. No earlier copy of it exists.
    The handback records Codex's own check: a hash of the whole file with only that line
    changed, taken before the write and read back after.
  - **Suites,** with this record in the working tree: common 151, Claude 104, Codex 297 and
    `tools` 31, all OK. `check` is clean (57 entries). Codex's commit is signed and carries
    its `Backlog:` line.
  - **For the next release:** the handback's "Reinstall record" is the procedure. A project
    loads the new copy at its next fresh Codex session.
- 2026-11-21, step 7: done. Release 1 is closed. "Released", at the end of this file, is its
  record.
  1. **The Claude edition from the release** (the runbook's step 8):
     - `claude --plugin-dir ~/Projects/amc-release/claude plugin details amc` lists 8 skills
       (briefs, build, intake, merge, pbbm, plan, settings, spec) and 5 agents (amc-builder,
       amc-checker, amc-designer, amc-scout, amc-writer).
     - The release's `status`, run in project-a, exits 0 with nothing on stderr. project-a's tree and the
       release checkout are the same after it as before.
  2. **The "until the first release" text is dropped** (the runbook's step 11), in the five
     places it names:
     - `AGENTS.md` → "How changes are made", and → "Backlog" (the `done` status)
     - `claude/AGENTS.md` → "Commands", and → "How changes are made"
     - `docs/supporting/backlog/plan.md`, design 1 (the `done` status)

     No other guide carried it, and `codex/` has none.
  3. **B2's entry** still asked, under "What is still missing", whether Codex's install
     follows a new source path. Step 6 answered that. The answer is now in its "What is
     known", with the release itself and what still loads the working checkout.
  4. **"Released"** is added.
  5. **"Verification"** above: all six lines hold, read again on this machine and on GitHub.
     - GitHub's `main` is at `f3059783`, and the tag `release-2026-11-21` points at it.
     - `~/Projects/amc-release` is on it, clean.
     - `dev` exists, here and on GitHub.
     - Codex's installed package and the release's built package carry the same hash.
     - `plugin details` is in point 1.
     - The release record is this commit.
  - **Suites,** with this record in the working tree: common 151, Claude 104, Codex 297 and
    `tools` 31, all OK. `check` is clean (57 entries), and `overlaps` exits 0.
  - **The push of `dev`** ("Push dev (Recommended)"), asked before this commit so that one
    commit could record it: `git push origin dev` sends this commit with the four before it
    (`0698a59d`, `8e7c9c95`, `ff71534d` and `622ebfe0`). GitHub's `dev` was at `f3059783`.
  - **`/usage` at this session's start** (about 20:00 UTC): session 52%, week 11%, Fable
    week 19%. Against step 6's reading, step 6's Claude session used 5 points of the session
    window, none of the week and 1 of the Fable week.
- Nothing is next in this plan. What follows release 1 is under "Released" → "After release
  1": each is its own plan, when the owner says.

## Codex's failing tests at step 0 (58)

- `test_bad_metadata_uses_common_failure_diagnostic (test_shared_runtime.SharedHost.test_bad_metadata_uses_common_failure_diagnostic)`
- `test_bare_parent_pair_is_refused_before_either_native_adapter (test_iteration.ReviewIntegration.test_bare_parent_pair_is_refused_before_either_native_adapter)`
- `test_both_hosts_and_mixed_native_routes_preserve_shared_split_ledger (test_iteration.ReviewIntegration.test_both_hosts_and_mixed_native_routes_preserve_shared_split_ledger)`
- `test_changed_runtime_history_or_author_identity_replaces_complete_baseline (test_review_sessions.ProductionSession.test_changed_runtime_history_or_author_identity_replaces_complete_baseline)`
- `test_common_cli_cannot_bypass_strict_metadata_and_pair (test_shared_runtime.SharedHost.test_common_cli_cannot_bypass_strict_metadata_and_pair)`
- `test_copied_lap_and_injected_findings_cannot_advance_ledger (test_review_policy.RoutedReview.test_copied_lap_and_injected_findings_cannot_advance_ledger)`
- `test_deferred_review_reports_ready_without_rewriting_transport_or_reply (test_review_readiness.ReadinessSessionStatus.test_deferred_review_reports_ready_without_rewriting_transport_or_reply)`
- `test_deleted_boundary_remains_explicit_and_missing_before_image_stops (test_review_sessions.ProductionSession.test_deleted_boundary_remains_explicit_and_missing_before_image_stops)`
- `test_failed_shared_writer_rolls_back_both_new_outputs (test_shared_runtime.SharedHost.test_failed_shared_writer_rolls_back_both_new_outputs)`
- `test_fallback_and_mixed_vendor_ledger_cannot_reset_or_repeat_unrecorded_lap (test_review_policy.RoutedReview.test_fallback_and_mixed_vendor_ledger_cannot_reset_or_repeat_unrecorded_lap)`
- `test_finite_native_qualification_commits_receipt_and_preserves_other_staging (test_review_budget.ReviewBudget.test_finite_native_qualification_commits_receipt_and_preserves_other_staging)`
- `test_foreign_committed_deletion_retains_exact_previous_source (test_review_sessions.ProductionSession.test_foreign_committed_deletion_retains_exact_previous_source)`
- `test_foreign_committed_rename_retains_attributed_tombstone_and_records (test_review_sessions.ProductionSession.test_foreign_committed_rename_retains_attributed_tombstone_and_records)`
- `test_foreign_host_context_and_findings_survive_fresh_baseline (test_review_sessions.ProductionSession.test_foreign_host_context_and_findings_survive_fresh_baseline)`
- `test_foreign_lap_breaks_existing_chain_without_resetting_laps (test_review_sessions.ProductionSession.test_foreign_lap_breaks_existing_chain_without_resetting_laps)`
- `test_foreign_metadata_tampering_and_native_missing_sidecar_refuse (test_review_sessions.ProductionSession.test_foreign_metadata_tampering_and_native_missing_sidecar_refuse) )`
- `test_foreign_metadata_tampering_and_native_missing_sidecar_refuse (test_review_sessions.ProductionSession.test_foreign_metadata_tampering_and_native_missing_sidecar_refuse) )`
- `test_foreign_metadata_tampering_and_native_missing_sidecar_refuse (test_review_sessions.ProductionSession.test_foreign_metadata_tampering_and_native_missing_sidecar_refuse) )`
- `test_foreign_metadata_tampering_and_native_missing_sidecar_refuse (test_review_sessions.ProductionSession.test_foreign_metadata_tampering_and_native_missing_sidecar_refuse) )`
- `test_foreign_missing_context_must_be_a_proven_committed_deletion (test_review_sessions.ProductionSession.test_foreign_missing_context_must_be_a_proven_committed_deletion)`
- `test_foreign_plugin_is_explicit_and_new_host_can_record_followup (test_review_sessions.ProductionSession.test_foreign_plugin_is_explicit_and_new_host_can_record_followup)`
- `test_forged_provider_model_or_known_author_metadata_refused (test_review_policy.RoutedReview.test_forged_provider_model_or_known_author_metadata_refused)`
- `test_grants_questions_reviews_and_markers_do_not_cross_deliverables (test_deliverables.DeliverableRuntime.test_grants_questions_reviews_and_markers_do_not_cross_deliverables)`
- `test_historical_overflow_reprepares_complete_children_and_resumes_same_lap (test_iteration.ReviewIntegration.test_historical_overflow_reprepares_complete_children_and_resumes_same_lap)`
- `test_host_subject_admission_uses_common_partition_start_and_parent_refusal (test_review_budget.ReviewBudget.test_host_subject_admission_uses_common_partition_start_and_parent_refusal)`
- `test_interrupted_first_qualification_is_scoped_and_blocks_live_child_retry (test_review_policy.RoutedReview.test_interrupted_first_qualification_is_scoped_and_blocks_live_child_retry)`
- `test_legacy_lap_without_sidecar_is_readable_but_never_verified (test_review_sessions.ProductionSession.test_legacy_lap_without_sidecar_is_readable_but_never_verified)`
- `test_legacy_session_baseline_records_without_sidecar_or_native_resend (test_review_sessions.ProductionSession.test_legacy_session_baseline_records_without_sidecar_or_native_resend)`
- `test_legacy_status_and_admission_remain_unchanged_on_both_hosts (test_iteration.ReviewIntegration.test_legacy_status_and_admission_remain_unchanged_on_both_hosts)`
- `test_metadata_is_required_and_recorded_automatically (test_runtime.ReviewFixes.test_metadata_is_required_and_recorded_automatically)`
- `test_native_quota_fallback_after_foreign_keeps_original_unsorted_packet (test_review_sessions.ProductionSession.test_native_quota_fallback_after_foreign_keeps_original_unsorted_packet)`
- `test_native_quota_fallback_after_legacy_keeps_original_unsorted_packet (test_review_sessions.ProductionSession.test_native_quota_fallback_after_legacy_keeps_original_unsorted_packet)`
- `test_native_quota_fallback_does_not_allow_another_execution_record (test_review_sessions.ProductionSession.test_native_quota_fallback_does_not_allow_another_execution_record)`
- `test_native_quota_fallback_does_not_allow_other_dirty_project_input (test_review_sessions.ProductionSession.test_native_quota_fallback_does_not_allow_other_dirty_project_input)`
- `test_negative_preferred_verdict_never_tries_fallback (test_review_policy.RoutedReview.test_negative_preferred_verdict_never_tries_fallback)`
- `test_nested_native_fixture_review_records_in_its_own_ledger (test_deliverables.DeliverableRuntime.test_nested_native_fixture_review_records_in_its_own_ledger)`
- `test_new_review_cannot_downgrade_to_legacy_or_drop_its_subject (test_review_policy.RoutedReview.test_new_review_cannot_downgrade_to_legacy_or_drop_its_subject)`
- `test_owner_extra_lap_is_subject_bound_and_cannot_reset_count (test_review_policy.RoutedReview.test_owner_extra_lap_is_subject_bound_and_cannot_reset_count)`
- `test_raw_bundle_is_private (test_runtime.FinalReviewFixes.test_raw_bundle_is_private)`
- `test_ready_followup_and_scope_change_use_canonical_admission (test_review_sessions.ProductionSession.test_ready_followup_and_scope_change_use_canonical_admission)`
- `test_record_rejects_changed_prompt_or_reply_for_both_routes (test_review_policy.RoutedReview.test_record_rejects_changed_prompt_or_reply_for_both_routes)`
- `test_recovery_imports_native_completion_after_process_dies_before_reply_files (test_review_sessions.ProductionSession.test_recovery_imports_native_completion_after_process_dies_before_reply_files)`
- `test_restart_complete_delta_omitted_boundary_and_canonical_chain (test_review_sessions.ProductionSession.test_restart_complete_delta_omitted_boundary_and_canonical_chain)`
- `test_resume_only_next_unfinished_scoped_lap_including_changed_dispatch_binding (test_review_budget.ReviewBudget.test_resume_only_next_unfinished_scoped_lap_including_changed_dispatch_binding)`
- `test_routed_base_review_records_for_both_providers_with_distinct_diff_bytes (test_review_budget.ReviewBudget.test_routed_base_review_records_for_both_providers_with_distinct_diff_bytes)`
- `test_safe_legacy_packet_shapes_and_inflight_subject_remain_admitted (test_review_budget.ReviewBudget.test_safe_legacy_packet_shapes_and_inflight_subject_remain_admitted)`
- `test_second_effective_child_lap_carries_own_finding_across_providers (test_iteration.ReviewIntegration.test_second_effective_child_lap_carries_own_finding_across_providers)`
- `test_split_child_baselines_isolate_sessions_and_owned_findings (test_review_sessions.ProductionSession.test_split_child_baselines_isolate_sessions_and_owned_findings)`
- `test_split_resume_survives_checkpoint_and_qualification_commits (test_review_budget.ReviewBudget.test_split_resume_survives_checkpoint_and_qualification_commits)`
- `test_stopped_timeout_replaces_same_pending_lap_with_full_baseline (test_review_sessions.ProductionSession.test_stopped_timeout_replaces_same_pending_lap_with_full_baseline)`
- `test_sub_four_megabyte_hash_packet_refuses_before_any_qualification_or_provider_call (test_review_budget.ReviewBudget.test_sub_four_megabyte_hash_packet_refuses_before_any_qualification_or_provider_call)`
- `test_submission_recomputes_budget_from_dispatched_prompt_and_provider (test_review_budget.ReviewBudget.test_submission_recomputes_budget_from_dispatched_prompt_and_provider)`
- `test_unqualified_refusal_preserves_subject_lap_and_exact_resume_without_dispatch (test_review_budget.ReviewBudget.test_unqualified_refusal_preserves_subject_lap_and_exact_resume_without_dispatch)`
- `test_unsupported_model_retains_packet_and_specific_resume_before_dispatch (test_review_budget.ReviewBudget.test_unsupported_model_retains_packet_and_specific_resume_before_dispatch)`
- `test_usage_fallback_and_return_keep_latest_findings_and_all_boundaries (test_review_sessions.ProductionSession.test_usage_fallback_and_return_keep_latest_findings_and_all_boundaries)`
- `test_usage_stop_preserves_an_attempt_without_model_call (test_review_policy.RoutedReview.test_usage_stop_preserves_an_attempt_without_model_call)`
- `test_completed_canonical_record_survives_private_checkpoint_write_failure (test_review_sessions.ProductionSession.test_completed_canonical_record_survives_private_checkpoint_write_failure)`
- `test_recording_lock_refuses_then_retries_without_native_resend (test_review_sessions.ProductionSession.test_recording_lock_refuses_then_retries_without_native_resend)`

## Released

Release 1 went out on 2026-11-21. Steps 0 to 7 ran in this plan's order, one at a time, and
each is recorded under "Progress".

- **The PR:** #234, "Release 1: deliverables, one review policy, the backlog", from
  `codex/deliverable-plan` into `main`. It carried the 426 commits past the old `main`
  (`f035770d`), the last of them `685daa77`. The repository runs no check, so there was none
  to wait for.
- **The merge:** the merge commit `f3059783`
  (`f3059783ab21cdb2a28df284abdf354c3e757574`), at 19:23 UTC, with the parents `f035770d` and
  `685daa77`. It was the owner's acceptance and release decision.
- **The tag:** `release-2026-11-21`, the signed tag object `8716a5ac`, points at `f3059783`.
  Its signature verifies, and it is on GitHub.
- **Where it lives:**
  - GitHub's `main` is at `f3059783`.
  - `~/Projects/amc-release` is on `main` at the tag, clean. Nobody works in it.
  - `dev` was created from `f3059783` and holds all work from here on.
  - `codex/deliverable-plan` is retired at `685daa77`. It still exists, here and on GitHub,
    until the owner says to delete it.
- **Both editions from the release:**
  - Claude: `plugin details` from `~/Projects/amc-release/claude` lists 8 skills and 5
    agents, and the release's `status` reads project-a (step 7).
  - Codex: the installed package, `amc@amc-local` 0.2.0 with 97 files, carries the hash
    `136d96e82071923aac386ea82fe7360df61c0e681a121de4f19bcce21bb21c1f`, the same as the
    package built in the release checkout (step 6).
- **The suites:** common 151, Claude 104, Codex 297 and `tools` 31, all OK. They gave the
  same counts at the gate, at `685daa77` before the push, and on `dev` after the release. At
  step 0 Codex's suite had 58 failing tests, all waiting on its adaptation; step 1 emptied
  that set.
- **The laps.** Every lap ended ready, and no lap had a BLOCKING finding.
  - Codex (`gpt-6-astra`, effort `xhigh`) on what the release holds, five laps:

    | Subject | Lap | Findings | Where they went |
    |---|---|---|---|
    | Readiness records (B3) | 4 | 2 MINOR | L4-2 is fixed, with a test (`cef1396e`). L4-1 is the known-issues line "Readiness records L4-1". |
    | One policy (B4) | 4, on 2026-11-19 | 1 MINOR | Fixed (`060c59e2`). |
    | Launches and usage (B5) | 1 | none | |
    | Small items (B6) | 1 | 2 MINOR | Both were the pre-review's TMPDIR findings again. They stay deferred in B16. |
    | The backlog (B1, B2) | 1 | 2 MINOR | Both fixed (`32fdad1a`). |

  - Claude on Codex's adaptation, its nine commits from `d8541ee4` to `f915dd04`: three laps
    by fresh Opus 5.5 reviewers, with 8, 2 and 1 MINOR findings. Codex fixed all eleven in its
    sessions 2 to 4. One known-issues line stays, "Codex adaptation L1-5", a difference
    between the editions.
- **Usage** (rule 7: readings, and no dollar cost).
  - **Codex.** The four laps of step 3 took 7,369,816 tokens, 90% to 94% of them cached, in
    19 min 22 s in all. Codex's weekly reading was 1% in step 1's handback (13:07 UTC), 3%
    before the first lap and 5% after the last. It was not read after the package session.
  - **Claude,** from the `/usage` reading at each session's start. The owner began giving
    them at step 3c:

    | Session | Start (UTC) | Session window | Week | Fable week | Used by that session, in points |
    |---|---|---|---|---|---|
    | 3c | 17:18 | 19% | 7% | 10% | 8, 1 and 2 |
    | 3d | about 17:50 | 27% | 8% | 12% | 11, 1 and 3 |
    | 4 | about 18:15 | 38% | 9% | 15% | 5, 1 and 2 |
    | 5 | about 19:10 | 43% | 10% | 17% | 4, 1 and 1 |
    | 6 | about 19:30 | 47% | 11% | 18% | 5, 0 and 1 |
    | 7 | about 20:00 | 52% | 11% | 19% | not read: no session of this plan follows |

    From 3c's start to step 7's start, that is 33 points of the session window, 4 of the
    week and 9 of the Fable week.
  - Steps 2 to 3c were first recorded in dollars at list. Those lines stay in "Progress" as
    they were written, and no dollar figure is carried here.

### After release 1

None of these is a step of this plan. Each is its own plan, when the owner says.

- **The demo run from the release:** project-t, loaded from `~/Projects/amc-release`, as the
  release's first real use.
- **project-a's move** (the runbook's step 9, in a project-a session, never from AMC). Until it is made:
  - project-a's `CLAUDE.md`:34 and `AGENTS.md`:77 load the working checkout, which is now `dev`.
  - The user status line runs `~/Projects/amc/claude/scripts/amc_statusline.py`. project-a's first
    run from the release points it at the release copy (B38).
- **project-p from the new package** (the runbook's step 10, point 5). Step 6 ran nothing
  there, as this plan says. A project loads the new copy at its next fresh Codex session.
- **The Next entries of the backlog,** B8 first, built with AMC itself ("After the release"
  above).
