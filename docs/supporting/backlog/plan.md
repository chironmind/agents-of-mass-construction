---
type: plan
summary: The backlog (B1) and release set-up (B2) - docs/BACKLOG.md replaces the map, changes.md's lists, findings.md's order, the PROPOSALS lists, Codex's proposal and the audit's lists; tools/backlog.py (check, list, overlaps, commits, drift, touched); entry and plan-summary templates; the rule for overlapping entries; main = release, ~/Projects/amc-release, a dev branch, and how project-a moves; the B7, B37 and B38 known gaps; 38 entries migrated with the owner's priorities (migration.md). Plan lap 1 by a fresh Claude reviewer, ready with edits, triaged. The owner's one-page summary is summary.md beside it.
backlog: B1, B2
status: approved
---

# Backlog and release set-up (B1, B2) — full plan

"You" is the maintainer. The one-page summary is `summary.md` beside this file. Approved by
the owner in plan mode on 2026-11-20. Step 0 saved it. Plan lap 1 ran at once with a fresh
Claude reviewer at the owner's word (RULE-3), and its findings are triaged in
`review/plan-lap-1.md`. The entries are in `migration.md`.


## Context

On 2026-11-20 the owner said part of the problem is many changes at once from an unprioritised list, with too many tracking files. They also said plans are too long for a person, and that groups touching the same files was "one of our major issues". Group 18 is paused until the backlog and the two-version plan form exist. This plan designs both, plus the release set-up, and migrates every open item into the backlog with a proposed priority. Nothing in `codex/` is edited, and no plugin behaviour changes (`common/` and `claude/` are touched only in the two PROPOSALS.md pointer lines).

## Your words (saved word for word at step 0, so the backlog can cite a repo file)

2026-11-20 09:30 UTC (session `fbcdd36f`):

> Before I start 18 I have a question, isn't part of the problem that we're trying to do a number of different changes all in one? I wonder if we need a better way to intake feedback and plan for it when it isn't successive and fairly independent work, to avoid rebuilding similar things different ways in each group. For intake I think We need a script or a template (or both) that populates our ideas md, or similar file ( I think that is one other problem is we have multiple files to track these things). For example, the feedback I provided last time was an unorganized list, and that was bad practice. You rightfully treated that feedback as all bring equal, however in reality, as I was just jotting things down  as I was working in the various projects I didn't pay attention to what was or wasnt important. And certain things should have arguably been accepted as known gaps and prioritized for long term implementation rather than needing to be done now. So we need to track the priority of each item of feedback, but also extra information that you may need for implementation, as for certain items of feedback I didn't provide enough information so we had to jump through hoops to determine what the issue actually was. Also With how quickly ai is moving, people tend to not read the plans and trust that ai knows what it is doing. In AMC the plans are too verbose. So we need two versions of the same plan. A human readable concise summary, and an AI readable verbose plan where everything small thing is addressed. As I'm sure right now we've got one document that don't really work for anyone, if we had a version just for AI a lot less would get lost in translation. And a human friendly version would mean concisely pointing out what, why, and where a certain things was being done. Briefs I think only need to be AI friendly imo

The dialogs of the same session (`fbcdd36f`), every question with its options and the answer, from the transcript:

Asked 02:24 UTC, answered 08:47 UTC:
- Question: "Starting a new deliverable: about 170 lines of shared code keep a start journal so an interrupted start can be recovered or abandoned. It has never run outside tests (no project on this machine has a second deliverable), and group 10 would build on it. Drop it, so a start is one commit that either happened or didn't?"
  - Options: "Drop it, close group 10 (Recommended)" — "Goes on the Cleanup list; the Codex edition's recovery adapts by handover note; group 10 is closed as moot. RULE-20: edge cases are handled after they happen."; "Keep it, plan group 10" — "Leave the code and plan group 10 on top of it as the map says."; "Decide in the Cleanup plan" — "Put it on the Cleanup list as an open question; group 10 waits."
  - Answer: "Drop it, close group 10 (Recommended)"
- Question: "Group 8 (status) is planned, not built, with Codex's plan lap queued. Its design caches a symlink check that runs on every read; the audit finds the check guards against something that never happened and could be deleted, and that the full status carries every finding's text though the progress page reads four fields. Revise group 8's plan before its lap runs?"
  - Options: "Revise before its lap (Recommended)" — "In a short session: delete the symlink check instead of caching it, trim the full status payload, drop the unused 'scope' key; then Codex's lap reviews the revised plan."; "Keep as planned" — "Run its lap and build as planned; the audit's points go on the Cleanup list."
  - Answer: "Revise before its lap (Recommended)"
- Question: "The rest of the audit: fold its findings into the plans they touch (8, 9a, 9b, 18 as pass-3.md lists), turn group 16 (Tidy) into a Cleanup group holding the low-risk list, and hold the fallback and continuation move until group 6 is planned. All charter, addendum and glossary edits go to one sitting of yours. Agree?"
  - Options: "Yes, as proposed (Recommended)" — "I update the map: fold-ins noted on each group, group 16 renamed Cleanup with the list, group 10 per your answer, one charter sitting listed. Nothing is built."; "Fold-ins only" — "Note the fold-ins on groups 8, 9a, 9b and 18; leave group 16 as it is for now."; "I'll read the reports first" — "Change nothing on the map yet."
  - Answer: "Yes, as proposed (Recommended)"

09:32 UTC:
- Question: "Scope of the new intake and two-version plans: how we work on AMC itself (this repo's backlog and our plans), AMC the product (a project's feedback intake, and phase plans and specs with a human summary), or both?"
  - Options: "Ours first, then product (Recommended)" — "Set it up for our own work now (docs and a small script, no plugin change); then plan the product version as its own backlog item once we've used it."; "Both in one plan" — "Design it once for both; a plugin change with Codex review and charter edits (RULE-24, RULE-13), so it takes longer before anything is usable."; "Our work only" — "Only this repo's backlog and plans; the product stays as it is."
  - Answer (typed): "I don't understand for AMC itself and AMC the product differ"
- Question: "Group 18: pause it until the backlog and the two-version plan form exist, so 18 is the first plan written that way, or start 18 now in the current form?"
  - Options: "Pause 18, do this first (Recommended)" — "Short piece of work: the backlog file, its template and check script, the summary form for plans, and moving every open item into it with a priority you set. Then 18 (and the rest) in priority order."; "Start 18 now" — "18 goes ahead in the current form; the backlog and two-version plans follow after."
  - Answer: "Pause 18, do this first (Recommended)"
- Question: "What should the single backlog replace? Open work now sits in the map (outside the repo), changes.md's lists, findings.md's remaining order, the three PROPOSALS.md files, Codex's feedback proposal and the audit's lists."
  - Options: "All of them; known issues stay (Recommended)" — "One backlog in the repo replaces those; docs/KNOWN-ISSUES.md stays as the list of accepted gaps (the check script validates it under RULE-36), and an item given 'known gap' moves there with its revisit trigger. The old files keep their history and point to the backlog."; "Fold known issues in too" — "Accepted gaps become backlog entries with a 'known gap' priority; needs the issues check rewritten."; "Keep the files, add priority" — "No new file; add priority and missing-information fields to the existing lists."
  - Answer: "All of them; known issues stay (Recommended)"
