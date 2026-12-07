# Briefs stage

Follow `<common-root>/reference/stage-common.md` and `<common-root>/reference/stage-documents.md`
throughout. N is the active phase.

## Inputs

1. Switch to `<branch-root>/phase-<N>`. If that branch does not exist or its plan is not approved,
   ask the user (a blocker).
2. If every brief in the plan's table exists and is approved or merged, and, in an AMC repo (see
   "Draft"), `codex-brief.md` exists and is approved or merged, go to "Finishing".
   If some drafts exist, keep them and write only the missing ones. In an AMC repo, the Codex brief
   counts as missing when `codex-brief.md` does not exist; write it then, as "Draft" says, and take it
   through review and approval before "Finishing", as an existing unapproved draft does too. It is not a row of the table.

## Draft

For each row of the plan's table, spawn one writer on `roles.writer`. Spawn them
in parallel, as many at once as the usage gate admits (`stage-common.md` → "Usage gate").
Each writes
`<deliverable-root>/phase-<N>/wave-<M>/<kebab-case title>.md` from `<common-root>/templates/brief.md`.
Inputs: the plan, `<deliverable-root>/spec.md`, `docs/GLOSSARY.md`. Tell each writer:
- `phase`, `wave` and `files` come exactly from its row, plus any test the search below adds;
- `depends_on` lists `wave-<M>/<slug>` for every brief this one needs merged first, as the
  plan says;
- `model` is a builder model (`<host>` → "Models"), and `effort` one of the settings' `efforts`, both sized to
  the task;
- `test` runs only what proves this task is done, not the whole suite: the tests
  `## New names` lists among them, each expected value from a source independent of the
  code under test (the spec, a measurement, a value worked out by hand), never from running
  that code;
- it searches the project's tests again (`git grep`, `grep -rn`) for the behaviour its task
  changes, and lists every test file that pins it under `## Tests that pin this behaviour`,
  or `none`. A pinning test missing from its row also goes into `files`, and is named in its
  final message;
- `## New names` lists every function, class, module, file, config key or flag its task
  creates, one line each on what it does, or `none`;
- if `<deliverable-root>/design/` exists and `files` include a file the plan's User interface section
  says renders the interface, `## Context` lists `<deliverable-root>/design/` as an input;
- `status: draft`, and the cap is `caps.brief` lines.

When the project root's `common/CHARTER.md` starts with `# AMC charter` (AMC's own repo; a clone or
fork counts), a writer on `roles.writer` also drafts the phase's Codex brief, beside the briefs and
outside the table, as `<deliverable-root>/phase-<N>/codex-brief.md`. This is host-neutral and works
offline. Its content comes from the plan's `### Codex brief` when present. Format (the user's decision,
`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T144315Z-briefs-phase-1-codex-brief-format.md`):
the brief template, frontmatter `type: brief`, `phase: <N>`, `wave: 1`, `depends_on: []`, a Codex
`model` and `effort` taken from the Codex edition's model list (not the Claude edition's), `files`
under `codex/` only, a `test` command over `codex/tests`, `status: draft`. It is approved with the
brief set. A handover document goes beside it only when the brief alone is not enough. It is not a
row: not in the plan's table and nothing in the brief files' `files` check. Other projects: no Codex brief.

## Plan corrections

After every writer returns and before the gate, for each test a writer named as missing
from its row:
- in no other row of the same wave: add it to the row's files as a small correction, and
  commit only the plan, as `briefs phase <N>: small correction: add <test> to <slug>`;
- already in another row of the same wave: the waves change. Ask the user a question about changing an approved document
  (`stage-common.md` → "Changes to approved documents").

## Review and approval

1. Run the pre-review gate on every brief (subject `phase-<N>/brief/<slug>`), with
   send-backs per brief. Each brief's checker gets as inputs the plan, its row,
   `<deliverable-root>/spec.md`, `docs/GLOSSARY.md` and every other brief of its wave. Extra checks:
   - for every brief except the Codex brief, its `wave`, title and `files` match its row (the Codex
     brief is not a row);
   - in AMC's own repo, the Codex brief's frontmatter is checked against the Codex edition's model
     list in place of the row check, by the same gate, under the subject `phase-<N>/brief/codex-brief` (slug `codex-brief`, no separate
     per-row subject), with the plan's `### Codex brief` as its input in place of the row,
     because the Claude edition's list has no Codex model;
   - it creates nothing another brief of its wave also creates, under any name: compare
     `## New names` and the tasks. A note names both briefs, and says whether a rename
     settles it or one brief must create it and the other reuse it;
   - if `<deliverable-root>/design/` exists and its `files` include a file that renders the user
     interface, its Context names `<deliverable-root>/design/`.
2. A duplicate a rename settles is a send-back. One where a brief must reuse what the other
   creates moves a brief to a later wave, which changes the approved plan: ask the user a
   question about changing the plan naming which brief creates it.
3. Once every brief's gate has passed, or the user accepted its notes, run review laps on the
   whole set with `review-briefs`. Subject: `phase-<N>/briefs`. Each
   fix round and the minor fix give a brief's findings and its gate's open minor notes to a
   fresh writer for that brief, then its gate (a recheck).
4. Approve every brief as `stage-documents.md` → "Approval" says, with stop name `briefs`. The
   question: approve the set, or request changes, with the plan's table, each brief's model,
   effort and test added. Awaiting: every brief of the phase and, in AMC's own repo, its Codex brief. Put a brief's text in the
   question only if the user asks.
5. "Finishing".
