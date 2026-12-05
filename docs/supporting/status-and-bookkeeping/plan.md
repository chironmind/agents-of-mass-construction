---
type: plan
summary: Status (group 8 of the map of open work) - step 7 only, at the owner's word after S3 and the page rule were measured small. status makes no Git call twice (one tree listing per ref answers the symlink check, exists and list; reads cached within one status), the compact form carries each deliverable's id, title and completion only, and compact skips the usage hook. common/scripts/amc_check.py and common tests; builds on group 4's unreviewed status change; Codex adapts nothing expected.
status: draft
---

# Status (map group 8)

"You" is the maintainer. This is a plan: nothing under "The design" has been made. Step 0
saves it with the request for Codex's plan lap 1, which is queued, not run. Steps 1 to 3
wait for your approval after that lap.

## Context

Group 8 of the map (`~/.claude/plans/amc-open-work-map.md`) was step 7 of the review's
order (`status`: piece 1 F2, F3; piece 2 F7) with S3 (status, commit, progress page and
usage log in one call), opened by S13 (measured and committed, `7fe2355c`).

Over this session's interview (below), you first kept S3 (re-reads are not "cheap"). Then
measurement showed S3 could remove about $19 of project-a's $653 orchestrator cost, and the page
rule $1.7 in the 30 sessions since the first two. You chose step 7 only. S3, the page rule
and S13's part in S3 are recorded as measured and not pursued. The rest of S13's shell text
goes on the map as a new item, not planned here (A3).

Outcome: one `status` reads each Git object once. The compact form the orchestrator reads
many times per run is about 40% smaller. Compact no longer spends 2.45 s reading
transcripts it throws away. The full status (the progress page's) is unchanged.

**It builds on code Codex has not reviewed.** Group 4's `status` change (`7c60d7c8`:
`status` reports an unsettled subject and carries on) and the readiness code it reads
through (`03e1d119` to `1ccce183`) wait for Codex's lap 4, queued for after
2026-11-21 10:22 UTC. This plan changes the functions that code runs in (`_git_run`,
`Source`, `project_status`, `compact_status`, `cmd_status`). So Codex's plan lap 1 for
this group is queued after group 4's lap 4. If lap 4 changes any of those functions or
`common/scripts/amc_readiness.py`, the build starts from the fixed code and step 3's project-a
measurement is taken on top of it.

## Your words

This session's opening message, 2026-11-19, word for word:

> Plan group 8 of the AMC open-work map ("status and bookkeeping"), plan only, in plan
> mode. Read AGENTS.md, claude/AGENTS.md, ~/.claude/plans/amc-open-work-map.md (group 8
> and what it depends on), docs/supporting/status-and-bookkeeping/s13-shell-text.md (S13,
> measured 2026-11-19), changes.md S3 and "What the meter experiment showed", and
> docs/supporting/codex-work-review/findings.md closing section, step 7 only.
> Group 4's status change is built (7c60d7c8) but Codex's lap 4 on it is queued for after
> 2026-11-21 10:22 UTC: the plan must say it builds on unreviewed code. Ask the owner first
> whether group 2's meter result makes re-reads "cheap" (the map: if so, step 7 goes ahead
> alone). Write Codex's plan lap as a request and queue it; do not run it. Give a cost
> estimate at list price before spending. Never edit codex/. Commit only when asked.

The three findings step 7 names (`docs/supporting/codex-work-review/findings.md`, read at
your answer A2), word for word:

> - **F2. One `status` makes three times the Git calls.** On project-a: 348 calls before, 1,053
>   now; 2.84 s before, 3.95 s now (three runs each, within 0.06 s of each other). The main
>   cause is `Source._path` (`amc_check.py:954`), which runs `git ls-tree` on every committed
>   read to look for a symlink, and `Source.context`, which re-reads the index on every use.
>   **Suggested:** check once per command.
> - **F3. Compact status more than doubled.** On project-a: 1,117 bytes before, 2,366 now. The
>   active deliverable is carried twice (`deliverable` and inside `deliverables`), and every
>   earlier deliverable brings its full path map, so it grows with each one. The orchestrator
>   reads this output many times in a run. **Suggested:** the compact form carries each
>   deliverable's ID, title and whether it is complete.

> - **F7. 150 Git calls per `status` to learn there is no policy and no split.** On project-a the
>   policy is looked up once per review subject (122 calls) and split declarations once per
>   phase (28). The answer cannot change within one command. Part of piece 1 F2.
>   **Suggested:** look once.

## The interview, word for word

**A1, A2 and A3** (one dialog)

