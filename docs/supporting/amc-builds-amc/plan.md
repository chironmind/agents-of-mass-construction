---
type: plan
summary: B8, the switch that lets AMC build AMC - RULE-25's new wording, the branch-name swap (main = work line, release = the release), the rewritten guides, tools/backlog.py show, B7's known-issues line removed, Codex's handover note, release 2, and the hand-off of B58 (the prioritised list and plan summaries) to /amc:intake as the first deliverable. Holds the interview word for word, the rules for every step and Progress.
backlog: B8, B58, B59, B60, B61
status: approved
---

# AMC builds AMC: the switch (B8)

## Context

B8 was "AMC builds AMC: priority intake and two-version plans in the plugin". Three things
stood between release 1 and a real run of AMC on its own repo:

- RULE-25 says the plugin is not built with its own process "until v1 is done".
- The process is fixed on a branch named `main` (intake runs on it, phases branch from it
  and merge into it). In this repo `main` is the release and work is on `dev`.
- B8's three open questions: what "v1 is done" means now, whether this repo's backlog
  becomes a project's list, and what intake asks for priority and missing detail.

The owner answered all of them on 2026-11-21 (the interview below). The result: this plan
is **the switch only**, built by hand the present way. The two plugin features move to a
new entry, B58, which is the first deliverable AMC builds on itself. One line of a shared
procedure changes (the size check, design 13, after Codex's lap 1). Nothing else in the
plugin's behaviour changes: one charter rule's text, three guides, one repo tool, branch
names.

## Your words

2026-11-20 10:07 UTC, typed (`docs/supporting/backlog/plan.md`, line 56):

> Shouldn't that be a known gap and something we should focus on? Surely we're at a point where we could do this. Well that was until we made changes, we're in a must in between State right now so going forward we e meet want different branches (release branch, dev branch) so we didn't get ourselves into this situation

2026-11-20, option chosen (`docs/supporting/backlog/plan.md`, line 67), to the question
"After the first release, does AMC build AMC (your feedback through AMC's own intake and
proposals, plans as AMC plans), with the priority intake and the two-version plans as its
first features? RULE-25 would change at your charter sitting.":

> Yes, after the release (Recommended)

2026-11-21, after release 1 closed. This line comes from the session memory written that
day, not from a transcript, so it is context and is not cited as a quote anywhere else:

> I thought the point of this release was to be able to use the AMC process on AMC and then proceed with the rest of our feedback, are we not there yet?

This session's request (2026-11-21, "Plan backlog entry B8 …") is not quoted as your
words. It may be a prompt a previous session wrote.

2026-11-22, typed after step 0's report (this session):

> I think we seem to be forgetting that the improvements made to this repo are just likely changes that need to be ma the amx prices too

Read as "… are just as likely changes that need to be made to the AMC process too". The
reading was stated to the owner, who answered batch 3 below on it.

## The interview, word for word (2026-11-21, this session)

**Batch 1**

- Question: "RULE-25 keeps AMC off its own process "until v1 is done". The charter's three v1 tests (a demo run per edition, a surprise "why was this done?" question answered by a fresh session, every document within its cap) have no record of being checked off for either edition. What should "v1 is done" mean now?"
  - Options: "Release 1 is the line (Recommended)" — "AMC builds AMC from release 1 (2026-11-21). The three tests stay in the charter as each edition's demo-run test but no longer gate this. Matches what you typed on 2026-11-20 and 2026-11-21."; "Run the three tests first" — "A demo run from the release for each edition, with the surprise question, before AMC builds AMC. B8 waits for both runs."; "Count the runs already done" — "You declare v1 done on Claude's run 4 and Codex's run 6. The surprise question was never recorded for either, and both ran before release 1's changes."
  - Answer: "Release 1 is the line (Recommended)"
- Question: "Only you change the charter. RULE-25's new wording is listed for the one charter sitting (B17), which waits for five entries (B9, B11, B13, B14, B15) that are themselves meant to be built with AMC. When does RULE-25 change?"
  - Options: "Now, on its own (Recommended)" — "This plan proposes the wording and you edit RULE-25 as part of B8. B17 keeps every other charter edit."; "Recorded exception, text at B17" — "Your decision is recorded and AMC builds AMC now. The charter keeps saying "until v1 is done" until the sitting, so text and practice disagree until then."; "Wait for B17" — "AMC is not run on itself until the sitting. B9, B11, B13, B14 and B15 are built by hand first."
  - Answer: "Now, on its own (Recommended)"
- Question: "AMC's process is fixed on a branch named `main`: intake runs there, and phases branch from it and merge into it. There is no base-branch setting. In the AMC repo `main` is the release and work is on `dev`. How should AMC run on its own repo?"
  - Options: "Swap the names here (Recommended)" — "In the AMC repo only: `main` becomes the work line again (it fast-forwards to `dev`), and the release moves to a `release` branch that ~/Projects/amc-release follows. Same model and release gate as you chose on 2026-11-20, with the names swapped. No plugin change."; "Add a base-branch setting" — "A new `amc.json` setting (default `main`, `dev` here), built by hand first: 2 shared scripts, 7 procedure files, tests, and Codex adapts its edition. Any project could use it, and AMC building AMC waits for it."
  - Answer: "Swap the names here (Recommended)"
- Question: "B8 has two parts: the switch (RULE-25, the branch question, setting the AMC repo up as an AMC project, rewriting "How changes are made") and two plugin features (a prioritised ideas list with intake questions, and plans with a one-page summary). Which part is built how?"
  - Options: "Switch by hand, features with AMC (Recommended)" — "This plan covers the switch only, built the present way with Codex's review. The two features then go through /amc:intake as AMC's first deliverable on itself, as the 2026-11-20 question you answered put it ("as its first features")."; "All by hand" — "One plan builds the switch and both features the present way. AMC first runs on itself with the next backlog entry."; "Features first, then switch" — "Build the two features by hand and release them, then switch, so AMC's first run on itself already has them."
  - Answer: "Switch by hand, features with AMC (Recommended)"

**Batch 2**

- Question: "When the prioritised list is built into the plugin, does the AMC repo's own backlog (docs/BACKLOG.md, 57 entries, with tools/backlog.py) become that project list? Today a project's list is docs/PROPOSALS.md: one line per idea, no priority. Once AMC runs on the AMC repo, the process creates that file there too, beside the backlog."
  - Options: "One list, the backlog's form (Recommended)" — "The plugin's project list takes the backlog's entry form, cut to what any project needs: your words, date, priority, what is known, what is missing. The AMC repo's backlog is then simply its project list and shows on the progress page. Touches and the overlap checks stay as this repo's own tooling."; "Two lists" — "Projects keep docs/PROPOSALS.md with a priority added. The AMC repo keeps its backlog and tool outside the plugin, and lines the process adds to its PROPOSALS file are read into the backlog."; "Leave it to the feature's intake" — "Not decided here. The feature's own interview asks it after AMC has run on the AMC repo once."
  - Answer: "One list, the backlog's form (Recommended)"
- Question: "When feedback or an idea is taken into a project's list, what should be asked? Today the plugin asks nothing (an idea is one line). On AMC's own backlog I ask the priority and whatever is missing, by hand."
  - Options: "Priority, then only what can't be looked up (Recommended)" — "One fixed question: Now, Next, Later or Known gap. Then the agent reads the project and asks only what it could not find out, one question at a time, three at most (where it was seen, what you expected, how to tell it is fixed). "Don't know yet" is recorded as still missing."; "A fixed form every time" — "Priority, where it was seen, what you expected, what happened, how to tell it is fixed: the same five questions for every item."; "Priority only" — "Only the priority is asked at intake. Missing detail is found when the entry is planned."
  - Answer: "Priority, then only what can't be looked up (Recommended)"
- Question: "Does the Codex edition switch to building with AMC at the same time as the Claude edition? Today each vendor builds its own edition by hand. Codex's guide is Codex's to edit, from a handoff note."
  - Options: "Claude first, Codex after one deliverable (Recommended)" — "RULE-25's new wording covers both editions. The Claude edition switches now. Codex keeps working by hand, adapting from handoff notes as now, until the first deliverable has merged, then switches by a handoff note. One new thing at a time."; "Both at once" — "Codex's own work also runs as deliverables with the Codex edition from the switch. The first time two hosts share one project's records would then coincide with AMC's first run on itself."; "Claude only for now" — "Only the Claude edition builds with AMC. Codex's switch becomes its own backlog entry with no date."
  - Answer: "Claude first, Codex after one deliverable (Recommended)"