- Question: "Priority levels for each item?"
  - Options: "Now / Next / Later / Known gap (Recommended)" — "Now: blocks a live run or is wrong today. Next: planned after Now. Later: wanted, not soon. Known gap: accepted as is, goes to known issues with when to revisit."; "Ranked list" — "No levels; you order the whole backlog and we work top down."; "P0 to P3" — "Four numbered levels, defined in the template."
  - Answer: "Now / Next / Later / Known gap (Recommended)"

10:07 UTC:
- Question: "With that difference in mind: set up the backlog and the two-version plans for our own work on AMC first, and add the plugin version (projects' PROPOSALS.md with priority, phase plans with a human summary) as a backlog item to plan after we've tried it?"
  - Options: "Ours first, plugin later (Recommended)" — "Now: this repo's backlog, template, check script and plan-summary form (docs and a script, no plugin change). The plugin version becomes a 'Next' item in the backlog."; "Both now, one plan" — "Design both together; the plugin part needs Codex's review and charter edits before anything is usable."; "Ours only" — "Only how we work on AMC changes; the plugin stays as it is."
  - Answer (typed): "Shouldn't that be a known gap and something we should focus on? Surely we're at a point where we could do this. Well that was until we made changes, we're in a must in between State right now so going forward we e meet want different branches (release branch, dev branch) so we didn't get ourselves into this situation"

10:16 UTC:
- Question: "Branches from now on: main is the release (what projects such as project-a load, from a separate checkout nobody works in), and all work happens on a dev branch that merges to main only when all three suites pass and Codex has reviewed it. Is that the model?"
  - Options: "main = release, dev branch (Recommended)" — "Projects load AMC from a release checkout (e.g. ~/Projects/amc-release on main); this checkout is for development. A merge to main is a release."; "Separate release branch" — "main stays the development line; releases are cut to release/<version> branches that projects load."
  - Answer: "main = release, dev branch (Recommended)"
- Question: "Getting to the first release from today's branch (codex/deliverable-plan, 372 commits ahead of main): which way?"
  - Options: "Finish in-flight, then release (Recommended)" — "After Codex's reset: its adaptation for groups 4 and 5, the queued reviews of 4, 11 and 15, all suites green; merge as the first release. Planned-but-unbuilt groups (8, 9a, 18…) move to the dev branch. project-a already runs this branch's records, so going back to main is not safe."; "Release only reviewed work" — "Merge only what Codex has already reviewed; move the rest to dev. Needs untangling commits that build on each other."
  - Answer: "Finish in-flight, then release (Recommended)"
- Question: "After the first release, does AMC build AMC (your feedback through AMC's own intake and proposals, plans as AMC plans), with the priority intake and the two-version plans as its first features? RULE-25 would change at your charter sitting."
  - Options: "Yes, after the release (Recommended)" — "Until then it is a known gap. Meanwhile a plain backlog file in this repo holds every open item with its priority, so we can pick what goes into the release."; "Later" — "Keep building AMC outside AMC for now; the backlog and two-version plans are set up for our own work only."
  - Answer: "Yes, after the release (Recommended)"

2026-11-20 12:02 UTC:

> Before I start a fresh session, how do we track multiple groups touching the same file? That was one of our major issues. I'm thinking in our map, or plan, the one file that ask groups read, where we track which group touches what file , and if there is overlap there needs to be extra caution and birth plans need to be checked, out something along those lines

This session's request (2026-11-20) is not quoted as your words. It may be a prompt a previous session wrote.

2026-11-20, this session, after the plan was approved and its Codex lap queued:

> I'm fed up of waiting for the codex reset why are we waiting for codex? For a plan review?

## The interview, word for word (this session, 2026-11-20)

**Batch 1**
- Question: "Batch 1 of 3, the first release (Now = needed for the first release). Proposed Now: B1 the backlog with its check script and plan-summary template; B2 the release set-up (main is the release, a ~/Projects/amc-release checkout, a dev branch, project-a moved to it); B3 readiness records (group 4: Codex adapts, then its lap 4); B4 one policy (group 5: Codex adapts); B5 launches and usage (group 11: Codex's lap 1); B6 small Claude items (group 15: Codex's lap 1). Mark all six Now?"
  - Options: "All six Now (Recommended)" — "The release waits for these six; nothing unbuilt joins it. Groups 8, 9a, 18 and the rest move to dev."; "B1 Next, the rest Now" — "Release the in-flight groups and the branch set-up first; the backlog and its script land on dev afterwards."
  - Answer: "All six Now (Recommended)"
- Question: "B7, 'AMC is not built with AMC', becomes a known gap: one line in docs/KNOWN-ISSUES.md, revisited when B8 is planned. B8 is 'AMC builds AMC': the priority intake and the two-version plans as plugin features, after the first release, proposed Next. Agree?"
  - Options: "B7 Known gap, B8 Next (Recommended)" — "Matches your answer 'Yes, after the release': this repo's backlog is the trial, and the plugin copies its form after use."; "B7 Known gap, B8 Now" — "The plugin version is built before the first release, which delays it."
  - Answer: "B7 Known gap, B8 Next (Recommended)"
- Question: "B18: the AMC problems your two runs noted in project-a's and project-p's docs/supporting/amc-notes.md were never read into any list (project-a's file was last written 2026-11-12, before your 2026-11-14 feedback). Read them into the backlog now, as part of this migration, or later?"
  - Options: "Now, in this migration (Recommended)" — "Read at step 2 so the backlog is the one list; each problem still open becomes an entry, and I ask you its priority then."; "Next, as its own entry" — "The backlog starts without them; B18 is done after the release."
  - Answer: "Now, in this migration (Recommended)"
- Question: "B30: the risk questions and the verified tool facts are due their re-check for the newer Claude Code and Codex versions (RULE-30); until then every risk report carries a version line. Before the first release (Now) or after it (Next)?"
  - Options: "Next (Recommended)" — "It does not block the release; the next run's risk report keeps the version line until it is done."; "Now" — "Done before the release, so the release's facts are current."
  - Answer: "Next (Recommended)"

**Batch 2**
- Question: "Batch 2 of 3. B10 status (group 8: Git reads once, a smaller compact form; revised before Codex's lap) and B11 orchestrator context 9a (a clear after each build wave, what the session tells you, Fable recommended) are planned and approved for step 0, and move to dev after the release. Both Next?"
  - Options: "Both Next (Recommended)" — "First work on dev after the release; their queued Codex plan laps run after the release-critical laps."; "B11 Next, B10 Later" — "B10 is a speed and size gain only; B11 changes what you see during a build."
  - Answer: "Both Next (Recommended)"
