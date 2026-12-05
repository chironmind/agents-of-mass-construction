---
type: supporting
summary: The maintainer's review of what Codex did on branch codex/deliverable-plan - the shared code and the Claude-edition code written by Claude sessions that Codex ran - piece by piece, with what was run to check it and a keep, simplify or remove recommendation for each part.
status: in-progress
---

# Review of Codex's work

Asked for by the maintainer on 2026-11-16: "we need to review everything it did before we
do any of our own implementation feedback. By everything I mean everything on the shared
code and when it ran it's own Claude session." Run by the Claude session working with the
maintainer, in that session. Nothing is changed by this review.

## Scope and method

- **Reviewed commit:** `c6a6959d` on `codex/deliverable-plan`, against `main` (`f035770d`).
  Codex is stopped there.
- **In scope:** `common/` (28 files, 3,926 lines added) and the Claude-edition code written
  by Claude sessions that Codex ran (15 files, 3,047 lines added, `main..be63dbb8`), with
  the verdicts those sessions gave. Neither is treated as settled.
- **Out of scope, by the maintainer's answer:** `codex/`.
- **Two questions per part:** is it correct, and is it something the maintainer asked for.
  "Asked for" is measured against the maintainer's own words in
  `docs/supporting/codex-usage-feedback/proposal.md` ("Maintainer feedback, verbatim") and
  `interview.md`. A part the approved plan added on its own is marked "plan only".
- **Recommendation per part:** keep, simplify or remove.
- **Checks are run, not read**, wherever a command can show the answer: on throwaway
  projects under `~/Projects/amc-probes/` (deleted afterwards) and, read-only, on
  `~/Projects/project-a` (confirmed untouched after each run).

The pieces, in order:

| # | Piece | State |
|---|---|---|
| 1 | Shared deliverable code | done, below |
| 2 | Shared review machinery (readiness policy, split reviews, review admission) | done, below |
| 3 | Claude edition: the Codex-reviewer route written by Codex-run Claude sessions | done, below |
| 4 | Charter, glossary and the remaining shared and Claude wording | done, below |
| 5 | The verdicts the Codex-run Claude sessions gave (R3, RI, RC, R7), against 1 to 4 | done, below, with the closing section |

## For the session that continues