**Batch 3 (2026-11-22, after step 0, on the owner's message above)**

Shown first, in chat: where each improvement to how this repo works stands for the process.
Carried by B58: the prioritised list, the questions at intake, the one-page summary. Not
carried: "decisions made without you" in what the owner reads (not named in B58); tracking
which pieces of work touch the same sections (the process checks only inside one wave of
one plan); a release line and a work line with a gate (the process is fixed on `main`, and
release stages are "Not in v1"); release 1's step rules; usage as `/usage` readings per
step.

- Question (several may be chosen): "You said the improvements made to the AMC repo are likely changes the AMC process needs too. Which of the ones the plan does not carry did you have in mind?"
  - Options: "All of them, and later ones" — "Every improvement to how the AMC repo works is a candidate for the process, including ones made from now on."; "Overlap tracking" — "Each piece of work declares the file sections it touches, and a check shows where two pieces of work meet. The process only checks this inside one wave of one plan."; "Release and work lines" — "A release branch nobody works on, a work branch, and a gate between them. The process is fixed on `main` and has no release stage."; "The step rules" — "Release 1's rules: one step at a time, every finding goes to exactly one place, each outward command asked on its own, usage read per step."
  - Answer: "Overlap tracking,Release and work lines"
- Question: "How should the improvements the plan does not carry reach the process? Today B58, the first deliverable, holds only the prioritised list and the plan summaries."
  - Options: "A new entry, plus a rule (Recommended)" — "B58 stays the two features you chose. A new backlog entry lists the rest as candidates for the process, each decided at its own intake. The guide also gains one line: an improvement to how this repo works gets a backlog entry for the process when it is made."; "Widen B58" — "The first deliverable's intake asks about all of them. AMC's first run on itself gets bigger."; "The rule only" — "No entry for the ones already made. From now on each improvement gets its entry when it is made."
  - Answer: "A new entry, plus a rule (Recommended)"
- Question: "What priority does carrying these improvements into the process get? Now means it is needed for the next release, which is release 2, the switch itself."
  - Options: "Next (Recommended)" — "Planned after B58, alongside the other Next entries. Release 2 and the first deliverable go ahead as planned."; "Now" — "Needed for release 2: the switch waits until this is planned and built."; "Later" — "Wanted, not soon."; "Known gap" — "Accepted as is: one line in the known issues with when to revisit it."
  - Answer: "Next (Recommended)"

**Batch 4 (2026-11-22, after Codex's plan lap 1: not ready, 6 blocking, 2 minor)**

Shown first, in chat: the eight findings, each with its fix, two of them left to the owner.

- Question: "Finding 1: AMC's size check fails on 36 old hand-made plans in the AMC repo's docs/ (typed `plan`, over 300 lines), which would stop every document gate in a run there. Codex suggests a rule so only new deliverable documents are checked. Which fix?"
  - Options: "Retype the old plans (Recommended)" — "One frontmatter line changes in each of the 36 files (`type: plan` to `type: supporting`), so the check skips them. 18 are Codex's records, changed by Codex from the handover note. No plugin change."; "Change the check" — "The process checks only the deliverable in hand. A plugin change built by hand before the switch, and Codex adapts its edition."
  - Answer (typed): "Why are we checking old plans? Are there plans that have been written previously that we're still planning on using for implementation?"
- Question: "Finding 4: when a deliverable's change to common/ breaks Codex's tests, where does Codex adapt? My planned rule (Codex works on the phase branch) cannot work, because the change is still in a brief's own branch."
  - Options: "Codex's suite at the phase merge (Recommended)" — "Briefs are checked with the common, Claude and tools suites. Before a phase merges, Codex's suite runs; if it fails, Codex adapts on the phase branch from a handoff note, then the merge. A break is found later, but no brief ever needs codex/ files."; "Codex's suite on every brief" — "Codex's suggestion: a failing brief stops, Codex adapts inside that brief's branch, and the brief's file list is widened to the codex/ files. A break is found sooner, but two vendors work in one brief."
  - Answer (typed): "Changes should be made hand in hand we don't want a drift in the tools. If a change to Claude and common is happening the plan needs to cover both vendors. There will be a brief for the Claude change and a brief for the codex change , and possibly one for the common first"

Said in chat before the next question. On the size check: it scans every file under
`docs/`, old or new, for no stated reason; two old plans still wait to be built (B10, B11),
as input only; so the check is fixed, not the files (design 13). On both vendors: Codex
builds its brief in a session the owner starts, never launched by Claude (release 1's rule
2), and the process cannot yet give a brief to the other vendor.

- Question: "AMC's process cannot yet give a brief to the other vendor. How should the first deliverable on the AMC repo (B58) handle its Codex brief?"
  - Options: "By hand at a stop (Recommended)" — "The plan holds Codex's brief. The run stops there, you start a Codex session with the brief, I review Codex's change, and all four test suites run before the phase merges. Process support becomes a backlog entry, Next."; "Build the support first" — "Add vendor-assigned briefs to the process by hand before B58: build, review and checks per vendor, in both editions. The switch waits for it."
  - Answer: "By hand at a stop (Recommended)"

**Batch 5 (2026-11-22, during Codex's plan lap 4, which was stopped)**

Laps 2 and 3 had moved Codex's brief out of the build stage (a section of the phase plan,
built by hand between the build and merge stages). Told of that, the owner typed:

> What are you on about, it would be part of the build phase, in codex we would use AMC:build and point it to the brief for codex

Said in chat before the question: neither edition's build command takes a brief; each
builds every unbuilt brief of the phase with its own edition's builders; a brief has no
field naming its vendor.

- Question: "Pointing Codex's amc:build at one brief is not possible today: amc:build builds every brief of the phase with its own edition, and a brief has no vendor. When should that be built (backlog entry B61)?"
  - Options: "B61 first, then B58 (Recommended)" — "Built by hand before AMC's first run on itself, with Codex doing its edition's side. B58 then runs the way you describe. The first run waits for it."; "B58 first, with a stopgap" — "B58 runs now; Codex's brief is done by hand between the build and merge stages, outside amc:build. B61 is built next, with AMC."
  - Answer (typed): "Stop with the numbers I'm not an ai agent I can't keep track of all of these numbers. It can go in the backlog a next. The workaround for the time being will be a plan for the Claude change and a plan for the codex change, so they act independently and I will have to manage the drift"

This replaces batch 4's "By hand at a stop": there is no Codex brief inside a Claude-led
plan until the process can build one.

## What was read (2026-11-21, on `dev` at `caba10a5`)

- **The v1 tests.** No record shows the charter's "v1 is done when" tests checked for
  either edition (`docs/supporting` searched for "why was this done", "v1 is done", "done
  when": only charter copies and plans).
- **Where `main` is fixed.** `common/reference/stages/{spec,intake,plan,merge}.md`,
  `common/reference/{settings,stage-common,session}.md`; `common/scripts/amc_context.py`
  (lines 270-273, 377, 394, 452) and `amc_check.py` (448, 940, 948, 964, 1234, 1243,
  1728); `claude/scripts/amc_host.py:378`; the Codex edition's own scripts and skills.
  There is no base-branch setting. None of this changes here.
- **Branches.** `origin/main` = `f3059783` (release 1, PR #234). `dev` = `origin/dev` =
  `caba10a5`, 5 commits ahead of `origin/main`, which is its ancestor. Local `main` =
  `f035770d` (PR #233), never pulled after the release; it is an ancestor of `dev`.
  `~/Projects/amc-release` is on `main` at `f3059783`, clean. GitHub's default branch is
  `main`; branch protection and rulesets are not available on this plan (HTTP 403).
- **This repo as a project.** No `amc.json`, `docs/PROPOSALS.md`, `docs/GLOSSARY.md` or
  `docs/deliverables/`. `docs/supporting/review-policy.md` exists (policy adopted). On
  2026-11-21 the release's `status`, run here, said stage `intake`, next `/amc:intake`, no
  start blockers (session memory of that day).
- **What pins the texts.** No test in `common/tests`, `claude/tests`, `codex/tests` or
  `tools` names RULE-25, "own process", `amc-release` or the `dev` branch. Live files that
  name `dev`: `AGENTS.md` lines 64-68 and 126, `claude/AGENTS.md` line 64. `codex/AGENTS.md`
  cites RULE-25 only in its summary line and names no branch; `codex/README.md` names none.
- **The backlog tool.** `tools/backlog.py` names no branch. `check` wants an existing
  `Plan` path from `planned` on (a directory passes `check`, but `overlaps` reads the path
  as a file: lap 1, L1-5), a resolving `Approved at` from
  `approved` on, and `Commits` from `built` on. It has no command that prints one entry.
- **How intake takes an idea.** `/amc:intake <path>` takes a readable file's whole content
  as the rough idea, word for word, and records `Source: <the path as given>`
  (`common/reference/stages/intake.md` → "Before the first question", step 5).
  `deliverable-start` needs a clean `main`.
- **The harness refuses a subagent's Write to `summary.md`** (`claude/AGENTS.md` →
  "Verified tool facts", 2026-11-02). It matters to B58, not to this plan.

## Design

### 1. The entries

- **B8** keeps its id and is narrowed to the switch. Title: "AMC builds AMC: the switch
  (RULE-25, branch names, the guides)". "Your words" gains the seven options chosen in the
  interview, copied from this file, labelled `option you chose`. "What is still missing":
  nothing. Touches:
  - `common/CHARTER.md` → RULE-25
  - `AGENTS.md` → Areas and who edits them; How changes are made; Backlog; Commands
  - `claude/AGENTS.md` → How changes are made; Commands
  - `CLAUDE.md`
  - `common/reference/stage-common.md` → Pre-review gate
  - `docs/KNOWN-ISSUES.md`
  - `tools/backlog.py` → (new) cmd_show; main
  - `tools/test_backlog.py` → (new) Show
- **B58 (new), Next, open, area shared**: "A prioritised project list with intake
  questions, and plans with a one-page summary". It is the first deliverable.
  - Your words: from the 2026-11-20 09:30 message (`docs/supporting/backlog/plan.md`, line
    24), copied not retyped: the sentence on a script or template that populates the ideas
    file, the sentence on tracking priority and the extra information, the sentences on two
    versions of the same plan, and the one on briefs. Plus two options chosen here: "One
    list, the backlog's form (Recommended)" and "Priority, then only what can't be looked
    up (Recommended)".
  - What is known: RULE-24's list is one line per idea with no priority; `_proposals` reads
    `docs/PROPOSALS.md` and the progress page shows it; this repo's backlog was the trial
    (`docs/templates/backlog-entry.md`, `tools/backlog.py`); the list takes the backlog's
    entry form cut to your words, date, priority, what is known and what is missing;
    touches and the overlap checks stay this repo's tooling; intake asks the priority, then
    at most three questions on what the agent could not look up, and "don't know yet" is
    recorded as still missing; phase plans have no human summary, and this repo's form is
    `docs/templates/plan-summary.md`; a subagent cannot write a file named `summary.md`.
  - What is still missing: the list's file name in a project and how existing
    `docs/PROPOSALS.md` files move (project-a and project-p have one; project-t, restarted on
    2026-11-21, has none); when the
    questions are asked (as each item is added, or at one sitting for the unsorted ones);
    which documents get a summary; RULE-24's new sentence (the maintainer edits it).
  - Touches: B8's former ones without the switch's: `common/CHARTER.md` → RULE-24;
    `common/reference/stages/intake.md` → The interview; `common/reference/stages/plan.md`
    → Draft; Review and approval; `common/templates/plan.md`;
    `common/templates/proposals.md`; `common/scripts/amc_check.py` → _proposals;
    `claude/templates/project-agents.md` → Built with AMC; and
    `unknown: the deliverable's plan stage names the rest (the progress page, the writer's agent file, the spec stage's lines on the list)`.
- **B59 (new), Next, open, area codex**: "The Codex edition builds with AMC". Your words:
  the option "Claude first, Codex after one deliverable (Recommended)". Missing: the first
  deliverable's notes, and how two hosts share one project's records in practice. Touches:
  `AGENTS.md` → How changes are made; `unknown: Codex names its own files in codex/`.
- **B60 (new, 2026-11-22), Next, open, area shared**: "Overlap tracking and a release
  line, in the process". The two improvements to this repo that the owner named in batch 3
  as changes the process needs too. This plan builds neither. Its touches are unknown
  until it is planned.
- **B61 (new, 2026-11-22), Next, open, area shared**: "A brief built by the other
  vendor". The owner's design (batches 4 and 5): one plan covers both vendors, and Codex
  builds its brief with its own edition's build command, pointed at that brief. The
  process cannot do that yet. Until it can, the owner's workaround holds: a plan for the
  Claude change and a plan for the Codex change (design 4). Its touches are unknown until
  it is planned.
- **B17**: RULE-37's sentence on where records go joins its list (lap 1, L1-7).
  RULE-25 leaves its touches. One line added to "What is known": RULE-25 was
  reworded on its own at B8; RULE-24 stays, shared with B58.
- **B7** (closed) and **B2** (done): one "What is known" line each, saying what B8 did
  (the gap resolved; the names swapped). Each line is written at the step that does it:
  B2's at step 2, B7's at step 3. At step 3, B7's priority also changes from Known gap to
  Next: `check` wants a known-issues line for every Known gap entry, closed ones included
  (`tools/backlog.py:380`; lap 1, L1-2).

### 2. RULE-25

Current text (`common/CHARTER.md`, line 301):

> - **RULE-25 The plugin is not built with its own process until v1 is done.** Each edition
>   is built by its own vendor with a reviewed plan: the plan and the change are reviewed by
>   an independent reviewer selected under RULE-3, within RULE-12, the maintainer approves
>   the plan, and the edition is then
>   tried on other projects. After v1, the plugin may be used for its own changes.

Proposed text:

> - **RULE-25 The plugin is built with its own process.** From release 1 (2026-11-21), a
>   change to the plugin is a deliverable of the plugin's own repository, run with the
>   released plugin, never with the copy being changed. Each edition is built by its own
>   vendor (RULE-37) and switches to this at the maintainer's word. Until it has switched,
>   its vendor builds it with a reviewed plan: the plan and the change are reviewed by an
>   independent reviewer selected under RULE-3, within RULE-12, and the maintainer approves
>   the plan. Each release is tried on other projects.

- Only the maintainer changes the charter. At step 3 the wording is shown in chat and asked
  once (approve, or give other words); the approved text is applied word for word and
  committed alone as `charter: RULE-25 - the plugin is built with its own process`. This is
  how the charter commits of 2026-11-17 to 2026-11-19 were made.
- "v1 is done when" and "Not in v1" stay as they are: the three tests remain each edition's
  demo-run test (the owner's answer), and RULE-25 no longer refers to them.
- No other rule, addendum or glossary row changes.

### 3. The branch names

Target: `main` is the work line; `release` is the release; `~/Projects/amc-release` follows
`release`; `dev` is gone. The model and the gate of 2026-11-20 are unchanged.

Checks first, all read-only: `git fetch origin`; `git status --short` is empty on `dev`;
`git merge-base --is-ancestor origin/main dev`; `gh pr list` shows no open PR;
`git -C ~/Projects/amc-release status -sb` is clean on `main` at `f3059783`; the owner
confirms no run is in progress in a project that loads the release.

Then, in this order. Each outward command is asked on its own, with a chat line first:

1. Commit the guides' branch lines on `dev` (design 4 and 5, the branch lines only). Until
   command 4 the text is ahead of the branches; "Progress" says so.
2. `git push origin origin/main:refs/heads/release` (owner's word): `release` exists on
   GitHub at `f3059783`.
3. `git -C ~/Projects/amc-release fetch origin`, then
   `git -C ~/Projects/amc-release switch release`. Same commit, so no file changes. Check:
   `status -sb` shows `## release...origin/release`, and `log -1` shows `f3059783`.
4. `git switch main`, `git merge --ff-only dev`, then `git push origin main` (owner's
   word): `origin/main` moves from `f3059783` to the work line's head, a fast-forward.
5. `git branch --unset-upstream dev`, `git merge-base --is-ancestor dev origin/main`, then
   `git branch -d dev` and `git push origin --delete dev` (owner's word). Without the first
   command `-d` refuses: it compares `dev` with `origin/dev`, which lacks the commits that
   were pushed only to `main` (lap 1, L1-3).
6. Check: `git ls-remote origin main release dev`; `git merge-base --is-ancestor
   origin/release main`.

The release checkout is switched (3) before `main` moves (4), so it never follows the work
line. `codex/deliverable-plan` stays as it is. GitHub's default branch stays `main`. The
tag `release-2026-11-21` stays on `f3059783`.

### 4. `AGENTS.md` → "How changes are made (RULE-25)", new text

```
## How changes are made (RULE-25)

From release 1, AMC is built with its own process: a change to `common/`, `claude/`,
`tools/` or a guide (`AGENTS.md`, `CLAUDE.md`, `claude/AGENTS.md`) is a deliverable of this
repository. The Claude edition switched on <date> (B8). The Codex edition switches after
the first deliverable has merged (B59); until then Codex plans and builds `codex/` with a
reviewed plan, as its guide says.

- **From the backlog.** Work is taken from `docs/BACKLOG.md` by priority ("Backlog"
  below). One entry is one deliverable; the maintainer may put small related entries into
  one at intake. An entry whose plan was approved by hand before the switch (B10, B11) is
  built as a deliverable too, and its intake reads that plan.
- **With the release, never the copy being changed.** Start Claude Code in this checkout,
  on a clean `main`, with `claude --plugin-dir ~/Projects/amc-release/claude`. Give intake
  the entry's text: `python3 tools/backlog.py show B<n> > <a file outside this repo>`,
  then `/amc:intake <that file>`. The process names each next command.
- **One plan per vendor, for now.** The maintainer's design is one plan for both vendors,
  with Codex building its own brief through its edition's build command. The process
  cannot do that yet: a build command takes no brief and builds every brief of the phase
  with its own edition, and a brief names no vendor (B61, Next). Until it can, the
  maintainer's workaround holds (2026-11-22): a plan for the Claude change and a plan for
  the Codex change. They act independently, and the maintainer manages the drift between
  the editions.
  - A deliverable run with the Claude edition changes `common/`, `claude/`, `tools/` and
    the guides. None of its briefs lists a file under `codex/`, and no Claude agent
    changes one (RULE-37).
  - The Codex edition's matching change is Codex's own plan, made and built by Codex as
    its guide says, at the maintainer's word.
- **What every deliverable's spec holds** (said at its intake):
  - as a constraint, that no brief lists a file under `codex/`; it may be read
  - its `checks` are the common, Claude and tools suites, `claude plugin validate claude`
    and `python3 tools/backlog.py check` ("Commands"). They run on every brief and at the
    merge
  - before the merge question, the session runs the Codex suite on the phase branch and
    gives its result in the question: a change to `common/` lands only when every
    edition's tests pass (RULE-37). When it fails, the session asks the maintainer (a
    blocker), who decides between a fix brief for a regression in `common/` (RULE-16) and
    Codex's adaptation on the phase branch from a handoff note, reviewed as Codex's own
    work is (RULE-37, RULE-25)
- **Records.** The process writes a deliverable's records under
  `docs/deliverables/<id>-<slug>/` (RULE-22). Work done by hand keeps its records in
  `docs/supporting/<work>/`.
- **By hand, outside a run.** Backlog entries, known-issues lines the maintainer decides,
  release steps and their records are committed on `main` only while no phase branch is
  open: before a deliverable's first phase, between phases and after its last. A commit on
  `main` after a phase has branched breaks that phase's PR merge. Feedback that arrives
  while a phase is open goes to the run's `docs/supporting/amc-notes.md` and is read into
  the backlog at the next such point. Their commit messages name their source and carry a
  `Backlog: B<n>` line. Work
  of this kind that is not trivial (a release) is planned in two versions, `summary.md`
  (`docs/templates/plan-summary.md`) and `plan.md`, kept with the interview word for word
  and the review laps in `docs/supporting/<work>/`. Only the maintainer changes the
  charter and the addenda; a deliverable proposes the wording.
- **What a run notes.** A problem with AMC seen in a run here goes to this repo's
  `docs/supporting/amc-notes.md`, and an idea a writer adds goes to `docs/PROPOSALS.md`
  (RULE-24). Both are read into the backlog after each deliverable merges, until the
  backlog is the project's list (B58).
- **What changes here, the process may need too.** An improvement to how this repo works
  (its backlog, plans, branches, checks or rules) gets a backlog entry for the process
  when it is made (the owner, 2026-11-22; B60 holds the two made before this rule).
- Commits are GPG-signed automatically.

**Branches and releases.**
- `main` is the work line: a deliverable starts on it and its phases merge into it.
- `release` is the release: a merge to `release` is a release, tagged
  `release-YYYY-MM-DD`.
- Projects load AMC from a clone at `~/Projects/amc-release`, on `release`, which nobody
  works in. After each release it is updated with
  `git -C ~/Projects/amc-release pull --ff-only`.
- `main` reaches `release` only when all of these hold; the maintainer merges, by a PR
  with a merge commit:
  - the three suites and the `tools` tests pass
  - no deliverable is part-way: each backlog entry going in is `done`
  - every release condition in `docs/KNOWN-ISSUES.md` is met, or deferred by a recorded
    maintainer decision
- After the merge, `main` is fast-forwarded to it, so `release` stays in `main`'s history.
- At each release, the Codex edition rebuilds its package in the release checkout and
  reinstalls it (`codex/README.md` → "Install locally"). The Claude edition loads the
  release checkout in place.
```

`AGENTS.md` → "Areas and who edits them": its last-but-one bullet, "Each vendor writes its
records in its own `docs/supporting/<work>/` folders", becomes "Each vendor writes the
records of work done by hand in its own `docs/supporting/<work>/` folders. A deliverable's
records are where the process puts them, under `docs/deliverables/<id>-<slug>/`" (lap 1,
L1-7). RULE-37 holds the same sentence; only the maintainer changes it, so it joins B17.

### 5. `AGENTS.md` → "Backlog" and "Commands"

- Statuses: "`done`: reviewed ready and merged to `main`".
- A new block after "Statuses":

  ```
  **An entry as a deliverable.**
  - Before its intake, run `tools/backlog.py overlaps`; an overlap with an entry that has
    a plan is named at intake, as a constraint.
  - When its intake has finished: `planned`, with `Plan:` the deliverable's intake record
    (`docs/deliverables/<id>-<slug>/supporting/intake.md`). `Plan:` is always a file,
    because `overlaps` reads it. An overlap with another planned entry is declared in the
    entry: a "Shared with B<m> (<sections>). <the choice>" line under "What is known".
  - When its last phase has merged: `done`, with `Approved at` the commit that approved
    its spec and `Commits` its first and last commit on `main`. Then run
    `tools/backlog.py commits B<n>`.
  - In between, the release's `status` says where it stands
    (`python3 ~/Projects/amc-release/common/scripts/amc_check.py --host ~/Projects/amc-release/claude status`).
    `approved`, `built` and `drift` are for plans made by hand.
  ```
- "Commands" gains: `python3 tools/backlog.py show B<n>      # one entry's text, for /amc:intake`.
- "Overlapping entries" is left as it is.

### 6. `claude/AGENTS.md`

"How changes are made": the first two bullets ("Work comes from …", "Until v1 is done …")
become:

```
- Work comes from `docs/BACKLOG.md` by priority. From <date> each change is a deliverable
  built with the released plugin (RULE-25; the root `AGENTS.md` → "How changes are made"):
  on a clean `main`, `claude --plugin-dir ~/Projects/amc-release/claude`, then
  `/amc:intake` with the entry's text. `main` is the work line; `release` is the release,
  which projects load from `~/Projects/amc-release`.
- `claude --plugin-dir claude` loads the copy being changed. Use it for a trial only
  (`plugin details`, a probe), never to build AMC.
- Claude edits only `common/`, `claude/`, `tools/`, the repo root and `docs/`, never
  `codex/` (RULE-37). The Codex edition's matching change is Codex's own plan, and a
  phase merges only when every suite passes, the Codex edition's included (the root
  `AGENTS.md` → "How changes are made").
```

The records bullet says a deliverable's records are under `docs/deliverables/<id>-<slug>/`,
keeps its list of earlier `docs/supporting/` folders and adds `amc-builds-amc/`. The triage
bullet is unchanged. The last bullet becomes "By-hand commits (the backlog, records,
release steps) name their source. Commits are GPG-signed automatically."

"Commands": the release line's comment becomes
`# use the release on a project, this repo included; then /amc:intake`.

"Verified tool facts" and the rest are untouched (B11, B30, B46 and B47 touch that section).

### 7. `CLAUDE.md`

Three bullets change:

```
- A change to the plugin is a deliverable, built with the release (RULE-25): start with
  `claude --plugin-dir ~/Projects/amc-release/claude` on a clean `main`, then `/amc:intake`
  with the entry's text (`AGENTS.md` → "How changes are made"). Work done by hand (the
  backlog, records, a release) is planned in plan mode when it is not trivial, in two
  versions: `summary.md` first (`docs/templates/plan-summary.md`), then `plan.md`.
- Ideas go into `docs/BACKLOG.md`; the PROPOSALS lists only point there (RULE-24). During
  a run, agents never write to the plugin's folder, which for a run here is
  `~/Projects/amc-release`; AMC problems go to the project's
  `docs/supporting/amc-notes.md`, which becomes backlog entries when read.
- `claude --plugin-dir claude` loads the copy being changed, for a trial only. Its agents
  appear as `amc:amc-*`. A trial points the user's status line at this checkout until the
  next run from the release (known gap B38).
```

### 8. `tools/backlog.py show B<n>`

- Prints one entry exactly as it stands in `docs/BACKLOG.md`: from its `## B<n> · ` heading
  to the line before the next entry heading, or to the end of the file. Exit 2 with one
  line when the id is not there. It reads the file's lines; it does not re-render parsed
  fields.
- `tools/test_backlog.py` → a new class `Show(Repo)`: the first, a middle and the last
  entry each print exactly; an unknown id exits 2.
- The module docstring's usage list and `main` gain the command.

### 9. `docs/KNOWN-ISSUES.md`

B7's line (line 114) is removed once RULE-25's new text is committed. The same commit
changes B7's priority from Known gap to Next and adds its "What is known" line, so
`tools/backlog.py check` passes at every commit (lap 1, L1-2). No triage record is
rewritten: the list's Git history is the record (`common/reference/readiness.md` →
"Accepted, fixed, and removing a line").

### 10. Codex

Nothing in `codex/` is edited. `docs/supporting/amc-builds-amc/codex-handover.md` tells
Codex:
- RULE-25's new text, and that the Codex edition has not switched: it builds `codex/` with
  a reviewed plan until the first deliverable has merged (B59).
- The branch names: `main` is the work line, `release` the release, and the release
  checkout follows `release`. Its path is unchanged.
- While a Claude-edition deliverable runs, this checkout sits on `amc/…` branches. A Codex
  session works here only on the branch and at the time the maintainer names.
- The maintainer's design is one plan for both vendors, with Codex building its brief
  through its own build command. That is a backlog entry (B61). Until it is built, each
  vendor has its own plan: when a Claude-led deliverable changes `common/` or `claude/`,
  the matching change to `codex/` is Codex's own plan, at the maintainer's word.
- Before a phase of a Claude-led deliverable merges, the Codex suite is run on the phase
  branch. If it fails, the maintainer may ask Codex to adapt on that branch from a
  handoff note (RULE-37).
- `codex/AGENTS.md`, line 18, sends all records to `docs/supporting/<work>/`. A
  deliverable's records are under `docs/deliverables/` (RULE-22). That line is Codex's to
  change (lap 2, L2-4).
- The size check's line changes (design 13). The Codex edition names the check nowhere of
  its own; Codex says so if that is wrong.
- If its guide or README should say any of this, that edit is Codex's.
- At release 2 it rebuilds and reinstalls its package as at release 1
  (`docs/supporting/release-1/codex-handback-5.md` → "Reinstall record").

### 11. Release 2

The gate, all of which must hold on `main`:
- The four suites pass, and `claude plugin validate claude` passes.
- `tools/backlog.py check` is clean; B8 is `done`; `commits B8` shows every touched section
  declared.
- Release conditions in `docs/KNOWN-ISSUES.md`: B37's deferral stands; there is no new one.
- `git status --short` is empty, and `git merge-base --is-ancestor origin/release HEAD`.

The steps, each outward command at the owner's word:
1. `git push origin main`.
2. `gh pr create --base release --head main --title "Release 2: AMC builds AMC" --body-file docs/supporting/amc-builds-amc/pr.md`
   (the body ends with the two attribution lines).
3. Wait for the PR's checks if any run (`gh pr checks <n> --watch`), and merge only when
   they pass (lap 1, L1-8). Then `gh pr merge <n> --merge`: a merge commit, never a squash
   or rebase.
4. `git fetch origin`, `git tag -m "Release 2" release-YYYY-MM-DD origin/release`,
   `git push origin release-YYYY-MM-DD`. If the date's tag exists already, ask the owner.
5. `git -C ~/Projects/amc-release pull --ff-only`.
6. `git switch main`, `git merge --ff-only origin/release`, `git push origin main`.
7. `claude --plugin-dir ~/Projects/amc-release/claude plugin details amc` lists 8 skills
   and 5 agents; `grep -n "RULE-25" ~/Projects/amc-release/common/CHARTER.md` shows the new
   heading.
8. Codex's package: a Codex session the owner starts, from the handover note.
9. A "Released" section at the end of this file, committed on `main`.

### 12. The first deliverable (B58): what this plan hands over

Before it starts:
- Release 2 is out and the release checkout is at it.
- project-a has moved to the release checkout (a project-a session at the owner's word, never from
  here; `docs/supporting/release-1/plan.md` → "The release steps", step 9), or the owner
  says project-a is not run meanwhile. Its `CLAUDE.md`:34 and `AGENTS.md`:77 still load this
  checkout, which will sit on phase branches.
- This checkout is on `main`, clean.

The commands, printed in full at the close:

```
cd ~/Projects/amc
python3 tools/backlog.py show B58 > ~/Projects/amc-probes/B58.md
claude --plugin-dir ~/Projects/amc-release/claude
/amc:intake ~/Projects/amc-probes/B58.md
```

What that intake does, so nothing surprises:
- Project set-up: writes `amc.json` with the defaults; asks whether to add an AMC section
  to the existing `AGENTS.md` and `CLAUDE.md`; adds `showClearContextOnPlanAccept` to
  `.claude/settings.json`. The review policy is already adopted.
- The interview: goals, non-goals, constraints, phases, checks, how each phase merges
  (local or PR), and B58's four missing points.
- Said at that intake, from the guide (design 4): no brief lists a file under `codex/`,
  the `checks`, and the Codex suite before the merge question.
- After it finishes: B58 becomes `planned` with its `Plan:` path, by hand on `main`. No
  phase branch is open then.

Risks that run may meet, to be said at its intake and noted if they bite (RULE-20):
- The host file tells a session to read nothing under a path the project's settings deny.
  This repo denies `Edit(/codex/**)`, an edit rule: `codex/` may be read and its suite run.
- The four suites take about 3 minutes and need `TMPDIR` outside this repo and `/tmp`
  (B40 is the open entry on gate command time limits).
- The repo holds its own working charter under `common/`, while the run's authority is the
  release's.
- The editions drift between a Claude-led deliverable and Codex's matching plan. The
  maintainer manages it (2026-11-22). The backlog entry for briefs by vendor (B61) ends
  it.

### 13. The size check (after lap 1, L1-1)

`common/reference/stage-common.md`, line 130, in "Pre-review gate": a document round runs
`<check> caps docs`. That checks every `.md` under `docs/` whose frontmatter type has a
cap, whatever its age (`cmd_caps`, `common/scripts/amc_check.py:333`). Run here with the
release, it fails on 36 hand-made plans over the 300-line cap (18 of them Codex's
records), so no document gate could pass. The owner, asked how to fix it: "Why are we
checking old plans?"

- The line becomes `<check> caps <deliverable-root>`. The script already takes the folder
  as its argument; nothing in it changes.
- In a project begun before deliverables were numbered, `<deliverable-root>` is `docs`, so
  nothing changes there. With numbered deliverables, a gate checks the deliverable in hand
  and no longer an earlier one's documents or records made by hand.
- It is the only place the check is called: no skill, agent, host file or script of either
  edition names it, and no test pins the line.
- Checked at step 3: `git grep 'caps docs' -- common claude` finds nothing, and the suites
  pass. The proof is B58's first document gate.

## Shared with

- **B9** (paused, no plan) and **B27** (open, no plan): `claude/AGENTS.md` → How changes
  are made. This plan first; theirs start from its text.
- **B17** (open, no plan): `common/CHARTER.md` → RULE-25 leaves the sitting, by the owner's
  answer. RULE-24 stays in B17 and is shared with B58.
- **B59** (open, no plan): `AGENTS.md` → How changes are made. This plan first; Codex's
  switch starts from its text.
- **B9, B14, B19, B39, B40, B43, B47, B48 and B52**, and **B29** for the whole file (none
  has a plan): `common/reference/stage-common.md` → Pre-review gate. This plan changes one
  line there (design 13) first.
- `overlaps` was run again at step 0, after the entries changed: B8 shares only the two
  sections above, and there is no planned pair. B58's overlaps (with B9, B13, B15, B17,
  B22, B29, B41, B42 and B53) are its own intake's to name.

## Rules for every step

1. **One step at a time.** A step is finished when its checks pass, `tools/backlog.py
   check` is clean, its commits are signed and carry `Backlog:` lines, and "Progress" is
   written. The session then stops; the owner clears. The next session starts from:

   ```
   Continue B8 (AMC builds AMC: the switch). Read `AGENTS.md`, `claude/AGENTS.md`, then
   `docs/supporting/amc-builds-amc/plan.md`: "Rules for every step" and "Progress". Do the
   step that "Progress" names as next, and only that step.
   ```
2. **One vendor in the repo.** Claude never launches Codex as an author; it runs only
   read-only `codex exec` review laps, as `claude/reference/host-claude.md` → "Review lap"
   says. The owner starts and ends Codex's sessions.
3. **One lap at a time.** The usage gate first (`<check> budget --codex-laps 1`). The
   request names the change's own commits, never `git diff <base> HEAD`. The reply and its
   `codex-meta` are recorded, triaged once under the readiness policy, and fixes are
   committed. If Codex's usage blocks a lap, offer the RULE-3 fresh same-vendor reviewer
   with its usage, instead of waiting.
4. **Every finding goes to one place:** fixed in a commit that names it, or a
   `docs/KNOWN-ISSUES.md` line, or a backlog entry. Minor findings are decided by context;
   blocking ones are fixed.
5. **Stop and ask the owner** at a lap limit (5), a usage stop, a suite failure the step
   does not explain, or a git state the step does not expect. Never work around one.
6. **Outward commands** (push, PR, merge, tag, branch delete) are each asked on their own,
   with a chat line first.
7. **Suites.** `TMPDIR` and `PYTHONPYCACHEPREFIX` under
   `~/Projects/amc-probes/amc-builds-amc/`, removed after; one background call for the
   four; each suite's output to a file.
8. **Usage, not dollars.** Each session writes its starting `/usage` readings into
   "Progress". Nothing is run to measure usage beyond rule 3's gate.

## Steps

0. **Save and record** (this session, on approval). `summary.md` and `plan.md` in
   `docs/supporting/amc-builds-amc/`; the backlog (design 1), B8 `planned`; `check`;
   `overlaps`; one commit on `dev` with `Backlog: B8, B58, B59, B17`; Codex's plan-lap
   request written to `review/plan-lap-1-request.md`; the session memory updated.
1. **Codex's plan lap 1.** Run, record, triage, fix the plan. Show the owner the verdict
   and what was done with each finding. On the owner's go: B8 `approved`, `Approved at`.
2. **The branch names** (design 3), with the guides' branch lines and B2's line.
3. **The texts.** RULE-25 at the owner's word (design 2), then designs 4 to 9 and 13 with
   B7's line and priority, then the handover note (design 10). Suites; `commits B8`; B8
   `built`.
4. **Codex's implementation lap 1.** Triage, fixes, suites; B8 `done`.
5. **Release 2** (design 11).
6. **Close.** The "Released" section, the memory, and design 12's commands in full. project-a's
   move is named as the owner's separate step.

## Verification

- The four suites and `claude plugin validate claude` pass after step 3 and at the gate;
  the new `Show` tests pass; `tools/backlog.py check` is clean after every backlog edit;
  `commits B8` shows no undeclared touch.
- After step 2: `git ls-remote origin main release dev` shows `main` at the work line's
  head, `release` at `f3059783` and no `dev`; the release checkout is on `release`.
- After release 2, read-only, from this checkout on `main`: the release's `status`
  (`PYTHONDONTWRITEBYTECODE=1 python3 ~/Projects/amc-release/common/scripts/amc_check.py
  --host ~/Projects/amc-release/claude status`) says stage `intake`, next `/amc:intake`, no
  start blockers; `python3 tools/backlog.py show B58` prints the entry.
- The real test of the switch is B58's own run, which is not part of this plan.

## Not in this plan

- B58's design: AMC's own intake, spec and plan stages make it.
- A release line or a base-branch setting in the process, and overlap tracking in the
  process: B60, by the owner's answers of 2026-11-22. The names are still swapped here, as
  chosen on 2026-11-21, so the process runs on this repo unchanged.
- Codex's switch (B59), and a lane for Codex's own work while a deliverable runs here.
- Process support for a brief built by the other vendor: B61. No Codex brief is handled
  by hand in a Claude-led run.
- Any change to plugin behaviour beyond design 13's line, to `codex/`, or to project-a,
  project-p and project-t.

## Progress

- 2026-11-21, planning session. `/usage` at start: session 3%, week 13%, Fable week 22%.
  The interview (two batches) is recorded above.
- 2026-11-22, **step 0 done**, same session. The owner approved the plan in plan mode
  (approval to save it and run Codex's plan lap; the go to build comes after the lap).
  - Saved: `summary.md` and this file, split from the approved plan-mode file by script,
    not retyped.
  - Corrected after approval, from a check of the three projects: project-t has no
    `docs/PROPOSALS.md` (design 1, B58); B7's and B2's lines are written at their own steps
    (design 1, Steps); B59 added to "Shared with".
  - Backlog: B8 narrowed and `planned`; B58 and B59 added; RULE-25 out of B17's touches.
    `check`: 59 entries, 0 errors. `overlaps`: no planned pair.
  - Codex's request is written: `review/plan-lap-1-request.md`. The lap has not run.
  - Committed as `187095d8`.
- 2026-11-22, same session, after step 0's report. The owner said the improvements made
  to this repo are likely changes the process needs too ("Your words", batch 3).
  - B60 added (Next): overlap tracking and a release line, in the process.
  - Design 4 gains the rule that such an improvement gets a backlog entry for the process.
  - "Not in this plan" no longer says the base-branch setting has no entry.
  - Codex's request names both; it still has not run.
- 2026-11-22, same session, **step 1, lap 1**. Codex reviewed the plan at `cef6e67a`:
  **not ready**, 6 blocking and 2 minor (`review/plan-lap-1.md`). Session
  `01a200b2-0e84-76a3-a7a4-53ecc08df818`, `gpt-6-astra`, `xhigh`; 2,346,678 tokens, of
  which 2,180,352 cached input; about 6.5 minutes; Codex's week read 6% after it.
  - All eight findings were checked against the code and are true
    (`review/plan-lap-1-triage.md`). All are fixed in this plan.
  - The owner answered two of them (batch 4): the size check is fixed in the process
    (design 13), and one plan covers both vendors, with a Codex brief by hand at a stop
    (design 4, B61).
  - Committed as `6e2b4be3`.
- 2026-11-22, same session, **step 1, lap 2**. Codex reviewed the plan at `6e2b4be3`:
  **not ready** (`review/plan-lap-2.md`). Six of lap 1's eight findings resolved; L1-4 and
  L1-7 not. Two new blocking findings and two minor, all true
  (`review/plan-lap-2-triage.md`). Session `01a200c9-73d7-7be0-abc7-9ebdf4566dad`,
  `gpt-6-astra`, `xhigh`; 1,494,208 tokens, of which 1,340,032 cached input; about 5
  minutes; Codex's week read 7% after it.
  - Both blocking findings were about building Codex's brief inside the build stage: a
    brief must name one of the host's own models, and the stage's resume and correction
    paths spawn Claude's builder. Fixed in design 4: Codex's brief is a section of the
    phase plan, built by hand between the build stage and the merge stage. The owner's
    choice ("By hand at a stop") is unchanged; the stop moved.
  - Committed as `f6636da3`.
- 2026-11-22, same session, **step 1, lap 3**. Codex reviewed the plan at `f6636da3`:
  **not ready** (`review/plan-lap-3.md`). Lap 2's L2-1, L2-2 and L2-3 resolved; L2-4
  stands as deferred. One new blocking finding and one minor, both true
  (`review/plan-lap-3-triage.md`). Session `01a200d1-366d-7b13-8cfe-1f988f15f831`,
  `gpt-6-astra`, `xhigh`; 952,477 tokens, of which 838,656 cached input; about 4 minutes;
  Codex's week read 7% after it.
  - L3-1, blocking: the check before the merge did not show that the review covers Codex's
    last commit. Fixed in design 4: the review file names the commit it read and its
    verdict, and the session compares both before the merge question.
  - L3-2, minor: fixed; the closeout's writer gets the review file.
  - Committed as `4f2a6877`.
- 2026-11-22, same session. **Lap 4 was started and stopped** (session
  `01a200d6-7bc0-79c0-9012-7eb2e4c59382`, no reply; its first request is in `4f2a6877`). The owner corrected the
  design while it ran (batch 5): Codex's brief belongs in the build stage, built by
  Codex's own build command pointed at it. The process cannot do that yet, so it is the
  backlog entry (Next), and the owner's workaround replaces everything laps 1 to 3 had
  added for a Codex brief: a plan per vendor, the owner managing the drift.
  - Design 4 is rewritten ("One plan per vendor, for now"). Lap 3's L3-1 and L3-2 fall
    with the by-hand review they were about.
  - Committed as `1bfb3bb4`.
- 2026-11-22, same session, **step 1, lap 4: ready**. Codex reviewed the plan at
  `1bfb3bb4` (`review/plan-lap-4.md`, triage beside it): no blocking finding; one minor,
  deferred as before (where records go: Codex's guide line and RULE-37's sentence).
  Session `01a200dc-3c66-7750-bcdc-f9f6a1f65c78`, `gpt-6-astra`, `xhigh`; 486,161 tokens,
  of which 396,416 cached input; under 2 minutes; Codex's week read 7% after it. The four
  laps took 5,279,524 tokens together.
  - Committed as `6f74d760`.
- 2026-11-22, same session, **the owner's go**. Step 1 is done.
  - Question: "Codex has reviewed the plan for switching AMC to build itself and found it ready. Go ahead and build it? I will still ask before every push, branch delete, pull request, merge and tag."
    - Options: "Go (Recommended)" — "I record your approval and stop, so you can clear. The next session starts with the branch-name swap."; "Not yet" — "Nothing is built. Tell me what to change or what you want to read first."
    - Answer: "Go (Recommended)"
  - B8 is `approved`, `Approved at` `6f74d760`. Both versions are `status: approved`.
  - Nothing is pushed: `dev` is ahead of `origin/dev` by the commits of steps 0 and 1.
  - **Next: step 2**, the branch names (design 3), in a fresh session. Run
    `python3 tools/backlog.py drift B8` first.
- 2026-11-22, a fresh session, **step 2 started: the branch names**. `/usage` at start: not
  given in this session.
  - `drift B8`: no declared section changed after approval.
  - Design 3's read-only checks hold: the tree was clean on `dev` at `2da06def`;
    `origin/main` (`f3059783`) and local `main` (`f035770d`) are ancestors of `dev`; no
    open PR; the release checkout is clean on `main` at `f3059783`. The repo has no CI
    workflow, and no branch on GitHub is named `release` or `release/…`.
  - Command 1, this commit: the guides' branch lines. `AGENTS.md` → "Branches and
    releases" (design 4's block, whole) and the `done` status line (design 5);
    `claude/AGENTS.md`'s branch sentence, in design 6's words, because it was the one other
    live line that named `dev`.
  - **Until command 4 the text is ahead of the branches**: `main` is still the release and
    `dev` still holds the work.
  - Then, in the next entry: commands 2 to 6 (each outward one at the owner's word, after
    the owner confirms that no run is in progress), and B2's line.
- 2026-11-22, same session, **step 2 done: the names are swapped**. `main` is the work
  line, `release` is the release, the release checkout follows `release`, `dev` is gone.
  - Question: "Is an AMC run in progress right now in any project (project-a, project-p, project-t or another)? The branch swap should only happen while none is running."
    - Options: "No run in progress" — "Nothing is running with AMC. The branch swap can go ahead."; "A run is in progress" — "I stop here. Only the local commit of the guide lines exists; nothing outward has happened."
    - Answer: "No run in progress"
  - Question: "Create the `release` branch on GitHub at release 1's commit (git push origin origin/main:refs/heads/release)? Nothing existing changes; `main` and `dev` stay where they are for now."
    - Options: "Yes, create it" — "GitHub gets a `release` branch at release 1. Then I switch the release checkout (~/Projects/amc-release) onto it, same commit, no file changes."; "Not yet" — "Nothing is pushed. Tell me what to change or check first."
    - Answer: "Yes, create it"
  - Question: "Move `main` on GitHub forward to the current work (git push origin main, a fast-forward of 14 commits of records and guide text)? From then on `main` is the work line; the release stays on the `release` branch."
    - Options: "Yes, push main" — "This checkout switches to `main`, takes everything `dev` has, and GitHub's `main` moves to it. `dev` still exists until the next question."; "Not yet" — "I stop here. `release` exists and the release checkout follows it; `main` and `dev` stay as they are."
    - Answer: "Yes, push main"
  - Question: "Delete the `dev` branch, in this checkout and on GitHub (git branch -d dev, git push origin --delete dev)? Every commit on it is already in `main`."
    - Options: "Yes, delete dev" — "`dev` is removed locally and on GitHub. Work continues on `main`."; "Keep it for now" — "`dev` stays where it is, behind `main`. The guides already say it is gone, so I record that it still exists."
    - Answer: "Yes, delete dev"
  - Command 2: `release` was created on GitHub at `f3059783`.
  - Command 3: the release checkout is on `release` (`## release...origin/release`, at
    `f3059783`, clean). No file changed.
  - The four suites were run before `main` moved, on `7a3a9487`, and passed: common 151
    tests, Claude 104, Codex 297, tools 31. The plan asks for them at step 3; they were run
    here because this push put the guide lines on GitHub's `main`.
  - Command 4: local `main` was fast-forwarded from `f035770d` to `7a3a9487`, and
    `origin/main` from `f3059783` to `7a3a9487` (14 commits).
  - Command 5: `dev` was deleted here and on GitHub, after the check that `origin/main`
    holds it.
  - Command 6: `git ls-remote origin main release dev` shows `main` at `7a3a9487`,
    `release` at `f3059783` and no `dev`; `origin/release` is an ancestor of `main`. The
    tag `release-2026-11-21` is on `f3059783`, and GitHub's default branch is `main`.
  - Left as found, not in design 3: the release checkout keeps its own local `main` branch
    (at `f3059783`, unused) and an `origin/dev` ref from its fetch.
  - B2's line is written. `check`: 61 entries, 0 errors.
  - This entry's commit is on `main` and is not pushed: `main` is ahead of `origin/main`
    by it alone.
  - **Next: step 3**, the texts, in a fresh session. It starts with RULE-25's wording,
    shown to the owner and asked once (design 2).
- 2026-11-22, a fresh session, **step 3 done: the texts**. `/usage` at start: not given in
  this session.
  - Before anything: `drift B8` showed no declared section changed after approval; the tree
    was clean on `main`, ahead of `origin/main` by step 2's record alone.
  - RULE-25 (design 2). The current and the proposed text were shown in chat, then asked
    once:
    - Question: "Approve this new wording for the charter rule on how the plugin itself is built? "RULE-25 The plugin is built with its own process. From release 1 (2026-11-21), a change to the plugin is a deliverable of the plugin's own repository, run with the released plugin, never with the copy being changed. Each edition is built by its own vendor (RULE-37) and switches to this at the maintainer's word. Until it has switched, its vendor builds it with a reviewed plan: the plan and the change are reviewed by an independent reviewer selected under RULE-3, within RULE-12, and the maintainer approves the plan. Each release is tried on other projects.""
      - Options: "Approve as written (Recommended)" — "I put exactly these words into the charter and commit that change alone. Then I write the guides and the rest of this step. Nothing is pushed."; "Different words" — "Nothing is changed yet. Tell me the wording you want, or what to change in this one, and I apply that instead."
      - Answer: "Approve as written (Recommended)"
    - Applied word for word and committed alone: `8fd4f786`.
  - Design 8, `c639103d`: `tools/backlog.py show B<n>` and the test class `Show`. A heading
    inside a code fence does not end an entry, as in the tool's own parsing.
  - Designs 4 to 7, `e79f2840`: the three guides, taken from this plan's own blocks by
    script, not retyped. Decided here, since the plan left them open:
    - `<date>` is 2026-11-22, the day the owner approved RULE-25's wording.
    - "An entry as a deliverable" sits after the whole Entries list, before "Overlapping
      entries". Directly after the Statuses bullet it would have taken the list's last
      bullet (the section keys) with it.
    - Two lines of design 4's "By hand, outside a run" bullet were rewrapped; no word
      changed.
  - Design 13, `dadefe7a`: the size check's line. `git grep 'caps docs' -- common claude`
    finds nothing.
  - Design 9, `af5cc83b`: B7's line is out of `docs/KNOWN-ISSUES.md`; B7 is Next, still
    closed, with its line on what B8 did.
  - Design 10, `dac09274`: `codex-handover.md`. Beyond design 10's list it has one more
    section, "Also new in the shared areas" (the `show` command, the new Backlog block,
    the rule on improvements to this repo, B7's line gone). Read for it: nothing under
    `codex/` names the `caps` command.
  - The four suites passed on the tree that became `dac09274`: common 151 tests, Claude
    104, Codex 297, tools 33 (31 and the two new). `claude plugin validate claude` passed,
    with the directory warnings the guide expects (README, LICENSE, icon). Nothing under
    test changed afterwards: no test reads the backlog or this file.
  - `commits B8` named two undeclared touches, both `(module)`: in `tools/backlog.py` the
    usage list in the docstring and the section comment (design 8 names the docstring), in
    `tools/test_backlog.py` the blank lines before the new class. Both are added to B8's
    touches. `overlaps`, run again: B8 shares what "Shared with" names and nothing new;
    no planned pair. `commits B8` now says every touched section is declared.
  - B8 is `built`, `Commits` `7a3a9487..dac09274` (steps 2 and 3). `check`: 61 entries, 0
    errors.
  - Nothing is pushed: `main` is ahead of `origin/main` by step 2's record, this step's six
    commits and this entry's.
  - **Next: step 4**, Codex's implementation lap 1, in a fresh session: the usage gate
    first (`<check> budget --codex-laps 1`), then a request that names the commits
    `7a3a9487..dac09274` and `codex-handover.md`.
- 2026-11-22, a fresh session, **step 4 started: Codex's review of the build**. `/usage` at
  start: session 0%, week 19%, Fable week 33%.
  - Before anything: the tree was clean on `main`, ahead of `origin/main` by 8 commits.
    `drift B8` showed no declared section changed after approval; `check`: 61 entries, 0
    errors; `commits B8`: every touched section is declared.
  - Preflight: Codex CLI 0.167.2, logged in. The usage gate
    (`<check> budget --codex-laps 1`): `ok`.
  - The request is written: `review/implementation-lap-1-request.md`. It names the seven
    commits of the change (`7a3a9487`, `8fd4f786`, `c639103d`, `e79f2840`, `dadefe7a`,
    `af5cc83b`, `dac09274`), the two record commits and the handover note. Its line
    numbers were checked against `HEAD`.
  - Then, in the next entry: the lap, its triage, any fixes, the suites, and B8 `done`.
- 2026-11-22, same session, **step 4 done: Codex's implementation lap 1 is ready**, with no
  finding (`review/implementation-lap-1.md`, triage beside it). Codex read the change at
  `a9e59ac4`. Session `01a20189-97ff-7d11-8a9e-0dac33814d2b`, `gpt-6-astra`, `xhigh`;
  1,270,019 tokens, of which 1,139,712 cached input; 3 minutes 10 seconds; Codex's week
  read 7% at the lap's start and 8% at its end.
  - Nothing was fixed, no line went to `docs/KNOWN-ISSUES.md` and no entry was added: the
    reply has no finding. Plan lap 4's minor finding was not reported again and keeps its
    disposition.
  - The reviewer ran neither the suites nor a query of GitHub; its own words are quoted in
    the triage, with what its 24 commands show.
  - Checked by the session beside the reply (the triage, "Checked by the session"): this
    repository counts as an empty project for the start transaction, so its first
    deliverable gets a numbered folder and design 13's size check reads that folder alone.
  - The four suites passed with this step's records in the working tree: common 151 tests,
    Claude 104, Codex 297, tools 33. `claude plugin validate claude` passed, with the
    directory warnings the guide expects.
  - B8 is `done`: reviewed ready, and on `main`. `Commits` and the touches are unchanged.
    `drift B8` was read before the change. `check`: 61 entries, 0 errors. `commits B8`:
    every touched section is declared.
  - The summary's "Reviewed" paragraph now names the review of the build.
  - Nothing is pushed: `main` is ahead of `origin/main` by step 2's record, step 3's seven
    commits and this step's two.
  - **Next: step 5**, release 2 (design 11), in a fresh session: the gate first, then each
    outward command asked on its own, starting with `git push origin main`. The PR's text
    (`docs/supporting/amc-builds-amc/pr.md`) is written in that step.
- 2026-11-22, a fresh session, **step 5 started: release 2's gate holds, and the PR's text
  is written**. `/usage` at start: session 7%, week 20%, Fable week 35%.
  - Before anything: the tree was clean on `main` at `770eb5c8`, ahead of `origin/main`
    (`7a3a9487`) by 10 commits.
  - **The gate** (design 11), read on `770eb5c8`. Every item holds:
    - The four suites passed: common 151 tests, Claude 104, Codex 297, tools 33.
      `claude plugin validate claude` passed, with the directory warnings the guide
      expects.
    - `check`: 61 entries, 0 errors. B8 is `done`. `commits B8`: every touched section is
      declared.
    - Release conditions: `docs/KNOWN-ISSUES.md` holds one, RC3's (R7 L1-4), and the
      owner's recorded deferral stands (B37's line). There is no new one: since release 1
      the file lost B7's line and gained none.
    - `git status --short` was empty, and `origin/release` (`f3059783`) is an ancestor of
      `HEAD`.
    - The guide's gate adds that no deliverable is part-way. The one entry going in is B8.
  - **GitHub, read before the push** (05:53 UTC):
    - The repository is private and has no workflow, so no check runs on the PR.
    - Merge commits are allowed. A merged PR's head branch is not deleted automatically,
      so `main` stays after the merge. `release` has no branch protection.
    - No PR is open. `main` is at `7a3a9487` and `release` at `f3059783`.
    - The one release tag is `release-2026-11-21`, so today's name, `release-2026-11-22`,
      is free.
  - **What goes in:** the 24 commits past `origin/release`, and this one. Each of the 24
    carries a good signature and a `Backlog:` line. Five are release 1's closing records
    (its steps 5 to 7), made on `dev` after that release.
  - **`pr.md` is written**, in release 1's form: what is in it by area, how it was
    reviewed, the known gaps shipped, and what follows the merge. The two attribution
    lines are added when the PR is opened.
  - The suites were run a second time, with `pr.md` and this entry in the working tree,
    and passed with the same counts.
  - Then, in the next entry: design 11's commands 1 to 7, each outward one at the owner's
    word, and the prompt for Codex's package session.
  - Committed as `165134b0`.
- 2026-11-22, same session, **step 5 done: release 2 is out**. This record is committed on
  `main` after `main` took the merge commit: nothing could be committed on it between the
  merge and that fast-forward. Each outward command was asked on its own, with a chat line
  first.
  - Question: "Push `main` to GitHub now (git push origin main)? It is a fast-forward of 11 commits: the switch that lets AMC build AMC, its review records and release 2's gate record. Nothing is released by this push."
    - Options: "Push now (Recommended)" — "GitHub's `main` moves forward to the gate record. Next I ask about opening the pull request from `main` into `release`."; "Not yet" — "Nothing is pushed. Tell me what to change or what you want to read first; the PR text is docs/supporting/amc-builds-amc/pr.md."
    - Answer: "Push now (Recommended)"
  - Question: "Open the pull request from `main` into `release`, titled "Release 2: AMC builds AMC" (gh pr create --base release --head main)? Its text is docs/supporting/amc-builds-amc/pr.md plus the two attribution lines. Opening it merges nothing."
    - Options: "Open the PR (Recommended)" — "The pull request is created on GitHub with 25 commits. The repository runs no checks, so next I ask about the merge."; "Not yet" — "No pull request is opened. `main` stays pushed. Tell me what to change in the text first."
    - Answer: "Open the PR (Recommended)"
  - Question: "Merge pull request 235 into `release` with a merge commit (gh pr merge 235 --merge)? This is release 2 and your acceptance of it. `main` is kept; the release checkout is not updated until a later question."
    - Options: "Merge now (Recommended)" — "`release` on GitHub gets a merge commit holding the 25 commits. Next I ask about the signed tag `release-2026-11-22`."; "Not yet" — "The pull request stays open and nothing is released. Tell me what you want to read or change first."
    - Answer: "Merge now (Recommended)"
  - Question: "Create the signed tag `release-2026-11-22` on release 2's merge commit (11c7ac85) and push it to GitHub (git tag -m "Release 2" release-2026-11-22 origin/release, then git push origin release-2026-11-22)?"
    - Options: "Tag and push (Recommended)" — "The tag is created here, signed with your key, and pushed. Next I ask about updating the release checkout that projects load."; "Not yet" — "No tag is made. Release 2 stays merged but untagged. Tell me if you want a different name or message."
    - Answer: "Tag and push (Recommended)"
  - Question: "Update the release checkout to release 2 now (git -C ~/Projects/amc-release pull --ff-only)? From then on every project that loads AMC from ~/Projects/amc-release gets the new charter rule and the size-check line. Only do this while no AMC run is using that checkout."
    - Options: "Pull now, nothing is running (Recommended)" — "No AMC run is using the release checkout. It fast-forwards from release 1 to release 2. Next I ask about bringing `main` up to the merge commit."; "Not yet, a run is using it" — "The release checkout stays on release 1. I carry on with `main` and record that the pull is still owed."
    - Answer: "Pull now, nothing is running (Recommended)"
  - Question: "Push `main` to GitHub so it includes release 2's merge commit (git push origin main)? It is a fast-forward of one commit, the merge itself (11c7ac85); after it `main` and `release` point at the same commit."
    - Options: "Push now (Recommended)" — "GitHub's `main` moves to the merge commit. Then I check the released plugin loads, write the prompt for Codex's package session, and record the step."; "Not yet" — "`main` is at the merge commit only in this checkout. I carry on with the checks and the record, and note that the push is still owed."
    - Answer: "Push now (Recommended)"
  - Command 1, the push: `origin/main` went from `7a3a9487` to `165134b0` (11 commits).
  - Command 2, the PR: #235, "Release 2: AMC builds AMC", from `main` into `release`, with
    25 commits. Its text is `pr.md` with the two attribution lines after it. GitHub
    reported it mergeable and clean.
  - Command 3, the merge: no check ran (`gh pr checks 235`: "no checks reported"), so
    there was none to wait for. `gh pr merge 235 --merge` made the merge commit `11c7ac85`
    (`11c7ac856784528fa1b4378da7632266f74e2104`) at 10:24 UTC, with the parents `f3059783`
    (release 1) and `165134b0`. Its tree is the tree of `165134b0`, the one the suites
    passed on. It is the owner's acceptance and release decision. `main` was kept.
  - Command 4, the tag: `release-2026-11-22`, the signed tag object `f39de563`, points at
    `11c7ac85`. Its signature verifies, and it is on GitHub.
  - Command 5, the release checkout: `~/Projects/amc-release` fast-forwarded from
    `f3059783` to `11c7ac85`. It is on `release`, clean, at the tag.
  - Command 6, `main`: fast-forwarded here from `165134b0` to `11c7ac85`
    (`git merge --ff-only origin/release`), then pushed. On GitHub `main` and `release`
    are both at `11c7ac85`.
  - Command 7, the release as loaded:
    - `claude --plugin-dir ~/Projects/amc-release/claude plugin details amc` lists 8
      skills and 5 agents.
    - The release's `common/CHARTER.md`, line 301, has the heading "RULE-25 The plugin is
      built with its own process." Its `common/reference/stage-common.md`, line 130, has
      `<check> caps <deliverable-root>`.
    - "Verification", read-only, from this checkout on `main`: the release's `status`
      says stage `intake`, next `/amc:intake`, no start blockers, and the review policy
      adopted. `python3 tools/backlog.py show B58` prints the entry.
  - Command 8, Codex's package: the prompt for its session is written,
    `codex-session-release-2.md`. **The session has not run**: the owner starts it.
    - It asks, in order: build the package in the release checkout, remove and re-add
      `amc@amc-local`, and check the installed copy's hash against the build's two ways.
      Then a handback note, `codex-handback-release-2.md`, committed on `main`, and stop.
    - It keeps out: a change to any tracked file but the handback, any Git change in the
      release checkout, any run in project-p, and Codex's own follow-ups from the
      handover note (its guide's lines), which are its own plan.
    - Read on this machine before writing it (11:30 UTC, Codex CLI 0.167.2): the
      installed copy is still release 1's (97 files, hash `136d96e8…1c1f`, in full in the
      prompt), and it lists both shared files the release changed. The marketplace
      already points at `~/Projects/amc-release/codex`, so the repointing of release 1 is
      not repeated.
    - Until that session has run, Codex's installed plugin is release 1's: a Codex run in
      a project still reads the old RULE-25 and the old size-check line.
  - Command 9, the "Released" section, is step 6's ("Steps").
  - The suites passed with this entry and the prompt in the working tree: common 151
    tests, Claude 104, Codex 297, tools 33. `check`: 61 entries, 0 errors.
  - This entry's commit is on `main` and is not pushed: `main` is ahead of `origin/main`
    by it alone.
  - **Next:** Codex's package session, which the owner starts with the prompt above (no
    Claude session works here meanwhile). Then **step 6, the close**, in a fresh Claude
    session: it first reads Codex's handback and checks the installed package, then
    writes the "Released" section, the memory, and design 12's commands in full.
  - Committed as `fe7b7d62`.
- 2026-11-22, **Codex's package session: done.** The owner started it with the prompt.
  Codex handed back in `9539d398` (`codex-handback-release-2.md`), its one commit, signed,
  with `Backlog: B8`; it changes that file only.
  - **The build:** `python3 codex/scripts/amc_package.py` in `~/Projects/amc-release` gave
    97 files, as release 1 had, with the new hash
    `a57c28b185245bdd3dafb44ccb98cc4f49d4f7bb2c16984b4528cdf0a13a3b7c`.
  - **The marketplace** needed no change. `~/.codex/config.toml` has the same hash before
    and after the reinstall.
  - **The reinstall:** `codex plugin remove amc@amc-local --json`, then
    `codex plugin add amc@amc-local --json`, each run once. Before the removal Codex saw
    another open session and paused. It went on after a second check found that every
    other visible session's last turn had completed, and that no process held a file of
    the plugin's cache open.
  - Codex ran every command itself; the owner typed none. It ran the backlog check and no
    suite, as the prompt said, and nothing in project-p.
  - **Checked by the Claude session** (12:21 UTC), all read-only:
    - The release build's manifest and the installed one each list 97 files with that
      hash, and `amc_package.py --identity`, run from the installed copy, prints it too.
    - The installed `common/CHARTER.md` has RULE-25's new heading, and the installed
      `common/reference/stage-common.md` has the size check's new line.
    - The release checkout is clean on `release` at `11c7ac85`.
- 2026-11-22, **step 6 done: the close.** It ran in step 5's session, not a fresh one: the
  owner came back to that session with "Codex is done and he's provided the handover doc".
  No new `/usage` reading was given.
  - The "Released" section is written, below.
  - B8's entry says release 2 went out. `check`: 61 entries, 0 errors.
  - The summary has a "Released" paragraph, and its last paragraph says what is needed
    now.
  - The memory is updated.
  - Read before writing "After release 2": project-a's `CLAUDE.md`:34 and `AGENTS.md`:77, and
    the user status line (`~/.claude/settings.json`), still load `~/Projects/amc`.
  - The four suites passed with this step's records in the working tree: common 151
    tests, Claude 104, Codex 297, tools 33.
  - Design 12's commands were printed in full in the chat, with project-a's move named as the
    owner's separate step.
  - Question: "After I commit the close, push `main` to GitHub (git push origin main)? It is a fast-forward of 3 commits, all records: release 2's step record, Codex's handback note, and the close. The `release` branch is not touched."
    - Options: "Commit and push (Recommended)" — "The close is committed on `main` and `main` is pushed. This checkout is then clean and level with GitHub, ready for the first run of AMC on itself."; "Commit, don't push" — "The close is committed here only. `main` stays 3 commits ahead of GitHub until you say."
    - Answer: "Commit and push (Recommended)"
  - This entry's commit is pushed with the two before it (`fe7b7d62`, `9539d398`), at
    that answer. `main` is then level with `origin/main`, three commits past `release`.
  - **This plan is finished.** What follows it is under "After release 2".

## Released

Release 2 went out on 2026-11-22. Steps 0 to 6 ran in this plan's order, one at a time, and
each is recorded under "Progress".

- **The PR:** #235, "Release 2: AMC builds AMC", from `main` into `release`. It carried the
  25 commits past release 1 (`f3059783`), the last of them `165134b0`. The repository runs
  no check, so there was none to wait for.
- **The merge:** the merge commit `11c7ac85`
  (`11c7ac856784528fa1b4378da7632266f74e2104`), at 10:24 UTC, with the parents `f3059783` and
  `165134b0`. It was the owner's acceptance and release decision.
- **The tag:** `release-2026-11-22`, the signed tag object `f39de563`, points at `11c7ac85`.
  Its signature verifies, and it is on GitHub.
- **Where it lives:**
  - GitHub's `release` is at `11c7ac85`. `main` took the same commit, and carries the
    records made after it.
  - `~/Projects/amc-release` is on `release` at the tag, clean. Nobody works in it.
  - `~/Projects/amc` is on `main`, the work line. `dev` no longer exists.
- **What a project gets from it:** RULE-25's new wording, and the size check reading the
  deliverable's own folder. No other file of either edition's plugin changed.
- **Both editions from the release:**
  - Claude: `plugin details` from `~/Projects/amc-release/claude` lists 8 skills and 5
    agents. The release's `status`, read in this repository, says stage `intake`, next
    `/amc:intake`, no start blockers.
  - Codex: the installed package, `amc@amc-local` 0.2.0 with 97 files, carries the hash
    `a57c28b185245bdd3dafb44ccb98cc4f49d4f7bb2c16984b4528cdf0a13a3b7c`, the same as the
    package built in the release checkout.
- **The suites:** common 151, Claude 104, Codex 297 and `tools` 33, all OK. They gave the
  same counts at the gate on `770eb5c8`, on the tree that was merged (`165134b0`), and on
  `main` after the release, with the records of steps 5 and 6.
- **The laps.** Codex (`gpt-6-astra`, effort `xhigh`), all on 2026-11-22:

  | Subject | Lap | Verdict | New findings | Where they went |
  |---|---|---|---|---|
  | The plan | 1 | not ready | 6 blocking, 2 minor | Fixed in the plan (`6e2b4be3`). Lap 2 found two of the eight not resolved, and reported them again as its own. |
  | The plan | 2 | not ready | 2 blocking, 2 minor | Fixed in the plan (`f6636da3`), apart from one minor, deferred: where records go. |
  | The plan | 3 | not ready | 1 blocking, 1 minor | Fixed in the plan (`4f2a6877`). |
  | The plan | 4 | ready | none | The deferred minor was reported again and stays deferred: Codex's guide line is named in its handover note, and RULE-37's sentence waits for the charter sitting (B17). |
  | The build | 1 | ready | none | |

  Laps 2 and 3's blocking findings were about a Codex brief built by hand. The owner
  replaced that design with a plan per vendor before lap 4 (`1bfb3bb4`), and the entry for
  the owner's own design is B61.
- **Usage** (rule 8: readings, and no dollar cost).
  - **Codex.** The five laps took 6,549,543 tokens: 5,279,524 for the plan's four and
    1,270,019 for the build's one. Codex's weekly reading was 6% after the first lap and 8%
    after the last. It was not read after the package session.
  - **Claude,** from the `/usage` reading at each session's start, where the owner gave
    one:

    | Session | Session window | Week | Fable week |
    |---|---|---|---|
    | Planning, steps 0 and 1 (from 2026-11-21) | 3% | 13% | 22% |
    | Step 2 | not given | not given | not given |
    | Step 3 | not given | not given | not given |
    | Step 4 | 0% | 19% | 33% |
    | Steps 5 and 6 | 7% | 20% | 35% |

    From the planning session's start to step 5's start, that is 7 points of the week and
    13 of the Fable week. Steps 5 and 6 are not read: no session of this plan follows.

### After release 2

None of these is a step of this plan. Each is at the owner's word.

- **The first deliverable AMC builds on itself** (B58: the prioritised list and plan
  summaries). Design 12 holds what must be true before it starts, the commands, what its
  intake does and the risks to say there. Of the three things to be true, two are: release
  2 is out with the release checkout at it, and this checkout is on `main`, clean. The
  third is project-a's move, next.
- **project-a's move to the release checkout,** in a project-a session, never from here
  (`docs/supporting/release-1/plan.md` → "The release steps", step 9), or the owner's word
  that project-a is not run meanwhile. Read on 2026-11-22: project-a's `CLAUDE.md`:34 and
  `AGENTS.md`:77 still load `~/Projects/amc`, which sits on phase branches while a
  deliverable runs here. The user status line follows the last checkout that ran AMC
  (B38); it points here today.
- **Codex's own follow-ups** from its handover note: its guide's line on where a
  deliverable's records go, and anything its guide or README should say about the switch.
  They are Codex's own plan.
- **The Codex edition's switch** (B59), after the first deliverable has merged.
- **project-p from the new package:** a project loads the new copy at its next fresh
  Codex session. Nothing was run there.
- **The demo run from the release** (project-t), which still waits from release 1.