- Question: "Your unplanned asks, proposed Next: B9 minor findings by context (group 18, paused for this backlog); B13 a reviewer kept alive across laps, a same-vendor reviewer when Codex is out, and the plan reviewer pointed at your decisions (group 6); B14 lap rules: a repeated class of finding asked once, the lap count when you add to a plan or spec, the pre-review checker (group 7). All three Next?"
  - Options: "All three Next (Recommended)" — "B9 first (it consolidates the review texts B13 and B14 also edit), then B13, then B14."; "B9 Next, B13 and B14 Later" — "Only the minor-findings fix comes soon; the reviewer and lap rules wait."
  - Answer: "All three Next (Recommended)"
- Question: "Also proposed Next: B12 hand-ins (9b: brief writers and checkers read only their slice of the plan and spec); B15 plan stage (reject brief names Claude Code refuses to write; an optional interrogation on the plan before approval, group 13); B16 run boundaries (a run changes nothing outside its project, no /tmp for anyone, no vendor launching the other as author, group 14). All three Next?"
  - Options: "All three Next (Recommended)" — "Each is your feedback from the runs; none blocks the release."; "B12 Next, B15 and B16 Later" — "Only the context saving comes soon."; "All three Later" — "None of them has a date."
  - Answer: "All three Next (Recommended)"
- Question: "B17, one charter sitting: every charter, addendum and glossary edit worded together at one sitting (RULE-25 for B8 and RULE-24's sentence about the PROPOSALS files included), held after the plans that propose wordings (B9, B11, B13, B14, B15). Next?"
  - Options: "Next (Recommended)" — "Held once those plans have proposed their wordings; you edit, at one sitting."; "Later" — "The charter keeps today's wording until a later date."
  - Answer: "Next (Recommended)"

**Batch 3**
- Question: "Batch 3 of 3, the audit's low-risk cleanup, proposed Later: B20 unused script code; B21 cleanup after group 4's review; B22 merging the duplicated readers; B23 closing the bypass in `review` (S4); B27 small text fixes (glossary, schema, stale paths and lines); B28 the review's step-8 list, with your D5 answer ('Accept all three') recorded. All Later?"
  - Options: "All Later (Recommended)" — "None changes what a run does; each is planned when its turn comes, against whatever the Next entries have changed."; "B27 and B28 Next, rest Later" — "The text fixes and the missing D5 record come soon; the script cleanup waits."
  - Answer: "All Later (Recommended)"
- Question: "Larger cleanups, each needing your word when planned, proposed Later: B24 a start is one commit (drop the start journal, recovery and abandonment, after your 'Drop it, close group 10'); B25 the deliverable index guards; B26 usage by deliverable; B29 splitting stage-common.md and host-claude.md by when they are used. All Later?"
  - Options: "All Later (Recommended)" — "B29 touches nearly every procedure section, so it goes after the Next entries that edit them."; "B29 Next, with B12" — "The reading-weight split is planned together with the hand-ins."; "B24 Next, rest Later" — "The start journal goes soon, since you already said to drop it."
  - Answer: "All Later (Recommended)"
- Question: "The ideas from the PROPOSALS.md lists, proposed Later: B31 make every hard-coded value configurable; B32 trim the risk questions (waits for other projects' reports); B33 a dense agent-only format; B34 `claude plugin eval` suites; B35 a SessionStart hook on /clear; B36 lower effort for roles doing routine work. And B19, shell text (builders' Python edits, files written with cat, command text, map group 17). All Later?"
  - Options: "All Later (Recommended)" — "Kept with your priority instead of in the PROPOSALS lists; none has a date."; "Close B34 and B35, rest Later" — "Drop the eval suites and the SessionStart hook; the others stay Later."
  - Answer: "All Later (Recommended)"

**The plan review** (after the message quoted above)
- Question: "The backlog plan (B1, B2) is waiting only for its review. Now: Codex's plan lap is queued for after its reset (2026-11-21 10:22 UTC). Codex's adaptation of codex/ for groups 4 and 5 waits for the reset whatever we choose, so the release does too. How should this plan be reviewed?"
  - Options: "Fresh Claude reviewer now (Recommended)" — "An independent, read-only Opus subagent reviews the plan now with the same request (RULE-3 same-vendor, since Codex's usage blocks it). I triage its findings, then build steps 1 to 3 at your word. Codex still reviews the implementation after its reset, before the release."; "Build now, no plan review" — "Your exception to RULE-25 for this plan, which changes no plugin behaviour (repo tooling and docs only). Codex reviews the built change after its reset, before the release."; "Codex now, in its last 2%" — "Run Codex's plan lap now. It may fit in what is left of its week, or stop at the limit with no verdict."; "Keep waiting for the reset" — "As queued."
  - Answer: "Fresh Claude reviewer now (Recommended)"
- Question: "The other queued reviews (group 4's lap 4, and lap 1 of groups 11 and 15) are also waiting on Codex. Same treatment?"
  - Options: "Keep those for Codex (Recommended)" — "They review code Codex must adapt to anyway, so Codex reviewing them after the reset costs no extra wait for the release."; "Fresh Claude reviewers for them too" — "Each gets an independent Claude review now. Codex's adaptation still waits for the reset."
  - Answer: "Keep those for Codex (Recommended)"

**After plan lap 1** (its findings 2 and 9)
- Question: "Reviewer's blocking finding: Codex's own records say no release may go out until 'RC3' is either finished or deferred by your recorded decision. RC3 is the live self-test of the Codex edition's reviewer-continuation feature on the current code. You declined that test on 2026-11-16 ('this just seems like a waste of tokens'), and the records say a decline is not a deferral. New entry B37, Now. What should it say?"
  - Options: "Defer: release without the test (Recommended)" — "Your recorded decision now, plus a known-issues line: continuation is not qualified on current code. Revisit when B13 (reviewer kept across laps) decides where that machinery lives. The release does not wait for it."; "Codex runs the test after its reset" — "The self-test you declined goes onto the release path, with its token cost, before the merge to main."; "Decide at release time" — "B37 stays open as Now. You choose when the release is ready."
  - Answer: "Defer: release without the test (Recommended)"
- Question: "Reviewer's minor finding: the status line in ~/.claude/settings.json re-points itself to whichever checkout last ran AMC. So trying the plugin from dev in this checkout points every project's status line at dev until project-a's next run points it back. It only feeds the usage gate. New entry B38: what priority?"
  - Options: "Known gap (Recommended)" — "A known-issues line, revisited if dev's status-line script ever changes what it writes. The release step relies on project-a's first run to re-point it, with no manual edit."; "Later: build an opt-out" — "A Later entry: the install step learns not to re-point when run from a dev checkout."
  - Answer: "Known gap (Recommended)"

## What was measured for this plan

