# AMC stage procedures

Read by the session, with the stage's file in `stages/`, when it runs a stage itself. "You" is the session.
`<plugin-root>`, `<common-root>`, `<check>` and `<host>` are as `session.md` defines them. N is `active_phase`
(`session.md` → "The loop"); `<stage>[ phase <N>]` adds ` phase <N>` for a stage that
repeats per phase.

## Setup

1. Read the plugin glossary, `<common-root>/GLOSSARY.md` with this edition's
   `<plugin-root>/GLOSSARY.md`, and, once it exists, the project's `docs/GLOSSARY.md`. Below,
   "both glossaries" means the plugin glossary (both files) and the project's, and "the charter"
   means `<common-root>/CHARTER.md` with this edition's addendum, `<plugin-root>/CHARTER.md`.
2. Settings are the JSON from `session.md` → "Setup" (`<check> settings`, run once): use
   `send_backs`, `review_laps`, `caps`, `stops`, `risk_check`, `design`, `roles` and
   any host setting `<host>` names from it. Don't run `<check> settings` again.
3. Read documents as "Subagents" says: frontmatter, and only the part a step names.
4. Resume from the committed records. If
   `<deliverable-root>/supporting/handoff.md` exists and its `summary` names this stage (and phase), read
   it. Don't redo a step whose result is committed: a draft, a gate round, a lap file, a
   report, risk mitigations, a saved fix. Go on from the last lap file's `## Open findings`
   and every standing `## User decision` in this subject's lap files, all of them: "accept
   as is" and "leave unfixed" decisions included. Read only those sections, not the earlier
   prompts and replies, and keep each decision's scope and any later reversal by the user; a
   later lap's NOT RESOLVED never revokes an earlier acceptance. Read any `## Outcome` after
   the last lap's findings: reuse its saved fix and gate while their subject is unchanged,
   and when it records a follow-up lap due, run that lap next, not the fix again; a saved
   fix alone does not finish the review while laps remain. A gate goes on from its gate record ("Pre-review
   gate"), instead of rerunning: read only its last `## Round` and any `## User decision`
   after it (`grep -n '^## '` gives their lines), for the open notes, the checked commit
   and the send-back count. That round stands while its work is unchanged (a document:
   `git diff --quiet <the round's commit> -- <files>`; a change: its `Checked:` is the
   worktree's HEAD); otherwise run the next round. An incomplete round (`(full, incomplete)`)
  never stands: run the next round as "Pre-review gate" step 2 says for one.
5. Resume decisions from `session.md` → "Resume". Intake's kept record, decision
   records and side notes follow that section, without a writer or a gate. Other edits the
   user kept in the main checkout go to a fresh writer for the document they touch, with the decision,
   then the pre-review gate, then a commit `<stage>[ phase <N>]: resume: <what>` with the
   question and the answer in its body ("Commits"). Kept edits outside `docs/` → ask the
   user (a blocker). A kept brief worktree: `stages/build.md` → "Markers". Never discard
   work: no `git reset`, `git checkout --`, `git clean` or `git stash drop`.

## Subagents

- Every subagent is spawned as `<host>` → "Subagent" says, with a description that starts
  `amc <stage>[ phase <N>]` exactly (`amc intake` in intake), completed as that action says:
  token use is attributed by that start. Its `model` and `effort` come from `roles`: `roles.design_writer` for
  a writer of the spec or a plan and for the designer, `roles.writer` for any other writer
  (briefs, the closeout), `roles.checker` for the checker, `roles.scout` for the scout. A
  builder takes its brief's `model` and `effort`.
- Documents: spawn the writer with paths in the "Hand-in" form to the template, the output file, the
  inputs, both glossaries, the project's `docs/PROPOSALS.md`, and the caps. Give notes from
  a send-back or review in the prompt.
- Writers' stray check: before spawning a writer, or a parallel batch of writers,
  run `S0="$(<check> temp --label writer-snapshot)/before.json"` and
  `<check> snapshot --out "$S0"`. After they return, run
  `<check> stray --since "$S0" --allow <every file their tasks name> docs/PROPOSALS.md
  docs/supporting/amc-notes.md <deliverable-root>/supporting/issue-candidates.md`, adding
  `docs/GLOSSARY.md` when a task allows new terms, and `docs/KNOWN-ISSUES.md` only for a
  task that names the committed decision record it applies (the user's decision): a line added unprompted must
  fail the stray check. Drafts dirty before the snapshot are not theirs. On
  `FAIL`, ask the user (a blocker) with those lines.
- Code: spawn the builder with the brief path, the worktree path that the build stage
  created, the phase branch and the spec's `checks`; never in a worktree of the host's own
  making (`<host>` → "Subagent").
- Design: the designer runs only in intake, as `stages/intake.md` → "Design" says. Stages read the saved design in `<deliverable-root>/design/` when it exists.
- Checking: the checker reads the work in the pre-review gate: all of it in a `full`
  round, the open notes and the fix's diff in a `recheck`. You read only frontmatter and the
  part a step names, such as one row of the plan's table; never a whole document or diff.
- Every send-back or fix goes to a **fresh** subagent with the notes.
- Never draft a document or write code yourself. Keep your own context small: use
  `<check> status --compact`, the current wave's brief frontmatter, and the records a step
  names. Workers read their full inputs and return short reports (aim under 30 lines): the
  paths they changed, commit and check results, and findings to act on; raw logs stay in
  files (`<check> temp`). Read only the error excerpt the next decision needs.
- A problem with AMC itself (a template, procedure or script): add one line
  `- YYYY-MM-DD — <where> — <problem>` to the project's `docs/supporting/amc-notes.md`. If it
  is missing, create it with frontmatter `type: log` and
  `summary: Problems with AMC itself found in this project's runs, for the maintainer.`
  Never write to `<plugin-root>` or `<common-root>`.

## Hand-in

Each subagent's task carries the facts it needs, by path in the form below and, where only part of a
file matters, line range. It names what the subagent must not read: `docs/supporting/` by
default, any document outside its inputs, and the project's denied paths
(`<host>` → "Project files"), with: "never name these in a command, not even to exclude
them; search the folders you need".

Path form: a file in the project by its path from the project root; a brief's worktree as
`<worktree-root>/phase-<N>-<S>`, a file in it as `<worktree>/<path>`; a file outside the project
under the home folder as `~/…`; one outside both by its path from the project root (`../…`).
Never an absolute path. A subagent starts at the project root, so a shell takes these as they are;
a file tool that asks for an absolute path gets the output of `pwd` (or the home folder for `~`)
joined to it in that call only. The task tells the subagent to keep paths out of what it writes
(document, record, report, final message, commit message, its `read:` line): it quotes each path
as the task gives it. Outside the project a subagent reads or runs only installed tools and what
`stage-common.md` → "Run boundary" allows.

## Run boundary

What AMC's agents, scripts and tests write stays in the project, setup included. Nothing goes under
`/tmp`, the host's scratch folder included. The host's own files are outside the boundary.

Every test run and check, at the gate and the merge included, sets `TMPDIR` to the test temp
folder: `T="$(<check> temp --label <x>)"`, then `TMPDIR="$T" <command>`. In a brief's worktree:
`<check> temp --root <worktree> --label <x>`.

Reads outside the project, besides the plugin's own files. This list is the authoritative one:
- the user's own instruction files;
- a repo to resemble, being the one on the spec's `Resembles:` line;
- the reviewer's session files, for the usage gate and a lap's metadata;
- this project's own session transcripts, only for a token report the user asks for;
- the leak check's run-time inputs (the private list and the project folder names), read only by it;
- the host's user settings file, one key only, only where `<host>` → "Usage" names it.

Runs: installed tools as usual; a tool build the plan names for a proving test, only by that
test's brief, from the path it gives, writing only in the test temp folder.

A project's test that fails for want of a folder outside any repository: add a maintainer note naming
the test (`docs/supporting/amc-notes.md`'s usual line), then the usual failure path ("Send-back").

## Usage gate

Before each batch of subagents, check usage as `<host>` → "Usage" says, with the batch's role
(`design_writer`, `writer`, `checker`, `scout` or `builder`) and the number about to start,
never the whole queue when a smaller batch starts. Before each review lap, check it for one
lap. The answer is one of:
- `ok`: go on.
- `fits <k> of <n>: …`: start k of them now; the other n − k are the next batch, gated
  again once these return. A `; unknown: …` part is told as `unknown` says.
- `unknown …`: go on; tell the user once per stage which windows are unknown.
- `stop: <window> <pct>% resets <time>` (exit 1): start nothing; follow "Stopping".

Before a review lap, `<host>` → "Review lap" says first whether another reviewer takes the lap;
only when none can, follow "Stopping".

## Pre-review gate

Every draft and change passes it before review, approval or a merge. It runs in
rounds, each committed in the subject's gate record.

**Gate records.** `<deliverable-root>/supporting/gates/<subject>.md`, always in the project's main
checkout, never in a brief's worktree. Subjects: `spec`, `spec/risks`, `phase-<N>/plan`,
`phase-<N>/risks`, `phase-<N>/brief/<slug>` (a brief document), `phase-<N>/wave-<M>/<slug>`
(its change), `phase-<N>/closeout`, `phase-<N>/spec-change`. Create it at its first round
with frontmatter `type: log` and
`summary: Pre-review gate of <subject>: each round's checker notes, word for word.`

**Revisions.** The draft is the first revision. Each later change to the work is the next: a
send-back, a fix for a review finding, the minor fix, risk mitigations, edits the user asks
for, a resume edit. `send_backs` counts per revision.

**A round.** r is one more than the last `## Round` in the gate record, or 1.
1. Commands. Read only their pass/fail output.
   - Document: `<check> frontmatter <file>` and `<check> caps <deliverable-root>`, then each
     command in `doc_checks` from the frontmatter of `<deliverable-root>/spec.md` (in the spec
     stage, the draft's), from the project root. The full `checks` run only at build
     and merge.
   - Change, in its worktree: the brief's `test`, every command in the spec's `checks` (each with
     `TMPDIR` set to the test temp folder, as `stage-common.md` → "Run boundary" says), and
     `<check> diff <brief> --base <phase branch>`.
   - A failure: "Send-back" with the output word for word. No checker runs, and the round
     is not recorded.
2. Checker: run the usage gate (`checker`, 1), then spawn the checker. Its task holds
   only what this step and the stage file name:
   - `full`, for the subject's first round and the first round of a document drafted anew
     (a spec revision, a rerun's closeout, a new risk report): the draft (a change: the
     worktree, the brief and the phase branch), its inputs (those the stage file names for
     the checker, otherwise the writer's), both glossaries, the charter (both files) for a
     document, the stage's extra checks, and r. Its `Must read:` line lists what it must
     read: a document: the draft, its inputs, the charter and both glossaries; a
     change: the brief, its inputs, the project's `docs/GLOSSARY.md`, `diff`, and each file
     the change touches (`git -C <worktree> diff --name-only --diff-filter=d <phase
     branch>...HEAD`); the plugin glossary is given, not required. The `Must read:` line takes the "Hand-in" form
     for every path (a changed file as `<worktree>/<path>`). The session's `read:` check still
     matches because the checker is told to quote each path as given.
   - `recheck`, every other round: the open notes, word for word with their ids (the last
     round's still open, less any the user accepted, plus for a fix the review findings it
     addresses, with their ids `L<k>-<n>`), the diff command, and r. Diff, document:
     `git diff <previous round's commit> -- <the subject's files>`, that commit being
     `git log -1 --format=%h -- <gate record>`; change:
     `git -C <worktree> diff <before>..HEAD -- <each entry of the brief's files>`, `<before>`
     the previous round's `Checked:`. The pathspecs keep out what a "merge phase before fix"
     brings in from other briefs. Name any affected-boundary evidence needed to
     check the correction and protect required behaviour; do not add unrelated hardening.
   - A `full` reply whose `read:` line lacks a path under its task's `Must read:` (never an
     optional one), or has no `read:` line, is an incomplete round: record it (step 3) as
     `## Round <r> (full, incomplete)` with a `- Missing: <paths>` line after `Send-backs`,
     commit it as `<stage>[ phase <N>]: gate <r> on <subject>, incomplete` (step 4), and run
     round r+1 as `full` with a fresh checker, without asking. Its task also gives the
     incomplete round's notes, word for word with their ids, which it settles first; they
     stay open until a later round settles them. A second incomplete round in a row: ask
     the user (a blocker).
3. Append the round to the gate record, never rewriting an earlier one:
   ```
   ## Round <r> (full|recheck)

   - Checked: <change: `git -C <worktree> rev-parse --short HEAD`; document: this commit>
   - Send-backs: <so far in this revision> of <send_backs>, revision: <revision>

   <the checker's reply, word for word>
   ```
   `<revision>`: draft, fix of lap <k>, minor fix of lap <k>, risk mitigations, user's
   edits, or resume edit.
4. Commit it in the main checkout, with the draft for a document:
   `<stage>[ phase <N>]: gate <r> on <subject>, pass` when no blocking note is open, otherwise
   `<stage>[ phase <N>]: gate <r> on <subject>, <b> blocking <m> minor`, counting the notes
   open after this round.
5. No blocking note open: the gate passes. Otherwise "Send-back".

**Open notes.** A note is blocking when it stops the deliverable or its next stage (the next
agent unable to act included), breaks a constraint of the spec, or breaks behaviour that
worked; any other is minor. A note stays open until a recheck, or a retry of an incomplete
round, says `resolved`, or the user accepts it. Open minor notes never send work back: give
them, word for word with their ids, to the next subagent that revises the work (a
send-back, a fix for a review finding, the minor fix, risk mitigations) and to its recheck.
Any still open are listed in the approval question (`stage-documents.md` → "Approval").

**Caps.** A writer still over its cap after tightening proposes a split; that is not a
send-back. A brief is split into two as a small correction to the plan's table, and
each half gets a fresh writer. Any other document: ask the user, with the writer's proposed
split.

Nothing reaches review, approval or a merge without passing the gate, or the user accepting
its notes ("Send-back").

## Send-back

When a round leaves a blocking note open, or a command failed:
1. Fewer than `send_backs` send-backs so far in this revision: send the work to a fresh
   subagent of its role (writer, scout or builder) with the open notes, blocking and minor,
   word for word with their ids, or the failed command's output. Then the next round.
2. `send_backs` reached: the work never goes to review. Ask the user (a blocker) one plain
   question saying what still fails and what each attempt changed, one line each. Options:
   - blocking notes open, every command passing: one more attempt; accept it with the open
     notes; stop;
   - a command failing: one more attempt; stop. Accepting covers checker notes only: the
     commands must pass before any review or merge.
3. One more attempt: exactly one send-back and its recheck. Still failing: step 2 again.
4. Accept: append `## User decision` to the gate record, with the question, its options and
   the answer word for word, and commit it:
   `<stage>[ phase <N>]: gate <r> on <subject>, accepted by user`. The accepted notes are no
   longer open, and the gate passes.
5. Stop: "Stopping".

## Review lap

From lap 3, a lap reads only the earlier findings and the fix's diff, with the affected-boundary evidence it needs.

k is the lap's number: one more than the highest lap file committed for the subject. The
previous lap file is lap k-1's. Before either host dispatches any review, run
`<check> review-admit --root <project root> --subject <subject> --lap <k>`. It admits lap k
only when k is that next number and, past `review_laps`, when committed lap k-1 holds the
user's answer: a `## User decision` section after its `## Open findings`, dated or not,
with text under it (step 6). `<check> review` makes the same check before it records, so a
committed lap is never written a second time. A failed check starts no reviewer and
consumes no lap.
1. Check usage for one lap. Fill the matching template (`review-document`,
   `review-briefs` or `review-change` in `<common-root>/templates/`), replacing every `<…>`
   and keeping only the paragraph for this lap: lap 1, lap 2, or lap 3 and later. From lap
   2, paste the previous lap file's `## Open findings` list verbatim where it asks, with
   every standing decision from this subject's lap files (step 4). From lap 3, the previous
   lap's commit is `git log -1 --diff-filter=A --format=%H -- <previous lap file>`: the
   commit that added the lap, not a later outcome or decision appended to it, so the diff
   still holds its fixes. The previous lap's reviewed commit is the `reviewed` field in its
   frontmatter. Write it to `P="$(<check> temp --label <subject>-lap-<k>)/prompt.md"`, with
   each `/` in the subject as `-`; each retry gets a fresh folder.
2. Run the lap as `<host>` → "Review lap" says, from the project root (or the brief's
   worktree for a change). It gives the reply, `$P.json`, and the lap's metadata,
   `$P.meta.json`: the reviewer that ran, its session, model and effort.
3. Run `<check> review "$P.json" --prompt "$P" --meta "$P.meta.json" --out <project root>/<deliverable-root>/supporting/reviews/<subject>/lap-<k>.md --summary "<one line>" --lap <k> [--phase <N>] [--previous <previous lap file>] [--reviewed <sha>]`.
   `--previous` is required from lap 2. `--reviewed`, for a change only, is
   `git rev-parse HEAD` in the worktree. Output:
   `open_blocking=<n> open_minor=<n> verdict=<v> written=<path>`.
   Subjects: `spec`, `phase-<N>/plan`, `phase-<N>/briefs`, `phase-<N>/wave-<M>/<slug>`.
   Lap files always go in the project's main checkout, never in a brief's worktree, where
   they would fail the diff check. If the reply or the metadata is invalid, ask the user (a
   blocker) with the error. Otherwise commit the lap file there, with any lap
   records `<host>` → "Review lap" names, together with the reviewed documents when the
   subject is a document or the brief set, so the findings' line numbers point to a
   committed version: `<stage>[ phase <N>]: review lap <k>, <verdict>`.
   Commit it before dispatching another fixer or starting the next lap.
4. The lap file's `## Open findings` lists every finding still open at that review,
   blocking and minor, each with a stable id kept across laps; the command's counts are
   that reviewer's view. A finding is blocking when it stops the deliverable or its next
   stage (the next agent unable to act included), breaks a constraint of the spec, or breaks
   behaviour that worked; any other is minor. Collect the standing decisions from all this
   subject's lap files ("Setup" step 4): a finding the user accepted as is or left unfixed
   is not fixed, never relabelled as fixed, and never starts a fix or a lap; later prompts
   give those decisions with the unchanged `## Open findings` list, so the reviewer can say
   NOT RESOLVED honestly without reopening an accepted limitation. A new regression is a new
   finding. Below, `open_blocking` and `open_minor` mean the findings still open and not
   accepted. Blocking fixes follow step 5; minor fixes follow step 7 and also get a
   follow-up lap while laps remain.
5. `open_blocking` > 0 and k < `review_laps`: send every open finding, blocking first, with
   the gate's open minor notes, to a fresh subagent to fix; then the gate (a recheck whose
   open notes are those findings and notes); record the saved fix and the lap now due in an
   outcome (step 8); then lap k+1.
6. `open_blocking` > 0 after `review_laps` laps: ask the user once what to do with the
   open blocking findings that have no decision: accept them as they are, have them fixed
   with no further review, or allow one more lap. Append `## User decision` to that lap
   file, with the question, its options and the answer word for word, and commit it with its
   decision record ("Commits"). Each choice leaves its record. Accepted: each accepted
   finding gets a line in the known issues list ("Known issues") that links that decision
   record. Fixed with no further review: a fresh subagent fixes them, then the gate (a
   recheck), and the outcome (step 8) reports them as not re-reviewed. One more lap: the
   answer, once recorded there and committed, allows one more lap of that subject, never a
   reset; `<host>` → "Review lap" names any further record a host keeps for it. An extra
   lap is listed in the closeout with its reason. A change to the requirement follows the
   rule on changes to approved documents.
7. Minor fix. Once no blocking finding is open or each has the user's decision, and
   `open_minor` > 0 or the gate records under review have open minor notes (the subject's
   own; for the brief set, `phase-<N>/briefs`, every brief's `phase-<N>/brief/<slug>`
   record): a fresh writer (documents) or builder (a change) fixes every open minor finding
   of lap k, the last lap, and the gate's open minor notes, then the gate (a recheck).
   Commit a document fix as `<stage>[ phase <N>]: fix minor findings of lap <k>`, with
   `--allow-empty` when its gate round committed it; a builder's own commits start with the
   brief path. For each minor finding the fixer could not fix, ask the user one plain
   question: leave it unfixed, or one more attempt. Record the answer as in step 6, under
   `## User decision` in lap k's file. An attempt goes to a fresh fixer, then the gate. A
   finding left unfixed gets a line in the known issues list ("Known issues"). Record the
   saved fix and its review coverage in an outcome (step 8). Then, if k < `review_laps` and
   the subject's content changed, run lap k+1 and go on from step 4: a fix of minor checker
   notes alone included, never a lap only for bookkeeping or for an unchanged subject whose
   findings the user accepted. After the limit, minor fixes get the checks only (the gate)
   and are reported as not re-reviewed, in the outcome and in any approval question covering
   them; another lap needs the user's explicit request. A bookkeeping change causes no lap.
8. The review is done when no follow-up lap is due and every finding is accounted for: each
   blocking one resolved, accepted by the user, or fixed with no further review by the
   user's decision (step 6), each minor one fixed or left by the user's recorded decision. A
   checker pass never replaces a follow-up lap due under step 7. After each saved fix, and
   at completion, append a dated `## Outcome` below the latest lap file's existing sections,
   keeping the reviewer's reply and the historical `## Open findings` as they are: each
   affected finding id with its fix commit and gate round or later lap, or the user's
   decision and its known issues line; the laps used and left; the reviewed and fixed
   commits; and `follow-up review: due`, `complete` or `not performed: lap limit reached`. A
   gate-only fix is checker-verified, not reviewed. Commit each outcome in the main checkout
   as `<stage>[ phase <N>]: outcome of lap <k> on <subject>`, before any merge, question,
   dispatch or another builder's stray check. Resume goes on from the latest outcome with
   the lap, the gate and the decisions; an outcome stands only while its subject is
   unchanged.

## Asking the user

Ask where a step says to ask the user; a blocker is a problem you cannot resolve yourself.
1. For an intake interview question, keep the record on disk as `stages/intake.md` says,
   without a commit. Otherwise commit as "Commits" says (its last point).
2. Update the progress page ("Progress page") with the activity, `--question "<the question>"`
   and one `--awaiting <path>` per document the user must read to decide: those the stage
   file lists after `Awaiting:`, or the changed document for a change to an approved document; none for
   other questions.
3. Ask (`<host>` → "Ask"): one plain, self-contained question; two to four options, each a
   label and a description; the recommended one first, its label ending ` (Recommended)`. For an
   approval, the approve option is always first, recommended or not. Anything the user must
   read to decide is in the question or, through `--awaiting`, on the progress page, never
   only a file path. When the host shows no progress, or that update failed, the
   question names each awaited document's path and its frontmatter `summary`.
4. Act on the answer, and record it word for word with its question in the commit or record
   that acts on it: an approval's or a decision's commit body ("Commits"), or a
   `## User decision` section.
5. At the spec, plan, briefs and merge stops, step 3 is `<host>` → "Approval" (`stage-documents.md` →
   "Approval", `stages/merge.md` → "Approval"), which says how the run goes on. At a wave stop:
   once the answer is acted on and the stage has finished, the run ends (`session.md` →
   "Finishing a stage"). Any other question: go on in this context. A "stop"
   answer: "Stopping".

## Commits

- Commit message: `<brief path>: <what>` for brief work. Any other commit is
  `<stage>: <what>`, or `<stage> phase <N>: <what>` for a stage that repeats per phase. An
  approval commit ends with `approved by user`, or `approved after review` without a stop.
- A commit that acts on the user's answer has in its body the question, its options and the
  answer, word for word. In the same Bash call as the commit:
  `B="$(<check> temp --label commit-body)/body.txt"`, write
  `Question: <question>`, `Options: <label> — <description> | …` and `Answer: <answer>` to
  it with a quoted heredoc (`cat > "$B" <<'EOF'`). Then save it as a decision record: `<check> decision --body-file "$B" --label <stage>[-phase-<N>]-<what>` prints
  its path; `git add` that path so the commit carries it. Before a merge (`git merge`
  refuses a staged change, and `stages/merge.md` → "Inputs" needs a clean checkout) or any
  step whose clean or stray check comes before the commit (a spec-change proposal's
  writer), commit the record alone first instead, as `<stage>[ phase <N>]: decision
  record`. Then pass the body: `--body-file "$B"` to `<check> approve` or `gh pr merge`, or
  `-m "<subject>" -m "$(cat "$B")"` to `git commit` or `git merge`. An answer recorded under `## User decision` in a lap or gate record gets a decision
  record too. Intake's interview answers need none: the intake record holds them word for
  word.
- Unsolicited steering, an instruction the user gives without being asked, is recorded the
  same way, with `Question: (none: unsolicited)` and `Options: none`, in the commit of the
  work it changes. An approval already given stays valid within its recorded scope: never
  ask it again only because the context changed.
- A milestone commit whose content a gate round already committed is made with
  `--allow-empty`, keeping its subject and body.
- Everything a later "why" question could need is committed. Uncommitted work is lost.
- Before asking the user, commit your work, except an ongoing intake's record, kept on disk
  between interview questions (`stages/intake.md`), and what is staged for an approval
  commit: `git status --porcelain` in the main checkout shows nothing else.

## Changes to approved documents

- A small correction keeps the meaning. Make it and commit it as
  `<stage>[ phase <N>]: small correction: <what>`.
- Any other change: ask the user one plain question, awaiting the document it changes
  ("Asking the user"). On approval, make it and commit it as
  `<stage>[ phase <N>]: change approved by user: <what>`, with the question and the
  answer in its body and its decision record ("Commits"). The question names the exact
  behaviour that changes and where; never infer an answer. A change that drops behaviour
  links that record from its known issues line ("Known issues").
- Either, made in any stage, runs the pre-review gate as a recheck on what it changes, its
  diff being the change's: subject `spec` for `<deliverable-root>/spec.md` and `docs/GLOSSARY.md`,
  `phase-<N>/plan` for the plan, `phase-<N>/brief/<slug>` for a brief.
- A change the user approves that drops behaviour gets a line in the known issues list
  ("Known issues"), committed with it.
- Neither of these starts a new review lap. A change to goals, non-goals or phases goes back
  through `amc:spec`, with its review and approval: ask the user (a blocker), with the
  options stop, then run `amc:spec <the change>`; or drop the change. On stop, follow
  "Stopping", with `resume:` `amc:spec <the change>`.
- A plan's spec-change proposal: `stage-documents.md` → "Spec-change proposal".
- The closeout writer finds these changes in the phase's `git log`, with their bodies.

## Known issues

`docs/KNOWN-ISSUES.md` holds only the project's accepted limitations, one line each,
`- YYYY-MM-DD — <issue> — <where> — <why not now> — <worth fixing when> — decision: <path>`,
the path being the decision record that holds the user's decision on it.
- A `candidate issue:` line in a builder's report or a writer's final message is a candidate, not an acceptance: add it word for word to
  `<deliverable-root>/supporting/issue-candidates.md` (frontmatter `type: log`; create it
  when missing), with its source (brief or gate), where it is, its disposition and, once
  decided, the decision's path. No candidate is discarded for being speculative or disputed.
  Commit each addition or update at once, as `<stage>[ phase <N>]: candidate issues from
  <source>`, before another builder's stray check or any question, even when the user's
  decision waits until the merge. Never add it to the known issues list directly: writers
  and builders never accept a limitation for the user.
- A candidate is fixed within scope or put to the user. Reuse an earlier decision only when
  the checker confirms that its question, answer and scope cover this same issue, where it
  is and the same disposition. Otherwise ask the user once, as "Asking the user" says: fix
  it within scope, leave it open with a reason, or stop (a scope change follows the rule on
  changes to approved documents). It is a real decision in every mode. Ask when it is found,
  or, for an observation outside the work that blocks nothing, before the merge approval. A
  limitation that breaks an approved test or requirement is a blocker, not an observation.
- Only a decision of the user adds a line: a finding the user left unfixed or accepted as is
  ("Review lap" steps 6 and 7), a change to an approved document that drops behaviour, or a
  candidate the user left open. Commit its decision record first, link it from the line, then
  run `<check> issues --base main`: each new line must link a committed, unchanged record
  that names its issue and where it is and holds the user's answer. That check does not read
  the answer: the checker of the gate that covers the line reads each linked question,
  options and answer and confirms the user's explicit decision to leave it open, within
  scope, and its round records that. A stop, a fix request or an unrelated approval is no
  acceptance. Keep the decided candidate's history in the candidates file.
- Never take work from it: only the user moves an issue into work, through the spec, a plan
  or a change to an approved document. The brief that fixes one has the file in its `files`
  and removes the line.

## Secrets

Never write keys or tokens to a commit, a log or `docs/supporting/`. Replace any you meet
with `[SECRET:<name>]` first.

## Progress page

When the host shows no progress, or it cannot be updated (`<host>` → "Progress page"), skip
this silently.

**Update** only at: the stage starting and ending, each question ("Asking the user"), each
wave starting and ending, and each lap verdict. An update never takes a turn of its own:
step 1 joins the Bash call of the step's own command (a commit, a lap, a merge), and step 2
goes in the same message as the next tool calls.
1. `S="$(<check> temp --label status)/status.json"`, then `<check> status --activity "<what is happening now, in a few words>" --out "$S"`.
   For a question, add `--question` and `--awaiting` as "Asking the user" says.
2. Write `$S` to the page as `<host>` → "Progress page" says (Update).
3. A failed update never stops the stage. Say so once and carry on.

## Finishing

When the stage's work is done, commit everything it produced: `git status --porcelain` in
the main checkout shows nothing. Nothing a later stage needs may stay uncommitted: once
context is cleared, the next stage reads only the committed records. Then go on with `session.md` →
"The loop" step 8.

## Stopping

On a usage gate `stop:`, or when the user's answer is to stop:
1. Start nothing new. Wait for running builders: each commits its own work in its worktree.
2. Write `<deliverable-root>/supporting/handoff.md`: frontmatter `type: log` and a one-line `summary`
   starting `<stage>[ phase <N>]:`, then what is done, what was in flight, and what comes
   next.
3. Commit it with all work in progress, as `wip: <stage>[ phase <N>]: <what>`.
4. Check that `git status --porcelain` in the main checkout is empty.
5. Update the progress page, with the activity "stopped".
6. Show the user the `stop:` line after a usage stop. Print `resume: <command>`: the command
   that started the run, with its argument, unless a step names another. Release the lock
   (`session.md` → "Run lock") and end the run.
