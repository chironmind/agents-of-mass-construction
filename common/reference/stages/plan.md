# Plan stage

Follow `<common-root>/reference/stage-common.md` and `<common-root>/reference/stage-documents.md`
throughout. N is the active phase.

## Branch

If branch `<branch-root>/phase-<N>` exists, switch to it and continue from its committed records: with
a draft plan, from the review below. Otherwise, with a clean working tree (if it is not
clean, ask the user: a blocker), run `git switch -c <branch-root>/phase-<N> main`.

## Draft

Spawn the writer on `roles.design_writer` to write `<deliverable-root>/phase-<N>/plan.md` from
`<common-root>/templates/plan.md`. Inputs: `<deliverable-root>/spec.md`, `docs/GLOSSARY.md`,
`<deliverable-root>/design/` when it exists, and for N > 1 the previous phase's `closeout.md`. Tell it,
and every later writer of the plan (a send-back, a fix, the minor fix):
- the plan covers phase N only: what it delivers, as the spec's Phases section says;
- before assigning waves, it searches the project's tests (`git grep`, `grep -rn`) for the
  behaviour each row changes, and puts every existing test file that pins it in that row's
  files; a test file in two rows puts those rows in different waves;
- for each name, file or section a row deletes or renames, it searches the project
  (`git grep`) and puts every file that names it in that row's files;
- a row prefers changing or removing code to adding it, and has its brief delete the code
  the change leaves without a caller;
- a row that adds a guard, a recovery path or a fallback names the incident it answers:
  what happened, and where;
- a fact the plan needs that an agent can look up and verify with read-only commands (an
  identifier, a URL, the shape of a live response) it looks up now, network included, and
  writes with how it was checked. Only what needs the user's account, a secret or a
  decision is left to the user. The plan never assigns work to the session: work is a
  lookup now or part of a brief;
- briefs in the same wave share no file, and a brief that needs another goes in a later wave;
- each brief is one short task: one subagent can build it, and its brief fits in
  `caps.brief` lines;
- the closing table has one row per brief: wave, title and the files it may change. The
  title becomes the brief's file name, in kebab-case;
- `ui` is `yes` if phase N builds or changes a user interface, else `no`. With `yes`,
  `## User interface` names the screens of `<deliverable-root>/design/` this phase builds and the files
  that render them; a screen the phase needs that the design lacks is a gap it names there,
  never invents. Without `<deliverable-root>/design/`, the section gives the screens, their content,
  layout and interactions, and the files that render them. With `no`, it deletes that
  section;
- it may add a term it introduces to `docs/GLOSSARY.md`, naming each in its final
  message. It never edits `<deliverable-root>/spec.md` or an existing glossary entry: a change the plan
  needs there goes in the spec-change proposal (`stage-documents.md` → "Spec-change
  proposal");
- the cap is `caps.plan` lines.

## Review and approval

1. Run the pre-review gate on the plan and `docs/GLOSSARY.md` (subject `phase-<N>/plan`),
   with send-backs. The checker's extra checks: each row's files hold every existing test
   that pins the behaviour the row changes; the plan assigns no work to the
   session, and leaves nothing to the user that an agent could look up. A term a
   writer added to the glossary
   is a small correction, committed with the plan: the body of the gate round's
   commit that first holds it says `small correction: add <term> to docs/GLOSSARY.md`. A
   revision that writes or changes `<deliverable-root>/supporting/phase-<N>-spec-change.md`
   (`git status --porcelain` shows it) also runs its gate, as `stage-documents.md` →
   "Spec-change proposal" says.
2. Run the risk check (`stage-documents.md` → "Risk check") when `risk_check` is
   `spec-and-plans`, writing `<deliverable-root>/phase-<N>/risks.md`.
3. Run review laps with `review-document`. Document: `<deliverable-root>/phase-<N>/plan.md`, and
   `<deliverable-root>/supporting/phase-<N>-spec-change.md` once it exists: both wherever the template
   says `<document path>`. Inputs: `<deliverable-root>/spec.md`, `docs/GLOSSARY.md`, `<deliverable-root>/design/` when
   it exists, `<deliverable-root>/phase-<N>/risks.md` when it exists (the plan may cite it), and the
   previous closeout if there is one. What it must do: split phase N into
   waves of briefs, say which run in parallel, and end with a table, one line per brief,
   giving its wave, title and files, including every existing test that pins the behaviour
   it changes. With `ui: yes`, add: a User interface section naming the screens of
   `<deliverable-root>/design/` this phase builds, and any it lacks as a gap (without `<deliverable-root>/design/`: the
   screens, their content, layout and interactions), and the files that render them. With the proposal, add: each change gives its document, section heading,
   current text word for word and proposed text, and none changes goals, non-goals or
   phases. Subject: `phase-<N>/plan`.
4. Approve `<deliverable-root>/phase-<N>/plan.md` on `<branch-root>/phase-<N>` as `stage-documents.md` → "Approval"
   says, with stop name `plan`. The question: approve the plan, or request changes, with
   what "Approval" lists (the spec-change gate record's open minor notes included) and each
   change of the proposal, one line each: document, section, current text, proposed text.
   Awaiting: `<deliverable-root>/phase-<N>/plan.md`, and the proposal when it exists. On approval, the
   proposal is applied before `approve` runs (`stage-documents.md` → "Spec-change proposal").
5. "Finishing".
