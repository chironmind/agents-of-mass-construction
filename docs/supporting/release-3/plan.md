---
type: plan
summary: Release 3 by hand - close the one backlog entry needed for the release (B62, Codex's charter addendum still describes the takeover this deliverable removed) through a Codex session, then the gate, the PR text listing what release 3 removed by path, the release commands each at the owner's word, Codex's package from the release, and the release record. Holds the interview word for word, the rules for every step and the progress.
backlog: B62
status: approved
---

# Release 3, by hand

## Context

The release 3 cleanup (the deliverable in `docs/deliverables/d0001-release-3-cleanup/`) is
merged on `main`: eight phases, all complete. You asked (2026-11-30): "Ok we're all done
with that deliverable, can we release it?"

Not yet, for one reason. The guide's three conditions for `main` to reach `release` hold
(`AGENTS.md` → "Branches and releases"). The release still waits for one backlog entry:
Codex's charter addendum still describes takeover between hosts, which this deliverable
removed (B62). Its priority is Now, which the guide defines as needed for the next release
(`AGENTS.md` → "Backlog"), by your answer of 2026-11-28 (the message of `d06cca37`).

This plan closes that entry, then releases, one step per session.

## What was measured (2026-11-30, `main` at `571c5d15`, tree clean)

- **Suites:** common 137 tests, Claude 57, Codex 315 (149 s), tools 11, all OK.
  `claude plugin validate claude` passes with warnings. The backlog check: 44 entries, 0 errors.
- **The run:** the release's `status` says stage `done`, next deliverable `/amc:intake`.
- **Known issues:** 4 lines, each with your recorded decision.
- **Git:** `main` is 1,315 commits ahead of `origin/release`, which is its ancestor. Nothing
  has been pushed since release 2. The repository runs no check on GitHub.
- **Since release 2:** 991 files changed. 238 whole files left their path: 225 under
  `docs/supporting/` and 13 outside `docs/`. One of the 13 moved from `common/scripts/` to
  Codex's area. Git's rename detection is on here and shows that one as a rename, so the
  count needs `git diff --no-renames --diff-filter=D`; without the flag it is 237 and 12.
- **Codex's charter** (`codex/CHARTER.md`, lines 70-73): the takeover entry sits under the
  common rule "One command runs a phase", which says nothing of takeover. No file in
  `codex/` outside the charter mentions takeover. The Claude addendum has no entry for
  that rule. Codex's test of the addendum only checks that each rule it names exists.
- **Codex's branch** `fix/codex-review-approval-handoff`: two commits of 2026-11-29, 9
  files, based on release 2; `main` has 23 commits in `codex/` since then.
- **Usage:** Claude week 74%, session window 26%. Codex week 90%, resets 2026-12-06. The
  usage check says one Codex review fits.

## Your decisions (2026-11-30, this session; the questions are below, word for word)

1. Codex's charter entry: "Delete it, Codex applies".
2. Codex's branch, in or out of release 3: "Ask Codex".
3. A Codex review of this plan: "No Codex review".
4. A review of the plan by Opus 5.5: "Get Opus 5.5 to review please" (typed after step 0).
5. How Codex's deletion is reviewed: "My check only". Codex runs no review, and step 2
   checks the diff and the suites. It is your exception, for your own text, to the guide's
   rule that Codex's changes are reviewed.
6. How much of its addendum Codex checks: "Every kept line".
7. A second review, of the fixes to the first one's findings: "Yes, review the fixes".
8. Codex's branch, on Codex's answer (step 2): "Out, add an entry (Recommended)". It stays
   out of release 3, and a backlog entry (Next) carries its port.
9. Codex's package (step 4, 2026-12-01), with four projects part-way under release 2 on
   the installed copy: "Hold until they finish (Recommended)". Step 5 waits until none of
   them has a deliverable part-way.

## Decisions this plan makes without you. You can overturn any of them.

1. **The one `approved` backlog entry does not block.** The orchestrator-context plan
   (B11) is `approved` and none of its work is on `main`, so it is not "going in". It had
   the same status at release 2.
2. **The run's 105 notes are read into the backlog after the release,** as their own work.
   The backlog is not part of what a project loads. At the gate I read them once and show
   you any line that describes lost work, a wrong approval or a run that cannot continue.
3. **If a line of Codex's addendum is stale,** Codex asks you in its session with its
   proposed wording and applies only what you answer. It is your text.
4. **Every commit of this plan carries `Backlog: B62`,** the plan's own entry, also after
   the entry leaves the file. The guide asks for the line on every commit by hand, release
   steps included, and a number with no entry names a removed one (`docs/BACKLOG.md`, the
   paragraph above the first entry).
5. **The tag** is `release-<the merge's date>`. If it exists, I ask.

Changed by the first review (`review/plan-lap-1.md`): the plan first said that release-step
commits carry no `Backlog:` line, against the guide (L1-1), and left Codex's review of its
change to its guide; that is now your decision 5 (L1-7).

## Rules for every step

1. **One step per session.** A step ends with its checks passed, its record in "Progress",
   and its commit. Then I stop and print the next prompt in full, in a code block:

   ```
   Continue release 3. Read `AGENTS.md`, `claude/AGENTS.md`, then
   `docs/supporting/release-3/plan.md`: "Rules for every step", "Progress", and under
   "Steps" the step that "Progress" names as next. Do that step, and only that step.
   ```

   A step that stops half-way records in "Progress" what ran and what is owed, commits
   that, and its prompt names the next owed command, except where rule 7 says.
2. **One vendor in the repo at a time.** Claude never edits `codex/`. You start and end
   Codex's sessions, each from a prompt file.
3. **Outward commands** (push, PR, merge, tag) are each asked on their own, with a chat
   line first. Approving this plan is your word for the local signed commits a step names,
   and for nothing outward.
4. **Stop and ask** at a suite failure, a git state the step does not expect, or a usage
   stop. Never work around one.
5. **Suites:** `TMPDIR` and `PYTHONPYCACHEPREFIX` under `~/Projects/amc-probes/release-3/`,
   removed after; each suite's stderr to a file. A script run from the release checkout
   gets `PYTHONDONTWRITEBYTECODE=1`.
6. **Usage as readings, never dollars.** Each session writes its starting readings into
   "Progress".
7. **From step 4's push (command 1) until command 4 has fast-forwarded `main` to
   `origin/release`,** nothing is committed on `main`, a failed command 4 included. A
   commit made then would not be in the PR, and `main` could no longer fast-forward to the
   merge. At a stop in between, the printed prompt names what ran, with the PR's number and
   URL once command 2 has run, and the next owed command. "Progress" lines the stopped
   session wrote (rule 6) stay uncommitted and go into the first commit after command 4,
   with what that session ran.
8. **Every commit of this plan** names its source and carries `Backlog: B62`.

## Steps

| # | Who | Step |
|---|---|---|
| 0 | Claude, this session | Save the plan and the prompt for Codex |
| 1 | Codex, a session you start | The charter entry, and its answer on its branch |
| 2 | Claude | Check Codex's change; close the backlog entry; your decision on the branch |
| 3 | Claude | The release gate and the PR text |
| 4 | You and Claude | The release, each command at your word |
| 5 | Codex, a session you start | Its package from the release |
| 6 | Claude | Close: the release record |

### Step 0: save (this session, on approval)

- Write in `docs/supporting/release-3/`:
  - `summary.md` from `docs/templates/plan-summary.md` (40 lines at most)
  - `plan.md`: this plan, the three questions and answers word for word, and "Progress"
  - `codex-session-1.md`: the prompt for step 1
- Remove `~/Projects/amc-probes/release-3-check/`, this session's suite outputs.
- `python3 tools/backlog.py check`. One commit on `main`, `Backlog: B62`. Stop.

**After step 0, at your word:** the plan's review by a fresh, read-only Opus 5.5 reviewer.
Each lap's request and reply are in `review/`, every finding is fixed, and Codex's session
waits for it.

### Step 1: Codex's session (`docs/supporting/release-3/codex-session-1.md`)

Modelled on `docs/supporting/amc-builds-amc/codex-session-release-2.md`. Where the prompt
and this plan differ, the prompt holds for Codex. Codex does not edit this file: its record
of the step is the handback. The prompt says:

- **Start:** `main`, clean tree; record `git rev-parse HEAD` as the start.
- **Do:** delete the takeover entry from `codex/CHARTER.md` (your decision of 2026-11-30).
- **Check:** every line the addendum keeps, against what phase 5 removed. If one is stale,
  ask you in the session and apply only your answer.
- **Answer, with evidence:** is what `fix/codex-review-approval-handoff` repairs still
  wrong on `main`, and does it belong in release 3? No merge in this session.
- **No review by Codex** (your decision 5): step 2 checks the change.
- **Done when:** the Codex suite passes; the work is committed on `main`; the diff from the
  start names only `codex/CHARTER.md` and the handback; Codex's branch and GitHub's `main`
  are where they were; the tree is clean.
- **Handback:** `docs/supporting/release-3/codex-handback-1.md`, committed on `main` with
  `Backlog: B62`. Push nothing. Then stop.

### Step 2: check Codex's change (Claude)

Starts once `codex-handback-1.md` is committed on `main`.

- Read the handback. It gives `<start>`.
- Where things are:
  - `git branch --show-current` prints `main`
  - `git rev-parse fix/codex-review-approval-handoff` still prints
    `8e73fe94d48c78479a987b151fc9763171368c26`
  - `git ls-remote origin refs/heads/main` still shows
    `28194b4887777894cd158ce361815d849d32798b`
- The change. This check is its review (your decision 5):
  - `git diff --stat <start>..HEAD` names only `codex/CHARTER.md` and
    `docs/supporting/release-3/codex-handback-1.md`
  - `git diff <start>..HEAD -- codex/CHARTER.md` removes the takeover entry (lines 70-73 at
    `<start>`), plus only the changes the handback quotes as your answers
  - `git grep -n -i "takeover\|host transfer" -- codex` finds nothing
- The four suites, `claude plugin validate claude`, the backlog check.
- Remove the charter entry (B62) from `docs/BACKLOG.md`: a finished entry leaves the file.
  `python3 tools/backlog.py list` then shows nothing under "Now". Commit.
- Put Codex's answer on its branch to you: what happens now, what Codex suggests, what I
  recommend.
  - If the branch stays out, "Progress" names step 3 as next.
  - If the branch goes in, "Progress" names Codex's own plan for the branch as next, in a
    session you start. This plan resumes at step 3 once the branch has merged on `main` and
    the four suites have passed.

### Step 3: the gate and the PR text (Claude)

**The gate.** All must hold on `main`:
- the four suites pass, and `claude plugin validate claude` passes
- the backlog check is clean; no entry marked as needed for the next release is open; no
  entry going in is `planned`, `approved` or `built`
- `docs/KNOWN-ISSUES.md`: each line holds a recorded decision; no new line
- `git status --short` is empty, and `git merge-base --is-ancestor origin/release HEAD`
- the run's notes, read once: any line that describes lost work, a wrong approval or a run
  that cannot continue is shown to you

Each line's output goes into "Progress".

**The PR text,** `docs/supporting/release-3/pr.md`, shaped like
`docs/supporting/amc-builds-amc/pr.md`:
- what is in it, by area: `common/`, `claude/`, `codex/`, this repo
- **what it removed, by path** (the guide asks for this): rules, steps, script parts, tests
  and texts
  - whole files from `git diff --no-renames --diff-filter=D --name-only origin/release main`:
    the 13 outside `docs/` one by one, the 225 under `docs/supporting/` by folder with
    counts. The one that moved to Codex's area
    (`git diff --diff-filter=R --name-status origin/release main`) is listed with where it went.
  - parts of kept files from the eight closeouts, one reader subagent per phase
  - I check every path with git before it goes in
- what breaks: no compatibility with earlier releases; a project moves to the new layout
  before its next run
- how it was reviewed, per phase, from the closeouts; the suites at release; the known gaps
- the two attribution lines at the end; under GitHub's 65,536 characters

Commit. Stop.

### Step 4: the release (each command at your word)

1. `git push origin main`
2. `gh pr create --base release --head main --title "Release 3: a clean and lean AMC" --body-file docs/supporting/release-3/pr.md`
3. `gh pr checks <n>`: "no checks reported on the 'main' branch", exit 1, is the expected
   result, since the repository runs none (release 2's PR #235 gives the same today). Then
   `gh pr merge <n> --merge`: a merge commit, never a squash or a rebase. The merge is your
   release decision.
4. `git fetch origin`, then `git merge --ff-only origin/release` on `main`. Both are local
   and need no question. From here a record can be committed on `main`.
5. `git tag -m "Release 3" release-<date> origin/release`; `git push origin release-<date>`.
   `git tag -v release-<date>` verifies.
6. `git -C ~/Projects/amc-release pull --ff-only`. The question says that from then on
   every project's next Claude session loads release 3, and asks whether an AMC run is
   using that checkout. A "not yet" is recorded as owed, and step 5 waits for it.
7. `git push origin main`
8. Checks, read-only:
   - `git ls-remote origin refs/heads/release refs/heads/main`: `release` at the merge
     commit; `main` at the merge commit, or past it only by this step's own "Progress"
     commits
   - `~/Projects/amc-release` is clean, on `release`, at the tag
   - `claude --plugin-dir ~/Projects/amc-release/claude plugin details amc` lists 8 skills
     and 5 agents, as this checkout does today
   - the release's `status`, run here, says stage `done`, next deliverable `/amc:intake`
9. Write `codex-session-2.md` from release 2's prompt, with the values read now. "Progress"
   names step 5 as next, and step 6 once `codex-handback-2.md` is committed on `main`.
   Commit. Stop.

**If a command fails or is declined:**
- until command 1 has pushed, or once command 4 has fast-forwarded `main`: "Progress"
  records what ran and what is owed, it is committed, and the prompt names the next owed
  command (rule 1)
- from command 1's push until command 4's fast-forward, a failed command 4 included:
  nothing is committed (rule 7). The printed prompt names what ran, with the PR's number
  and URL once command 2 has run, and the next owed command. The resumed session first
  reads where GitHub stands:
  - with a PR number: `gh pr view <n> --json state,mergeCommit`; once the merge has run,
    command 4 comes first
  - while command 2 is owed:
    `gh pr list --base release --head main --state open --json number,url`; if a PR is
    open, it goes on from command 3 with that number

### Step 5: Codex's package (`docs/supporting/release-3/codex-session-2.md`)

As at release 2: build the package in `~/Projects/amc-release`, remove and re-add
`amc@amc-local`, check that the installed copy's hash is the build's. Handback:
`codex-handback-2.md`, committed on `main`.

### Step 6: close (Claude)

Starts once `codex-handback-2.md` is committed on `main`.

- Check the handback: the build's hash, the installed manifest's hash and the installed
  bytes' hash are equal.
- The four suites on `main`.
- A "Released" section in `plan.md`: the PR, the merge commit, the tag, where it lives,
  both editions from the release, the suites, the usage readings.
- `summary.md` keeps `status: approved`, gains a "**Released.**" paragraph (the PR, the
  merge commit, the tag) in place of "The steps", so it stays within 40 lines, and its
  "What I need from you" says what comes next.
- Commit. Pushing it is asked on its own.

## Verification

Each check is in its own step, where the session that runs the step reads it: the charter
in steps 1 and 2, the gate in step 3, the release in step 4 (command 8), the package in
steps 5 and 6.

## Not in this plan (each at your word, after the release)

- Trying release 3 on another project, as the guide asks of each release (`AGENTS.md` →
  "How changes are made"): the demo project, or the first run after project-a's or project-p's
  move.
- Reading the run's 105 notes and 3 proposals into the backlog: the next work by hand.
- Moving project-a and project-p to the new layout before their next run.
- Codex's branch, if it stays out of release 3.
- The re-check for newer Claude Code and Codex versions (in the backlog, Next).
- The local phase branches of the deliverable: they stay; deleting them is your call.

## The interview, word for word (2026-11-30, this session)

The owner typed: "Ok we're all done with that deliverable, can we release it?"

**Batch 1** (before plan mode)

- Question: "Codex's charter addendum (codex/CHARTER.md, lines 70-73) still describes takeover between hosts, which this deliverable removed from both editions. It is the one backlog entry marked as needed for this release. What should happen to it before the release?"
  - Options: "Delete it, Codex applies (Recommended)" — "I write a handover note; you start a Codex session that deletes the four lines and checks the addendum's two 'pinned deliverable' phrases against its code. Checked: the common rule already states the run lock, and the Claude addendum has no entry for that rule."; "Delete it, you edit" — "You remove lines 70-73 in vim and commit. No Codex session, and nobody checks the two 'pinned deliverable' phrases."; "You write new wording" — "You give the replacement text; the release waits until it is in and Codex's suite has passed again."; "Ship it as is" — "Your recorded decision moves the entry out of 'needed for this release'. Release 3 goes out with an addendum entry describing machinery that no longer exists."
  - Answer: "Delete it, Codex applies (Recommended)"
- Question: "A Codex branch from 29 Nov (fix/codex-review-approval-handoff) holds two commits that are not on main: a repair to how Codex hands a Claude review to an attended approval, 9 files, built on release 2's code. Should release 3 include it?"
  - Options: "Leave it out (Recommended)" — "Release what main holds; the branch stays for a later Codex change. Checked: its own record says it is based on release 2, and main has 23 commits in codex/ since then, so it would need rework and a fresh review. Not checked: whether Codex still needs it."; "Put it in first" — "Codex moves it onto main in a session you start, its suite runs again, then the release. Adds a Codex session and a review before the release."; "Ask Codex" — "I add the question to the handover note and Codex answers in its handback; the release plan waits for that answer."
  - Answer: "Ask Codex"

**Batch 2** (in plan mode)

- Question: "Should Codex review the release plan before the first step? The plan changes nothing in the plugin: it is the charter fix by Codex, the release checks, the PR text and the outward commands, each asked on its own. Codex's week is at 90% and two Codex sessions are still needed (the charter fix, then its package after the release). The usage check says one review fits today."
  - Options: "No Codex review (Recommended)" — "Your approval of the plan is its review, as at release 1. The built work was already reviewed change by change during the run. Keeps Codex's remaining week for its two sessions."; "Codex reviews the plan" — "One review of the plan before the charter session, findings fixed, then on. Release 2's plan was reviewed this way, but it also held a build. Earlier reviews each took about one point of Codex's week."; "Codex reviews the PR text" — "No review of the plan; instead one review of the release's record, the text listing what release 3 holds and what it removed by path, before anything is pushed. About one point of Codex's week."
  - Answer: "No Codex review (Recommended)"

**The approval.** The owner approved the plan in plan mode's dialog on 2026-11-30. The
dialog's label does not reach the session.

**After step 0.** The owner typed: "Get Opus 5.5 to review please"

**Batch 3** (after the first review, `review/plan-lap-1.md`)

- Question: "How should Codex's four-line deletion from its charter addendum be reviewed? Now: the prompt leaves it to Codex's guide, which has Codex launch Claude Opus 5.5 reviews itself with no limit; its last change by hand took 4 plan reviews and 5 implementation reviews that way. Claude's week is at 75%. The reviewer suggests asking you. I recommend my own check only, since it is your text deleted at your word."
  - Options: "My check only (Recommended)" — "Codex runs no review. In the next step I check that the diff shows only that deletion (plus anything you answer Codex) and run all four suites. Recorded as your exception to the guide's rule that Codex's changes are reviewed."; "One Opus review of the diff" — "After Codex stops, a fresh Opus 5.5 reviewer reads the diff in my next step, as at release 1. Today's plan review, with my own session, moved Claude's week from 74% to 75%."; "As Codex's guide says" — "Codex launches the Claude reviews itself, a plan review and an implementation review, repeated until ready. No limit from me."
  - Answer: "My check only (Recommended)"
- Question: "How much of its charter addendum should Codex check for wording that describes things this deliverable removed? Now: the prompt says every line the addendum keeps (75 lines). The option you chose named only two 'pinned deliverable' phrases, and one of those is inside the entry being deleted. Either way Codex changes nothing without asking you."
  - Options: "Every kept line (Recommended)" — "Codex checks the whole addendum against what was removed (takeover, the deliverable pin, its guards, the index hash). The backlog entry itself lists this as still missing."; "Only the two named lines" — "Codex checks the 'pinned deliverable identity' sentence and the 'guarded Git operations' line, and nothing else. Other stale wording, if any, ships."
  - Answer: "Every kept line (Recommended)"
- Question: "After I fix the 13 findings, should a fresh Opus 5.5 reviewer check the fixes before Codex's session starts? The fixes change the order of the release commands and the prompt for Codex. Release 3's own rule for runs is that any fix gets another review until one finds nothing; this is work by hand, so it is your call."
  - Options: "Yes, review the fixes (Recommended)" — "A fresh reviewer reads the 13 findings and the diff of the fixes only. About one point of Claude's week, going by today's review. Codex's session waits for it."; "No second review" — "I fix the 13, show you what changed, and Codex's session can start."
  - Answer: "Yes, review the fixes (Recommended)"

**Batch 4** (step 2, a new session, after Codex's handback)

- Question: "Should release 3 include Codex's branch from 29 Nov? The branch fixes the case where Codex's host refuses a mandatory Claude review and needs you to approve it directly: your typed approval can go unrecognised, and nothing brings the finished review back to the stage. None of the fix is on main. The branch is built on release 2, conflicts with main in two scripts and uses a helper main removed (checked). Nobody has reproduced the failure in a live run. Codex suggests leaving it out and porting it later as its own reviewed plan. I agree."
  - Options: "Out, add an entry (Recommended)" — "Release 3 ships what main holds; the gate and the PR text are next. I add a backlog entry now (priority Next) for porting the fix onto main as Codex's own planned and reviewed change, from Codex's handback. The branch itself is left untouched."; "Out, no entry now" — "Same release, gate next. No backlog entry yet: the branch stays on the plan's after-the-release list, decided when the run's notes are read into the backlog."; "Put it in first" — "Codex plans and builds the port on main in a session you start, with its own reviews; the release waits until it has merged and all four suites pass. Codex's week is at 92% (resets 6 Dec), and the release still needs one more Codex session for its package."
  - Answer: "Out, add an entry (Recommended)"

**Batch 5** (step 4, a new session, 2026-12-01; one question per outward command, each
after a chat line)

- Question: "Push main to GitHub (git push origin main)? It sends the 1,325 local commits GitHub doesn't have yet, a fast-forward. Projects still load release 2 until the merge and the pull of the release checkout. From this push until main is fast-forwarded to the merge, nothing gets committed on main."
  - Options: "Push it (Recommended)" — "Run git push origin main now. The next question is opening the release PR from main to release, with pr.md as its text."; "Not now" — "Nothing is pushed. I record in the plan's progress that command 1 is owed, commit that on main, and print the prompt to resume."
  - Answer: "Push it (Recommended)"
- Question: "Open the release PR on GitHub, from main into release, titled \"Release 3: a clean and lean AMC\", with docs/supporting/release-3/pr.md as its text? Opening it merges nothing; the merge is asked separately after the checks are read."
  - Options: "Open it (Recommended)" — "Run gh pr create --base release --head main with that title and pr.md as the body. Next I read the PR's checks and ask you about the merge."; "Not now" — "No PR is opened. main stays pushed and nothing is committed; I print the prompt to resume at opening the PR."
  - Answer: "Open it (Recommended)"
- Question: "Merge the release PR (#236) into release with a merge commit (gh pr merge 236 --merge)? This is the release decision: GitHub's release branch becomes release 3. Projects keep loading release 2 until the release checkout is pulled, which is asked separately later."
  - Options: "Merge it (Recommended)" — "Merge commit, never squash or rebase. Then, without asking, I fetch and fast-forward local main to the merge; both are local. The tag comes next as its own question."; "Not now" — "The PR stays open, nothing is committed on main, and I print the prompt to resume at the merge with the PR's number and link."
  - Answer: "Merge it (Recommended)"
- Question: "Tag the merge as release-2026-12-01 (a signed tag, message \"Release 3\", on GitHub's release branch) and push the tag to GitHub? I verify the signature after."
  - Options: "Tag and push (Recommended)" — "git tag -m \"Release 3\" release-2026-12-01 origin/release, then git push origin release-2026-12-01, then git tag -v. Next comes pulling the release checkout, asked on its own."; "Not now" — "No tag. I record in the plan's progress that the tag is owed, commit that on main, and print the prompt to resume at the tag."
  - Answer: "Tag and push (Recommended)"
- Question: "Pull release 3 into the release checkout (git -C ~/Projects/amc-release pull --ff-only)? From then on, every project's next Claude session loads release 3. Is any AMC run using that checkout right now? I found none: the only Claude session loading it is this one."
  - Options: "Pull now (Recommended)" — "No run is using it. I pull, push this step's local main (asked on its own), run the read-only checks, and write the prompt for Codex's package session."; "Not yet, a run is using it" — "I record the pull as owed in the plan's progress and commit that. Codex's package session waits until the pull has been done."
  - Answer: "Pull now (Recommended)"
- Question: "Push main to GitHub again (git push origin main)? It sends one commit, the release merge, so GitHub's main and release point at the same commit. After it come only read-only checks, the prompt for Codex's package session, and one local commit of this step's record."
  - Options: "Push it (Recommended)" — "Run git push origin main, then the read-only checks."; "Not now" — "Nothing pushed. I record the push as owed in the plan's progress, commit it locally, and print the prompt to resume at the push."
  - Answer: "Push it (Recommended)"
- Question: "When should Codex rebuild and reinstall its AMC package from release 3? Four projects (project-af, project-ag, project-ah, project-v) are mid-deliverable on release 2 through that package. The reinstall replaces it in place, so their next command would run release 3, which says a deliverable started under release 2 is finished with release 2."
  - Options: "Hold until they finish (Recommended)" — "I write Codex's prompt now. Before removing the package, Codex checks those projects and stops if any still has a phase open. The plan's progress records the package session as waiting on those four runs. Claude's side is on release 3 now; Codex stays on release 2 until then."; "Reinstall now anyway" — "Codex's package becomes release 3 at the next session you start. The four runs can't continue as they stand: each would be finished, restarted or moved by hand under release 3, at your word per project."
  - Answer: "Hold until they finish (Recommended)"

## Progress

- 2026-11-30, planning session. Usage at start, from the status file and not from a
  `/usage` reading the owner gave: Claude session window 23%, Claude week 74%, Codex week
  89% (90% when read again in plan mode; resets 2026-12-06).
  - Checked before the plan, on `main` at `571c5d15`: "What was measured" above.
- 2026-11-30, **step 0 done**, same session.
  - Saved: `summary.md`, this file (the approved plan-mode file copied by script, not
    retyped, with the frontmatter, the interview and "Progress" added) and
    `codex-session-1.md`.
  - Corrected after approval, in `codex-session-1.md` only; the plan's text above is as
    approved:
    - Batch 1's first question and step 1 say the addendum has two "pinned deliverable"
      phrases. One of the two (line 72) is inside the entry being deleted. One is left,
      line 44, and line 67 names "guarded Git operations". The prompt asks Codex to check
      every line the addendum keeps against what phase 5 removed.
    - Step 1's "Done when" names only `codex/CHARTER.md` and the handback. The prompt also
      lets Codex commit its own records of the change under `docs/supporting/release-3/`,
      if its guide asks for any (decision 4: how Codex reviews its change is its guide's
      call).
  - `~/Projects/amc-probes/release-3-check/`, this session's suite outputs, is removed.
  - `python3 tools/backlog.py check`: 44 entries, 0 errors.
  - Committed as `64715fd0`.
- 2026-11-30, same session, **the plan's review, lap 1**, at the owner's word ("Get Opus
  5.5 to review please"). A fresh read-only Claude subagent on `claude-opus-5-5` reviewed
  the three files as committed in `64715fd0`: **not ready**, 1 blocking and 12 minor
  (`review/plan-lap-1-request.md`, `review/plan-lap-1.md`). It took 260,743 subagent
  tokens and about 16 minutes. The status file read Claude week 74% before it and 75%
  after, this session's own work included.
  - All 13 findings were checked against the repository and are true. All are fixed in
    this file, `summary.md` and `codex-session-1.md`; the triage is in
    `review/plan-lap-1.md`.
  - The owner answered three questions (batch 3): Codex runs no review of its deletion and
    step 2's check is the review (L1-7); Codex checks every kept line of its addendum
    (L1-4); a second review reads the fixes.
  - The step 0 note above on `codex-session-1.md`'s "Done when" no longer holds: Codex
    commits only the charter and the handback.
  - `python3 tools/backlog.py check`: 44 entries, 0 errors.
  - Committed as `53371c62`.
- 2026-11-30, same session, **the plan's review, lap 2**, at the owner's answer "Yes, review
  the fixes". A fresh read-only Claude subagent on `claude-opus-5-5` read lap 1's findings
  and `53371c62` only: **not ready**. Of lap 1's 13, 12 resolved and 1 partly (L1-13); 6
  new findings, 1 blocking and 5 minor (`review/plan-lap-2-request.md`,
  `review/plan-lap-2.md`). It took 167,175 subagent tokens and about 10 minutes.
  - All 6 were checked and are true; all are fixed, with L1-13's rest. The blocking one:
    rule 1's half-way commit could land on `main` while the PR was open, so the merge would
    lack it and `main` could not fast-forward. Rule 7 now covers command 1 to command 4.
  - Read for the fixes: `gh pr checks 235`, release 2's merged PR, prints "no checks
    reported on the 'main' branch" and exits 1; command 3 now says that is expected.
  - Corrected in lap 1's triage: `git config diff.renames` is unset here, not `true`. Git
    detects renames by default, so the counts hold.
  - Batch 3's second question said 75 kept lines; the addendum has 75 and keeps 71.
  - **Next:** the owner's word on a third review of lap 2's fixes. Then **step 1,** Codex's
    session, which the owner starts from `docs/supporting/release-3/codex-session-1.md`,
    and **step 2,** Claude, once `codex-handback-1.md` is committed on `main`.
  - Committed as `f7ac6f0c`.
- 2026-11-30, same session, **the plan's review, lap 3**, at the owner's answer "Yes, a
  third review (Recommended)". A fresh read-only Claude subagent on `claude-opus-5-5` read
  lap 2's findings, lap 1's partly resolved L1-13 and `f7ac6f0c` only, and walked step 4
  with a stop after each command: **ready**. All 7 earlier findings resolved; 3 new, all
  minor (`review/plan-lap-3-request.md`, `review/plan-lap-3.md`).
  - All 3 were checked and are true; all are fixed. Rule 7 and step 4's stop paragraph now
    name states, not command numbers, so a failed command 4 commits nothing (L3-1). The
    printed prompt carries the PR's number and URL, and a stopped session's uncommitted
    "Progress" lines go into the first commit after command 4 (L3-2). The summary's "Cost"
    names Codex's two sessions again (L3-3).
  - From its "Not checked": the resumed session reads the PR's state before running the
    merge again, in case GitHub merged but the client reported a failure.
  - **Next:** the owner's word on a fourth review of lap 3's fixes. Then **step 1,** Codex's
    session, from `docs/supporting/release-3/codex-session-1.md`, and **step 2,** Claude,
    once `codex-handback-1.md` is committed on `main`.
  - Committed as `131b4dd2`.
- 2026-11-30, same session, **the plan's review, lap 4**, at the owner's answer "Yes, a
  fourth review (Recommended)". A fresh read-only Claude subagent on `claude-opus-5-5`
  read lap 3's findings and `131b4dd2` only, and walked step 4 again: **ready**. L3-1 to
  L3-3 resolved; 2 new, both minor (`review/plan-lap-4-request.md`, `review/plan-lap-4.md`).
  - Both were checked and are true; both are fixed. While command 2 is owed there is no PR
    number, so the resumed session looks for an open PR with `gh pr list` (L4-1). The
    summary's "Reviewed" gives each lap's verdict again (L4-2).
  - **Next:** the owner's word on a fifth and last review of lap 4's fixes (the limit is
    five). Then **step 1,** Codex's session, from
    `docs/supporting/release-3/codex-session-1.md`, and **step 2,** Claude, once
    `codex-handback-1.md` is committed on `main`.
  - Committed as `643975c4`. It took 100,353 subagent tokens and about 5 minutes.
- 2026-11-30, same session, **the plan's review, lap 5, the last**, at the owner's answer
  "Yes, the last review (Recommended)". A fresh read-only Claude subagent on
  `claude-opus-5-5` read lap 4's findings and `643975c4` only: **ready**. L4-1 and L4-2
  resolved; 1 new, minor (`review/plan-lap-5-request.md`, `review/plan-lap-5.md`).
  - It is true and fixed: the `gh pr list` command in step 4's stop paragraph was wrapped
    inside its backticks, so a copy would run it without its fields. It is on one line now.
  - **Not re-reviewed:** that fix comes after the fifth lap, the limit, so it had my check
    only. The check: the only lines of `plan.md` with an odd number of backticks are the
    two code-fence lines around the resume prompt in rule 1; no inline command is split.
  - The plan's review is over: five laps, 24 findings (2 blocking), all true and all fixed.
  - **Next: step 1,** Codex's session, which the owner starts from
    `docs/supporting/release-3/codex-session-1.md`. Then **step 2,** Claude, once
    `codex-handback-1.md` is committed on `main`.
- 2026-11-30, **step 1 done** by Codex: the deletion in `be0ab55f`, the handback in
  `36534daf`, both signed and carrying `Backlog: B62`. Its start was `58c487ca`.
- 2026-11-30, **step 2 done**, a new session. Usage at start, from the status file and not
  from a `/usage` reading the owner gave: Claude session window 4%, Claude week 76%, Codex
  week 92% (resets 2026-12-06).
  - Where things are: `git branch --show-current` printed `main`;
    `git rev-parse fix/codex-review-approval-handoff` printed
    `8e73fe94d48c78479a987b151fc9763171368c26`; `git ls-remote origin refs/heads/main`
    printed `28194b4887777894cd158ce361815d849d32798b`. The tree was clean.
  - The change, checked as its review (decision 5): `git diff --stat 58c487ca..HEAD` named
    only `codex/CHARTER.md` (4 deletions) and `codex-handback-1.md` (154 lines). The
    charter's diff removes lines 70-73 and nothing else; the handback reports no kept line
    needing new wording, so it quotes no answer of the owner's.
    `git grep -n -i "takeover\|host transfer" -- codex` found nothing (exit 1).
  - Suites, with `TMPDIR` and `PYTHONPYCACHEPREFIX` under `~/Projects/amc-probes/release-3/`
    and stderr to files, removed after: common 137 tests, Claude 57, Codex 315 (149 s),
    tools 11, all OK. `claude plugin validate claude` passes with warnings (no icon). The
    backlog check: 44 entries, 0 errors.
  - The charter entry (B62) is removed from `docs/BACKLOG.md`; `list` shows nothing under
    "Now"; the check: 43 entries, 0 errors. Committed as `5f42ad55`.
  - Codex's answer on its branch, checked before it went to the owner: its merge base is
    release 2 (`11c7ac85`, `origin/release`); `codex/` has 23 commits since;
    `git merge-tree` of `main` and the branch conflicts in `codex/scripts/amc_review.py` and
    `codex/scripts/amc_run.py`; its new `amc_review_transfer.py` imports `scoped` from
    `amc_state`, which `main` no longer defines; `main` has neither of its reviewer options
    (`--transfer-manifest`, `--manifest-sha256`). Not checked: whether the failure happens
    in a live run; Codex did not reproduce it either.
  - The owner's decision (batch 4, decision 8): the branch stays out of release 3. Its port
    is the new backlog entry B71, priority Next, area `codex`. The check: 44 entries,
    0 errors.
  - **Next: step 3,** the gate and the PR text (Claude).
- 2026-12-01, **step 3 done**, a new session. Usage at start, from the status file and not
  from a `/usage` reading the owner gave: Claude session window 5%, Claude week 76%, Codex
  week 92% (resets 2026-12-06).
  - **The gate**, on `main` at `8fc17996`; every line holds:
    - Suites, with `TMPDIR` and `PYTHONPYCACHEPREFIX` under `~/Projects/amc-probes/release-3/`
      and stderr to files, removed after: common 137 tests, Claude 57, Codex 315 (148 s),
      tools 11, all OK. `claude plugin validate claude` (Claude Code 2.1.333): "Validation
      passed with warnings", one warning, no icon.
    - `python3 tools/backlog.py check`: 44 entries, 0 errors. `list`: nothing under "Now".
      The one entry `planned`, `approved` or `built` is B11, `approved`, not going in
      (decision 1 above).
    - `docs/KNOWN-ISSUES.md`: 4 lines, each naming its decision record, and the four records
      exist. No line is new: the file is unchanged since `571c5d15`.
    - `git status --short` printed nothing. `git merge-base --is-ancestor origin/release HEAD`
      exited 0. `git ls-remote origin refs/heads/release refs/heads/main`: `release` at
      `11c7ac85`, equal to `origin/release`; `main` at `28194b48`.
    - The run's notes (`docs/supporting/amc-notes.md`, 105), read once. None records work
      lost. Shown to the owner in chat, by date and subject:
      - a wrong or unrecorded approval: phase 3's wave stops 1 to 3 asked with no approval
        brief (2026-11-24); a last wave's "stop" never asked again once `status` reads merge
        (2026-11-29); the release condition rewording that left out `built`, corrected by a
        second question (2026-11-30); checker rounds whose `read:` line named files the
        checker had not read whole, each caught by the session, once only after the round
        was committed as a pass (15 notes, 2026-11-23 to 2026-11-30)
      - a run that stalls or cannot go on as written: a checker held 62 minutes at a
        permission check (2026-11-23); a brief's `test` ending in `rm -rf` refused unattended
        (2026-11-24, 2026-11-29); a `cd` into a brief's worktree moving the session's folder
        (2026-11-29, twice); two incomplete gate rounds stopping the gate (2026-11-23,
        2026-11-28); a Codex handoff between waves with no stop of its own (2026-11-24,
        2026-11-30); a stale handoff note read as current (2026-11-29)
      - closest to lost work, none lost: a writer undid its own edit with `git checkout --`
        (2026-11-29); a Claude run not refused on a project the Codex edition is part-way
        through, which could admit a lap Codex has not recorded (unverified, 2026-11-30)
  - **The PR text,** `pr.md`, 21,124 characters, shaped like release 2's.
    - Whole files from `git diff --no-renames --diff-filter=D --name-only origin/release main`:
      238, the 13 outside `docs/` one by one, the 225 under `docs/supporting/` (all `.py`) by
      folder. The one rename: `common/scripts/amc_review_policy.py` to
      `codex/scripts/amc_codex_review_policy.py`.
    - Parts of kept files from the eight closeouts, one reader subagent per phase, in
      parallel. Their reports are claims; the PR text rests on git:
      - every path and 129 removed names checked with a script under
        `~/Projects/amc-probes/release-3-pr/`, removed after: each name present at
        `origin/release` and absent on `main` in its file
      - three claims corrected from that check: this repo's `AGENTS.md` had no
        `AMC:DELIVERABLE` block at release 2 (the run's intake added it, phase 5 removed it);
        B62 was not in release 2's backlog; old charter rules 25 and 30 were already in the
        guides, so they now "stand only" there rather than "moved"
    - The lap table counts the 119 lap files (`reviewer_model: gpt-6-astra`, `xhigh`) by
      subject and verdict; Claude's laps on Codex's changes count the lap files in
      `docs/supporting/codex-d0001-phase-<N>/`. Blocking counts come from the closeouts.
  - **Next: step 4,** the release, each command at the owner's word, starting with command 1,
    `git push origin main`. From that push until command 4 has fast-forwarded `main`, nothing
    is committed on `main` (rule 7).
- 2026-12-01, **step 4 done**, a new session. Usage at start, from the status file and not
  from a `/usage` reading the owner gave: Claude session window 15%, Claude week 78%, Codex
  week 92% (resets 2026-12-06).
  - Where things were: `main` at `eed864fc`, clean; GitHub's `main` at `28194b48`, its
    ancestor, 1,325 commits behind; GitHub's `release` at `11c7ac85`, equal to
    `origin/release`; `gh pr list --base release --head main --state all` showed only
    release 2's PR, merged.
  - Each outward command was asked on its own after a chat line (batch 5):
    1. `git push origin main`: `28194b48..eed864fc`.
    2. `gh pr create`: PR #236,
       <https://github.com/chironmind/agents-of-mass-construction/pull/236>. Its body as
       GitHub holds it differs from `pr.md` only by the trailing newline `jq` adds;
       mergeable, state `CLEAN`.
    3. `gh pr checks 236`: "no checks reported on the 'main' branch", exit 1, as expected.
       `gh pr merge 236 --merge`: the merge commit `05923abb` (parents `11c7ac85` and
       `eed864fc`), 2026-12-01 00:54:18 UTC.
    4. `git fetch origin`, `git merge --ff-only origin/release`: `main` at `05923abb`.
    5. `git tag -m "Release 3" release-2026-12-01 origin/release` (the tag object
       `d1600663`), pushed. `git tag -v`: "Good signature from ChironMind", key
       `…4CA6811F18BF7078`.
    6. Before the question, `ps` showed one process loading `~/Projects/amc-release`: this
       session (its `--plugin-dir` is the checkout's root). Read after the pull: no
       project's `AGENTS.md` or `CLAUDE.md` names that checkout but this repo's. project-a names
       `~/Projects/amc/claude`, and five projects name Codex's installed copy. So the
       question's "every project's next Claude session loads release 3" holds for this repo
       only. `git -C ~/Projects/amc-release pull --ff-only`: `11c7ac85..05923abb`.
    7. `git push origin main`: `eed864fc..05923abb`.
    8. The checks, read-only, all as the plan expects:
       - `git ls-remote`: `release` and `main` both at `05923abb`
       - `~/Projects/amc-release`: clean, on `release`, at `release-2026-12-01`
       - `claude --plugin-dir ~/Projects/amc-release/claude plugin details amc` (Claude
         Code 2.1.333): 8 skills and 5 agents, output identical to this checkout's
       - the release's `status`, run here: stage `done`, `next_deliverable` `/amc:intake`
    9. `codex-session-2.md`, from release 2's prompt with the values read now: the
       installed copy is release 2's (97 files, `a57c28b1…`); the marketplace already
       points at the release checkout; the version is still `0.2.0`, so the reinstall
       replaces the same folder. Predicted build, not Codex's: 97 files, `8e5b02ba…`, 77
       changed, 5 added and 5 removed against the installed copy.
  - Found while writing it: five projects load Codex's installed copy (project-v,
    project-p, project-af, project-ag, project-ah). Four are on a phase branch
    with a Codex session open, last committed 2026-11-29 or 11-30: project-af phase 1,
    project-ag phase 1, project-ah phase 2, project-v phase 2.
    project-p is on `main`. The owner's decision 9: hold the reinstall until those four
    finish with release 2. The prompt's first scope item checks that and stops if not.
  - Also seen: a Codex session has been open in this repo since 15:01 UTC on
    2026-11-30; step 1's commits are from 22:31 and 22:33 that day. Which session it is
    was not checked. The tree stayed clean throughout.
  - **Next: step 5,** Codex's package, once project-af, project-ag, project-ah
    and project-v have finished their deliverables with release 2. The owner starts
    it from `docs/supporting/release-3/codex-session-2.md`. Then **step 6,** Claude, once
    `codex-handback-2.md` is committed on `main`.