The maintainer chose a fresh Claude session per piece (2026-11-16: "Let's do fresh sessions
then"), because a long session re-reads itself on every step. One session does one piece,
adds its section to this file, updates the table above and reports to the maintainer.

**Rules for every piece**

- Review only. The one file a session writes is this one. No commit unless the maintainer
  asks. Never edit `codex/`, `common/` or `claude/` here.
- Do the piece yourself, in the session. No subagents, no Codex, no other launched agent.
- Temporary projects go under `~/Projects/amc-probes/` (never `/tmp`), with
  `TMPDIR=$HOME/Projects/amc-probes PYTHONDONTWRITEBYTECODE=1`, and the folder is deleted
  before the report.
- `~/Projects/project-a` may be read and have read-only commands run against it
  (`status`, `context`, `deliverables`, `readiness`). Take `git status --porcelain` and
  `git rev-parse HEAD` before and after, and say in the report that it is untouched.
- Prefer running a command to reading about it. To compare with the code before Codex's
  work: `git archive main common claude | tar -x -C ~/Projects/amc-probes/main`, then run
  that copy's `common/scripts/amc_check.py --host <that copy>/claude` beside the current one.
- For each part say: whether the maintainer asked for it (their own words, or "plan
  only"), whether it is correct and how that was checked, and keep, simplify or remove.
  Number findings within the piece. Say what was not checked.
- Do not read the Codex-run sessions' verdicts on a piece before reviewing it. Piece 5
  compares them afterwards.
- End the section with the measured cost: sum `message.usage` once per `message.id` over
  the `assistant` rows of the session's own transcript, the newest `.jsonl` under
  `~/.claude/projects/-home-user-Projects-amc/`.

**Piece 2: shared review machinery**

- Code: `common/scripts/amc_readiness.py`, `common/scripts/amc_review_policy.py`, and in
  `common/scripts/amc_check.py` everything the diff adds outside piece 1: `cmd_readiness`,
  `review_readiness`, the immutable-review and review-scope and review-session validators,
  `review_location`, `supporting_path`, the `_split_*` family, `review_admission`,
  `cmd_review_admit`, the split gate inside `_stage`, the review filter inside `_phase`,
  and `status.review_policy`. Read with `git diff main..c6a6959d -- common/scripts`.
- Instructions and templates: `common/reference/readiness.md` (new),
  `common/reference/stage-common.md`, `common/templates/review-*.md`,
  `common/templates/known-issues.md`, and the review-policy question that
  `common/reference/stages/intake.md` now asks every project.
- Tests: `common/tests/test_readiness.py`, `test_amc_check.py`, `test_common_layer.py`.
- What the maintainer asked for: feedback item 3 in `proposal.md` (a review refused for
  exceeding one million tokens); `interview.md` I3 (a same-vendor reviewer when the other
  is out of tokens); the review stop recorded in `owner-review-stop.json` ("It's also ok to
  have known issues open, we don't have to fix every single thing"); and the adoption in
  `docs/supporting/review-policy.md`.
- Seen in passing during piece 1, unverified: project-a's `status` reports
  `review_policy: {"policy": "legacy", "adopted": false}`; the validator needs a
  `## Open findings` heading in a review.

**Piece 3: the Codex-reviewer route in the Claude edition**

- Subject: `git diff main..be63dbb8 -- claude` (15 files; `amc_codex_review.py` 1,283
  lines, `amc_codex_rpc.py` 190, `test_codex_review.py` 1,150, and smaller edits to
  `amc_host.py`, `host-claude.md`, the agents, `AGENTS.md`, the addendum and templates).
  The authoring commits are `8d0fbf55`, `42fdc224`, `89c6d3cf`, `f08d6db7`, `6898c6bd`,
  `632c9c9f` and `f7e6c6cb`.
- Not in scope: `be63dbb8..c6a6959d -- claude`. That is the repeated-deliverables adapter,
  written by the maintainer's own Claude session and reviewed once by Codex
  (`docs/supporting/deliverables-claude/`). It changed the reviewer script, so read the
  script as it was at `be63dbb8` for this piece.
- What the maintainer asked for: the same sources as piece 2, plus
  `docs/supporting/codex-usage-feedback/reviewer-continuity/plan.md` and
  `docs/supporting/claude-reviewer-continuity/` for what the plan added.
- Carried from piece 1: whether withdrawing unfinished work by a committed decision
  (`deliverable-resolve`) is worth keeping.
- Carried from piece 2: confirm from the Claude side that a lap past the limit is refused
  without an `extra-lap-<k>.json` receipt that no Claude instruction describes (piece 2 F2,
  `admit` in `amc_codex_review.py`); and whether "No fallback reviewer"
  (`host-claude.md:101`) was the maintainer's choice, given I3 (piece 2 F10).
- The shared checker bound to `--host claude` refuses `review` ("new Claude-edition Codex
  laps come from codex-review"). To run the shared code alone, bind it to
  `common/tests/fixture_host`.
- Known and open, to confirm or dismiss rather than rediscover: the two items in
  `docs/supporting/codex-usage-feedback/resumption-2026-11-16/claude-review-handover.md`,
  and RC2-A1 to RC2-A6 in `docs/KNOWN-ISSUES.md`.

**Piece 4: charter, glossary and the remaining wording**

- `common/CHARTER.md`, `claude/CHARTER.md`, `common/GLOSSARY.md`, `claude/GLOSSARY.md`,
  the stage files piece 1 did not read (`plan.md`, `briefs.md`, `build.md`, `merge.md`),
  `common/reference/settings.md` and the remaining templates.
- Only the maintainer changes the charter and the addenda. Check that each changed line
  traces to a patch the maintainer approved: `protected-wording-decision.md` (patch SHA256
  `dd4b209fd331beb8b4174ae70e4bcca77d274fd179aa96883e3dc71bd1cfe3d4`), the review-readiness
  charter amendment and the continuity addendum. Report any line that does not.

**Piece 5: the verdicts**

- R3, RI, RC-integration and R7 under `docs/supporting/codex-usage-feedback/reviews/`,
  summarised in `resumption-2026-11-16/review-progress.md` and `delivery-closeout.md`.
  R4 and R6 reviewed `codex/` and are out of scope.
- For each: did it find what pieces 1 to 4 found, what did it defer and on what ground,
  and does "effective ready" hold. Then one closing section: what to keep, simplify and
  remove across the whole, in the order it should be done.

## Piece 1: shared deliverable code

**What the maintainer asked for** (the fourth feedback item): "we need to allow multiple
intakes and specs and see them as per deliverable rather than for the project once", with
"I focus on one deliverable at a time".

**Files read in full:** `common/scripts/amc_context.py` (518 lines, new); the deliverable
parts of `common/scripts/amc_check.py` (`Source`, the context and status functions, `stage`,
`mark`, `lock`, `approve`, `decision`, the five new commands); the changes to
`common/reference/session.md`, `stages/intake.md` and `stages/spec.md`. The 19 tests in
`common/tests/test_deliverables.py` were listed and run, not read line by line.

### Verdict

It does what was asked, and an existing project is unaffected. About 200 of the 518 new
lines are recovery machinery that the plan added on its own, and a plain failure showed
what that costs the user. Nothing found here loses or corrupts records.

### What was run

| Check | Result |
|---|---|
| Shared suite | 149 of 149 pass |
| New project, first intake | Creates `docs/deliverables/d0001-<slug>/` with the spec path and the intake record inside it |
| Second deliverable while the first is unfinished | Refused: "The current deliverable is unfinished; resume it or revise its scope" |
| Project with `docs/spec.md` (the project-a layout), unfinished | Next intake refused |
| The same project once finished | Stays `d0001` where it is; the next intake creates `docs/deliverables/d0002-<slug>/`; the old spec is not moved |
| The intake record the start command writes | Passes the `frontmatter` check |
| project-a, old checker against new, `status` and `status --compact` | Every existing field identical; six fields added |
| project-a on its phase branch, the new guard before `lock`, `mark`, `approve` | Passes; the stage marker is unchanged (`stage plan phase 4`) |
| A start whose commit fails (a pre-commit hook refusing) | See F1 |
| A repository with no commits | See F4 |

### Parts and recommendations

| Part | Asked for | Correct | Recommendation |
|---|---|---|---|
| The index `docs/deliverables.md`, the path resolver, `context` and `deliverables` | Yes | Yes | Keep |
| `deliverable-start` | Yes | Yes | Keep the command |
| The start journal, `deliverable-recover`, abandon, and the decision record each needs | Plan only | Works | Simplify (F1) |
| "A finished deliverable is never reopened" (`approve` refuses its spec) | Yes | Yes | Keep. A finished project can no longer be extended by revising its spec; new work goes through intake |
| The check that a stale branch cannot write into a newer deliverable, on every `lock`, `mark`, `approve` and `decision` | Plan only | Yes, bar F4 | Keep |
| The host hook that reports unfinished work before a start | Partly: one at a time needs it | Yes | Keep |
| Withdrawing unfinished work by a committed decision (`deliverable-resolve`) | Plan only | Yes | Decide in piece 3, with the Claude side of it |
| A symlink check on every committed file read | Plan only | Yes | Simplify (F2) |
| Six new `status` fields | Partly | Yes | Simplify the compact form (F3) |
| Shared instructions (`session.md`, `intake.md`, `spec.md`) | Yes | Paths complete bar F6 | Keep; tidy (F5, F6) |

### Findings

- **F1. A start that is interrupted needs a ceremony to continue.** Plan only. When the
  commit inside `deliverable-start` fails for an ordinary reason (shown with a refusing
  pre-commit hook; a signing failure would do the same), four files are left staged and a
  journal is left under `.git/amc-deliverable-starts/`. Running the start again is refused:
  "A start needs recovery". Continuing takes a question to the user, a decision record
  under `docs/supporting/project-decisions/` holding a hand-written JSON block that the
  `decision` command does not produce, a commit of that record, then `deliverable-recover`.
  The path was followed to the end and works. The same machinery also adds
  `start_blockers` to `status`, a panel on the Claude progress page and a step in the demo
  restart. **Suggested:** running the start again finishes or undoes an interrupted start
  by itself, since the files are small, known and listed in the journal.
- **F2. One `status` makes three times the Git calls.** On project-a: 348 calls before, 1,053
  now; 2.84 s before, 3.95 s now (three runs each, within 0.06 s of each other). The main
  cause is `Source._path` (`amc_check.py:954`), which runs `git ls-tree` on every committed
  read to look for a symlink, and `Source.context`, which re-reads the index on every use.
  **Suggested:** check once per command.
- **F3. Compact status more than doubled.** On project-a: 1,117 bytes before, 2,366 now. The
  active deliverable is carried twice (`deliverable` and inside `deliverables`), and every
  earlier deliverable brings its full path map, so it grows with each one. The orchestrator
  reads this output many times in a run. **Suggested:** the compact form carries each
  deliverable's ID, title and whether it is complete.
- **F4. `lock take` fails on a repository with no commits.** The old checker printed `ok`;
  the new one prints "FAIL Cannot inspect deliverable index history"
  (`validate_deliverable_history`, `amc_check.py:1022`). `mark`, `approve` and `decision`
  share the guard. No stage reaches it today: intake takes no lock, and later stages run
  after intake's commits. Minor.
- **F5. `deliverable-start` refuses while the caller holds the stage lock**, with "Project
  run lock is held; resume or recover its owner first", which reads as another run's lock.
  `intake.md` step 4 tells the orchestrator to release and retake its own lock around the
  start. The Claude intake takes no lock, so it is not hit there. Minor; wording.
- **F6. Small leftovers.** `common/reference/settings.md:72` still names `docs/spec.md`.
  `REVIEW_ROOT` and `SPLIT_ROOT` (`amc_check.py:1098`) are defined and never used.
- **F7. A deliverable started by mistake cannot be dropped.** Not a defect: the approved
  plan left abandonment out (decision D1). Its ID, slug and folder name are fixed once the
  start commits, so a change of idea revises the scope inside a folder named for the old
  one. For the maintainer to decide whether that matters.

### Not checked in this piece

- A full live run through the stages: only the commands were run.
- The tests' assertions line by line.
- The intake's new review-policy question: it belongs to piece 2.

### Cost of this piece

Measured from this session's transcript (`claude-fable-5-2`), from the start of the piece
(2026-11-16 23:31 UTC) to this write-up: 20 model calls, 4,596,452 tokens. Of those,
4,497,092 are cached re-reads of the conversation (about 225,000 per call, because the
session was already long), 70,382 newly cached and 28,936 written. The final report to the
maintainer is one more call and is not counted.

## Piece 2: shared review machinery

**What the maintainer asked for**, in their own words:

- Feedback item 3: "in project-p the Claude review was refused because the request exceed
  1M tokens."
- I3: "we should also allow the orchestrator to review from the same vendor, because claude
  is running low on tokens and we need a way to carry on doing work when one of them is out
  of tokens".
- The review stop and the direction of 2026-11-15
  (`docs/supporting/review-readiness/owner-direction.md`): "It's also ok to have known
  issues open, we don't have to fix every single thing"; "Everything is going to be
  recorded, but only what is stopping us from being able to go live is going to be fixed.
  Everything else should be recorded and the user can decided when (if) they're going to
  fix it"; "I'm not ok if we're breaking the code by making a change". Adopted for AMC
  itself with "Approved" (`docs/supporting/review-policy.md`).
- Keeping one reviewer session across laps: "Let's do that", to Codex's suggestion
  (`docs/supporting/claude-reviewer-continuity/plan.md:99`).

**Files read in full:** `common/scripts/amc_readiness.py` (284 lines, new),
`amc_review_policy.py` (40, new), everything `git diff main..c6a6959d` adds to
`amc_check.py` outside piece 1, `common/reference/readiness.md` (195, new), the diff of
`stage-common.md` (551 to 669 lines), the three review templates, the known-issues
template, the intake's policy question, `common/tests/test_readiness.py` (21 tests) and
the fixtures of the split tests in `test_amc_check.py`. The other tests were listed and
run, not read line by line.

### Verdict

The centre of what was asked for is there and works: a project that has not adopted the
policy has its reviews recorded and reported exactly as before, and in a project that has,
a recorded minor finding lets the work go on with no fix and no extra lap. Around that
centre the records are heavy and brittle. Under the adopted policy `status` stops working
altogether in three ordinary states (F1), and the owner's own acceptance is harder to
record than the orchestrator overruling the reviewer (F3). Three things reach project-a as it
stands today, without adoption: a lap past the limit is now refused with no instruction
for allowing it (F2), the legacy review steps shrank to one paragraph (F5), and the review
prompts changed (F6). The 349 lines for split reviews have never been used by any project
on this machine (F9). Nothing found here loses or corrupts records.

Sizes of the new review code: split reviews 349 lines; helpers shared by splits and
readiness 82; lap limit and extra-lap receipts 73; reviewer-session validator 52; review
byte-binding 21; `amc_readiness.py` 284; `amc_review_policy.py` 40.

### project-a's own numbers

From the 123 lap files committed on project-a's branch (66 review subjects):

- 87 findings were raised: 77 labelled BLOCKING, 10 MINOR.
- Of the 57 follow-up laps, 38 followed a lap with a blocker open and 5 followed a lap with
  only minor findings open.
- 62 subjects ended "ready" with nothing open; 4 ended with findings still listed and
  settled in prose; none ended with nothing open and a verdict other than "ready".
- Two subjects went past the five-lap limit by the owner's choice: 7 laps
  (`phase-1/wave-24/check-parity-coverage`) and 6 (`phase-2/plan`).

So on project-a's history, not fixing minor findings would have saved at most 5 of 57 follow-up
laps. The saving the maintainer wants comes from the narrower meaning of BLOCKING (a few
lines in each review template) and from the orchestrator's triage, not from the records
built around them.

### What was run

Shared code was run bound to `common/tests/fixture_host`, old checker beside new.

| Check | Result |
|---|---|
| Shared suite | 149 of 149 pass, 18.6 s |
| project-a `readiness` | `{"policy": "legacy", "adopted": false}`, as piece 1 saw |
| project-a lap files with the `## Open findings` heading the validator needs | 123 of 123; the note from piece 1 is dismissed |
| The same lap recorded by the old and new checker, no adoption | Lap files identical byte for byte; stage and review block unchanged |
| project-a `issues --base main`, old and new | Both `ok` |
| project-a `issues` with a base from before its list existed | Old `ok`; new fails on 5 lines (F8) |
| One project-a `status`, Git calls by caller | 1,053 (348 before); 150 of them ask whether a policy or a split exists (F7) |
| Adopted project, one minor finding | Stage held at `spec` until the triage and the known-issues line are committed; then effective `ready`, stage `plan` |
| Adopted: triage committed before its line; adoption record reworded; a fixed issue's line removed | `status` fails in all three (F1) |
| Adopted: last lap with nothing open and verdict "ready with edits" | Never completes (F4) |
| Adopted: owner accepts a blocker, recorded with `## User decision`, `<check> decision` and a known-issues line | `issues` passes; the gate stays closed (F3) |
| Adopted: orchestrator's triage calls the same blocker MINOR, one-letter explanations | The gate opens (F3) |
| A lap past the limit | Refused without a hand-written `extra-lap-<k>.json` (F2) |
| Fallback selection, six cases by hand | As `settings.md` describes |
| Split declarations in any project under `~/Projects` | 0 |

project-a was untouched: `git status --porcelain` empty and HEAD `55a12a39` on `amc/phase-4`
before and after. `~/Projects/amc-probes/` is deleted.

### Parts and recommendations

| Part | Asked for | Correct | Recommendation |
|---|---|---|---|
| The policy: adoption record, `readiness` command, narrower BLOCKING in the templates, one triage pass, deferral into known issues | Yes | Centre works; F1, F4 | Keep; fix F1 and F4 |
| The triage record: 13 required text fields per finding, bound to two hashes | Plan only: "recorded" asks for a record, not this form | Checks form only (F3) | Simplify |
| Settlement records for an owner's acceptance or a locally checked fix (`settlements.json`, decision and work records, checks file) | Plan only | Passes its tests; F3 | Simplify |
| Proof needed to remove a fixed issue's line (`.resolutions.json`) | Plan only | Passes its tests; F1 | Remove |
| The legacy path kept beside the policy | Plan only | Checker yes; instructions thinned (F5) | Maintainer decides (F5) |
| Intake's review-policy question | Yes: "not just for writing code here, but for code that uses AMC" | Asked at intake only (F5) | Keep; also offer it to a project past intake |
| Lap limit enforced by `extra-lap-<k>.json` receipts | Plan only | Refuses; nothing says how to allow (F2) | Simplify |
| Split reviews and `review-admit` | Plan only: the plan's answer to feedback item 3 | Passes its 20 or so tests; not run by hand | Remove the split family (F9) |
| Fallback selection (`amc_review_policy.py`, `review_fallback`) | Yes (I3) | Yes | Keep; not connected in the Claude edition (F10) |
| Reviewer-session validator, selection receipts, review byte-binding | Continuity yes; the rest plan only | Not exercised: only Codex-edition metadata reaches them | Leave as they are |
| Templates: continued-session paragraph, longer `problem` | Plan only | Changes prompts without adoption (F6) | Keep the BLOCKING definition; simplify the rest |
| `status.review_policy`, effective verdict in status, stage held until the gate completes | Plan only | Yes without adoption; F1 with it | Keep; F7 |

### Findings

- **F1. Under the adopted policy, `status` fails outright in three ordinary states.** Each
  prints one `FAIL` line and exits 1, with `--compact` too, so there is no stage, no next
  step and no progress page until it is repaired:
  (a) a triage committed before its known-issues line, which is the order "Known issues"
  gives ("Commit the provenance first, then the line");
  (b) the adoption record edited after any triage exists, because every triage binds the
  record's SHA-256;
  (c) a deferred issue fixed later and its line removed, as the list's own text says,
  without a `.resolutions.json`, a checks file hashing every file in scope and a work
  record holding a nine-field JSON block. No command writes any of the three.
  **Suggested:** `status` reports the subject as unsettled with the reason and carries on;
  removing a line needs no proof beyond the commit that fixed it.
- **F2. A lap past the limit is refused, and nothing says how to allow it.** Plan only.
  On `main` no code refused one: the owner's "one more lap" in the lap file was enough, and
  project-a used it twice. Now `review_limit` (`amc_check.py:612`) needs `extra-lap-<k>.json`
  with seven exact fields, among them the byte length and SHA-256 of the previous lap file
  up to the decision. Its format is written down only in `codex/reference/host-codex.md`;
  `stage-common.md` says "its subject-specific receipt" and the Claude host file says
  nothing. The Claude review route calls it and stops with "beyond ... review limit". This
  applies without adoption, so it reaches project-a. **Suggested:** the owner's recorded answer
  in the lap file allows the lap, or one command writes the receipt.
- **F3. The owner's acceptance is harder to record than the orchestrator overruling the
  reviewer.** An acceptance recorded the usual way (`## User decision`, a `<check>
  decision` record and a known-issues line that passes `issues`) leaves the gate closed
  and the stage held. It also needs `settlements.json` and a decision record in a form
  `<check> decision` does not write (question and answer on adjacent lines, then a fenced
  JSON block). A triage whose six explanation fields each hold one letter defers a finding
  the reviewer called BLOCKING and opens the gate, with no owner answer. That the
  orchestrator may reclassify is what the maintainer was told. But the 13 fields are
  checked for presence only, and "a confirmed regression cannot be deferred" tests a word
  the orchestrator writes itself. **Suggested:** a triage row holds the ID, severity,
  disposition, origin, and a reason when the severity changes; an acceptance recorded by
  `<check> decision` counts.
- **F4. A last lap with nothing open and a verdict other than "ready" never completes.**
  Effective readiness reads "not ready", the stage is held, and no record clears it, an
  empty triage included; only another lap does. Without adoption the same two laps move on
  to `plan`. It did not happen in project-a's 66 subjects. Minor. **Suggested:** nothing open and
  no follow-up due means complete.
- **F5. Without adoption, the review steps are now one paragraph.** Not run: it needs a
  live stage. "Review lap" steps 4 to 8 and "Known issues" in `stage-common.md` were
  rewritten for the policy. About 75 lines went: the minor fix, the question at the limit
  with its three options, the outcome's wording, the commit messages, how a candidate issue
  is decided. A project without adoption gets 12 lines in `readiness.md` → "Legacy projects
  before adoption" instead, while steps 4, 7 and 8 still tell it to triage and to run
  `readiness --review`, which there refuses a triage and reports `gate_complete: false`
  for any listed finding. Only intake offers adoption, so project-a, in phase 4, stays on this
  path until its next deliverable. **For the maintainer to decide:** have project-a adopt now and
  let the legacy path go, or keep legacy and restore its steps in a file of their own.
  Recommended: offer adoption at the next session of any project without a choice, and
  drop the double path.
- **F6. Review prompts changed for every project.** Each template nearly doubled
  (`review-document` 2,305 to 4,347 bytes, the others alike). Without adoption the reviewer
  is still told to state workflow, trigger, impact, evidence, reason and origin in each
  `problem` (before: "one or two sentences"), reads both policies' rules, and from lap 3
  "nothing else" became "and the named affected-boundary evidence". The effect on a
  reviewer's reply was not measured. **Suggested:** fill in one policy's paragraph, not
  both.
- **F7. 150 Git calls per `status` to learn there is no policy and no split.** On project-a the
  policy is looked up once per review subject (122 calls) and split declarations once per
  phase (28). The answer cannot change within one command. Part of piece 1 F2.
  **Suggested:** look once.
- **F8. The known-issues check treats the old template's sentences as new content.** It
  lets through lines that match the current template, and the template's wording changed.
  On project-a with a base from before its list existed, the old checker says `ok` and the new
  one fails five lines of the old template. project-a is not hit today, because its list is on
  `main`. A project that created its list in a phase not yet merged would be. Minor.
- **F9. Split reviews: 349 lines, used by no project.** Plan only. It is the plan's answer
  for a review that still cannot fit after a size check; in project-p the smaller retry
  worked without one. A declaration is a ten-key JSON file with a hash per earlier lap, an
  allocation per child and an owner record repeating the whole declaration. The lookup
  runs on every `status`. `amc_readiness.py` reuses `_split_requirements` for checked
  fixes, and the Codex edition calls `review_admission`, so removal goes with F1 and F3 and
  needs the Codex side. **Recommended:** remove the family and keep `review-admit` as the
  check of lap number and limit.
- **F10. The same-vendor reviewer does not exist in the Claude edition.** Asked for in I3.
  `claude/reference/host-claude.md:101` says "No fallback reviewer", and the Claude scripts
  never call `amc_review_policy`. The shared `review_fallback` setting defaults to
  `usage-only` and `settings.md` offers it to every project; in a Claude-edition project it
  does nothing. The selection function has no test in the shared suite. For piece 3.
- **F11. Small things.** The continuity plan cites `interview.md` for "Let's do that";
  that file has no such entry. `readiness.md` binds a triage to the review's "immutable
  reviewer prefix hash", which no command prints for an unsplit review; it equals
  `sha256sum` only while the lap file has no appendix. Under adoption, full `status`
  carries every brief's review with its finding text and 13-field rows; its size was not
  measured. Correction to piece 1 F6: `REVIEW_ROOT` and `SPLIT_ROOT` are used by the tests,
  not by the script.

### Not checked in this piece

- A live stage run on either path: only the commands were run. F5 and F6 rest on reading.
- A split review by hand: its tests pass; none was declared, admitted or settled here.
- The reviewer-session validator, the selection receipts and the review byte-binding
  beyond the suite: the Claude edition's metadata does not reach them.
- The assertions of `test_amc_check.py` and `test_common_layer.py` line by line.
- The Claude edition's own use of this code (`amc_codex_review.py`): piece 3.
- The charter and glossary wording for the policy: piece 4.

### Cost of this piece

Measured from this session's transcript (`claude-fable-5-2`, a fresh session for this
piece), from its first call (2026-11-16 23:56 UTC) to this write-up: 51 model calls,
8,514,977 tokens. Of those, 8,253,540 are cached re-reads of the conversation (about
162,000 per call on average), 202,628 newly cached, 58,707 written and 102 uncached input.
Filling in this paragraph and the final report to the maintainer are two more calls and
are not counted.

A fresh session did not make the piece cheaper than piece 1 (4,596,452 tokens in 20
calls): the reading for this piece (about 1,400 lines of code diff, 735 lines of
instructions and 360 lines of tests) stays in the conversation and is re-read on each of
the 30 or so calls that ran checks afterwards.

## Piece 3: the Codex-reviewer route in the Claude edition

**What the maintainer asked for**, in their own words:

- A reviewer kept across laps (`codex-usage-feedback/reviewer-continuity/interview.md`,
  2026-11-13): "Is there a way to keep a reviewer sub agent alive until it returns ready?
  That way we only ask it to review the diff which should alleviate my concerns, right?"
  and, to Codex's proposal, "Let's do that".
- The model (`claude-reviewer-continuity/astra-model-amendment/interview.md`): "is Sol the
  right model? I've been using astra so far", then "Agreed" to Astra at `xhigh` with a
  larger window.
- I3, a same-vendor reviewer when the other vendor is out of tokens (as piece 2).
- The review stop: "we've been burning through tokens and I don't understand why" and "It
  feels like we're in an infinite loop".
- The readiness policy (as piece 2), for the wording in the agents.

What the maintainer answered to the plan this code follows: "It's fine, I've asked to stand
down, please launch the Claude session yourself", to a question that said the plan "replaces
the Claude edition's review command with isolated, tool-free fresh Codex reviews" and that
"Codex reviewer continuation and a Claude same-vendor reviewer route remain unavailable in
that edition"; "Let's double the allowance and keep going", to the choice about the
reviewer's tools; and "Ok, are we able to proceed with the rest of the changes?" before the
code was written. So the maintainer was told. None of those answers asks for what was built.

**Files read in full:** `claude/scripts/amc_codex_review.py` (1,283 lines) and
`amc_codex_rpc.py` (190) as they were at `be63dbb8`; the diff of `amc_host.py`,
`host-claude.md`, `claude/AGENTS.md`, the addendum, the glossary, the three agents and both
templates; the active plan's sections 1 to 3, 6.10, 6.11, 15 and 16
(`astra-model-amendment/lap-7/candidate.md`, 1,151 lines); the interviews, approvals and
decisions quoted above; the fake server and two tests of `test_codex_review.py`. The other
tests were listed and run, not read.

### Verdict

The code does what its plan says: its 105 tests pass, and the recorded run against the real
Codex CLI (12 threads on made-up files, 2026-11-15) passed. The plan is not what the
maintainer asked for. They asked for a reviewer kept across laps so that later laps review
only the diff; the plan's own text says "The owner's request is not met in this edition".
What was built instead replaces `main`'s one-command lap with 1,473 lines whose aim, a
reviewer that cannot touch the checkout and whose every turn is verified, is in none of the
maintainer's messages. It has never reviewed anything real: no project on this machine
holds a receipt or a lap from it. On project-a its first lap stops at `unqualified:`, and after
that it takes away what project-a's reviewers did in all 123 laps, which is open files for
themselves. Nothing found here loses or corrupts records. **Recommended:** remove the route
and go back to `main`'s lap (F1).

Sizes at `be63dbb8`: `claude/scripts/` went from 713 lines to 2,223. In the reviewer script:
the transport and its history checks 454 lines, the recording transaction 170, qualification
and the receipt 141, recovery and attempts 102, the packet 100, admission 73; the client is
190 more. The Claude suite went from 69 tests in 6 s to 105 in 74 s.

### project-a's own numbers

From the Codex session files of project-a's 123 laps, all still on this machine. Every lap ran on
`main`'s route: `gpt-6-astra` at `xhigh`, a window of 258,400, CLI 0.166.0 or 0.167.0.

- Every lap used tools: 1,658 commands in all, 13 per lap at the median, 42 at most (`nl`,
  `sed`, `cat`, `git diff`, `rg`).
- In 118 laps the reviewer opened at least one file whose path is not in its prompt (4 at
  the median).
- A lap read 171,263 bytes at the median and 679,183 at most. Its context peaked at 72,153
  tokens at the median and 216,728 at most. None was refused for size.
- 55.6M tokens in all, of which 46.5M were cached re-reads and 9.1M were not.
- 24 laps ran while another lap was running, up to four at once. A lap took 82 s at the
  median and 292 s at most.

### What was run

Throwaway projects, with the suite's fake Codex server unless "real" is said.

| Check | Result |
|---|---|
| Claude suite at `be63dbb8`; at the current commit; on `main` | 105 of 105; 137 of 137; 69 of 69 |
| A project with no receipt, as project-a is | `unqualified: no qualification receipt for this binding`; nothing launched (F4) |
| Receipt committed, then `docs/supporting/temp/` removed; a fresh clone | `unqualified: private evidence … is missing or changed`, both (F5) |
| `codex --version` one patch higher | `unqualified:` (F5) |
| The script's hash at `f08d6db7`, `be63dbb8` and now | Equal at the first two; different now, so the one real qualification no longer matches the code (F5) |
| Real CLI, schema generation only (no thread, no model call) | 0.167.2; 0.06 s; equals the qualified binding's schema hash |
| The reviewer runs one command | `FAIL boundary: tool activity: commandExecution`; the attempt is kept; a retry sends everything again (F3) |
| Lap 2 past a limit of 1, with the owner's yes in the lap file | `FAIL lap 2 is beyond doc's review limit of 1`; nothing launched (F9) |
| Recording a `codex exec` lap, `main`'s route | `FAIL new Claude-edition Codex laps come from codex-review` (F5) |
| One source file of 150 KB, 400 KB, 560 KB | 4 turns; 5 turns; `stop: the packet serializes to 608,184 bytes, over 600,000` (F7) |
| A dead attempt whose saved PID now belongs to another process | `running <attempt>`, for as long as that process lives (F13) |
| The recorded real run, `rc2-native-qualification.json` | Seven qualification threads: 312,205 tokens, 111 s. One 209,974-byte lap: 4 turns, 328,412 tokens, 31,872 of them cached (F8) |
| project-a's 123 laps put through the route's size rules | 4 refused at project-a's 0.29 tokens per byte, 7 at 0.51 (F7) |

project-a was untouched: `git status --porcelain` empty and HEAD `55a12a39` on `amc/phase-4`
before and after; only its committed lap files were read. `~/Projects/amc-probes/` is
deleted. Nothing was written to `~/.codex` or to the reviewer folder under `~/.local/share/amc`.

### Parts and recommendations

| Part | Asked for | Correct | Recommendation |
|---|---|---|---|
| A reviewer kept across laps | Yes: "Let's do that" | Not built: "Fresh only" (F1) | Try it on `main`'s lap, as its own change |
| The app-server transport: an empty folder, no tools, evidence in acknowledged chunks, each turn's history checked | Plan only; told at approval | Passes its tests and the real run; F2, F3, F5, F6 | Remove; restore `main`'s `codex exec` lap |
| The qualification receipt and `codex-qualify` | Plan only | Works; void after any CLI update, script edit or lost temp folder (F4, F5) | Remove |
| A fixed reviewer: Astra, `xhigh`, window 475,000 | Yes: "I've been using astra so far", "Agreed" | Yes, in the real run | Keep the choice; set it by flags on the lap |
| Packet building and size admission | Plan only: item 3 was the Codex edition's Claude reviewer | Yes; refuses laps `main` reviewed (F7) | Goes with the transport |
| Attempt folders, recovery, the recording transaction, the dispatch lock | Plan only | Passes its tests; F6, F13 | Goes with the transport |
| The lap limit, through `admit` | Plan only | Refuses; nothing allows (F9) | As piece 2 F2 |
| "No fallback reviewer" | No: I3 asks for the opposite | As written (F10) | Build the fallback |
| Usage counting for reviewer threads outside the project | Follows from the transport | Yes, by its tests and the real run | Goes with the transport |
| Readiness wording in the three agents, `AGENTS.md` and both templates | Yes (piece 2's sources) | Read, not run | Keep; drop the `legacy` half with piece 2 F5 |
| Three glossary terms; the addendum paragraph | Follow the transport | The glossary matches the code | Go with the transport; the addendum is piece 4's |
| Withdrawing unfinished work (`deliverable-resolve`), from piece 1 | Plan only | Not run here | Remove from the Claude side (F11) |

### Findings

- **F1. What was asked for is not in it, and what is in it was not asked for.** The request
  was one reviewer kept across laps, reviewing the diff. The Claude edition got "Fresh
  only": every lap, retry and replacement is a new thread sent the complete evidence. The
  ground given is that Codex's resume cannot prove three start settings (`dynamicTools`,
  `selectedCapabilityRoots`, `allowProviderModelFallback`). That those must be proved is the
  plan's requirement, not the maintainer's. **Now:** 1,473 lines, a receipt and a new
  failure for each of F2 to F7. **Suggested:** `main`'s lap back (one `codex exec` command
  and `codex-meta`), with the model and window as flags. Then the asked-for continuity as a
  small change of its own: `codex exec resume <the lap's session>` with the fix's diff,
  measured on one project-a subject. **Recommended:** that. Not tested here: it launches Codex.
  The repeated-deliverables adapter (`be63dbb8..c6a6959d`) builds on the route's attempt
  folders, so that part of it goes too.
- **F2. The reviewer can no longer look at the code.** Plan only. On `main` it ran read-only
  in the checkout and chose what to read: in project-a, 13 commands a lap, and in 118 of 123 laps
  files its prompt did not name. Now it sits in an empty folder under "Call no tool: any
  tool call ends this review and nothing is recorded", and the orchestrator has to name
  every file beforehand: "a file that is not supplied is not reviewed". The maintainer was
  told ("every required review input must be supplied because the reviewer has no checkout
  tools"). What this does to what a review finds was not measured; it needs live laps.
- **F3. The review prompts still tell the reviewer to read files and run Git.** The shared
  `review-change.md` says "in this worktree. Read only: <brief path>, the diff from
  `git diff <phase branch>...HEAD`, the files that diff touches", and from lap 3 names
  another `git diff` to run. The route forbids every one of those. One command from the
  reviewer fails the attempt, the user is asked, and a retry sends the whole packet again.
  No lap has run with a real AMC prompt: the 12 real threads used made-up prompts. Also
  read, not run: a relative `--input` is taken from the project root (the phase branch,
  before the change) and an absolute path under the worktree from after it; the host file
  does not say which to give for "the files that diff touches".
- **F4. No project has used it, and project-a's next lap stops.** No receipt, sidecar or attempt
  folder exists in any project under `~/Projects`. With this branch's plugin, project-a's next
  `codex-review` prints `unqualified:`. The host file then has it run
  `budget --codex-laps 7` and `codex-qualify` (seven threads; 312,205 tokens and 111 s in
  the recorded run), commit the receipt alone, and dispatch again.
- **F5. The receipt is void after ordinary events, and the route leans on one CLI build.**
  (a) Any Codex CLI version change: this machine's session files show 50 versions since
  2026-02-28, one about every five days; project-a's laps span two and the CLI has moved again.
  (b) Any edit to either script: the later adapter changed one, so the only real
  qualification no longer matches the code. (c) Loss of the seven probe folders under
  `docs/supporting/temp/`, which Git ignores: a fresh clone or a tidied temp folder voids a
  committed receipt. Each time: seven threads and a commit, in every project. Beyond the
  receipt, the script lists by name the 12 kinds of session record, the item events and the
  15 feature flags of CLI 0.167.2, and fails closed on anything else. Four of those 12 kinds
  first appear in this machine's session files in July, September and October
  (`world_state`, `thread_settings_applied`, `token_usage_record`, `additional_tools`). A
  release that adds one fails every review until the script is edited; `main`'s lap is
  refused meanwhile, and there is no fallback (F10). Known issue RC2-A2 is this, and wider:
  the version string itself is bound.
- **F6. Reviews now run one at a time; project-a ran up to four at once.** A second dispatch
  while one runs prints `FAIL another review dispatch or recording owns this project` (the
  suite's test 13), and the host file's rule for `FAIL` is to ask the user. Nothing tells
  the orchestrator to send reviews one by one, while `build.md` starts every ready brief's
  builder at once. 24 of project-a's 123 laps overlapped another. **Suggested**, if the route
  stays: wait for the lock.
- **F7. Laps that `main` reviewed are now refused for size.** The packet may serialize to
  588,000 bytes at most; a 560 KB source file alone is over it. Taking each project-a lap's packet
  to be exactly what its reviewer chose to read, 4 of 123 are refused (611 to 679 KB) at
  project-a's measured 0.29 tokens per byte, and 7 at 0.51, the rate of the one real 210 KB lap.
  A real packet holds whole files, so it would be larger. On refusal the host file asks the
  user; the plan's answer is split reviews (piece 2 F9). Feedback item 3 was the Codex
  edition's Claude reviewer; no Claude-edition lap had been refused for size.
- **F8. Tokens: fewer in total, more that are not cached.** Evidence goes in chunks of
  160,000 bytes, each its own turn, and the real run shows only about 7,500 tokens of each
  turn cached. The 210 KB lap cost 328,412 tokens for a final context of 117,080. Over the
  119 project-a laps the route would admit: about 20.2M tokens, nearly all uncached, against
  45.9M on `main`'s route of which 8.3M were uncached. Whether cached tokens weigh less in
  Codex's weekly window was not established, so this is neither a saving nor a loss yet.
- **F9. Carried from piece 2 F2: confirmed.** A lap past the limit is refused before
  anything is launched, with the owner's yes already in the lap file. In `claude/`,
  `extra-lap` appears only in one test, which writes the receipt by hand. The host file's
  rule for the `FAIL` is to ask the user, and nothing can record their yes.
- **F10. Carried from piece 2 F10: "No fallback reviewer" was not the maintainer's choice.**
  I3 asks for it. The fallback plan gave it to Claude ("so a fresh Claude reviewer can
  replace an unavailable Codex reviewer"); this plan left it out as "a new offering outside
  the handoff"; the approval question mentioned it in one clause. With F5 it matters more:
  a CLI update can also leave the edition with no reviewer. **Recommended:** build it.
- **F11. Carried from piece 1: `deliverable-resolve` is not worth keeping on the Claude
  side.** There it can withdraw one thing: a reviewer attempt that died with no result. It
  takes a question to the user, a decision record holding a hand-written JSON block, a
  commit and the command. Such an attempt holds nothing to lose, and at `be63dbb8` the next
  dispatch of its lap already replaces it. **Suggested:** the check before a new deliverable
  skips dead attempts with no result. Without the route (F1) there are no attempts at all.
  The Codex edition's use of the shared command is out of scope.
- **F12. The known open items.** Handover item 1 (a result from the other edition for the
  same subject and lap): needs both editions reviewing one project, and the maintainer runs
  one per project; dismissed until that changes. Handover item 2 (an unknown attempt state):
  at `be63dbb8` any state the script does not name is treated as interrupted and replaced
  once nothing is running, and only this script writes states; dismissed. RC2-A1 (a refusal
  that came once, cause unknown): not seen in two suite runs and nine probes; stays open.
  RC2-A2: confirmed, see F5. RC2-A3 (`FAIL` where `unqualified:` would guide): confirmed by
  reading. RC2-A5 (no direct assertion on the preflight's share of the size projection):
  confirmed by reading test 6. RC2-A4 was not looked for. RC2-A6 is about the order the
  code was written in, not a defect in it.
- **F13. Small things.** Each attempt keeps about six times its packet in
  `docs/supporting/temp/amc-claude/` (1.3 MB for the 210 KB lap) and an empty folder under
  `~/.local/share/amc/claude-edition-reviewer-cwd/` (33 there now); nothing removes either.
  An attempt counts as running if any process has its saved PID. `claude/demo/audit.py:94`
  still recognises a review by the text `codex exec`, so the demo audit no longer counts
  review time. Correction to piece 2 F11: "Let's do that" is in
  `codex-usage-feedback/reviewer-continuity/interview.md`, as the plan cites.

### Not checked in this piece

- A live lap through the route: it launches Codex, which this review does not do. F2, F3
  and F8 rest on project-a's history, the recorded real run and reading.
- Whether `codex exec resume` gives the continuity F1 suggests, and whether `codex exec`
  takes the window flag.
- The withdrawal path and the rest of `be63dbb8..c6a6959d -- claude`: not this piece.
- The progress page's new verdict text in a browser, and the diffs of `test_host_layer.py`
  and `test_usage.py` line by line.
- The first plan (`claude-reviewer-continuity/plan.md`, 911 lines) and the active plan's
  sections 4 to 14 beyond those named.
- That each addendum line traces to an approved patch: piece 4. The Codex-run sessions'
  verdicts on this code: piece 5; none was read.

### Cost of this piece

Measured from this session's transcript (`claude-fable-5-2`, a fresh session for this
piece), from its first call (2026-11-17 02:44 UTC) to the call that wrote this section: 27
model calls, 4,658,472 tokens. Of those, 4,355,434 are cached re-reads of the conversation
(about 161,000 per call on average), 229,465 newly cached, 73,519 written and 54
uncached input. Filling in this paragraph and the final report to the maintainer are two
more calls and are not counted.

For comparison: piece 1 took 4,596,452 tokens in 20 calls and piece 2 took 8,514,977 in 51.
The conversation was about as large per call here as in piece 2; the difference is the
number of calls, because the checks were batched.

## Piece 4: charter, glossary and the remaining wording

**What the maintainer asked for**, and what they answered about the protected wording, in
their own words:

- Fallback: I3 (as piece 2). To "Approve the reviewed fallback plan and let me apply its
  exact common/Codex charter wording on your behalf?": "approved"
  (`reviewer-fallback/implementation-question.json`, 2026-11-13).
- Continuity: "Let's do that" (as piece 3). To "do you approve the reviewed
  reviewer-continuity plan, including the exact charter/addendum wording, P2
  evidence-inventory amendment and schedule change?": "Approved"
  (`reviewer-continuity/approval.md`, 2026-11-14).
- Readiness: the direction of 2026-11-15 (as piece 2). To "do you approve this
  implementation sequence, including those two reviews under the new triage policy?":
  "Approved" (`review-readiness/approval.md`). That question does not name the charter (F1).
- Deliverables: the fourth feedback item (as piece 1). To "may Codex and Claude apply their
  respective parts of the prepared charter patch?": "Approve the prepared charter patch
  (Recommended)" (`protected-wording-decision.md`, 2026-11-15).

**Files read in full:** the diff `main..c6a6959d` of `common/CHARTER.md` (180 lines added,
89 removed), `claude/CHARTER.md` (22 and 5), both glossaries, `stages/plan.md`,
`briefs.md`, `build.md` and `merge.md`, `settings.md`, `templates/closeout.md` and
`plan.md`, and `defaults.json`; the four approval records with their questions; the
fallback amendment's text; the "Legacy projects before adoption" section of `readiness.md`.
The patch files were compared with the commits by program, not read line by line.

### Verdict

Every changed line of the charter and of the Claude addendum traces to wording the
maintainer approved: six commits, four approvals, no line left over. What needs attention
is what the approved wording says. The patches wrote each plan's machinery into the
charter, so part of what pieces 1 to 3 recommend now needs the maintainer to change the
charter first (F2). The Claude addendum describes a reviewer the Claude edition does not
have (F3). The charter, the glossary and the four stage files now state only the new
review policy, so a project that has not adopted it, as project-a has not, finds its rules in
none of them (F4). The stage files' other change, paths and branches as placeholders, is
right: on project-a they resolve to the paths it already uses. Nothing found here loses or
corrupts records.

### What was run

| Check | Result |
|---|---|
| The file before each commit plus the approved patch, compared with the file after | Identical byte for byte, 5 of 5: `ea4325b6` and `2ba3fc74` (the `dd4b209f…` patch), `0274a67b` (`review-readiness/charter-amendment.diff`), `301d8388` and `632c9c9f` (the two continuity patches) |
| `558ba5a5` against the fallback amendment, which is prose | All five replacements word for word, by eye |
| SHA-256 of each patch file against the hash its approval record binds | 5 of 5 match |
| Each patch file's history | Committed before its approval was recorded; unchanged since |
| Rule ids, `main` against now | 37 and 37; none dropped, added or reused |
| Shared suite; Claude suite | 149 of 149; 137 of 137 |
| project-a `context` | `d0001`, layout `legacy`, base `docs`: the stage files' placeholders resolve to project-a's present paths and to `amc/phase-<N>` |
| Fixed paths left in the shared and Claude instructions | `settings.md:72` (piece 1 F6) and `readiness.md:103`; `amc-builder.md:39` is an example |
| The folders RULE-22's new layout names, searched in the scripts and instructions | `executions/` appears nowhere in `common/` or `claude/` (F8) |
| The words the new charter text leans on, against the glossary rows | 3 have a row; 13 do not (F6) |
| Size, `main` against now | Charter 286 to 377 lines, 3,318 to 4,202 words. RULE-3 58 to 185 words, RULE-12 183 to 322, RULE-22 142 to 435 with its layout |

project-a was untouched: `git status --porcelain` empty and HEAD `55a12a39` on `amc/phase-4`
before and after. `~/Projects/amc-probes/` is deleted.

### Parts and recommendations

| Part | Asked for | Correct | Recommendation |
|---|---|---|---|
| Charter, fallback wording (introduction, RULE-3, RULE-25, RULE-32, "Not in v1") | Yes (I3); wording approved by name | Traces. Not true of the Claude edition (F3) | Keep; build the fallback (piece 3 F10) |
| Charter, continuity wording (RULE-3, RULE-12) | Continuity yes; wording approved by name | Traces. States the transport's checks as rules (F2) | Simplify with piece 3 F1 |
| Charter, readiness wording (RULE-11, RULE-12, RULE-13, RULE-36) | Yes; the approval does not name the charter (F1) | Traces. Holds the new policy only (F4, F5) | Keep; the maintainer confirms F1 |
| Charter, deliverable wording (RULE-5, 6, 10, 15, 16, 18, 22, 27, 28, 33, 34) | Yes; wording approved by name | Traces. F2, F7 | Keep; trim RULE-22 and RULE-33 with piece 1 F1 |
| Claude addendum, RULE-3 | Wording approved by name, for a plan since replaced | Traces. Four of its six sentences describe what is not built (F3) | The maintainer rewrites it once piece 3 F1 is decided |
| Claude addendum, deliverable entries | Wording approved by name | Traces. Read against the host file, not run | Keep |
| Common glossary: 7 rows rewritten, 3 added, a "Deliverable context" paragraph | Follows the policy and the deliverables | F4, F6 | Keep; add the missing rows |
| Claude glossary: 3 rows added, 1 changed | Follows the transport | Matches the code (piece 3) | Goes with the transport |
| Stage files: paths and branches as placeholders | Yes (deliverables) | Yes; project-a resolves to its present paths | Keep |
| Stage files: review wording | Yes (readiness) | Wrong for a project without adoption (F4) | As piece 2 F5 |
| `settings.md`: the review-fallback setting; "Deliverable settings scope" | I3; plan only | The setting does nothing in the Claude edition (piece 2 F10); F8 | Keep the setting; drop or reword the paragraph |
| `templates/closeout.md`, `templates/plan.md` | Follow the above | Yes; no script reads the changed lines | Keep |

### Findings

- **F1. One of the four approvals does not name the charter.** The fallback, continuity
  and deliverable questions each ask about the charter wording in so many words. The
  readiness question asks to approve "this implementation sequence", whose second step is
  "Implement it consistently across shared rules, checks, templates and both editions".
  The proposal it belongs to says "Maintainer adopts the exact proposed charter changes
  … No agent edits the live charter here" (`proposal.md:115`). The sentence "Owner approves
  application of the exact bound charter amendment, as maintainer" in `approval.json` is
  Codex's, and Codex then applied the patch (`0274a67b`): 65 lines added and 48 removed,
  the whole of RULE-11, RULE-12, RULE-13 and RULE-36. The patch applied is exactly the one
  the record binds. **For the maintainer:** say whether "Approved" covered it.
- **F2. The charter now holds the plans' machinery, so removing some of it needs a charter
  change.** Only the maintainer makes one. What stands in the way of an earlier
  recommendation:
  - RULE-3, "Continued laps additionally bind native turn/result identities and the
    evidence chain" and "unknown or altered history cannot authorize an incremental
    review"; RULE-12, "verified retained evidence plus complete intervening changes".
    Piece 3 F1's continuity (`codex exec resume` with the fix's diff) does none of this.
  - RULE-3, "The selected provider must pass its own usage, capability and packet/context
    checks". `main`'s lap, which piece 3 F1 goes back to, checks usage only.
  - RULE-22's layout names `start-recovery/` ("preserved start recovery"). Piece 1 F1
    removes the need for it.
  - RULE-33, "with earlier pending intent answered or explicitly withdrawn", and the
    addendum's "settles pending intent on both hosts before rebinding". Piece 3 F11 has
    dead attempts skipped without a withdrawal.

  Not held by the charter, so open to change as it stands: the 13-field triage row (RULE-36
  names six things and RULE-11 four), `.resolutions.json` (RULE-36 asks only that history
  is kept), the extra-lap receipt, split reviews, the qualification receipt and reviews
  one at a time. **Suggested:** when piece 5 orders the work, list these four charter
  edits with it, for the maintainer to make.
- **F3. The Claude addendum's RULE-3 describes a reviewer the edition does not have.** Its
  six sentences were approved on 2026-11-14 for a reviewer that resumes its session. The
  plan that was built later is "Fresh only" (`host-claude.md:47`) with "No fallback
  reviewer" (`host-claude.md:101`), and applied the wording unchanged, noting that it
  "already says 'Unavailable continuation retains the qualified fresh-review route'".
  **Now:** "prefers Codex under the common provider/fallback policy", "Qualified correction
  turns may resume that exact session", "Continued laps additionally bind…" and "provider
  switches receive…" describe nothing in the edition; the first and last sentences hold.
  The common charter has the same gap for this edition: its introduction says each edition
  "may use an independent reviewer from its own provider", and RULE-32 says to "evaluate
  the configured RULE-3 fallback before stopping", where the Claude host file stops.
  **Suggested:** the addendum says what the edition does, in one or two sentences, written
  after piece 3 F1 and F10 are decided.
- **F4. Only the new policy is written down; a project that has not adopted it has no
  rules in the charter.** Extends piece 2 F5. RULE-11 and RULE-12 as they were on `main`
  (394 words: fix every minor finding, a fix gets another lap, the questions at the limits)
  are gone from the charter. RULE-36 says the new policy "takes effect in a project through
  a recorded adoption", and the glossary says "absent adoption preserves legacy review
  rules", but those rules now exist only as 12 lines in `readiness.md`. Four glossary rows
  (*candidate issue*, *checker note*, *finding*, *known issues list*) define their term
  "under the adopted readiness policy" and give no other meaning. The stage files tell
  every project the new behaviour, with no mention of adoption: `build.md` step 5 ("Triage
  once, dispatch only selected blocker fixes … Deferred minor findings stay recorded; they
  cause no fix or further lap"), its `fixing` step, `briefs.md:59`, `plan.md:16`, and the
  closeout check and merge question in `merge.md`. On project-a the checker refuses a triage
  (piece 2 F5), so the steps cannot be followed as written. Not run: it needs a live stage.
  **Recommended:** as piece 2 F5, offer adoption to any project without a choice and drop
  the second path. Then the charter and the stage files are right as they stand, and what
  goes is the 12-line section and two glossary clauses. Keeping the legacy path instead
  means the maintainer putting the old rules back into the charter beside the new.
- **F5. The user's choices at the review limit are no longer written anywhere.** `main`'s
  RULE-12: "one plain question: accept it as is, apply a proposed fix, or run one more
  lap". Now: "present the remaining blockers and concrete choices once; no automatic extra
  lap or reset". Those three phrases are in no shared instruction either (the send-back
  choices are still at `stage-common.md:206`). With piece 2 F2, "one more lap" also has no
  way to be recorded. **Suggested:** one sentence naming the choices, in `stage-common.md`,
  which needs no charter change.
- **F6. The new wording uses words the glossary does not define** (RULE-14: "An agent that
  introduces a term adds it"). With a row: *readiness policy*, *triage*, *reviewer
  session*. Without: deliverable (a paragraph under the table, not a row), subject, packet,
  provenance, execution grant, pending intent, host sidecar, attempt index,
  affected-boundary evidence, retained evidence, essential release constraint, release
  blocker and owner. "Owner" is a second word for the user: 0 uses in `main`'s charter and
  8 now, beside 27 of "user", both within RULE-12; the glossary has rows for *user* and
  *maintainer* only. **Suggested:** rows for the ones that stay after F2, and one word for
  the user.
- **F7. RULE-15's new sentence is not carried out for stage commits.** "New indexed work
  also names its deliverable identity." A brief's commit names it through its path, and the
  start commit does ("intake: start deliverable d0002"). The commit rule
  (`stage-common.md:529`) is unchanged: `<stage> phase <N>: <what>`. Phases are numbered
  from 1 in each deliverable, so a second deliverable gives `main` a second "plan phase 1"
  and "merge phase 1" with nothing to tell them apart but the branch. Read, not run. Minor.
  **Suggested:** the id in the stage commit's subject for an indexed deliverable.
- **F8. Small things.** Both pages still say "Draft 9, 2026-11-06" after four amendments
  made from 2026-11-13 to 2026-11-15; no patch touched the line. RULE-22's layout lists
  `docs/supporting/executions/` as the "attempt index": no script or instruction in
  `common/` or `claude/` names it (13 files in `codex/` do), and the Claude edition keeps
  its attempts under `docs/supporting/temp/amc-claude/`, so a common rule describes one
  edition's folder. `readiness.md:103` still says `docs/supporting/reviews/`. The four new
  lines "Deliverable settings scope" in `settings.md` give the orchestrator one
  instruction, to resolve paths through `context`, which `session.md` already gives; the
  rest ("boundary recovery and transition choices", "cannot widen a workflow grant") uses
  words defined nowhere. The charter is 27% longer in words, and the three rules in "What
  was run" account for most of it.

### Not checked in this piece

- Whether the maintainer read each patch before answering. The approval records are
  Codex's record of the answers; the repository shows only that each patch existed,
  unchanged, before its answer was recorded.
- `codex/CHARTER.md` and the Codex parts of the patches: out of scope.
- A live stage on either path. F4 and F5 rest on reading, as piece 2 F5 does.
- The progress page's deliverable and revision labels in a browser, and the host transfer
  the addendum names (its tests pass in the suite; not read).
- The glossary rows against the code, beyond the three piece 3 checked.
- The Claude wording changed after `be63dbb8` other than the addendum and glossary (host
  file, skills, agents and templates, 157 lines added in 11 files): the maintainer's own
  session wrote it, outside this review.
- The Codex-run sessions' verdicts: none was read. Piece 5.

### Cost of this piece

Measured from this session's transcript (`claude-fable-5-2`, a fresh session for this
piece), from its first call (2026-11-17 05:18 UTC) to the call that wrote this section: 18
model calls, 2,067,122 tokens. Of those, 1,879,739 are cached re-reads of the conversation
(about 104,000 per call on average), 134,301 newly cached, 53,046 written and 36 uncached
input. The two calls that measured this, the one that filled in this paragraph and the
final report to the maintainer are not counted.

For comparison: piece 1 took 4,596,452 tokens in 20 calls, piece 2 took 8,514,977 in 51
and piece 3 took 4,658,472 in 27. This piece had less to read (about 700 changed lines of
wording and no code), so each call re-read a smaller conversation.

## Piece 5: the verdicts

**What the maintainer said** about these reviews, in their own words:

- 2026-11-16: "What do you need Claude for? You should be able to ask it for review just
  not for implementation" (`resumption-2026-11-16/review-only-direction.md`) and "Ok let's
  start with the reviews" (`review-progress.md`).
- The policy the triage runs under (as piece 2): "Everything is going to be recorded, but
  only what is stopping us from being able to go live is going to be fixed". And "Approved"
  to a question that said "I triage the feedback: release blockers and regressions get
  fixed; other findings are recorded for later" (`docs/supporting/review-policy.md`). The
  "I" there is Codex.

**Files read in full:** for the eight laps, every `reply.json`, `closeout.json` and ledger,
the instructions at the head of every prompt, and every triage record (R3's two and
RI/Codex's whole; of the other five, the prose and each row's severities, disposition,
origin, issue and reason); `investigation.json`, `source-assessment.json`,
`paired-review-disposition.json` and `repair-validation.md`; `review-progress.md`,
`delivery-closeout.md`, `final-handoff.md`, `final-review-validation.json`,
`claude-review-handover.md`, `token-cost-checkpoint.md`, `review-subjects.md` and
`docs/KNOWN-ISSUES.md`; `common/scripts/amc_context.py` from line 268. The packets
themselves (339 to 567 KB each, copies of source and records) were not read.

### The eight laps

| Verdict | Reviewer | What it was given | Laps | Raw verdict | Effective |
|---|---|---|---|---|---|
| R3 | Claude Opus 5.5, `xhigh` | The shared deliverable code: `common/` from `7ed28b90` to `9ff7fe2a`, 1,397 of the 3,926 lines `common/` gained | 2 | not ready, then ready | ready |
| RI/Claude | Claude Opus 5.5 | How the shared code and both editions fit together, at `17ccc3aa` | 1 | ready | ready |
| RI/Codex | Codex `gpt-6.1-sol` | The same packet | 1 | not ready | ready, by the orchestrator |
| RC-integration/claude | Codex `gpt-6.1-sol` | The Claude edition's side of reviews recorded across editions | 1 | not ready | ready, by the orchestrator |
| RC-integration/codex | Claude Opus 5.5 | The Codex edition's side | 2 | not ready, then ready | ready |
| R7 | Claude Opus 5.5 | `final-handoff.md` with 62 records | 1 | ready with edits | ready, by the orchestrator |

Six of the eight laps are Claude sessions that Codex ran. The two with a Codex reviewer are
here because RI and RC-integration each pair one of each. In "RC-integration/claude" the
name is the edition reviewed, not the reviewer.

What the six Claude laps cost, from their own metadata: 1,574,653 tokens (1,241,778 of
input, none of it a cached re-read; 319,903 written, of which 305,570 thinking), 279 to
631 s each. The two Codex laps record only a final context of 162,169 and 162,254 tokens.
Codex's own tokens for preparing the packets and triaging the replies were not measured.

### Verdict

In form, every "effective ready" holds: the `readiness` command gives, for each of the
eight lap files, what its closeout says. In substance it says less than the words suggest.
Each lap is a reading of a supplied packet by a reviewer with no tools, against the plan,
with at most five findings; none ran the code (F1). So the verdicts neither confirm nor
contradict most of pieces 1 to 4: of the earlier findings they hold piece 1 F4 and part of
F1, and they add a few of their own. Three reviewer blockers were overruled by Codex as
orchestrator and never put to the maintainer (F2). The three defects R3 had fixed were real
and the fixes hold (F7). Nothing a verdict deferred stops the maintainer's use, which is
one edition per project. What does stop project-a with this branch's plugin (piece 2 F2, piece 3
F4) is in no verdict. Nothing found here loses or corrupts records.

### What was run

| Check | Result |
|---|---|
| `readiness --review` on each of the eight lap files, in the AMC checkout | Matches every closeout. R3 lap 1 and RC-integration/codex lap 1: "not ready", 3 open. The other six: effective "ready", nothing open; 5, 4, 2, 2, 4 and 5 deferred |
| `issues --base main` on AMC's own `docs/KNOWN-ISSUES.md` | Exit 1; four lines fail (F8) |
| A nested spec approved with the glossary, proposals and known-issues files (R3 L1-1), on current code and on `8cab887d` | Current: `ok`, spec approved, tree clean. Before the fix: "FAIL Approval paths must belong to the active deliverable" |
| The five tests R3's fixes added, on current code and on `8cab887d` | 5 of 5 pass; 4 of 5 fail before the fixes, as `validation.md` says |
| `common/tests/test_deliverables.py` | 19 of 19 |
| A first start in a repository holding only the owner's `docs/design/notes.md`, or `docs/risks.md`, or `docs/phase-1/notes.md` (R3 L2-1) | Refused, all three: "Incomplete legacy records cannot be treated as an empty project". With `docs/notes/design.md` it starts |
| Repositories under `~/Projects` with such folders and no AMC records | 0. Five have the folders; all five are AMC projects |
| `decision` in a repository with no commits (R3 L2-2), new checker and `main`'s | New: "FAIL Cannot inspect deliverable index history". `main`: writes the record |
| An interrupted start, then resume by decision record | Works, as in piece 1 |
| An interrupted start, one unrelated commit, then resume and abandon (RI/Claude L1-1) | Both: "FAIL HEAD changed beyond the recovery decision". A new start: "A start needs recovery" (F6) |
| The same project by hand: journal file deleted, the four files unstaged and deleted, start again | Starts. The first deliverable is `d0002` |
| A recovery record whose answer is "Stop. Do nothing until I am back." and whose JSON block says `abandon` (R3 L1-5) | Abandoned |
| `decision --project` while a start is interrupted (R3 L1-5) | "FAIL Deliverable index must be committed and unchanged before mutation" |
| The fixes the two second laps were for, against what those laps were sent | 100 and 206 added lines (11 KB and 22 KB of diff); 580 KB and 586 KB sent (F3) |

project-a was untouched: `git status --porcelain` empty and HEAD `55a12a39` on `amc/phase-4`
before and after; nothing was run against it. The AMC checkout holds no change but this
file. `~/Projects/amc-probes/` is deleted.

### Each verdict: what it found, what it deferred, whether it holds

| Verdict | Found | Deferred, and the ground given | Does "effective ready" hold |
|---|---|---|---|
| R3 | Lap 1: 2 blockers, 3 minors. Codex raised one minor to a blocker after reading two templates the reviewer had not been sent. All three fixed. Lap 2 confirmed them and added 3 minors | 5, all raw MINOR. Needs a hand-made record (L1-3, L1-5); refuses without loss and has a way round (L2-1, L2-2); wording (L2-3) | Yes, for the deliverable code against its plan. It agrees with piece 1 |
| RI/Claude | 4 minors | 4. Needs an interruption (L1-1); cost only (L1-2); guidance text only (L1-3); a missing test (L1-4) | Yes; the raw verdict is ready |
| RI/Codex | 1 blocker, 1 minor; both repeat RI/Claude L1-2 and L1-4 | 2. Codex made the blocker MINOR after its own run on a made-up project: an unfinished deliverable still refuses the next start, and going back to Codex works | For the maintainer's use, yes: it needs both editions on one project (piece 3 F12). It is the orchestrator's call (F2) |
| RC-integration/claude | 1 blocker, 1 minor: the two items of `claude-review-handover.md` | 2. Codex made the blocker MINOR on reading alone ("no new runtime reproduction"): it needs two finished attempts for one lap, one per edition | As RI/Codex |
| RC-integration/codex | Lap 1: 3 blockers, 1 minor, in `codex/`. Fixed. Lap 2 confirmed them and added 3 minors | 4, all raw MINOR. Three sit behind continuation, which these records call "unqualified" | Not judged here: `codex/`. One fix changed 11 lines of `common/scripts/amc_check.py` (`validate_review_session`), which only Codex-edition metadata reaches (piece 2) |
| R7 | 1 blocker, 4 minors, all about what the handoff leaves out | 5. Codex made the blocker MINOR: "Acceptance/release is not the next authorized stage" | In form. The finding is true and the handoff is unchanged (F5) |

### Against pieces 1 to 4

| Earlier finding | In a verdict? |
|---|---|
| Piece 1 F1, the ceremony after an interrupted start | In part. R3 L1-5 and RI/Claude L1-1 name two faults in it; both deferred. Neither asks whether it is needed |
| Piece 1 F4, a repository with no commits | Yes: R3 L2-2, the same guard reached through `decision`; deferred |
| Piece 1 F2, F3, F5, F6, F7 | No |
| Piece 2, all | No, and not their subject. R3 starts at `7ed28b90`, after the review machinery was written (2,544 of the 3,926 lines). That code was reviewed under other subjects (R2-A, RF, RC-code, the policy's own two reviews), outside this piece. One deferred line from those is near piece 2 F1: "Implementation L1-3: Uncommitted readiness records interrupt status until committed" |
| Piece 3, F1 to F11 | No. RC-integration/claude was sent the changed definitions for recording across editions. Its two findings are the handover items piece 3 F12 dismissed |
| Piece 4, all | No. R3 was told "The charter wording was explicitly approved; check its application/interaction, not redesign" |

New from the verdicts, for the earlier pieces: R3 L1-3 (a receipt in one deliverable can
cite an owner's acceptance from an earlier one, because subjects and finding IDs restart;
not run here); R3 L2-1; R3 L2-3 (seven rows of the common glossary still give the old
fixed paths: checked, rows 12 to 32, among them `docs/supporting/handoff.md`, which in a
project with an index is now a different file); and RI/Claude L1-1 (F6).

### Findings

- **F1. "Ready" here means: read, against the plan, no blocker found.** Every lap ran
  with "no file, shell, browser or messaging tools" in an empty folder. Seven of the eight
  packets were filled to just under the 600,000-byte ceiling (592,075 to 599,848 with the
  reserve); R7's was 352,684. The replies say what that allows: "This is a code-path
  inference and was not executed", "inferred from the code and untested". The instructions
  set the question: the plan's sections and its contract, "not redesign of the approved
  feature", "No style, speculative edge-case or maximal-hardening requests", and in at
  least six of the eight "at most five" findings. R3 lap 1 and R7 returned exactly five.
  Whether a part was asked for, what it costs in Git calls or bytes, and what reaches project-a
  were not asked. That is why so little of pieces 1 to 4 appears. It is a limit on what
  the verdicts tell the maintainer, not a fault in the reviewers.
- **F2. Three reviewer blockers were overruled by Codex, and none was put to the
  maintainer.** RI/Codex L1-1, RC-integration/claude L1-1 and R7 L1-1. Each triage says
  "no individual owner acceptance". The policy's own text (`readiness.md:49`): "A material
  uncertainty or disagreement about whether shipping is acceptable needs one concrete owner
  decision"; the R7 triage calls its case "an attributed disagreement". This is piece 2 F3
  happening. The form check showed too: R7's five rows first gave their origin as "new
  documentation", `readiness` failed, and commit `f5d85229` changed all five to "new
  functionality", which the wording of a handoff is not. **Now:** all three are deferred
  lines in `docs/KNOWN-ISSUES.md`. **Suggested** by the reviewers: a guard for results from
  the other edition; three rows of the handoff edited. **Recommended:** the maintainer
  accepts all three as minor. The first two are one case that needs both editions on one
  project; the third is met by reading `delivery-closeout.md` beside the handoff.
- **F3. Both second laps sent everything again to a new session.** R3 lap 2 was for a fix
  of 100 added lines (11,344 bytes of diff): a new session was sent 580,075 bytes and used
  266,876 tokens. RC-integration/codex lap 2 was for 206 lines (22,228 bytes): 585,572
  bytes, 278,103 tokens. What the resend bought at R3: three new minor findings in code
  the fix had not touched, all deferred. Reviewing only the diff is what the maintainer
  asked for on 2026-11-13. In the Claude edition it is not built (piece 3 F1). In the
  Codex edition these records call continuation "unqualified, which is the current product
  state" (RC-integration/codex L1-1); `codex/` was not read to confirm. The handoff's line
  for it is "Reviewer interoperability carries findings across foreign laps, replaces
  incompatible continuation and serializes recording". Nowhere does it say in plain words
  that neither edition keeps a reviewer across laps today.
- **F4. What "ready" leaves open, in the closeouts' own words.** "Current-product native
  qualification is unverified", "RC3 aggregate qualification/settlement remains
  incomplete", no owner acceptance, no live project. The first is piece 3 F4 and F5 seen
  from the other side: the one real qualification is of code that has since changed, so
  with this branch's plugin the Claude edition's reviewer stops at `unqualified:`. The
  closeout does not draw that consequence. The handoff's own table marks 14 of its 22
  acceptance criteria "Partial"; R7 L1-5 says A12 should be the fifteenth.
- **F5. R7's blocker is true, and the handoff still has it.** Rows 77, 79 and 81 give RC2
  as "effective settlement" and R4 and R6 as "Raw/effective ready". They leave out that R4
  and R6 were "not ready" at lap 1, that RC2's transport is still raw "not ready", and that
  two reviewer blockers there were made MINOR by Codex. Codex's ground, "Acceptance/release
  is not the next authorized stage", does not fit its own schedule: `review-subjects.md:37`
  places R7 "Before maintainer acceptance/release decision". Instead of three rows being
  edited, the document was frozen and the corrections went into `delivery-closeout.md`,
  five known-issue lines and a validation file. The two files have to be read together.
- **F6. An interrupted start can be left with no way out, and one commit does it.**
  Extends piece 1 F1; run here, where the reviewers inferred. After an interrupted start,
  any other commit on `main` (shown with a one-line change to the README, such as a user
  makes while repairing whatever refused the commit) makes `deliverable-recover` refuse
  both resume and abandon, while a new start is refused because a start needs recovery. No
  command clears it. By hand it is three steps: delete the journal file under
  `.git/amc-deliverable-starts/`, unstage and delete the four files, start again. The first
  deliverable is then `d0002`, because the two recovery records committed along the way
  reserve `d0001` (`_next_id`, `amc_context.py:278`). Also run: the recovery acts on the
  JSON block whatever the answer line says, and `decision --project` cannot write the
  record while a start is interrupted. Codex deferred these with "Do not hand-edit or
  delete the journal on this evidence". **Suggested**, as piece 1 F1: running the start
  again finishes or undoes it. That removes all three.
- **F7. The defects R3 had fixed were real, and the fixes hold.** Before `9ff7fe2a` the
  documented command could not approve the spec of any new project (L1-1), `plan.md` named
  the old path for a spec-change proposal (L1-2), and every start replaced the edition's
  section of the project's `AGENTS.md`, losing the continue command (L1-4). The reviewer
  called the last one MINOR because it had not been sent the templates; Codex read them
  and raised it. The orchestrator's triage moved a finding up here, as well as down in F2.
- **F8. AMC's own known-issues list.** 73 lines, 35,552 bytes. 25 lines come from these
  eight laps, for 18 different issues: 3 are "carried at lap 2" copies and 4 repeat another
  reviewer's finding. The five R7 lines are about a document's wording. `issues --base
  main` fails on four other lines: "owner answer must be in a project or deliverable
  decisions directory" for Codex's RC3-LOCAL-2 and for two lines from the maintainer's own
  Claude session (P5, Phone), and "Split review lacks its final Open findings section" for
  a third (P5 implementation I1-2). Whether `issues` is meant to pass on AMC itself was not
  established. Minor.
- **F9. Seen in passing, outside the four: the route piece 3 would remove got its weight
  from its plan's reviews.** The Claude reviewer route's own reviews (RC2: 17 laps by Codex
  reviewers on the plan, its sizing plan and the code; 45 findings, 42 labelled BLOCKING)
  were listed, with the first 230 characters of each finding. None is piece 3 F2 to F7.
  Several are their cause. Plan lap 1 blocked keeping `main`'s lap ("Read-only execution in
  the project directory does not establish disabled MCP/features"), asked for a
  qualification bound to "an exact transport/model/effort/profile/schema" (piece 3 F5) and
  for "durable attempt inspection" before a retry. The first cites "the approved parent's
  required Codex start controls". So what piece 3 F1 calls the plan's requirement came from
  the parent plan and was enforced by the plan's reviewer. Useful to whoever plans the
  removal: the same review, asked the same way, would block it again.

### Not checked in this piece

- The packets: whether a reviewer missed something it had in front of it.
- R3 L1-3: not run. RI/Claude L1-3 and all of RC-integration/codex: `codex/`.
- The findings that need both editions on one project: not run.
- R4, R5 and R6: out of scope (R5 reviewed the adapter the maintainer's own session wrote).
  R2-A, RF, RC-plan, RC-code, the policy's reviews and RC2: not this piece; RC2 only as far
  as F9 says.
- Codex's own token cost for this review pass, and the two Codex reviewers' totals.
- The shared and Claude suites: not rerun. Piece 4 ran them at this commit (149 and 137).

### Cost of this piece

Measured from this session's transcript (`claude-fable-5-2`, a fresh session for this
piece), from its first call (2026-11-17 05:45 UTC) to the call that wrote this section: 22
model calls, 4,144,155 tokens. Of those, 3,788,593 are cached re-reads of the conversation
(about 172,000 per call on average), 267,562 newly cached, 87,956 written and 44 uncached
input. The calls after that one (measuring, filling in and checking this paragraph, the
final report to the maintainer) are not counted.

For comparison: piece 1 took 4,596,452 tokens in 20 calls, piece 2 took 8,514,977 in 51,
piece 3 took 4,658,472 in 27 and piece 4 took 2,067,122 in 18. The five pieces together:
23,981,178 tokens in 138 calls. This piece read more records than piece 4 (the replies,
triage records, closeouts, the known-issues list and the handoff), and this file, which
grows with each piece, is part of what every call re-reads.

## Across the whole: what to keep, simplify and remove, and in what order

This orders the recommendations of pieces 1 to 5; it adds none. `codex/` was not reviewed,
so nothing here is about it, except where shared code it calls would change. Each step
that changes the plugin is its own plan, reviewed and approved in the usual way (RULE-25).
The charter and the addenda are changed only by the maintainer.

**Keep as it is**

- Deliverables: the index, the path resolver, `context`, `deliverables`,
  `deliverable-start`, "a finished deliverable is never reopened", the stale-branch check,
  the hook that reports unfinished work, the placeholders in the stage files (piece 1,
  piece 4), and R3's three fixes (piece 5 F7).
- The readiness policy's centre: the adoption record, the `readiness` command, the
  narrower BLOCKING in the templates, one triage pass, deferral into known issues, the
  intake's policy question, the fallback selection, the policy fields in `status` (piece 2).
- The reviewer choice: Astra, `xhigh`, window 475,000 (piece 3).
- The charter wording for the fallback, the policy and the deliverables (piece 4).
- Left alone because only Codex-edition metadata reaches them: the reviewer-session
  validator, the selection receipts, the review byte-binding (piece 2).

**Remove**

- The Claude edition's Codex-reviewer route, 1,473 lines: transport, qualification
  receipt, packet and size admission, attempt folders and recovery, its three glossary
  terms (piece 3 F1). `main`'s lap comes back.
- `deliverable-resolve` on the Claude side (piece 3 F11).
- Split reviews, 349 lines, keeping `review-admit` as the check of lap number and limit
  (piece 2 F9).
- The proof needed to remove a fixed issue's line, `.resolutions.json` (piece 2).
- The legacy review path, once projects have been offered the policy (piece 2 F5, piece 4
  F4).

**Simplify**

- The interrupted start: no journal ceremony (piece 1 F1, piece 5 F6).
- The triage row, and the owner's acceptance through `<check> decision` (piece 2 F3).
- The lap past the limit: the owner's recorded answer allows it (piece 2 F2, piece 3 F9).
- `status`: Git calls once per command, a smaller compact form, and no outright failure
  under the policy (piece 1 F2, F3; piece 2 F1, F4, F7).
- The review templates: one policy's paragraph (piece 2 F6).

**Build: asked for and not there**

- A reviewer kept across laps (piece 3 F1; piece 5 F3).
- A same-vendor reviewer in the Claude edition, I3 (piece 2 F10, piece 3 F10).
- The policy offered to a project that is past intake (piece 2 F5).

### Decisions that come first, all the maintainer's

| # | Decision | Now | Recommended |
|---|---|---|---|
| D1 | The Claude edition's Codex-reviewer route (piece 3 F1) | On project-a its first lap stops at `unqualified:`; after that the reviewer cannot open files | Remove it; `main`'s lap back |
| D2 | One review policy or two (piece 2 F5, piece 4 F4) | project-a is on the legacy path, whose steps are now 12 lines | Offer project-a the policy; drop the legacy path |
| D3 | Whether "Approved" covered the readiness amendment to the charter (piece 4 F1) | Applied by Codex on an approval that does not name the charter | Confirm it; the wording is what was asked for |
| D4 | Split reviews (piece 2 F9) | Used by no project | Remove; the Codex side is handed over by file |
| D5 | The three reviewer blockers Codex overruled (piece 5 F2) | Deferred with no owner answer | Accept as minor |
| D6 | A deliverable started by mistake cannot be dropped (piece 1 F7) | By the plan's decision | Leave it |

D1 also decides what the next item in the maintainer's list is. The P5 adapter's loose ends
(`docs/supporting/deliverables-claude/`) are mostly about attempts of the route D1 removes.

**D1, the maintainer's direction, 2026-11-17**, word for word: "What I really wanted was to
keep a reviewer session alive so they had the context and wouldn't need to refind context
on every review, so that when we did a fix we could just tell it it was fixed and the
reviewer that was still live would know where to look and what to do. So what you're
suggesting is correct." This is a direction, not an approved plan: the removal and the
live reviewer each still go through a reviewed plan (RULE-25).

**D2 to D6, the maintainer's answers, 2026-11-17.** Each was put as a question with
options; the answer is the option chosen, with its description as it was shown. Like D1,
these are answers, not approved plans.

| # | Answer |
|---|---|
| D2 | "One policy": first fix the two faults that stop `status` under the new policy, then offer it to project-a and delete the old path |
| D3 | "Yes, it stands": the "Approved" of 2026-11-15 covered the readiness amendment to the charter |
| D4 | "Remove": delete the split code and keep the simple check of lap number and limit; the Codex side is handed over by file |
| D5 | "Accept all three": the three reviewer blockers Codex overruled stay in the known-issues list as minor |
| D6 | "Leave it": a deliverable started by mistake stays as it is |

**One plan for everything, asked for by the maintainer, 2026-11-17:** "we've also got all
of my feedback from project-a to address, so shouldn't we have one big plan to look into
addressing everything? We don't have to do the work all at once, but I'm assuming that
there will be some overlap in the work". Suggested in reply, not yet answered: one short
map of every item from this order and from the project-a feedback's change list
(`docs/supporting/claude-usage-feedback/changes.md`), grouped and ordered, with each
group planned and approved on its own when its turn comes. Overlap seen in that list: C8, C9 and S5 with the reviewer (steps 1
and 5 below); S6, S7 and S11 with the review-lap rules (steps 2 and 4); S3 with `status`
(step 7); RULE-12 in both lists of charter edits; and S1 to S4 and C10 rest on re-reads
being the cost, which this session's price split puts in question (95% of the five
pieces' tokens, about 15% of their list price), so the plan-meter experiment comes
before them. The order below stands until that map replaces it.

### Order of the work

**Replaced by `docs/BACKLOG.md` on 2026-11-20** (old steps → B-numbers:
`docs/supporting/backlog/plan.md`, Appendix C). The order below is kept as history.

1. **Remove the Claude reviewer route and restore `main`'s lap**, with the model, effort
   and window as flags. First, because project-a loads the plugin from this checkout (its
   sessions of 2026-11-12 ran `~/Projects/amc/common/scripts/amc_check.py`). With this
   branch checked out, project-a's next review lap does not start until a qualification is run
   and committed (seven threads; 312,205 tokens in the recorded run), and it stops again
   after each Codex CLI update (piece 3 F4, F5). By piece 3's reading the route is in
   `claude/` alone (the refusal of `main`'s lap is at `amc_codex_review.py:1100`).
   With it go the adapter's handling of attempts, `deliverable-resolve` on the Claude side,
   and the RC2 and RC-integration/claude lines of the known-issues list. The maintainer
   edits RULE-3 and RULE-12 and rewrites the addendum's RULE-3 for it (piece 4 F2, F3).
   To check in its plan: what the takeover between editions expects of the Claude side,
   and F9 above.
2. **The lap past the limit** (piece 2 F2). Second, because it reaches project-a without
   adoption and is small. Shared code: the Codex edition documents the receipt, so its side
   is handed over.
3. **The readiness records, as one change** (piece 2 F1, F3, F4, F9): split reviews and
   `.resolutions.json` go; `status` reports an unsettled subject and carries on; the triage
   row shrinks; an acceptance recorded by `<check> decision` counts. One change, because
   the parts share code. The Codex edition calls `review_admission`: handed over.
4. **One policy** (piece 2 F5, F6; piece 4 F4, F5). After 3, because under the policy as
   it is `status` can stop working. A project past intake is offered the policy; project-a
   adopts; then the legacy section, the glossary's two clauses and the second paragraph in
   each template go, and one sentence names the user's choices at the limit.
5. **Build the two things asked for.** The reviewer kept across laps, on `main`'s lap,
   tried and measured on one project-a subject (piece 3 F1); then the same-vendor reviewer for
   the Claude edition (I3). After 1 to 4, so that they are built on the small lap and one
   policy; before 6 and 7, because these are the maintainer's requests and 6 and 7 block
   nothing.
6. **The interrupted start** (piece 1 F1, piece 5 F6): running the start again finishes or
   undoes it. The maintainer's edits to RULE-22 and RULE-33 go with it (piece 4 F2).
7. **`status`** (piece 1 F2, F3; piece 2 F7).
8. **Tidy, at any point:** piece 1 F4 (the same as R3 L2-2), F5, F6; piece 2 F8, F11;
   piece 3 F13; piece 4 F6, F7, F8; R3 L2-1 and L2-3; the known-issues list (piece 5 F8).
