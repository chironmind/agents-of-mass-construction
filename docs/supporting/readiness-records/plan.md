---
type: plan
summary: The readiness records as one change (group 4 of the map of open work) - split reviews, the proof files and the shared receipt check go; the triage row shrinks and gains `accepted` and `fixed`; `review-admit` checks the lap number and, past the limit, the maintainer's recorded answer; `status` reports an unsettled subject and carries on; 16 known-issues lines go; Codex adapts by handover file. Revised after Codex's review laps 1 and 2 (not ready, six blocking findings in all, each fixed here) and found ready at lap 3; steps 1 to 7 and both charter wordings approved by the maintainer on 2026-11-18; not implemented yet.
status: approved
---

# The readiness records, as one change (map group 4)

"You" is the maintainer. Step 0 (save this plan, Codex's plan review) was approved in plan
mode on 2026-11-18. Revised the same day after Codex's three review laps: every blocking
finding and, at your choice, five of the six minor ones are fixed here; each fix is marked
with its finding's ID (`review/plan-lap-1.md` to `plan-lap-3.md` and their triage files).
Lap 3 found the plan ready, and you then approved steps 1 to 7 and the two wordings under
"Charter" as proposed. Nothing described under "The design" has been made: the steps run
in a fresh session.

## Context

Group 4 of the map of open work, step 3 of "Order of the work" in
`docs/supporting/codex-work-review/findings.md`, findings F1, F3, F4 and F9 of piece 2,
and your answers D4 and D5 there.

Codex's readiness work left four things that are heavier than what you asked for:

- **Split reviews** (F9): 349 lines, used by no project.
- **Proof files** (F1): removing a fixed issue's line needs `.resolutions.json`, a checks
  file and a work record; no command writes any of them.
- **`status` fails outright** (F1) in three ordinary states under the policy: one `FAIL`
  line, no stage, no next step.
- **The triage row** (F3) has 13 fields checked for presence only, while your own
  acceptance recorded with `<check> decision` does not open the gate.

Group 3 moved two more things here (`docs/supporting/lap-past-limit/codex-handover.md`):
the shared receipt check for a lap past the limit, and the Codex edition's
`extra-lap-<k>.json`. And you decided on 2026-11-17 that the 14 known-issues lines about
the removed reviewer route go once the proof rule is gone
(`docs/supporting/reviewer-route-removal/plan.md`).

Outcome: one change on `codex/deliverable-plan` that removes about 500 lines of shared
code and about 170 lines of reference text, with Codex adapting its edition from a
handover file on the same branch before the merge (`AGENTS.md`).

## What is true today

Read at `6870f1d9`.

- `review_admission` (`common/scripts/amc_check.py:1546`), for a subject with no declared
  split, checks only the form of the subject name and that the lap is a whole number of 1
  or more. Group 3's own test admits `--lap 6` on a subject with no laps at all
  (`common/tests/test_amc_check.py:1088`).
- Saved records. AMC's repo holds 29 triage files with 13-field rows and one
  `settlements.json` (two `fixed` rows, in
  `docs/supporting/review-readiness/reviews/readiness-implementation-lap-1/`). On
  2026-11-18 `project-a` and `project-p` hold no triage, settlement, split,
  resolution or receipt file, and no saved lap in any of the three carries
  `authorizations` or `split`.
- The Claude edition's scripts call none of the code removed here. The Codex edition's
  call it in seven places (listed under "Codex's side").
- `common/CHARTER.md` and both addenda do not mention split reviews, settlements,
  resolutions or the receipt. One sentence of RULE-36 collides with the smaller row.
- `amc_readiness.py` and the split code depend on each other: `_checked_resolution` calls
  `_split_requirements` and `_split_file_bytes`; `_split_settlements` calls `effective`.
- How answers are recorded in `project-a`, read on 2026-11-18. Six lap files hold
  a decision section, each headed with a date, `## User decision (2026-11-09)`, with prose
  under it and no `**Asked:**` or `**Answer:**` line. Two subjects went past five laps.
  `phase-1/wave-24/check-parity-coverage` has such a section in laps 5, 6 and 7.
  `phase-2/plan` does not: the answer that allowed its lap 6 is a decision record named
  under `## Outcome` in lap 5. Under answer A1 that lap would be refused until the answer
  is written into lap 5; you kept A1 knowing this (interview 2, question 3).

## The design

### 1. The triage row (`common/scripts/amc_readiness.py`, `triage`)

The file keeps its shape: `actor`, `policy`, `review` (or `source`), `findings`.

| Field | When |
|---|---|
| `id`, `severity`, `disposition`, `origin` | every row |
| `reason` | only when `severity` differs from the reviewer's |
| `issue`, `location` | `deferred` and `accepted` rows: the two parts of the known-issues line |
| `decision` | `accepted` and `fixed` rows: the path of the committed record that holds your answer |
| `fix_commit` | `fixed` rows: a commit in the project's history |
| `quote` | rows of a checker or worker triage, as today |

- `disposition` is `blocking`, `deferred`, `accepted` or `fixed`.
- `blocking` keeps BLOCKING; `deferred` needs MINOR and not `confirmed regression`: both
  as today.
- `accepted`: any severity (RULE-12: you may accept a blocker). `decision` is a record
  `<check> decision` writes: committed, under `docs/supporting/` or a deliverable's
  supporting folder, with a nonempty `**Answer:**`. Its known-issues line ends
  `decision: <the triage's path>`, exactly like a deferred row's, so the linked record
  gives the finding's ID, its disposition and its review, and names your answer's record
  (L1-7).
- `fixed`: `fix_commit` and `decision`. Reported in `not_re_reviewed` as fixed in place.
  No known-issues line. It counts only for the review its triage binds: once a later lap
  is the subject's last, the row no longer applies and the finding is open again until a
  fresh triage (L1-3). `deferred` and `accepted` rows carry forward as today.
- `known_issue`, which the `issues` check calls for each new line, looks at a row's
  disposition before reading its `issue` and `location`, and takes a `deferred` or an
  `accepted` row as the line's provenance (L1-2, L1-7). A small `blocking` or `fixed` row
  has neither field and must not break it.
- The older fields (`original_severity`, `requirement`, `trigger`, `impact`, `evidence`,
  `recovery`, and `reason`, `issue`, `location` on any row) are allowed and not checked,
  so the 29 saved files keep validating. Any other key is refused.

### 2. Proofs go (`amc_readiness.py`)

- `_checked_resolution` and `_retired` (`.resolutions.json`) are deleted.
- A `deferred` or `accepted` row whose line is in the list: as today.
- Line absent, but Git history of `docs/KNOWN-ISSUES.md` shows it was there
  (`git log -S` on its issue and location, within the history of the revision being
  read): the finding is reported in `resolved_findings` with the commit that removed the
  line. No other proof. A line reworded without its row is reported the same way; that is
  finding L1-6, deferred.
- Line never in the list: an error naming the finding, as today. Under `status` that
  becomes "unsettled" (part 5).
- A saved `settlements.json` is still read: an `accepted` row counts as accepted, a `fixed`
  row whose `review_sha256` matches counts as not re-reviewed. Their proof files are no
  longer re-checked. Nothing writes a new one and the reference no longer describes it.

### 3. The gate (`effective`)

- F4: nothing open means complete, whatever the reviewer's verdict.
- F1 (b): a triage still names the adoption record, but its hash is no longer compared.

### 4. Split reviews and the receipt go (`common/scripts/amc_check.py`)

- Deleted: `SPLIT_ROOT`, `_split_child_laps`, `_split_declarations`, `_split_file_bytes`,
  `_split_requirements`, `_split_source_revision`, `_split_checked_fix`,
  `_split_settlements`, `_split_status`, `_review_decision`, `review_limit`; the split
  branches of `cmd_review`, `_reviews`, `_phase` and `_stage`.
- Renamed: `_split_review_hash` becomes `_review_hash` (triage still binds a review by it).
- `validate_review_scope`: the `split` branch and the `selection` branch go, and a lap is
  no longer compared with the scope's `limit`. `authorizations`, `split` and
  `source_revision` stay allowed keys that are not checked, so a saved lap carrying them
  still validates.
- `review_admission` (answer A1): k must be one more than the highest lap file committed
  for the subject; when k is past `review_laps` from the project's settings, the committed
  lap k-1 must hold your recorded answer. That is a section after the lap's final
  `## Open findings` whose heading is `## User decision`, alone or followed by a date in
  brackets as project-a writes it, with text under it. A decision pasted into the lap's prompt
  comes before that point and does not count (L1-4). It returns `subject`, `lap`, `limit`
  and the deliverable. `cmd_review` calls it before recording, as today, so a committed lap
  can no longer be overwritten.
- One pattern for an appendix heading (L2-1): `## Outcome` or `## User decision`, alone or
  followed by text in brackets. The three places that read an appendix use it:
  `review_admission` (your answer); `_immutable_review_data` (`:604-608`: what a lap with
  `selection` metadata may carry after the reviewer's bytes); `_review_hash`
  (`:1168-1174`: where the reviewer's part ends). Today the last two know the two exact
  headings only, so a dated answer would pass admission and then stop the Codex edition
  from reading that lap, and a dated section appended after a triage would change the hash
  the triage binds. Any other heading after the reviewer's part is still refused. The hash
  computed for a saved lap that already has a dated appendix does change, because that
  appendix was counted into it until now: project-a's
  `phase-1/wave-24/check-parity-coverage/lap-5.md` is one (L3-2). No saved record binds
  such a hash. Checked on 2026-11-18: none of AMC's 22 saved review triages binds a
  review with an appendix heading of either kind, the review bound by AMC's one
  `settlements.json` has none, and the two live projects hold no triage and no
  settlement.

### 5. `status` reports and carries on (`_reviews`, `compact_status`)

- A subject whose readiness check raises is reported with `gate_complete: false` and
  `unsettled: <the reason>`; `status` exits 0 with every other field.
- The stage is held at that subject's stage, with its command, as for any incomplete gate.
- The adoption record itself failing to read (an uncommitted edit, a malformed block) is
  caught in both places that read it, `_reviews` and `project_status`: `review_policy`
  carries `unsettled: <the reason>`, every reviewed subject is reported unsettled with it,
  and the gates stay closed (L1-5). A missing record still means legacy, with no error.
- `--compact` gains `unsettled: [{subject, reason}]` when there is one.
- `claude/templates/progress.html`: the review line shows the reason (one line).

## Files

| File | Change |
|---|---|
| `common/scripts/amc_readiness.py` | parts 1 to 3 |
| `common/scripts/amc_check.py` | parts 4 and 5 |
| `common/reference/readiness.md` | "Committed triage records" rewritten for the row; "Settle accepted or locally checked non-split findings" (43 lines) and "Resolve an owner-scheduled deferred issue" (18 lines) replaced by a short section on `accepted`, `fixed` and removing a line |
| `common/reference/stage-common.md` | "Review partitions" removed (110 lines); "Review lap" opening says what `review-admit` checks; steps 6 and 8 lose their split and settlement sentences; one sentence under "Known issues" follows RULE-36 |
| `common/CHARTER.md`, `common/GLOSSARY.md` | your wording, below |
| `common/tests/test_readiness.py`, `common/tests/test_amc_check.py` | below |
| `claude/templates/progress.html` | one line |
| `docs/KNOWN-ISSUES.md` | 16 lines out at step 6, and with them this plan's own "Readiness records L2-2", "L3-1" and "L3-2" lines; "Readiness records L1-6" stays |
| `docs/supporting/readiness-records/` | this plan, `review/`, `codex-handover.md` |

Read and expected to stay as they are: `claude/reference/host-claude.md` ("Review lap"),
`claude/AGENTS.md`, `common/templates/` (the review templates belong to the next group,
"One policy"). Nothing under `codex/` is edited.

## Charter

Rests on, with no edit:

- **RULE-12**: five laps by default; "At the lap limit, present the remaining blockers and
  concrete choices once; no automatic extra lap or reset" (A1); "A blocker may be
  explicitly accepted by the owner"; "The owner alone schedules that work" and "disclose
  any subsequent locally checked correction as not re-reviewed" (the `fixed` row).
- **RULE-36**: "Resolving it removes the active entry while retaining its history";
  "Existing accepted records retain their meaning" (old rows, the saved settlement).
- **RULE-1, RULE-18**: your answer, word for word, in a committed record.
- **RULE-25**: Codex reviews this plan before you approve it.

Yours to edit (I apply exactly what you approve):

1. `common/CHARTER.md`, RULE-36.
   - Now: "Its linked record includes the stable finding id, trigger, consequence,
     evidence, recovery or its uncertainty, and disposition."
   - Proposed: "Its linked record gives the stable finding id and the disposition, and
     names the review or report that holds the finding's own text."
2. `common/GLOSSARY.md`, "known issue".
   - Now: "Its linked record distinguishes policy deferral from individual owner
     acceptance and retains stable ID, trigger, impact, evidence and recovery uncertainty."
   - Proposed: "Its linked record distinguishes policy deferral from individual owner
     acceptance, gives the stable ID and names the review or report that holds the
     finding's text."

No addendum changes: neither `claude/CHARTER.md` nor `codex/CHARTER.md` mentions any of
this.

## Tests

Removed: class `ReviewPartitions` (`test_amc_check.py`, about 385 lines), class
`SplitReadiness` and the proof tests of `ResolutionLifecycle` (`test_readiness.py`). Any
test in them that covers something still there (a policy gate holding the stage, legacy
status unchanged) is kept and moved.

Added to `common/tests/test_readiness.py`:

- a small row defers a minor finding;
- a saved 13-field row still validates;
- a reason is needed only when the severity changes;
- an acceptance recorded by `<check> decision` counts (the command is run in the test);
- a `fixed` row needs the commit and the answer, and is reported as not re-reviewed;
- a later lap that reports the finding NOT RESOLVED reopens it: the earlier `fixed` row no
  longer counts (L1-3);
- through `issue_provenance`: a triage mixing small `blocking`, `fixed`, `deferred` and
  `accepted` rows passes for its deferred and accepted lines, and so does a saved 13-field
  triage (L1-2, L1-7);
- a line removed by a later commit needs no proof; a `.resolutions.json` is ignored;
- a deferral never listed is not settled;
- editing the adoption record leaves earlier triage valid;
- nothing open completes the gate whatever the verdict;
- a saved `settlements.json` still counts.

Added to `common/tests/test_amc_check.py`:

- `LapPastTheLimit`, rewritten: lap 6 is refused without the answer and admitted with it;
  a decision pasted into lap 5's prompt does not admit lap 6 (L1-4); a dated heading is
  accepted; a lap that is not the next one is refused; a committed lap is not overwritten;
  lap 6 is recorded with no receipt file.
- Dated appendix headings (L2-1): after a dated answer in lap 5, lap 6 is admitted and
  recorded; `_immutable_review_data` with `selection` metadata accepts a dated heading and
  still refuses any other; a triage's bound hash is the same before and after a dated
  `## Outcome` is appended.
- A saved scope that carries `authorizations` still validates (Codex's L1-1 on group 3).
- A scope whose lap is past its limit validates.
- `status` exits 0 and reports `unsettled` with the reason in F1's three states, holds the
  stage there, and `--compact` carries it.
- An uncommitted edit to the adoption record: `status` exits 0 in both forms, reports it,
  and keeps the gates closed (L1-5).

## Steps, one commit each

Each step is one signed commit, made only when you ask; nothing is pushed. Common and
Claude suites (18 s each) pass after every step. The Codex suite (180 s) is run twice:
before step 1 (290 expected) and after step 4.

0. **Save and review the plan.** This plan and the request file. Codex's plan lap 1, past
   the usage gate on answer A4, with the line in `claude/reference/host-claude.md`: done,
   not ready. The plan revised; Codex's plan lap 2, past the gate on your answer in
   interview 2. Record and triage each lap. Then your approval of steps 1 to 7 and the two
   wordings.
1. **The row.** Part 1 and part 3, their tests, "Committed triage records".
2. **The proofs.** Part 2, its tests, the two `readiness.md` sections. The one test outside
   `ReviewPartitions` that borrows its `owner` helper (`test_readiness.py:185`) is
   rewritten here for the saved-settlement read, so nothing outside the class uses it when
   the class goes (L1-1).
3. **Split reviews, `review-admit` and the receipt, together** (L1-1). Part 4 whole: the
   deletions, `review_admission`, `review_limit`, `validate_review_scope`;
   `ReviewPartitions` out with any surviving test moved first; "Review partitions" out and
   the "Review lap" sentences. One commit, because `review_admission` calls
   `_split_declarations` and cannot outlive it by a step.
4. **`status`.** Part 5, its tests, the progress page line.
5. **Charter and glossary**, as you approve them, with the "Known issues" sentence.
6. **Known-issues list.** The 14 route lines (RC2-A1 to A6, the two RC2 transport lines,
   RC2-DOC-1, RC2 docs L1-1, P5, P5 implementation I1-2, RC integration Claude L1-1 and
   L1-2) and "Route removal L2-1" and "L2-2". With them the three lines "Readiness records
   L2-2", "L3-1" and "L3-2": findings of this plan's own laps that are already fixed here.
   "Readiness records L1-6" stays: it is deferred, not fixed.
7. **Handover note to Codex and the request for Codex's review of the change.**

After that, not this session's to start: Codex's session on the note (you start it), then
Codex's review of the change (asked first, with the reading), then closing the records.

The order follows the dependency between the two scripts: the row is additive (step 1);
the proofs must go (step 2) before the split code they call can go (step 3).

## Codex's side, by handover file

`docs/supporting/readiness-records/codex-handover.md` will list, with line numbers checked
at step 7:

- **Calls to shared code that is gone or changed:** `codex/scripts/amc_review.py:675`
  (`_split_declarations`), `:677`, `:687`, `:784`, `:792` (`review_admission`, its
  `review_scope` and `previous` keys), `:690` (`review_limit`), `:714` (writes
  `authorizations`); `codex/scripts/amc_review_session.py:240` (`review_admission`).
- **Readers of a split in its own code** (L1-8): `codex/scripts/amc_review_session.py:188`
  and `:435` (the session key hashes `scope.get('split')`), `:328-332` (a child's first
  lap and its owned findings); `codex/scripts/amc_preflight.py:39` (the pending-scope
  comparison that sets `source_revision` aside). The note separates the split behaviour
  that goes from the session identity of saved records, which must stay readable.
- **Its reference:** `codex/reference/host-codex.md:272-277` (partitions), `:304-312` (the
  receipt).
- **Its tests:** the split tests in `codex/tests/test_iteration.py`,
  `codex/tests/test_review_policy.py:246` (the receipt),
  `codex/tests/test_review_readiness.py:33` (`_split_review_hash`, renamed); and (L1-8)
  `codex/tests/test_review_budget.py:291` and `:400`, which load the shared
  `ReviewPartitions` class this change deletes, and
  `codex/tests/test_review_sessions.py:220`.
- **Saved laps stay readable:** the shared test is added here; a Codex test for
  `prior_lap` and `verify_lap` is its own.
- **The new row and the new `review-admit`**, and the list of Codex tests failing after
  step 4.

**Consequence:** from step 3 until Codex adapts, the Codex suite fails and the Codex
edition cannot run a review lap from this checkout. `project-p` should run no lap on this
branch in between.

## Cost

Rates are the ones recorded on 2026-11-17, not looked up again. The Fable-week and
all-models percentages in the task were blank.

| Step | Cost |
|---|---|
| Planning, measured | 26 calls, 2.94M tokens: 2.76M re-read, 0.14M newly cached, 36k output. About $4.20, about 1.6 points of the Fable week |
| Step 0, Codex lap 1 | Estimate 1.0M to 1.3M Codex tokens. Measured: 1,546,425 (1,403,264 cached, 13,601 output), 6 min 57 s; the gate read 94% before and after |
| Step 0, Codex lap 2 | Estimate 1.2M to 1.6M Codex tokens. Measured: 1,286,864 (1,157,504 cached, 10,794 output), 4 min 50 s; the gate read 94% before and 95% after |
| Step 0, Codex lap 3 | A narrow lap: estimate 0.5M to 0.9M Codex tokens. Measured: 463,972 (376,960 cached, 7,338 output), 3 min 4 s; the gate read 95% before and after |
| Step 0, the Claude session | Measured after lap 3: 64 calls, 12.97M tokens (12.30M re-read, 0.52M newly cached, 153k output), about $17 at the recorded rates |
| Steps 1 to 7, Claude | Not measured for a change this size. Estimate $15 to $35, about 6 to 13 points of the Fable week. Step 1 is measured from the transcript and reported before step 2 |
| Codex's session and its review of the change | Codex's own; after its reset; the review estimated like lap 1 |

## Verification

- The three suites, as `AGENTS.md` runs them.
- AMC's own records, before and after step 6 (L2-2), by the kind of record behind each
  removed line:
  - Five review triages stand behind 7 of the 16 lines (the two RC2 transport lines, RC2
    docs L1-1, RC integration Claude L1-1 and L1-2, Route removal L2-1 and L2-2). For
    each, `readiness --review <the review it binds> --triage <it>` keeps `gate_complete`,
    with those findings moving from deferred to resolved.
  - Two checker-style triages (`amc-issue-triage`) stand behind 7 lines:
    `claude-reviewer-continuity/resumption-2026-11-15/author-triage.md` (RC2-A1 to A6) and
    `qualification-doc-triage.md` beside it (RC2-DOC-1). For each, `readiness --triage <it>`
    lists them under `resolved_findings`.
  - Two lines cannot be shown through `readiness` (L3-1). P5's line links
    `docs/supporting/deliverables-claude/plan.md`, which has no triage block. P5
    implementation I1-2 has a review triage, but the review it binds,
    `docs/supporting/deliverables-claude/review/implementation-lap-1.md`, has no
    `## Open findings` section, so `readiness` cannot read it. Both removals are checked in
    the list's Git history only.
  - `issues --base main` fails no line of this change. It does not pass as a whole:
    measured at `66a630e2`, right after step 0's commit, it fails four older lines. Two
    are P5 (line 38) and P5 implementation I1-2 (line 40), which step 6 removes. Two stay
    and are outside this change: RC3-LOCAL-2 (line 8, whose record
    `docs/supporting/codex-usage-feedback/reviewer-continuity/rc3/offline-triage.md` has
    no triage block) and the Phone note (line 39, linked to
    `docs/supporting/claude-usage-feedback/interview.md`, not a decisions folder). After
    step 6 those two are the only failures expected.
- Both live projects, read-only: `status` on `project-a` and on `project-p`
  gives the same output before and after, apart from `generated_at`; `review-admit` on a
  project-a subject with laps admits its next lap and refuses any other.
- Codex's review of the change.

## Choices of this session inside the plan

Shown to you in plan mode as "say if any is wrong"; none was objected to at step 0's
approval. They are under Codex's review.

1. **`fixed` covers a blocking finding too**, fixed on your answer after you stop reviews
   or at the limit. That is what the settlement's `fixed` row did; without it nothing
   records that case. A2 was asked about minor findings only.
2. **The adoption record's hash is no longer compared** (F1 b). Otherwise one edit to that
   record unsettles every triaged subject at once.
3. **A saved `settlements.json` is read without re-checking its proofs.** The other way is
   to keep about 150 lines of split code to re-check one file in AMC's own history.
4. **Two more known-issues lines describe what this change fixes or removes:**
   "Implementation L1-3" (uncommitted readiness records interrupt `status`) and
   "Implementation L1-5" (checker-only split corrections). Both stay unless you say they
   go with the 16.
5. **The progress page line** is in scope as part of "`status` reports".

## Review and approval state

**The task, 2026-11-18, the limits word for word.** "Use no subagents while planning. My
Fable week is at __% and my all-models week at __% until 21 November 07:00. Say what a
step costs before it spends tokens." (The two percentages arrived blank.) "Codex is at 94%
of its week until 21 November 10:22 UTC and the usage gate prints stop. Ask me first
whether this plan's Codex review waits for the reset, and run no Codex lap without asking.
For sizing: group 3's two laps cost 0.6M and 0.3M tokens; group 1's cost 1.3M and 1.2M."
"Never edit codex/. Commit only when I ask."

Two things the task said to settle with you and not assume: what `review-admit` should
check after this change, and whether the smaller row should record a minor finding fixed
in place. They are the first two questions below.

**Interview, 2026-11-18, word for word.**

- A1. Question: "After split reviews go, what should `review-admit` check? Today, for a
  subject with no split, it checks only that the subject name is well formed and the lap
  is a whole number of 1 or more: `--lap 6` on a subject with no laps at all is admitted."
  - "Lap number, answer past limit (Recommended)": "Lap k is admitted only when k is one
    more than the subject's highest committed lap file. Past `review_laps`, lap k-1 must
    also hold a `## User decision` section: your recorded answer, no other file. About 10
    lines, the same for both editions. It cannot tell "one more lap" from "accept it"; it
    only sees that you answered."
  - "Lap number only": "Lap k must be one more than the highest committed lap file. The
    limit stays an instruction in step 6 of "Review lap", as on `main`: no code refuses a
    lap past it. Codex's edition decides for itself whether to look for your answer."
  - "As it is today": "Name and number format only. `review-admit` stays as a command both
    editions call, but checks nothing about earlier laps or the limit."
  - Answer: "Lap number, answer past limit (Recommended)".
- A2. Question: "Should the smaller triage row be able to record a minor finding fixed in
  place? Today a row is `blocking` or `deferred` only, so group 3's L1-1 (fixed in the
  plan at your choice) has no row, and `readiness` lists it as open until a later lap
  reports it resolved."
  - "`fixed` row with your answer (Recommended)": "A third disposition, `fixed`: the row
    names the fix commit and the record that holds your answer. It settles the finding, is
    reported as fixed and not re-reviewed, and needs no known-issues line. RULE-12 stands
    as written, because you still schedule the fix."
  - "`fixed` row, commit only": "The same without naming your answer. Simpler, but RULE-12
    says only you schedule work on a minor finding, so that sentence would need your edit
    to let the orchestrator fix one by itself."
  - "No new row: list, then remove": "The finding gets a known-issues line, and the commit
    that fixes it removes the line, which after this change needs no proof. No new
    disposition; two edits to the list for a fix made the same day."
  - "Leave it as prose": "As today: the triage says it in words, and the lap shows the
    finding as open until another lap."
  - Answer: "`fixed` row with your answer (Recommended)".
- A3. Question: "How far should the triage row shrink from its 13 fields? RULE-36 says a
  known issue's linked record "includes the stable finding id, trigger, consequence,
  evidence, recovery or its uncertainty, and disposition", and the glossary's "known
  issue" entry says the same."
  - "Shrink fully, edit RULE-36 (Recommended)": "Row: id, severity, disposition, origin; a
    reason only when the severity differs from the reviewer's; issue and location only
    when the row has a known-issues line. Trigger, impact and evidence stay in the
    reviewer's finding, which the triage already binds by path and hash. You edit one
    sentence of RULE-36 and one glossary entry; I propose the wording in the plan. Old
    13-field rows stay readable."
  - "Keep RULE-36's fields": "The row also keeps trigger, impact, evidence and recovery: 8
    to 10 fields instead of 13. No charter edit, but most of the writing that finding F3
    objected to remains."
  - Answer: "Shrink fully, edit RULE-36 (Recommended)".
- A4. Question: "Codex is at 94% of its week until 21 November 10:22 UTC and its usage
  gate prints stop (ceiling 95%). Does Codex's review of this plan wait for the reset? I
  estimate the plan lap at 1.0M to 1.3M tokens, about one point of its week: this plan is
  nearer group 1's size (1.3M) than group 3's (0.6M)."
  - "Run the plan lap now (Recommended)": "One lap past the gate: 94% to about 95%. On your
    approval I can then implement while Codex's week resets; Codex adapts its edition and
    reviews the change after 21 November. Worth it only if your Claude week has room to
    implement before 21 November 07:00: the two percentages in your message were blank."
  - "Wait for the reset": "I save the plan and the review request and run nothing. The lap
    runs on or after 21 November 10:22 UTC and implementation waits for it. Until then
    only the planning of other groups can go on."
  - Answer: "Run the plan lap now (Recommended)".

**Step 0, 2026-11-18.** Question: the plan above, shown in plan mode's approval dialog,
which said "Approving this dialog approves step 0 only." Answer: approved.

**Codex's review lap 1, 2026-11-18** (`review/plan-lap-1.md`, triage in
`review/plan-lap-1-triage.md`): **not ready**, five BLOCKING and three MINOR findings.
All eight were checked against the code and confirmed. The five blocking ones are fixed
in this plan, as the policy requires:

| # | Finding | Fix, and where |
|---|---|---|
| L1-1 | Step 3 deleted `_split_declarations` while `review_admission` called it until step 4; one retained test borrowed a helper from the deleted class | Steps 3 and 4 are one step; step 2 rewrites that test |
| L1-2 | `known_issue` reads `issue` and `location` before the disposition, so a small `blocking` row breaks `issues` | Part 1, `known_issue`; a test through `issue_provenance` |
| L1-3 | A `fixed` row would carry forward past a later NOT RESOLVED | Part 1, `fixed` counts only for the review its triage binds; a test |
| L1-4 | A `## User decision` pasted into a lap's prompt would pass as the answer | Part 4, only a section after the final `## Open findings` counts; a test |
| L1-5 | An uncommitted edit to the adoption record still ends `status` in `FAIL` | Part 5, the policy read is caught in both places; a test |

**Interview 2, 2026-11-18, word for word.**

- Question: "Codex's plan lap 1 found three MINOR findings besides the five blocking ones
  I am fixing in the plan. Which minor ones should I also fix in the plan now? Any left
  unticked gets a known-issues line and no fix, as the policy says." (More than one could
  be ticked.)
  - "L1-7: line links the triage (Recommended)": "Now: an accepted finding's known-issues
    line would link the `<check> decision` record, which holds your question and answer
    but not the finding's ID or its review. Suggested and recommended: the line links the
    triage, like a deferred one, and the triage row names your answer's record. Same
    number of files, and the RULE-36 wording I proposed stays true."
  - "L1-8: complete Codex's list (Recommended)": "Now: the plan's list of what Codex adapts
    misses four places in its scripts and three tests that read a split. Suggested and
    recommended: add them to the plan and to the handover note. No code involved."
  - "L1-6: a reworded line": "Now: a known-issues line reworded without its triage row
    would be reported as resolved, because its old wording is in the history and no longer
    in the list. Suggested: match lines by provenance too. I recommend deferring it:
    nothing sure identifies a reworded line, and the finding stays allowed either way."
  - Answer: "L1-7: line links the triage (Recommended)" and "L1-8: complete Codex's list
    (Recommended)". So L1-7 and L1-8 are fixed in this plan (part 1; "Codex's side") and
    L1-6 is deferred under the policy.
- Question: "Who checks the five blocking fixes, and when? Lap 1 cost 1.55M Codex tokens
  (1.40M of them cached) in 6 min 57 s, and the usage gate still reads 94% (ceiling 95%,
  reset 21 November 10:22 UTC)."
  - "Lap 2 reviews the change (Recommended)": "As in groups 1 and 3: no second plan lap.
    You approve the revised plan, I implement, and Codex's lap on the change after its
    reset checks the five fixes in the code. Each fix has its own test in the plan. Saves
    about 1.5M Codex tokens now; a flaw in a fix would be found after it is built."
  - "Second plan lap now": "One more lap past the gate before you approve: about 1.2M to
    1.6M tokens, 94% to about 95%. The fixes are checked on paper first."
  - "Second plan lap after the reset": "The same lap on or after 21 November 10:22 UTC.
    Implementation waits for it."
  - Answer: "Second plan lap now".
- Question: "project-a went past five laps on two subjects. For one (phase 2 plan, lap 6) your
  answer was saved as a decision record and noted under `## Outcome` in lap 5; lap 5 has
  no `## User decision` section. Under your answer A1, `review-admit` would have refused
  that lap until the answer was written into lap 5. Keep A1 as answered?"
  - "Keep A1 as answered (Recommended)": "Your answer has to be written under
    `## User decision` in the lap file before the next lap, which step 6 of "Review lap"
    already asks. The check accepts the dated heading project-a uses
    (`## User decision (2026-11-09)`) and plain prose under it."
  - "Also accept a named decision record": "The check also admits the lap when lap k-1's
    `## Outcome` names a file in a decisions folder. It covers the phase 2 case as it was
    recorded, with a little more code and a looser sign of your answer."
  - Answer: "Keep A1 as answered (Recommended)".

**Codex's review lap 2, 2026-11-18** (`review/plan-lap-2.md`, triage in
`review/plan-lap-2-triage.md`): **not ready**. Of lap 1's eight findings, seven are
RESOLVED and L1-6 is NOT RESOLVED with its standing deferral. Two new findings, both
checked and confirmed:

| # | Finding | Disposition |
|---|---|---|
| L2-1, BLOCKING | A dated heading such as `## User decision (2026-11-09)` would pass admission, but `_immutable_review_data` refuses it for a lap with `selection` metadata and `_split_review_hash` does not recognise it as the start of the appendix | Fixed here: part 4, one pattern for the three readers; tests |
| L2-2, MINOR | The verification expected `readiness --review` to show all 16 removed lines as resolved; 7 belong to two checker-style triages and P5 links a plan with no block | Fixed here at your choice: "Verification" |

**Interview 3, 2026-11-18, word for word.**

- Question: "Codex's plan lap 2 found one new BLOCKING finding, L2-1, which I have fixed
  in the plan: the places that read a lap's appendix did not agree on a dated heading such
  as `## User decision (2026-11-09)`. Who reviews that fix, and when? Lap 2 cost 1.29M
  Codex tokens in 4 min 50 s, and the usage gate now reads 95%, its ceiling."
  - "The review of the change (Recommended)": "No third plan lap. You approve steps 1 to 7,
    and Codex's review of the change after its reset checks the fix in the code, with the
    three tests the plan names. I checked AMC's 22 saved review triages: none binds a
    review with such a heading, so no saved hash changes."
  - "Third plan lap now": "A narrow lap, as RULE-12 says from lap 3: the one blocking fix
    and its diff only. Estimate 0.5M to 0.9M tokens, not measured for a narrow plan lap:
    95% to about 96%, past the gate's ceiling."
  - "Third plan lap after the reset": "The same narrow lap on or after 21 November 10:22
    UTC. Implementation waits for it."
  - Answer: "Third plan lap now".