- Question: "Group 2's meter result: are re-reads \"cheap\" for group 8? Data: the meter
  follows list price (re-read : newly cached : output about 1 : 44 : 219), but re-reads are
  still 35-40% of project-a's orchestrator meter cost, and bookkeeping-only turns were 29% of
  phase 1 build's context use, so S3 (status, commit, page and usage log in one call) aims
  at up to about a tenth of the orchestrator's meter cost. Now: undecided. Map: if cheap,
  step 7 goes ahead alone. I recommend: not cheap, plan S3 with step 7."
- Options: "Not cheap: S3 + step 7 (Recommended)" — "Group 8 plans step 7 (Git calls once
  per command, smaller compact form) and S3 (one bookkeeping call) together. Codex adapts
  its edition to S3 by handover." | "Cheap: step 7 alone" — "Group 8 plans step 7 only. S3
  leaves group 8; it stays tracked in changes.md for group 9 or later."
- Answer: "Not cheap: S3 + step 7 (Recommended)".

- Question: "You asked me to read findings.md's closing section, step 7 only. Step 7 says
  just \"`status` (piece 1 F2, F3; piece 2 F7)\". May I read those three findings (by
  heading, nothing else in the file) to plan it? Now: only the map's summary, \"Git calls
  once per command, a smaller compact form\". I recommend reading the three."
- Options: "Read the three (Recommended)" — "Read piece 1 F2 and F3, and piece 2 F7, and
  nothing else of findings.md." | "Map's line only" — "Plan step 7 from the map's summary
  and the code; the findings stay unread."
- Answer: "Read the three (Recommended)".

- Question: "What does group 8 do with S13's result? S13 found shell text is $71.3 of project-a's
  $294 output cost, but only $3.7 of it reaches amc_check.py. The rest: command text $27.1,
  files written with cat $14.7 (gate records $5.1, 59% of their text already in context),
  Python edits $12.6 (builders' code edits $6.0), commit messages $2.3. I recommend: only
  what S3 touches."
- Options: "Only what S3 touches (Recommended)" — "The bookkeeping call takes text the
  session already has in files (e.g. checker notes for gate records) instead of retyping
  it. Builders' edits, files written with cat and command text go on the map as a new
  item, not planned here." | "Record only" — "S13 stays an input; group 8 changes nothing
  about shell text." | "All of it" — "Group 8 also changes how builders and writers write
  files and make edits (larger, touches agents and stage procedures)."
- Answer: "Only what S3 touches (Recommended)".

Before A4 I gave the bookkeeping figures below in chat and said the "tenth" was too high.

**A4**

- Question: "S3 measured smaller than I framed it (I said up to ~a tenth; measured ~3%). On
  project-a, bookkeeping-only turns cost $85.6 of the orchestrator's $653; what S3 could remove
  is about $19: merging consecutive bookkeeping turns $8.2, page-only turns that the
  existing rule already says should join the next calls $7.4, retyped gate-record text ~$3.
  Now: S3 + step 7, as you chose. Suggested: drop the new bookkeeping command; keep step 7
  and tighten the existing page rule. I recommend that. Which?"
- Options: "Step 7 + page rule (Recommended)" — "Step 7 (Git calls once per command,
  smaller compact form, compact skips the usage hook) plus one tightened sentence in the
  shared progress-page procedure (~$7.4). No new command; S3's command and S13's part
  recorded as measured and not pursued." | "Keep S3 as chosen" — "Step 7 plus one new
  shared check command doing commit, mark, usage gate and status file in one call, the page
  rule, and gate records taken from the checker's file (~$19, ~3%). Codex adapts its
  edition by handover." | "Step 7 alone" — "Only step 7. Nothing on bookkeeping or the
  page; S3 and S13 stay as measured records."
- Answer: "Step 7 + page rule (Recommended)".

**A5**

- Question: "The page rule is worth less than the $7.4 I gave. 47 of project-a's 61 page-only
  turns (ArtifactData set alone) were in two early Fable 5.1 sessions (intake 2026-11-07
  and the long phase 1 build of 2026-11-07 to 09). The 30 later sessions had 14 such turns:
  $1.7 in all, under the rule as written today. Now: step 7 + the page rule, as you chose.
  Suggested: drop the page rule (RULE-20: it has hardly recurred) and plan step 7 only,
  with the measurement recorded. I recommend that. Which?"
- Options: "Step 7 only (Recommended)" — "Group 8 plans step 7: Git calls once per command,
  the smaller compact form, compact skips the usage hook. S3 and the page rule are recorded
  as measured (~$19 and $1.7 per project-a-sized run) and not pursued." | "Keep the page
  sentence" — "Step 7 plus one tightened sentence on the progress-page update (send the
  write with the next tool call, never alone), aimed at ~$1.7 per project-a-sized run."
