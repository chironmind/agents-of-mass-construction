# AMC host: Claude Code, at a stop

Read at the spec, plan, briefs and merge stops, and in the context that acts on their approval.

## Approval

At the stops whose approval ends their stage, the spec, plan, briefs and merge stops, the
approval is plan mode's clear-context dialog (the addendum): one answer
approves, clears context and carries the run on. Release the lock (`session.md` → "Run
lock") and ask with "Approve form", its heading holding the stop's question with
everything `stage-documents.md` → "Approval" lists, the approval brief included. The run here
ends with the dialog; "An approval with the clear" acts on the answer, in the fresh context
or in this session. Where that dialog is not available ("Approve form"), "Approve form" says how the
question is asked instead, and the answer is acted on in this session. A wave stop and every
other question use `host-claude.md` → "Ask".

## Approve form

Steps 1, 2 and 4 of `host-claude.md` → "Clear" apply to the approve form.

   Approve form, `<Next>` being the next command once the approval is committed
   (`/amc:pbbm`, or none after the last phase's merge) and `<Resume>` the stop's own command
   (`/amc:spec` for the spec, otherwise the command that ran the stage):
   ```
   # Approve: <the stop's question, with everything stage-documents.md → "Approval" lists>
   Approval: <stage>[ phase <N>]; documents: <the paths, or <branch-root>/phase-<N> for a merge>; message: <the approve or merge commit subject>
   Next: <Next>
   Resume: <Resume>
   Deliverable: <id, or none>
   Plugin root: <absolute plugin root>
   Common root: <absolute common root>
   Host file: <absolute plugin root>/reference/host-claude.md
   On approval: read <common root>/reference/session.md and follow "The loop" for <Next>
   (<Resume> when Next is none) from step 1; after its "Setup", check the Deliverable line
   as `host-claude.md` → "Clear" says; after step 4,
   `<plugin root>/reference/host-claude-stops.md` → "An approval with the clear" records this approval. If it fails before the approval is committed, or the amc:amc-*
   agents are not available, tell the user to restart with plain `claude` (marketplace
   install, `amc@amc`) or `claude --plugin-dir <plugin root>` (local copy) and type <Resume>.
   ```

Any other answer:
- A `Yes` that keeps context. Approve form: take the run lock (`session.md` → "Run lock") and follow "An approval with
  the clear" here; it says how the run goes on.
- `No, keep planning`. Plan mode stays on, so nothing can be written or committed. Approve form, at the spec, plan or
  briefs stop, with the user's text: the text is their change request. Write the plan file
  again, headed `# Change request: <the user's words, word for word>`, then
  `For: <the approve form's heading text>`, the approve form's `Approval:`, `Resume:`,
  `Deliverable:`, `Plugin root:`, `Common root:` and `Host file:` lines, `Next: <Resume>`, and
  `On approval:` as the approve form's, applying this change request; call ExitPlanMode and
  read its answer as this list says. Without text, or at the merge stop: say that nothing
  changed and everything is committed, and to type `/clear`, then `<Resume>` to be asked
  again.
- Plan mode declined or not loaded, or no clear option in the settings. Approve form: take the run lock and ask the
  stop's question with `host-claude.md` → "Ask", the approve option first (the merge: merge, or stop). On
  approve, write `B` as `stage-common.md` → "Commits" says and act as "An approval with the
  clear" step 3 says; edits go as `stage-documents.md` → "Approval" says,
  then ask again; stop: `stage-common.md` → "Stopping". Then release the lock and give the
  clear form's message.

What the session receives, for the record ("An approval with the clear"):
`Options: plan mode's approval dialog (its labels do not reach the session)`; `Answer:` the
opening of the fresh context's first message, `Implement the following plan:`, or, in the
session that asked, the tool result `User has approved your plan`. A change request's
declining answer: `No, keep planning: <the user's words>`.

## An approval with the clear

A stop's approval, or a change request, given in the dialog that also clears context
("Approve form"). It runs with the run lock held: in a fresh context after
`session.md` → "The loop" step 4, or in the session that asked, after an approval that kept
context.
1. The handoff's `Approval:` line gives the stage, N, the documents (`<branch-root>/phase-<N>`
   for a merge) and the commit subject; `Next:` and `Resume:` give the commands. Its
   `Deliverable:` line was checked after "Setup" (`host-claude.md` → "Clear"): an approval is acted on only in
   the deliverable it was asked in.
2. Write `B="$(<check> temp --label approval)/body.txt"` with what this session received, word for word: `Question:`
   the handoff's heading text, then `Options:` and `Answer:` as "Approve form" says this host passes
   them on. For a change request, the approval it answers comes first: `Question:` its
   `For:` line, then the declining answer as "Approve form" gives it.
   Save it as a decision record and commit it alone, as `<stage>[ phase <N>]: decision
   record`, before acting (`stage-common.md` → "Commits"): a merge needs a clean checkout,
   and a spec-change proposal's stray check allows only its documents. `B` stays the body of
   the approval or merge commit.
3. Act on it:
   - `# Approve:`, a document stop: at a plan stop, apply the spec-change proposal first
     (`stage-documents.md` → "Spec-change proposal"); then run `<check> approve` as
     `stage-documents.md` → "Approval" → "On the approve answer" says, with `--body-file "$B"`.
     On `FAIL`, show the user that line and ask how to proceed.
   - `# Approve:`, the merge: `stages/merge.md` → "Inputs" (the branch, the briefs, and
     `checks` and `merge` from the spec), then its "Merge" with `B`, the phase's name from
     its plan; then commit everything it produced: `git status --porcelain` shows nothing.
   - `# Change request:`: the user's words go to a fresh writer as `stage-documents.md` →
     "Approval" says for edits the user asks for, with `B` in that gate round's commit body.
4. Go on:
   - An approval, in a fresh context: `session.md` → "The loop" step 5, in this context; after
     a merge, that is the next phase's plan stage.
   - An approval, in the session that asked: update the progress page with `<Next>` as the
     activity, release the lock, and have the user clear context and go on to `<Next>`
     (`host-claude.md` → "Clear", the clear form's message); with no `<Next>`, say that every phase
     in the spec is done. End the run.
   - A change request: ask the stop's approval again (`stage-documents.md` → "Approval"), with
     no new lap unless the user's words ask for one.