- Question: "Lap 2 also found one new MINOR finding, L2-2: the plan's verification says
  `readiness --review` will show all 16 removed known-issues lines as resolved, but 7 of
  them belong to two checker-style triage records and one (P5) links a plan with no triage
  block. What should happen to L2-2?"
  - "Fix it in the plan (Recommended)": "I correct the verification list: `--review` for
    the review triages, `--triage` for the two checker-style ones, Git history for P5.
    Today's triage row cannot say "minor, fixed", so, as with group 1's two route-removal
    findings, it gets a known-issues line saying it was fixed, and that line goes at step 6
    with the other 16."
  - "Defer it": "A known-issues line and no fix, as the policy says by default. The plan's
    verification list stays as it is and I work around it at step 6."
  - Answer: "Fix it in the plan (Recommended)".

**Codex's review lap 3, 2026-11-18** (`review/plan-lap-3.md`, triage in
`review/plan-lap-3-triage.md`), a narrow lap on the fix to L2-1: **ready**. L2-1 is
RESOLVED. L1-6 is NOT RESOLVED with its standing deferral. L2-2 is NOT RESOLVED, and with
it two new MINOR findings, both checked and confirmed:

| # | Finding | Disposition |
|---|---|---|
| L2-2 with L3-1 | The corrected verification still sent "P5 implementation I1-2" to `readiness --review`; the review that triage binds has no `## Open findings` section | Fixed here at your choice: "Verification", five review triages and two lines checked in Git history |
| L3-2 | "No saved hash changes" was too broad: a saved lap with a dated appendix computes a different hash afterwards, though no saved record binds one | Fixed here at your choice: part 4, the L2-1 bullet |