- Answer: "Step 7 only (Recommended)".

## What was measured, 2026-11-19

Read-only: inline scripts, no file written; project-a (`amc/phase-4`) had a clean `git status`
before and after. Every cost is at list price per million tokens: Fable 5.2 re-read $0.20,
5-minute write $10, 1-hour write $16, output $40 (the meter record's 1 : 50 : 200 and S13's
output price). Opus 5.5 is $0.20, $5, $8 and $20, and Sonnet 5.5 $0.10, $2.5, $4 and $10.
Fable 5.1 is taken as 1.25 times Fable 5.2, from its $50 output price; that is an estimate.

**`status` on project-a, with this checkout at `7fe2355c` (group 4 included):**

- 932 Git calls per `status`, compact or full; only 453 are distinct. Calls by kind, with
  distinct calls in brackets: `ls-tree` 440 (149), `cat-file` 265 (148), `show` 187 (125),
  `rev-parse` 23 (18), `log` 11 (7), `merge-base` 5, `branch` 1. At review it was 1,053,
  and 348 before the deliverable change.
- Most repeated: the deliverable index is looked up on each phase branch for every read
  there. Each lookup is `ls-tree <branch> -- docs docs/deliverables.md` with
  `cat-file -e <branch>:docs/deliverables.md`: 56, 32 and 27 times on phases 1 to 3. Symlink
  prefix checks by ref: phase 1 198, phase 2 119, phase 3 109, `main` 6, `HEAD` 2.
- 3.36 to 3.44 s over three runs. Of that, the host's usage hook takes 2.45 s and Git
  0.88 s. The hook runs on `--compact` too, whose output then drops `usage`.
- Compact is 2,366 bytes (F3's figure): `deliverable` 527, `deliverables` 591 (one legacy
  deliverable, carried twice with nine paths each), `current_wave` 428, `spec` 314. Full
  status is 90,861 bytes.
- A full tree listing of a project-a ref has 322 to 656 entries (34 to 71 KB) and takes under
  0.01 s.

**Bookkeeping-only turns on project-a (for S3).** A turn is one orchestrator response. It is
bookkeeping-only when every tool call in it is one of these:

- `<check>` `status`, `temp`, `mark`, `budget`, `stage` or `lock`;
- `git commit` (with its `add`);
- a record written through the shell (a here-document);
- the page (`ArtifactData`, or the ToolSearch that loads it).

Plain shell parts (`cd`, variable setup, `echo`) are ignored. Data: the 32 run sessions,
with the owner's adoption session of 2026-11-19 left out as in S13.

- 3,345 orchestrator turns, $653. Bookkeeping-only: 385 turns (11.5%), 11.5% of context
  tokens, $85.6 (13.1%). That splits into re-reads $26.6, cache writes $38.9 and output
  $20.0.
- Turns containing each call (a turn can contain several): `temp` 128 ($24.1), `status`
  126 ($35.3), records 120 ($30.4), page 100 ($16.1), commit 94 ($18.3), `budget` 89
  ($15.9), `mark` 46 ($9.1), `lock` 23 ($2.6), `stage` 11 ($3.0).
- Runs of bookkeeping-only turns: 264 single turns, 46 runs of 2, 8 of 3, 1 of 5. Merging
  each run into one turn removes 66 turns: $8.2, of which re-reads are $3.7.
- Page-only turns: 61, mostly an `ArtifactData` `set` alone (56). The rule since v1.3
  (`stage-common.md` → "Progress page") already says the write goes with the next calls.
  47 of these turns were in two Fable 5.1 sessions of 2026-11-07 to 09 (intake, and the
  long phase 1 build), costing $7.6. The 30 later sessions had 14, costing $1.7. Counting
  the turns where a plain shell call sits beside the page call gives 71; the $7.4 asked in
  A4 was the 37 of those not already in a run.
- Gate-record text the session retyped from its context: about $3 (S13: gate records
  $5.1, 59% already in the context).
- The 2026-11-14 figure ("bookkeeping-only turns were 29% of its context use", phase 1
  build) has no recorded definition. These figures use the definition above.

**Suites before any change:** common 148 pass; Claude 103 pass; Codex 290 run, 2 failures
and 56 errors. The Codex failures wait on its adaptation to the earlier groups' handover
notes.

## The design

All code is in `common/scripts/amc_check.py`. No procedure, template, charter or
`claude/` file changes.

