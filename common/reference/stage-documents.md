# AMC document stages

Read with `stage-common.md` by the spec, plan, briefs and merge stages, which draft, gate and
approve documents. `<plugin-root>`, `<common-root>`, `<check>`, `<host>`, N and
`<stage>[ phase <N>]` are as `stage-common.md` says.

## Risk check

Run it after a spec's or a plan's draft passes the pre-review gate, before the first review
lap, when `risk_check` allows: `spec-and-plans`, the spec and each plan; `spec`, the spec
only; `off`, never.
1. Commit everything the stage has produced so far as
   `<stage>[ phase <N>]: draft for risk check`, with `--allow-empty` (the gate round
   committed the draft), so the working tree is clean.
2. Read the frontmatter of `<common-root>/reference/risk-questions.md`, and get the
   installed versions (`<host>` → "Versions"). `questions_for` is
   `Claude Code <claude_code>, Codex <codex>` from that frontmatter; `checked_with` is as
   `<host>` → "Versions" gives it.
3. Spawn the scout on `roles.scout` with the questions file,
   `<common-root>/templates/risks.md`, the output path (`<deliverable-root>/risks.md` for the spec,
   `<deliverable-root>/phase-<N>/risks.md` for a plan), the spec and any plan, both glossaries,
   `<plugin-root>/AGENTS.md`, `questions_for`, `checked_with` and `caps.risks`.
4. Stray check: `git status --porcelain` must show only the report. Anything else means the
   scout changed the project: ask the user (a blocker).
5. Run the document gate on the report (subject `spec/risks` or `phase-<N>/risks`), with
   the questions file, the spec, any plan and `<plugin-root>/AGENTS.md` as the checker's
   inputs, and send-backs to a fresh scout. Its only extra check: each answer's evidence
   supports its claim.
6. Commit the report: `<stage>[ phase <N>]: risk report`, with `--allow-empty` (its gate
   round committed it).
7. If any high or medium answer has a mitigation other than "none needed", spawn a fresh
   writer on `roles.design_writer` with the draft, the report, both glossaries and
   the draft's open minor notes. Tell it to apply every high and medium mitigation to the
   draft, and to name in its final message any it could not apply, and why. A mitigation
   never assigns work to the session or leaves to the user a fact an agent can look up: it
   looks the fact up now, as the plan's writer does (`stages/plan.md` → "Draft"), and other
   work goes in a brief. Then run the
   document gate on the draft, and commit `<stage>[ phase <N>]: apply risk mitigations`
   with `--allow-empty`, with any it could not apply, and why, in the commit body.
   Mitigations of low answers are not applied.

## Approval

