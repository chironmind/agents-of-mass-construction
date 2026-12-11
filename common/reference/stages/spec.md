# Spec stage

Resolve the current deliverable as `session.md` → "Setup" says. A revision request
cannot reopen a completed delivery: preserve it as recorded unapplied project input and
point to `amc:intake` for a new delivery. With intake incomplete, preserve it as an intake
change and finish intake first. Revisions of the approved spec affect only the unfinished delivery.

Follow `<common-root>/reference/stage-common.md` and `<common-root>/reference/stage-documents.md`
throughout. The spec has no phase.

## Inputs

- The spec stage runs on `main`, including a revision during a phase. If another branch is
  checked out, switch to `main` with a clean working tree, or ask the user (a blocker).
- `<deliverable-root>/supporting/intake.md` must be committed. If it is not, ask the user (a blocker):
  intake (`amc:intake`) comes first.
- If the run has a revision request (`amc:spec <request>`) and `<deliverable-root>/spec.md` has
  `status: approved`, this run revises it as a change to an approved document (goals, non-goals or phases). Record
  the request word for word in the commit that sets the spec back to `status: draft`:
  `spec: revision requested by user: <request>`. While the run has a revision
  request, the review and gate subject `spec` is `spec/revision-<r>`, where r counts the
  revisions so far.

## Draft

1. If `docs/GLOSSARY.md` does not exist, copy `<common-root>/templates/glossary.md`
   there and fill in its frontmatter. If `docs/PROPOSALS.md` does not exist, copy
   `<common-root>/templates/proposals.md` there and replace its `<…>`. Likewise
   `docs/KNOWN-ISSUES.md` from `<common-root>/templates/known-issues.md`.
2. Spawn the writer on `roles.design_writer` to write `<deliverable-root>/spec.md` from
   `<common-root>/templates/spec.md`. Inputs: the intake record, `<deliverable-root>/design/` when it
   exists, and, for a revision, the approved
   spec and the request. Tell it:
   - each decision cites the intake question it came from, as `(intake Q<n>)`;
   - each design choice in `<deliverable-root>/design/` the spec relies on is a decision, citing the
     intake question it came from: the design offer, a gap or a change request;
   - `checks` holds the exact commands from intake, `doc_checks` intake's exact commands
     that check documents or `[]`, `merge` is `local` or `pr` from the merge answer, and
     `phases` holds short names, one per phase, in build order;
   - `checks` runs a formatter in its check mode (such as `--check`), never one that
     rewrites files, and covers what the project's CI runs (its CI files, such as
     `.github/workflows/`); a CI command intake did not give is named in its final message;
   - it adds every project term it uses to `docs/GLOSSARY.md`;
   - the cap is `caps.spec` lines.

## Review and approval

1. Run the pre-review gate on `<deliverable-root>/spec.md` and `docs/GLOSSARY.md` (subject `spec`), with
   send-backs.
2. Run the risk check (`stage-documents.md` → "Risk check") when `risk_check` is
   `spec-and-plans` or `spec`, writing `<deliverable-root>/risks.md`.
3. Run review laps with `review-document`. Document: `<deliverable-root>/spec.md`. Inputs: the intake
   record, `docs/GLOSSARY.md`, `<deliverable-root>/design/`, `<deliverable-root>/risks.md` and the gate record
   `<deliverable-root>/supporting/gates/spec.md`, each when it exists: the spec may cite the risk report
   and a gate's `## User decision`. What it must do: goals,
   non-goals, constraints, phases, the commands that check the code and, optionally, the
   commands that check documents, and the decisions from intake, each pointing to the
   intake question it came from; with `<deliverable-root>/design/`, its choices as decisions. Subject: `spec`, or this run's revision subject.
4. Approve as `stage-documents.md` → "Approval" says; the spec is always a stop. The
   documents are `<deliverable-root>/spec.md docs/GLOSSARY.md docs/PROPOSALS.md`, and
   `docs/KNOWN-ISSUES.md`:
   `approve` sets the spec's `status` and commits the glossary, the proposals list and the
   known issues list unchanged in the same commit, `spec: approved by user`. The question: approve `<deliverable-root>/spec.md`, or request
   changes, with what "Approval" lists. Awaiting: `<deliverable-root>/spec.md`.
5. "Finishing".