1. **Git reads once per `status`** (piece 1 F2, piece 2 F7).
   - `_git_run` (line 134) gets a read cache that is on only while one `project_status`
     call runs. The same `(repo, argv, text)` returns the same result, so the host's `git`
     hook runs once per distinct call. A small context manager turns the cache on and
     clears it on every exit, an error included. A nested use keeps the outer cache.
     `project_status` (line 1377) runs its body inside it.
   - `Source` (line 863) gets `_tree()`: one `ls-tree -r -z --full-tree <ref>` through
     `_git_run`, giving each committed path's mode. `_path` refuses a path that is a
     symlink (mode 120000), or that has a symlink parent, in that listing, with today's
     message. `exists` answers from the listing instead of `cat-file -e`, and `list`
     instead of `ls-tree -r --name-only`. Working-tree reads (ref `None`) are unchanged.
   - Outside `status`, nothing is cached and call counts stay as today: each use makes one
     listing where it made one `ls-tree`. So a command that commits and then reads
     (`Lifecycle` reads `HEAD` right after its commits, `amc_context.py:486`) can never
     read a cached answer from before the commit.
   - F7's lookups (the policy record, its `git log` calls) hit the cache: once per ref.
   - Expected on project-a: about 5 listings, about 125 file reads and about 35 other calls.
     That is under 200, none repeated (from 932 now; 348 before the deliverable change).
2. **The compact form** (piece 1 F3), `compact_status` (line 1429).
   - `deliverable` becomes `{id, title}`. Today it is the whole context: layout, base,
     index hash, slug, nine paths, run root, indexed.
   - `deliverables` becomes one `{id, title, complete}` per deliverable. Today each entry
     is the whole context plus `complete` and `active`.
   - The handoff path comes from the status passed in
     (`status['deliverable']['paths']['handoff']`) instead of resolving the context again.
   - Every other field is unchanged. The full status, which the page reads, keeps both
     blocks whole.
   - Record paths keep coming from `<check> context`, as `session.md` → "Setup" and both
     editions' project `AGENTS.md` templates already say.
   - Expected on project-a: 2,366 bytes down to about 1,400. That is about 400 fewer tokens per
     compact read, at S13's 2.4 characters per token (an estimate).
3. **Compact skips the usage hook.** `project_status(root, activity="", usage=True)`, and
   `cmd_status` passes `usage=not args.compact`. Compact never carried `usage`. Expected on
   project-a: compact `status` goes from about 3.4 s to under 1 s.
4. **Records.**
   - `docs/supporting/claude-usage-feedback/changes.md`:
     - S3 gets the measured figures and A4 and A5: not pursued.
     - S13 gets A3: the part S3 would have taken is not pursued, and the rest goes to the
       map.
   - The map (outside the repo):
     - Group 8 is updated.
     - A new item is added: S13's remaining shell text (builders' Python edits, files
       written with cat, command text), not planned.

## Codex's side

- **What its edition reads from compact status.** It runs `status --compact` (its
  `status` skill, its project template, its README) for `active_phase`, `next` and the
  current delivery. All three are kept. `<deliverable-root>` comes from `context` there
  too. No Codex test reads compact's deliverable blocks (`codex/tests`: none found).
- **Its `git` hook** (`codex/scripts/amc_host.py:19`) gets fewer calls and one new form,
  `ls-tree -r -z --full-tree <ref>`, which is among its allowed reads.
- **Its archive refusal.** That refusal stops `show` and `cat-file` on `:archive` paths.
  Common never reads `archive/`, and `exists` stops calling `cat-file`.
- **Result:** nothing for Codex to adapt is expected, so there is no handover note. The
  lap request asks Codex to confirm, and to report anything it finds as a finding.
- **Its suite** must keep the same failing set as the baseline above, compared by test id.

## Tests (common)

- T1 (F2, F7): a project with an adopted policy, a phase branch holding a plan, briefs and
  at least two reviewed subjects. Record the Git calls `status` makes, through a counting
  `git` hook as `HostHooks` uses (`test_amc_check.py:1048`). No call is repeated, and there
  is at most one tree listing per ref.
- T2: a committed symlink on a phase branch still refuses with "Committed deliverable path
  is a symlink" (no test covers it today).