When a stage file says to approve documents:
- At a stop (the stage's stop name is in `stops`; the spec is always a stop), first prepare
  the approval brief (below). Then:
  - At a stop whose approval ends its stage, the spec, plan and briefs stops (and the merge,
    `stages/merge.md` → "Approval"): commit and update the progress page as
    `stage-common.md` → "Asking the user" steps 1-2 say, and ask the stage file's question
    as `<host>` → "Approval" says. It says whether the answer is acted on here ("On the
    approve answer" below) or in the next stage's fresh context, and how the run here ends.
  - At a wave stop: stage anything else the approval commit must include, then ask the user
    the stage file's question (`stage-common.md` → "Asking the user"), the approve option
    first.
- The approval brief: run the usage gate for one writer, take a snapshot as
  `stage-common.md` → "Subagents" says, and spawn a fresh writer on `roles.writer`,
  read-only, with the documents' exact current revision, their inputs' paths, and the
  review, gate and mitigation facts below by path and line range. It reads the whole document and returns a
  short report with source line references: goals and non-goals, the phases or work
  approved, important decisions, the exact checks, mitigations, accepted limitations, the
  review coverage and laps used, and what approval permits; you read only that report.
  Tell it to write no file at all, the proposals list, the known issues list and the AMC
  notes included: it returns any such observation in its report, for you to record as
  those procedures say. When it returns, run `<check> stray --since "$S0"` with no allowed
  paths; on any change, ask the user (a blocker). Reuse a brief while its revision and
  review facts are unchanged; refresh it after an edit. An approval without a stop gets no
  brief.
- On the approve answer: in one Bash call, write the question, its options and the answer,
  word for word, to `B="$(<check> temp --label approval)/body.txt"` (`stage-common.md` →
  "Commits"), then run
  `<check> approve <documents> --message "<stage>[ phase <N>]: approved by user" --body-file "$B"`.
  On `FAIL`, show the user that line and ask how to proceed. On `ok`, go on with the stage
  file; once the stage has finished, the run ends (`session.md` → "Finishing a stage").
- The question leads with the review's coverage: the laps used of `review_laps` (and any
  extra lap the user asked for), and whether the latest fixes were reviewed or only passed
  the checker. The reviewer's last verdict stays as given; an accepted finding is not a
  fixed finding.
- The question gives the reviewer's last verdict, the minor findings fixed after the last
  lap, any the user left unfixed, and the minor checker notes still open on the documents
  approved (the last round of each one's gate record, the risk report's included). If the
  risk check applied mitigations, it lists each one, one line each: the risk, one line of evidence,
  the change; then any the writer could not apply, and why. Take them from the report's
  high and medium answers and the body of the `apply risk mitigations` commit. The user may
  drop any mitigation.
- The question holds the approval brief, word for word, also kept in its decision record,
  with the documents' paths for a full reading; it does not paste the document, which is
  also where the progress shows it (`stage-common.md` → "Asking the user", `--awaiting`).
  The mitigations need no other document.
- No stop: run `<check> approve <documents> --message "<stage> phase <N>: approved after review"`.
  On `FAIL`, ask the user (a blocker) with that line. Otherwise go on.
- Edits the user asks for before approving, a dropped mitigation included, go to a fresh
  writer with the user's words, then the gate; that round's commit has the question and the
  answer in its body. Then ask the same approval question again, with no new lap unless the
  user asks for one.

## Spec-change proposal

When a checker note or review finding on a
plan needs a change to the approved `<deliverable-root>/spec.md` or to an existing entry of
`docs/GLOSSARY.md`, the plan's writer never edits them. With its plan revision, it writes
the change to `<deliverable-root>/supporting/phase-<N>-spec-change.md`: frontmatter `type: log` and
`summary: Phase <N>'s proposed changes to approved documents, applied only on approval.`,
then one `## Change <n>` per change, giving the document, its section heading, the
current text and the proposed text, word for word. A change to goals, non-goals or phases
is not proposed here: `stage-common.md` → "Changes to approved documents".
1. Gate it in each revision that writes or changes it (`stage-common.md` → "Pre-review
   gate", subject
   `phase-<N>/spec-change`), with the plan, `<deliverable-root>/spec.md` and `docs/GLOSSARY.md` as the
   checker's inputs. Extra check: each current text is word for word in its document's
   named section. The reviewer reviews it with the plan (`stages/plan.md`).
2. The plan's approval question lists each change. Without a `plan` stop, ask the same as
   a question about changing an approved document before the plan is approved, awaiting the plan and the proposal.
   Options: apply the changes; request changes (as "Approval"'s last point says); stop.
3. On approval: run the usage gate (`writer`, 1), then a fresh writer on
   `roles.writer` with the proposal, told to put each proposed text in place of its
   current text and change nothing else. Stray check: `git status --porcelain` shows
   only the documents the proposal names; otherwise ask the user (a blocker). `git add`
   them; then the plan's `<check> approve` commit takes them, with the question and the
   answer in its body (`--body-file "$B"`, `stage-common.md` → "Commits"), with or
   without the stop.
4. A usage stop before approval commits only the proposal (`stage-common.md` → "Stopping"):
   the approved documents stay unchanged.