**Interview 4, 2026-11-18, word for word.**

- Question: "Lap 3's verdict is ready. It leaves two minor matters, both about sentences
  in the plan: (a) L2-2 with L3-1: the verification list still sends "P5 implementation
  I1-2" to `readiness --review`, which cannot read its review file; (b) L3-2: "no saved
  hash changes" should say that project-a's dated legacy laps will compute a different hash
  while no saved triage binds one. Fix both in the plan?"
  - "Fix both in the plan (Recommended)": "Two sentences corrected, no further lap. As with
    L2-2, today's triage row cannot say "minor, fixed", so L3-1 and L3-2 each get a
    known-issues line saying it is fixed, and step 6 removes those lines with the others."
  - "Defer both": "Known-issues lines and no fix, as the policy says by default. The two
    sentences stay as they are and I work around the list at step 6."
  - Answer: "Fix both in the plan (Recommended)".
- Question: "Codex's review of the plan ended at lap 3 with "ready" and no blocking
  finding open. Do you approve steps 1 to 7 of
  `docs/supporting/readiness-records/plan.md` and the two wordings it proposes (one
  sentence of RULE-36 and the glossary's "known issue" entry)?"
  - "Approve, wordings as proposed": "Steps 1 to 7 go ahead. RULE-36 becomes: "Its linked
    record gives the stable finding id and the disposition, and names the review or report
    that holds the finding's own text." The glossary entry follows it. One signed commit
    per step, made when you ask."
  - "Approve the steps, I reword": "Steps 1 to 4 and 6 to 7 go ahead. You give me the
    RULE-36 sentence and the glossary entry in your words before step 5."
  - "Not yet": "Nothing is implemented. You read the plan first, or tell me what to
    change."
  - Answer: "Approve, wordings as proposed".
- Question: "Step 0's records are not committed: the plan, three review requests, three
  lap files, their triages, and the new lines in `docs/KNOWN-ISSUES.md`. Commit them now?"
  - "Commit now (Recommended)": "One signed commit on `codex/deliverable-plan`, not pushed.
    `readiness` and `issues` read only committed records, so I run both on the triage and
    the new lines right after, and fix and report anything they refuse."
  - "Not yet": "The files stay in the working tree. The triage block and the new lines
    stay checked by script only."
  - Answer: "Commit now (Recommended)".
- Question: "If you approve the steps: where should the implementation run? This session
  now re-reads about 320k tokens on every call and has cost about $17 so far (about 6.5
  points of the Fable week at the rates recorded on 2026-11-17)."
  - "A fresh session (Recommended)": "I finish the records here and give you a prompt to
    paste. The new session reads the plan from the repo, measures step 1 and reports
    before step 2."
  - "Here, now": "I start step 1 in this session, measure it and report before step 2.
    Every call carries this session's 320k tokens."
  - Answer: "A fresh session (Recommended)".

**State.** Step 0 is done and committed, not pushed. Steps 1 to 7 are approved and not
started. The two findings fixed after lap 3 (L2-2 with L3-1, and L3-2) are minor and have
not been read by Codex since; its review of the change is where they are next seen.