- T3 (F3): with two deliverables (`test_deliverables.py:162`'s fixture), compact
  `deliverable` is exactly `{id, title}` and each `deliverables` row is exactly
  `{id, title, complete}`. The full status keeps the whole blocks.
- T4: a host whose `usage_status` records its calls. Compact `status` does not call it;
  full `status` does.
- The existing compact and status tests (`test_amc_check.py:601`, `test_deliverables.py:162`,
  `test_readiness.py` `UnsettledStatus`) pass unchanged.

## Verification

- All three suites. Common and Claude pass. Codex shows the same failing set as the
  baseline, compared by test id. Under `AGENTS.md`, a `common/` change lands only when
  every suite passes, so this change lands with the branch once Codex's adaptation to the
  earlier groups makes its suite pass. It must add nothing to that adaptation.
- The project-a probe is read-only, with its outputs in `~/Projects/amc-probes/status-group-8/`,
  deleted after. Run before and after the change: Git calls (total and distinct), time over
  three runs, and compact bytes. The full status JSON must be identical before and after,
  apart from `generated_at` and the live readings in `usage.windows`. Compact may differ
  only in `deliverable` and `deliverables`. project-a's `git status --porcelain` is empty before
  and after.

## Steps, one commit each, made only when you ask

0. Save this plan as `docs/supporting/status-and-bookkeeping/plan.md` and the request as
   `docs/supporting/status-and-bookkeeping/review/plan-lap-1-request.md`. The request uses
   group 15's form:
   - what to read, with line numbers;
   - what to judge: the account, designs 1 to 3, the scope claim, Codex's side, the tests,
     the choices, the open items;
   - classing under `release-readiness-v1`;
   - at most 10 findings;
   - an explicit question: does the Codex edition read anything compact drops, or rely on
     `cat-file -e` refusing?

   Make design 4's records. Queue the lap: it runs at your word, after Codex's reset
   (2026-11-21 10:22 UTC) and after group 4's lap 4, with the host file's "Review lap"
   line and outputs in `~/Projects/amc-probes/status-lap/` (deleted after). Stop.
1. Design 1 with T1 and T2; the common suite.
2. Designs 2 and 3 with T3 and T4; the common suite.
3. The three suites, the project-a probe, its figures added to this plan's record, and the
   request for Codex's implementation lap 1, which runs at your word.

Commit messages name the plan path and step.

## Cost

- **This planning session** (Opus 5.5, per million: re-read $0.20, 1-hour cache write $8,
  output $20, the rates groups 11 and 15 used):
  - Estimated $5 to $8 in chat at its 34th response ($2.07 then).
  - Measured at its 60th response, project-a measurements included: 8,689,398 tokens, $4.42.
    That is re-reads 8,445,411 ($1.69), newly cached 178,762 ($1.43), output 65,111
    ($1.30) and uncached input 114.
  - Expected at the end of step 0: $6 to $8. Measured through step 0 (71 responses):
    11,360,223 tokens, $5.94. That is re-reads 11,040,312 ($2.21), newly cached 222,340
    ($1.78) and output 97,437 ($1.95); the last few calls (memory) are not in the figure.
    No subagent ran.
- **Codex's plan lap 1:** estimated 0.5M to 1.0M tokens, 2 to 5 minutes. Group 15's laps
  took 881,173 and 410,604 tokens, group 11's 845,474 and 479,967. Each lap moved Codex's
  week by 0 or 1 point. Queued.
- **Steps 1 to 3:** one fresh session, with about 40 changed lines, four tests, three runs
  of each suite (Codex's takes about 2 minutes) and the project-a probe. Estimated 2M to 4M
  tokens, $3 to $6.
- **Codex's implementation lap:** about 0.5M to 1M tokens.

## Choices of this session inside the plan

1. The read cache covers one `project_status` call, not every command. `status` is what F2
   and F7 measured. Commands that commit keep today's calls, and so do Codex's host
   commands, which commit through their own Git function. So no stale read is possible.
2. One tree listing per ref answers the symlink check, `exists` and `list` (F2's "check
   once"). Caching today's per-prefix calls instead would still leave about 300 distinct
   calls on project-a.
3. Design 3 comes from the measurement, not from the findings: 2.45 s of 3.4 s went on
   usage that compact drops.
4. Compact `deliverable` keeps `id` and `title`, because the Codex edition's texts say
   compact shows the current delivery.
5. No subagent was used for the design: Codex's lap is the independent check.
6. No handover note, because nothing was found for Codex to adapt. The request asks it to
   confirm.

## Not verified, and open

- Group 4's lap 4 may change the code this plan builds on (see Context).
- How fast the Codex edition's `usage_status` is: not measured. Design 3 skips it for
  compact on both hosts.
- The Fable 5.1 rates in the bookkeeping figures are an estimate (see "What was measured").
- The figures for design 1 to 3's expected results are estimates until step 3's probe.