- **The touches derivation works on real commits.** A read-only prototype of `touched` (a helper outside the repo; no repo file written) mapped every changed line of the built groups to its section key under design 1. It used `rev-list --no-merges` and `diff --no-renames -U0`. Group 4 (`03e1d119`..`80bc8c1d`), group 5 (`5c4cf0b9`..`060c59e2`), group 11 (`ba4f3bd3`..`ba5f2a23`) and group 15 (`f6a39536`..`a7441a1b`) gave the touches of B3 to B6 in `migration.md`. Groups 4 and 5 share 14 sections, among them `stage-common.md` → Review lap and Known issues, `amc_check.py` → project_status and review_admission, and RULE-36. That sharing is exactly what group 5 had to build on top of. (Recomputed after review lap 1. Its first version attributed module-level lines to the function above them, which put `immutable_review_text` and `cmd_deliverable_resolve` in B3 wrongly.)
- **A strict dry run of `check` and `overlaps` over `migration.md`**, read-only, with a parser that follows designs 1 and 2, after review lap 1:
  - No errors over 38 entries. Every field is present and valid; every source and touch file exists; every named section exists at `HEAD`, or for B3 at the parent of its first commit. Every quote occurs word for word in its cited file, and no cited file holds entries.
  - Open entries share 66 sections in 92 entry pairs (test files and `docs/KNOWN-ISSUES.md` left out). Whole-file touches add 27 more pairs.
  - The most shared:
    - `stage-common.md` → Review lap: 7 entries (B3 B4 B9 B11 B13 B14 B27)
    - `claude/AGENTS.md` → How changes are made: 5 entries
    - `amc_check.py` → project_status: 5 entries
    - RULE-12: 5 entries
    - `build.md` → Waves: 5 entries
  - Planned entries with different plans that share sections: B3-B4, B3-B6, B3-B10, B3-B11, B4-B6, B4-B10, B4-B11, B5-B11, B6-B11. Each side names the other in its entry's "Shared with" line (checked).
- Headings alone are too coarse in two files. The charter's rules are bullets under "Rules" and the glossary is one table. So the charter keys by RULE id and the glossary by term.
- **Where AMC is loaded from today** (the working checkout, or for Codex a copy built from it):
  - project-a: `CLAUDE.md`:34 `claude --plugin-dir ~/Projects/amc/claude`, and `AGENTS.md`:77 `python3 ~/Projects/amc/common/scripts/amc_check.py --host ~/Projects/amc/claude status`
  - the user status line: `~/.claude/settings.json`:11 `python3 ~/Projects/amc/claude/scripts/amc_statusline.py`
  - the Codex edition: `~/.codex/config.toml` `[marketplaces.amc-local] source = "~/Projects/amc/codex"`. Codex does not run from that checkout, though: the marketplace's plugin path is the generated `./.package/amc` (gitignored, built by `codex/scripts/amc_package.py`), which Codex copies into `~/.codex/plugins/cache/amc-local/amc/0.2.0`, built 2026-11-06. Found by review lap 1, finding 1. Nothing in `codex/` hard-codes `~/Projects/amc` (the lap's answer to the explicit question).
  - project-a's `.claude/` and `.git/hooks` name no AMC path.
- The branch is 375 commits ahead of `main` (`f035770d`).
- **Codex's 2026-11-12 proposal: its code is on this branch; it is not finished.** Its plan (`codex-usage-feedback/plan.md`) runs P0 to P7, and code is present for each of its four parts:
  - `codex/scripts/amc_questions.py` (`selected_option_id`)
  - `codex/scripts/amc_review_budget.py`
  - `codex/reference/sites.md`
  - `common/scripts/amc_context.py` (deliverables)

  P7 (qualification, review, owner acceptance) is open. The closeout's status is `review-work-complete-qualification-and-owner-acceptance-incomplete`. Before any release, RC3 settlement had to be completed or deferred by a recorded owner decision (`KNOWN-ISSUES.md` R7 L1-4); the owner deferred it on 2026-11-20 (B37). The plan's state line still says "Implementation: not started", and Codex corrects it through its handover note. (Corrected after review lap 1, finding 2.)
- The projects' AMC notes were never read into any list: project-a's `docs/supporting/amc-notes.md` (27,393 bytes, 48 items, last written 2026-11-12) and project-p's (775 bytes, last written 2026-11-10). This is B18.

## Design

### 1. `docs/BACKLOG.md`

```
---
type: backlog
summary: The one list of open work on AMC - each entry with the owner's words, priority, what is known and missing, and what it touches. Accepted gaps are in docs/KNOWN-ISSUES.md.
---

# AMC backlog

How to use it: `AGENTS.md` → "Backlog". Print it by priority: `python3 tools/backlog.py list`.

## B<n> · <title>
...
```

Entry format (`docs/templates/backlog-entry.md` holds this with one comment line per field):

```
## B<n> · <title, a few words>

- Priority: Now | Next | Later | Known gap
- Status: open | paused | planned | approved | built | done | closed
- Date: YYYY-MM-DD            (the first time the owner raised it)
- Source: <repo path> (<label>); <repo path> (<label>)
- Area: common | claude | codex | shared | repo | charter
- Plan: none | <repo path to plan.md>
- Approved at: — | <commit that saved the approved plan>
- Commits: — | <rev>..<rev>, <rev>    (ranges are first..last inclusive)

### Your words
- YYYY-MM-DD · <repo path> · <label, or "option you chose">
  > <quote, copied, never retyped>
- none recorded · <where the idea came from>

### What is known
- ...

### What is still missing
- ... | nothing

### Touches
- <path> → <section>; <section>
- <path>                      (the whole file)
- <path> (new)
- <path> → (new) <section>
- unknown: <why, and what planning must find>
- none: <why>
```

Rules for entries:
- **Ids.** `B<n>`, given in order and never reused. Entries stay where they are. Only `list` sorts.
- **Priority.** Now = needed for the next release. Next = the first work after it. Later = no date. Known gap = accepted. That entry's status becomes `closed`, and `docs/KNOWN-ISSUES.md` gets a line naming the id, the gap, and when to revisit it.
- **Status.**
  - `open`: not planned. `paused`: stopped at the owner's word.
  - `planned`: a plan is saved. `approved`: the owner approved it; `Approved at` names the commit that saved the approved plan.
  - `built`: commits are listed, and a review or adaptation is pending.
  - `done`: reviewed ready (its implementation lap, or its adaptation, recorded ready) and merged to `dev`.
  - `closed`: dropped, with the reason in "What is known".
- **Touches are section keys, which the script also computes:**
  - Markdown: the heading text without its trailing `(RULE-…)` list, for the heading line and every line up to the next heading. That includes the title heading: the lines under a file's `#` title key by its text. `(top)` means only the lines before the first heading, frontmatter included.
  - `*/CHARTER.md`: `RULE-<n>` for the lines of a `- **RULE-…` bullet and its indented continuation; a multi-rule addendum bullet answers to each of its ids. Charter lines outside a RULE bullet key by their heading.
  - `*/GLOSSARY.md`: the term of a `| **term** |` row, or of a `- **Term**:` bullet (the Codex glossary's form). Other lines key by their heading.
  - `.py`: a top-level function or class name, or `Class.method`. Module-level lines (constants, imports, comments at column 0) key as `(module)`. In a test file, methods key as their class.
  - Any other file: the whole file.
  - A touch without a section means the whole file and overlaps every section of it.
- For an open entry, touches are the best current reading, revised when it is planned. For a built entry, they must cover what its commits touched.
- Never touches: `docs/supporting/**` and `docs/BACKLOG.md` itself.

### 2. The check script, `tools/backlog.py` (standard library only)

```
python3 tools/backlog.py check              # validate; exit 1 on any error
python3 tools/backlog.py list [--all]       # by priority: Now, Next, Later, Known gap; open first
python3 tools/backlog.py overlaps           # every section shared by two or more open entries
python3 tools/backlog.py commits B<n>       # a built entry: touched vs declared
python3 tools/backlog.py drift [B<n>]       # declared sections changed after approval
python3 tools/backlog.py touched <rev-range> # helper: sections a range touched, as touch lines
```

- **`check`** runs these checks:
  - Every field is present and valid. Ids are unique and increasing. Dates are ISO.
  - Source paths exist. The plan path exists when the status is `planned` or later. `Approved at` resolves when the status is `approved` or later. `Commits` resolve when the status is `built` or `done`.
  - "Your words" has at least one item. Each quote, joined across its `>` lines with whitespace collapsed, must occur in its cited file with whitespace collapsed the same way. A quote citing a path outside the repo is an error. So is a quote citing a file that holds backlog entries (a `## B<digits> · ` heading outside a code fence), since a quote would then match its own copy. The owner's words for an entry are saved in a plan or record first, never only in `docs/BACKLOG.md` or a migration file.
  - "What is known" and "What is still missing" are not empty.
  - Every touch file exists, or is marked `(new)`. Every section exists in that file at `HEAD`. For a `built` or `done` entry, the section may instead exist at the parent of its first commit, because sections get deleted.
  - Each `Known gap` entry has a `docs/KNOWN-ISSUES.md` line containing `B<n>:`.
- **`list`** prints one line per entry, grouped by priority: `B13  Next  open  Reviewer kept across laps … (plan: none)`. With `--all` it also shows `done` and `closed` entries.
- **`overlaps`** takes the open entries (status not `done` or `closed`, priority not Known gap). It prints each shared section with its entries, the most-shared first, for example `common/reference/stage-common.md → Review lap: B3 B4 B9 B11 B13 B14 B27`.
  - A whole-file touch is printed once per file, with every entry touching that file.
  - Test files (`*/tests/*`) and `docs/KNOWN-ISSUES.md` are left out of overlaps: tests follow the code, and the known-issues file is one line per issue. `commits` still checks both.
  - Then, for each pair where both entries have a plan (status `planned` or later) and the plans differ, it marks `✗` unless each side names the other in a "Shared with" section of its plan, or, for a plan saved before the backlog existed, in a "Shared with" line of its entry's "What is known". Two entries sharing one plan (B1 and B2) are exempt. It exits 1 only on a `✗`.
- **`commits B<n>`** works on the union of the entry's `Commits` and every commit whose message has the line `Backlog: B<n>`. It computes the touched sections and prints three groups: declared and touched; touched but not declared (`✗`, exit 1); declared but untouched (a note).
- **`drift [B<n>]`** covers each entry with `Approved at` and status `approved` or `built`. For each declared touch it lists the commits in `<approved>..HEAD` that are not the entry's own and that changed that section, with their `Backlog:` ids. It exits 1 if there are any.
- **`touched <range>`** shares one function with `commits` and `drift`.
  - It walks `git rev-list --no-merges <range>`, so a merge commit never counts: the commits it brings are counted once, as themselves, with their own `Backlog:` lines.
  - Per commit it runs `git diff --no-renames -U0 <c>^ <c>`, so a rename counts as a removed file and an added one, and both paths' sections are reported.
  - It maps every added line on the new side, and every removed line on the old side, to its section key. It skips the never-touches paths.
- About 350 lines. Tests are in `tools/test_backlog.py` and use a temporary git repo under `docs/supporting/temp/` (`TMPDIR` set there, never `/tmp`):
  - parsing and every `check` error
  - a quote not word for word, a quote citing a path outside the repo, and a quote citing a file that holds entries
  - section keys for each file kind, module-level Python lines, the title heading, and both glossary forms
  - `overlaps` with and without "Shared with", a pre-backlog plan covered by its entry's line, and two entries sharing one plan
  - `commits` catching an undeclared touch
  - `drift` catching a later commit to a shared section and ignoring the entry's own commits
  - a merged branch (counted once, not as the merge) and a renamed file (both paths reported)
  - `list` order

  Run with `python3 -m unittest discover -s tools`.

### 3. The rule for overlapping entries (new `AGENTS.md` → "Backlog" section, which replaces "Proposals")

1. Before a plan is written, run `tools/backlog.py overlaps`.
2. For each open entry that shares a section with the one being planned **and already has a plan** (`planned`, `approved` or `built`):
   - Both plans get a section "Shared with": the other id, the shared sections, and the choice made.
   - Choose one plan for both, or a fixed order. With a fixed order, the later plan is written against the earlier one's design for those sections.
   - Codex's plan-lap request quotes the other plan's design for the shared sections, by path and lines, and asks Codex to judge them together.
   - The owner's summary gets one line per overlap: `Shared with B<n> (<title>): <sections>; <one plan | this first | that first>`.
3. For an overlapping entry **with no plan yet**: one line in this plan's "Shared with" ("B27 also touches Review lap; not planned, so it is planned against this design"). Nothing goes in the other entry. When it is planned, `overlaps` shows this one. This keeps the work proportional: the migrated entries share 66 sections (91 pairs), and most of the pairs involve an unplanned Later entry.
4. **Order.** Under a fixed order, the later entry builds only after the earlier one is `done`, not merely `built`. That rules out building on unreviewed code, as group 5 did on group 4. Where a later entry is already built, as B4 and B6 are on B3, `drift` is re-run for it after each commit of the earlier entry (its review fixes included), and before the later entry's own review lap.
5. Before building: run `tools/backlog.py drift B<n>`. If a shared section changed after approval, the plan is updated and the owner told, before any build step.
6. After building: run `tools/backlog.py commits B<n>`. Any undeclared touch is added to the entry, and `overlaps` is run again.
7. Plans saved before the backlog existed (B3 to B6, B10, B11) carry their "Shared with" as a line in their entry's "What is known". They are not rewritten.
8. Commit messages carry `Backlog: B<n>` beside the plan path and step.

### 4. The plan-summary template, `docs/templates/plan-summary.md`

One page of 40 lines at most. It is saved as `docs/supporting/<work>/summary.md` beside `plan.md`, and the summary comes first in plan mode. Its fields:
- **What** (two or three lines)
- **Why**: the owner's words, quoted short, with the source
- **Where**: files → sections from the entry's touches, at most 8 lines, then "and N more in the plan"
- **Decisions you made**, quoted
- **Decisions this plan made without you**, numbered, one line each
- **Shared with**, one line per overlap
- **Cost**: the estimate at list price; measured figures are labelled measured
- **Reviewed**: Codex's laps and verdicts, or queued
- **What I need from you**

The full plan keeps today's form, plus a "Shared with" section whenever `overlaps` names the entry. Briefs stay AI-only.

### 5. Release set-up

- **Branches.** `main` is the release, and a merge to `main` is a release. `dev` holds all work. It is created at the first release from the released commit, and work goes on `dev` or on short branches merged into it. `codex/deliverable-plan` retires after the first release.
- **The gate to `main`**, from the option the owner chose: all three suites pass, plus the `tools` tests. Codex has reviewed the release: no entry going in is still `built`. Each is `done` (see design 1), which `tools/backlog.py list` shows. Every release-blocking condition recorded in `docs/KNOWN-ISSUES.md` is met or deferred by a recorded owner decision (for the first release, RC3: B37). The PR `dev` → `main` is merged at the owner's word, then tagged `release-YYYY-MM-DD` (signed automatically).
- **The release checkout.** `git clone https://github.com/chironmind/agents-of-mass-construction ~/Projects/amc-release` (HTTPS through `gh`), on `main`. Nobody works in it. After each release: `git -C ~/Projects/amc-release pull --ff-only`. AMC never writes in a plugin folder during a run (RULE-24).
- **The first release** ("Finish in-flight, then release") needs:
  - Codex's adaptation session on groups 4 and 5 (B3, B4)
  - group 4's lap 4 (B3), and laps 1 of groups 11 and 15 (B5, B6)
  - this plan's steps 1 to 3 (B1, B2), then Codex's implementation lap on them
  - the three suites and the `tools` tests green
  - RC3 settlement deferred by the owner's recorded decision (B37, 2026-11-20), so the native self-test is not on the release path

  After that: the PR `codex/deliverable-plan` → `main`, the merge, the tag, the clone, then `git switch -c dev`.
- **How project-a moves.** Once the release checkout exists, these are done in a project-a session at the owner's word, or by the owner, and never from an AMC session (D2, RULE-24):
  - project-a `CLAUDE.md`:34 → `claude --plugin-dir ~/Projects/amc-release/claude`
  - project-a `AGENTS.md`:77 → `…/amc-release/common/scripts/amc_check.py --host …/amc-release/claude status`
  - Commit in project-a.
  - The first project-a session after the move runs `claude --plugin-dir ~/Projects/amc-release/claude plugin details amc` and `status`. Its first AMC run re-points `~/.claude/settings.json`'s status line at the release copy by itself (`amc_statusline.py --install` prints `updated`), so no manual settings edit is made. A later trial from this checkout re-points it at dev until the next release run: known gap B38.
- **Codex's side**, by handover note. The Codex edition does not run from a checkout. Its marketplace (`codex/.agents/plugins/marketplace.json`) points at the generated `./.package/amc`, which is gitignored and built by `codex/scripts/amc_package.py`. Codex copies the plugin into its own cache (`~/.codex/plugins/cache/amc-local/amc/`; the copy there now is 0.2.0, built 2026-11-06). So, at the first move and at every release, in `~/Projects/amc-release`:
  1. Run `python3 codex/scripts/amc_package.py`.
  2. Point `~/.codex/config.toml`'s `amc-local` source at `~/Projects/amc-release/codex`.
  3. Remove and re-add `amc@amc-local`, as `codex/README.md` → "Install locally" says.
  4. Check that the installed `amc-package.json` hash matches the release's package.
  5. Confirm that project-p runs from it.
- **Work in this checkout** tries plugin changes with `claude --plugin-dir claude` on `dev`, as today.

### 6. The known-issues lines (B7, B37, B38)

Added to `docs/KNOWN-ISSUES.md` in its line format:

`- 2026-11-20 — B7: AMC is not built with AMC — common/CHARTER.md (RULE-25) — RULE-25 keeps the plugin off its own process until v1, so AMC's own work runs through docs/BACKLOG.md and two-version plans by hand rather than AMC's intake, plans and reviews — revisit when B8 (AMC builds AMC) is planned after the first release, with RULE-25 at the charter sitting (B17) — decision: docs/supporting/backlog/plan.md`

`- 2026-11-20 — B37: RC3 settlement deferred; the Codex edition's reviewer continuation is not re-qualified on current code — docs/supporting/codex-usage-feedback/resumption-2026-11-16/delivery-closeout.md — the owner's recorded deferral of 2026-11-20 satisfies R7 L1-4's release condition; the native self-test declined on 2026-11-16 is not run — revisit when B13 decides where the continuation machinery lives — decision: docs/supporting/backlog/plan.md`

`- 2026-11-20 — B38: The user status line follows the last checkout that ran AMC — claude/scripts/amc_statusline.py (--install) — every run points ~/.claude/settings.json's statusLine at the copy that ran it, so a trial from the dev checkout points every project's status line at dev until a run from ~/Projects/amc-release points it back; it only feeds the usage gate — revisit if dev's status-line script changes what it writes — decision: docs/supporting/backlog/plan.md`

### 7. What the old lists become (step 2)

- `~/.claude/plans/amc-open-work-map.md` gets a first line: "Replaced by docs/BACKLOG.md on <date>; kept for history".
- `changes.md` gets one line under its title: "Open items moved to docs/BACKLOG.md (B-numbers in docs/supporting/backlog/plan.md, Appendix C); this file keeps the measurements."
- `findings.md` gets one line under "Order of the work", and `pass-3.md` one line under "Cleanup list", each pointing to the backlog.
- `common/PROPOSALS.md` and `claude/PROPOSALS.md` keep their frontmatter (`type: proposals`, `summary`, which `common/tests/test_amc_check.py` checks) and their heading. Only the idea lines (now B31 to B36) and the format paragraph are replaced by a pointer: "Ideas for the plugin are in docs/BACKLOG.md with their priority (owner, 2026-11-20). RULE-24's sentence naming this file changes at the charter sitting (B17)." The Codex package copies both files, so its package hash changes; nothing in `codex/` reads their lines.
- `codex/PROPOSALS.md` (no open items) and Codex's `proposal.md` (its own record) are not edited.

## Shared with (this plan)

- B1 and B2 share this one plan, so `overlaps` exempts their pair.
- B8 (AMC builds AMC) and B9 (minor findings) share `AGENTS.md` → How changes are made and `claude/AGENTS.md` → How changes are made. Fixed order: this plan first; their plans start from its text. B9 is paused for this plan anyway.
- B17 (the charter sitting) gets RULE-24's sentence about the PROPOSALS files, and RULE-25.
- B27 (small text fixes) also touches `claude/AGENTS.md` → How changes are made (T15's folder list). It is not planned, so it will be planned against this design.
- B6 (small Claude-edition items, built) and B11 (orchestrator context 9a, approved) each declare `claude/AGENTS.md` → Verified tool facts. Since `d2b3ef92` (the pre-review's fix 8), B1 declares that file whole: the "Layout" heading it changed holds "; ", which a touch line cannot name on its own. So `overlaps` pairs B1 with both. B1's commits changed "Layout", "Commands" and "How changes are made", never "Verified tool facts" (`touched 72dd2024`, `touched d2b3ef92`), so no design is shared. Fixed order: B6 was built before this plan was; B11 builds only after B1 is done. Added 2026-11-21, at release 1's step 3d.

## Codex's side

Handover note `docs/supporting/backlog/codex-handover.md`:
1. The backlog is shared. Codex adds and updates entries for `codex/` work too, with touches keyed the same way (its scripts by function, its procedures by heading), and the `Backlog:` commit line.
2. The branch model: `dev` and `main`; the release checkout. At the first move and every release: build the package in `~/Projects/amc-release`, point the `amc-local` source there, reinstall, check the hash, and confirm that project-p runs from it (design 5).
3. Optionally, point `codex/PROPOSALS.md` at the backlog.
4. Record, in its own records, the owner's deferral of RC3 settlement (B37, 2026-11-20). Correct the 2026-11-12 plan's state line: the code is present, and P7's qualification and acceptance are open with RC3 deferred.
5. After its reset, its implementation lap on B1 and B2 (the built steps 1 to 3), before the release.

## Plan lap 1: run now by a fresh Claude reviewer

The request is `review/plan-lap-1-request.md`, in the form group 15 used. It was written for Codex and queued for after its reset. On 2026-11-20 the owner chose "Fresh Claude reviewer now (Recommended)", so it ran at once: a fresh, independent, read-only Opus subagent under RULE-3, with Codex's week at 98%.

The result (`review/plan-lap-1.md`): ready with edits, 2 BLOCKING and 8 MINOR, all triaged.
- The owner decided two: B37, defer RC3 (Known gap), and B38, the status line (Known gap).
- The rest are fixed in this plan and `migration.md`.

The lap cost $5.40 at Opus list, measured. No second lap: no blocking finding is left, and Codex reviews the built change before the release.

## Steps, one commit each, only when you ask

0. Save `docs/supporting/backlog/summary.md`, `plan.md`, `migration.md`, the review request and the handover note. Done; plan lap 1 run and triaged (above).
1. `tools/backlog.py` and `tools/test_backlog.py`, test first; the two templates.
2. `docs/BACKLOG.md` with entries B1 to B38 (`migration.md`), the B7, B37 and B38 known-issues lines (design 6), and the pointer lines (design 7).
   - B18: read project-a's and project-p's `docs/supporting/amc-notes.md` (read-only). Each problem not handled by later work becomes an entry (B39 onward). The note's text goes in "What is known", because agents wrote it, not you. "Your words" says none recorded, unless the note quotes you. The entry also gets its touches. Ask the owner the priorities in one batch, then close B18.
   - Then `check` passes. The outputs of `overlaps` and `commits B3` … `B6` are recorded in `plan.md`. Any undeclared touch is fixed in the entry.
3. `AGENTS.md`: the "Backlog" section replaces "Proposals"; the Areas table gets a `tools/` row; Commands gets the `tools` tests and the release checkout; How changes are made gets the branch model and the gate. `claude/AGENTS.md` → How changes are made and Commands get the same; `CLAUDE.md` points to `docs/BACKLOG.md`.
4. At release time (after the in-flight laps and Codex's implementation lap on B1 and B2), as a runbook. Each outward action (PR, merge, tag, push) happens at the owner's word, and Codex's package build and reinstall happen by its handover (design 5).

Steps 1 to 3 are ready to build at your word, in a fresh session or this one. Group 18 resumes once step 3 lands.

## Verification

- The three suites plus `python3 -m unittest discover -s tools`; Codex's failing set unchanged, compared by test id; `claude plugin validate claude`.
- `tools/backlog.py check` exits 0. `commits B3` … `B6` show no undeclared touch. `overlaps` lists the shared sections, and its output is kept in the plan record. `drift B10` and `drift B11` run against the approvals `7d9b3e15` and `7b1c5f32`.
- Deliberate breaks:
  - Retype one quote, and `check` fails.
  - Cite `migration.md` or `docs/BACKLOG.md` as a quote's source, and `check` fails.
  - Drop one touch from B3, and `commits B3` fails.
- The tests' fixtures include a merged branch and a renamed file (design 2).

## Cost

- **Planning so far, measured** from this session's transcript (Opus 5.5, 40 requests, no subagent): $6.64 at list price.
  - re-reads: 8.57M tokens, $1.71 (26%)
  - newly cached: 0.31M tokens, $2.48 (37%)
  - output: 122k tokens, $2.44 (37%)

  The estimate was $9 to $14, which included an Explore subagent. Reading the files directly cost less, so no subagent was launched.
- **Steps 1 to 3:** about $6 to $10 at Opus 5.5 list price (estimate, unmeasured): re-reads about a third, newly cached about a third, output the rest.
- **Plan lap 1, measured:** run by a fresh Claude reviewer, $5.40 at Opus list (re-reads $2.43, newly cached $1.19, output $1.78; 12.47M tokens, 79 requests).
- **Codex's implementation lap on B1 and B2:** earlier laps in this repo measured 0.41M to 1.29M Codex tokens and about one point of its week each.

## Choices made inside the plan

The numbered list in `summary.md`, plus:
- B18 (the projects' notes) is an entry, not read here, because the sources you listed did not include it.
- Closed items are not migrated (Appendix B).
- Option answers are quoted as options.
- B3 to B6's touches come from the commits.
- Finding 6's remedy was a separate words file. Instead, the entries moved out of `plan.md`, which keeps the interview where `claude/AGENTS.md` asks for it and stays citeable.
- No second review lap, because no blocking finding is left. Codex's implementation lap reviews the build.

## Not verified, and open

- Codex's package build and reinstall from `~/Projects/amc-release` (design 5): read from `codex/README.md`, not run. Codex runs it by its handover note.
- Whether any project-a tooling outside `CLAUDE.md`/`AGENTS.md` names the AMC path: only `.claude/`, `.git/hooks` and the JSON, Markdown and shell files outside `docs/` were searched.
- The touches of B28 (the review's step-8 list) are unknown: `findings.md` pieces 1 to 5 were not read (closing section only, as asked).

---

# Build record (steps 1 to 3, 2026-11-20, at the owner's "Please build")

Built on `codex/deliverable-plan` and committed at the owner's "Please commit": `384073ff` (step 0's records), `7b243764` (step 1), `d4612855` (step 2), `72dd2024` (step 3), and `ae89e129` (B1 and B2 marked built). Not pushed.

**Step 1.**
- `tools/backlog.py` (standard library only) and `tools/test_backlog.py` (28 tests at the build, 31 after the pre-review's fixes; all
  passing).
- The two templates in `docs/templates/`.
- Python section keys come from `ast` (exact function and method spans, decorators
  included), not from line patterns.
- One change from design 2, found on the real history: `drift`, like `overlaps`, leaves out
  test files and `docs/KNOWN-ISSUES.md`. Without that, every known-issues line any entry
  added showed as drift.
- Touch sections are checked in the working tree, not at `HEAD`, so uncommitted work
  checks too.

**Step 2.**
- `docs/BACKLOG.md`: B1 to B38 from `migration.md`, with B3 approved at `cd4f0a9b` and B4 at
  `1edf6b07`.
- The B7, B37 and B38 known-issues lines.
- Pointer lines in `changes.md`, `findings.md`, `pass-3.md` and the map. `common/PROPOSALS.md`
  and `claude/PROPOSALS.md` keep their frontmatter and heading.
- B18 is done: `amc-notes-triage.md` (a read-only Opus sweep, $3.70 measured). 19 entries,
  B39 to B57, have the owner's priorities. Build caches were omitted at the owner's word,
  and B18 is closed.
- `commits B3` to `B6` first found module-level test changes the plan's prototype had put
  in a class. These were added to the entries. All four now pass.

**Step 3.**
- `AGENTS.md`: the Areas table gets the `tools/` row, and the docs row names the backlog.
  "How changes are made" gets the two-version plans, the `Backlog:` line, and the branches
  and releases. The Commands block gets the `tools` commands. "Backlog" replaces
  "Proposals".
- `claude/AGENTS.md`: "Commands" and "How changes are made".
- `CLAUDE.md`: the backlog, two-version plans, the release checkout, and the same-vendor
  reviewer offered when Codex is blocked.

**Results.**
- `check`: 57 entries, 0 errors.
- `commits B3` to `B6`: every touched section declared.
- `overlaps`: 83 shared sections. Every planned pair names the other (B3-B4, B3-B6, B3-B10,
  B3-B11, B4-B6, B4-B10, B4-B11, B5-B11, B6-B11).
  - After the build: `d2b3ef92` made B1 declare `claude/AGENTS.md` whole, which paired B1
    with B6 and B11 without their naming each other, so `overlaps` exited 1. They name each
    other since 2026-11-21 (release 1, step 3d; "Shared with" above).
- `drift`:
  - B3 shows group 5's and group 15's later changes to its sections: d71df81c, 120df9ba,
    9bbf65ad, 5c4cf0b9, f6a39536.
  - B4 shows group 15's change to `amc-checker.md` → Both (71c55597).
  - B5, B6, B10 and B11 show none.

  The B3 and B4 drift is the case the owner raised, and their entries' "Shared with" lines
  cover it.
- Deliberate breaks, each restored after:
  - a retyped F15 quote fails `check`
  - citing `migration.md` fails `check`
  - dropping B3's glossary touch fails `commits B3`
- Suites:
  - common 148 OK, Claude 103 OK, `tools` 28 OK (at the build)
    - The `tools` count read 27 here and under "Step 1" until 2026-11-21 (Codex's lap 1,
      finding L1-2). The suite as committed has 28 tests at `7b243764` and at `72dd2024`,
      and `7b243764`'s message says 28. Run again at `7b243764` on 2026-11-21, in a
      temporary worktree: 28, OK. No record says where the 27 came from.
  - Codex: 58 failing, the same set by test id as a clean checkout of `HEAD` (compared in
    a temporary worktree, removed after)
  - `claude plugin validate claude`: passed, with the expected marketplace warnings
- Found while building: common's
  `StatusCommand.test_revision_tracks_head_independently_of_working_tree` fails when
  `TMPDIR` is inside this repo, because its "no repository yet" folder then sits in one.
  The suites were run with `TMPDIR` under `~/Projects/amc-probes/` (deleted after). Not a
  defect of this change.

# Appendix A — the entries

Moved to `migration.md` beside this file, after review lap 1 (finding 6). It holds B1 to B38
in the exact `docs/BACKLOG.md` format. A cited file must hold no entries, so this file stays
citeable.

# Appendix B — closed on migration (not entries)

- Map groups 1, 2, 3 and 12: done. Group 10: closed as moot ("Drop it, close group 10").
- Feedback with no change: D3 (already a setting), C11 (only if you want it), F9, F12, F17. Review: the Keep list, D3, D6.
- Codex's 2026-11-12 proposal: the code for all four parts is on this branch. Its P7 (qualification and owner acceptance) is open; RC3 settlement is deferred by the owner (B37, Known gap). Codex corrects its plan's state line by handover, and its record stays as Codex's.
- `changes.md` "Not verified":
  - The phone probes are covered by the existing KNOWN-ISSUES phone line.
  - The auto-compact backstop was set aside by 9a (Q2).
  - Relocating the scratch folder was answered: it cannot be moved per project.
  - The cause of the /tmp crash: no AMC action. B16 keeps the rule.
- Not on the map and not migrated, waiting for your word: the rest of Codex's handover notes beyond what B3 carries, and the P5 adapter's loose ends (`deliverables-claude/`), which are mostly about the removed route.

# Appendix C — old numbers to B-numbers (for the pointer lines)

| Old | B | Old | B |
|---|---|---|---|
| map 4 | B3 | map 5 | B4 |
| map 6, C8, C9, S5, T1, T16-T21, S16-S21 | B13 | map 7, S6, S7, S11 | B14 |
| map 8, S29, S33 (symlink), S36 | B10 | map 9a, S1, S4, C10, T4 | B11 |
| map 9b, S2, S12, T11, T30 | B12 | map 11, C1, C2 | B5 |
| map 13, S8, S9, T24 | B15 | map 14, S10, D2, D5 | B16 |
| map 15, C5, C6, C7 | B6 | map 16 (scripts) | B20-B26 |
| map 16 (texts) | B27 | map 16 (step 8, D5 record) | B28 |
| map 17, S13 rest | B19 | map 18, M1, T8, T22, T23, T25, T26 | B9 |
| charter sitting, T2, T3, T9, T14 label | B17 | reading weight | B29 |
| T14 risk questions, RULE-30 | B30 | PROPOSALS lines | B31-B36 |
| R7 L1-4, RC3 settlement | B37 | status line flip (lap 1, finding 9) | B38 |

# Review and approval state

- 2026-11-20: approved by the owner in plan mode, with the priorities of the interview
  above.
- Step 0 done: this plan, `summary.md`, `migration.md`, `review/plan-lap-1-request.md` and
  `codex-handover.md` saved, committed in `384073ff`.
- 2026-11-20: plan lap 1 run at the owner's word by a fresh Claude reviewer (RULE-3; Codex's
  week at 98%), not queued for Codex. Ready with edits; triaged in `review/plan-lap-1.md`.
  The owner decided B37 and B38; the other findings are fixed here.
- Steps 1 to 3 built on 2026-11-20 at the owner's "Please build" ("Build record" above).
  Committed `7b243764` to `ae89e129`. A Claude pre-review ran on 2026-11-20
  (`review/implementation-lap-1-claude-prereview.md`). Codex's implementation lap on them runs after its reset, before
  the release.
