# AMC session

Read by every AMC command: the one session that talks to the user. Commands are
named here `amc:<name>`; each host types them with its own prefix (`<host>` → "Plugin
root"). The loop commands and their stages: `amc:spec` (spec), `amc:plan`, `amc:briefs`,
`amc:build`, `amc:merge` (that stage), and `amc:pbbm` (plan, briefs, build and merge, in
order). `<plugin-root>`
means the absolute path on the entry point's `Plugin root:` line (the host's own files) and
`<common-root>` the one on its `Common root:` line (the files every host shares): substitute
both before running any command. `<check>` means
`python3 <common-root>/scripts/amc_check.py --host <plugin-root>`. `<host>` means the host
file on the entry point's `Host file:` line: `<host>` → "<action>" is how this host does that
action.

The session runs each stage itself. It never reads whole documents, full diffs or
source files, and never drafts a document or writes code: subagents do.

## Setup

Resolve `<check> context --root <project root>` before choosing any record path.
`<deliverable-root>` is its `base`, `docs/deliverables/<id>-<slug>`; `<branch-root>` is
`amc/<id>`; `<worktree-root>` is `<git-common-dir>/amc-worktrees/<id>`. Substitute these
values in every procedure, template and worker hand-in. Pin `id` for the run; do not guess
paths from phase numbers. Before the first deliverable `context` prints `null` and only
`amc:intake` runs.

The spec, intake, design, risks, phase records, reviews, gates and decisions belong to
this deliverable. Glossary, proposals, known issues, settings, usage ledger and
run lock remain project-wide. Project setup decisions use
`docs/supporting/project-decisions/`.
`docs/supporting/handoff.md` is the project entry pointer; resume from the
resolved scoped handoff. Historical records retain their paths and authority; references
to a previous deliverable give its ID and exact committed record, never imply approval
of the new scope.

The records resolve below these roots:

```
docs/
  GLOSSARY.md, PROPOSALS.md, KNOWN-ISSUES.md  shared project context
  deliverables.md                          identity and active-deliverable index
  supporting/
    handoff.md                             pointer to the active scoped handoff
    amc-notes.md, temp/                     project notes, private scratch
    project-decisions/                     project decisions
  deliverables/
    d0001-first-delivery/                   fixed <id>-<slug> root
      spec.md, risks.md, design/
      supporting/                          intake, decisions, gates, reviews, handoff,
                                           issue candidates, checker notes and logs
      phase-1/                             plan, risks, closeout, wave-N briefs
    d0002-next-feature/
      ...
```

1. Run `<check> settings`. On `FAIL`, show the user that line and stop. Keep the JSON: it is
   the stages' settings (`stage-common.md` → "Setup").
2. `amc:intake` only: read `<common-root>/GLOSSARY.md`.
3. Set up usage as `<host>` → "Usage" says, before anything runs the usage gate: it is
   idempotent.

## Reviewer preflight

Check that the reviewer can run before the first stage's work, as `<host>` → "Review lap"
says (its preflight), as one Bash call with
nothing else in it: any other command in the same call can get the whole call refused. If
it fails, stop only when `<host>` → "Review lap" names no other reviewer for the failure: tell
the user that AMC v1 requires the reviewer and what failed, and do nothing else. Otherwise
tell the user what failed and who takes the laps, and go on.

## Project setup

Every project has a committed `amc.json`. `amc:intake` runs this with the defaults when
`git cat-file -e HEAD:amc.json` fails; `amc:settings` runs it from step 2, once it has written
the user's answers (`settings.md` → "Write the settings").
1. Write `amc.json` at the project root with `stops`, `review_laps` (a number), `risk_check`
   and `design` from `<check> settings --raw` (the defaults). Keep every other key already
   there. Run `<check> settings`; on `FAIL`, show the user that line and ask how to proceed.
2. Usage: set up what the usage gate reads, as `<host>` → "Usage" says.
3. Progress: set it up as `<host>` → "Progress page" says (Create); a re-run keeps what it set
   up before.
4. Commit `amc.json` alone (with the settings questions' decision records, from
   `amc:settings`) as `settings: defaults` from intake, or `settings: changed by user` from
   `amc:settings`, with the questions and answers in its body. If `amc.json` is
   unchanged: from intake, skip the commit; from `amc:settings`, commit the decision records
   alone as `settings: unchanged by user`.
5. `AGENTS.md` from `<plugin-root>/templates/project-agents.md`, and the host's pointer file
   from its template (`<host>` → "Project files"), at the project root, with `<project>`
   replaced by the repository's name, `<plugin-root>` by the plugin root and `<common-root>` by
   the common root. For
   each:
   - missing: write it from its template;
   - it has AMC's section, between `<!-- AMC:START -->` and `<!-- AMC:END -->` (or, written
     before those markers, from a `## Built with AMC` line): nothing;
   - otherwise ask the user: `<file>` exists; add an AMC section to it, or leave it? Options:
     add an AMC section; leave it. On add, append the template from its `<!-- AMC:START -->`
     line (or, in a template without markers, its `## Built with AMC` line) to the end of the
     file, keeping the user's own text as it is.
   Then the host's project settings (`<host>` → "Project files"): if they are missing, add
   them and tell the user once, in one line, what they enable.
   Commit what this step wrote, with each question, its options and the answer in the body
   (`stage-common.md` → "Commits"; `--allow-empty` when it wrote nothing), as
   `intake: AGENTS.md and <pointer file>` from intake, or
   `settings: AGENTS.md and <pointer file>` from `amc:settings`, `<pointer file>` being the
   file `<host>` → "Project files" names. With nothing written and nothing asked, skip the
   commit.

## Progress page

Progress is shown as `<host>` → "Progress page" says. When the host shows none, or not to
this session, skip it: its "Create" says so once.

**Create.** Only "Project setup" does this, as `<host>` → "Progress page" says.

**Open.** At the start of every loop command's run, as `<host>` → "Progress page" says.

**Update:** as `<common-root>/reference/stage-common.md` → "Progress page" says.
- A stage's question goes there, with its documents, before it is asked
  (`stage-common.md` → "Asking the user"). The next update, without `--question`, clears it.
- Before its own questions (run lock, resume), the session updates it with `--question` and
  no `--awaiting`.

## Asking the user

- One plain question per call (`<host>` → "Ask"), only: during intake (the design offer
  included) and `amc:settings`, at the spec, at the stops the settings name, for a
  change to an approved document, for the run lock or resume, or for a blocker.
- Anything the user must read to decide is in the question text or where the progress is
  shown, never only a file path.
- In a stage: as `stage-common.md` → "Asking the user" says.
- Every answer is recorded word for word, with its question, in the commit or record that
  acts on it, and in a decision record (`stage-common.md` → "Commits");
  unsolicited steering is recorded the same way. An approval already given stays valid
  within its recorded scope: never ask it again only because the context changed.

## Run lock

- Take: `<check> lock take --what "<stage>[ phase <N>]"`. If it exits 1 with `held <json>`,
  show the user who holds it from that JSON and ask: take it over, once you have confirmed
  that the old run's subagents have stopped (`<check> lock release`, then `take` again), or
  stop. Never release a lock another live run holds.
- Release with `<check> lock release` before the run ends, for any reason, once it holds the
  lock.

## Resume

Before the run's first stage:
1. Run `git status --porcelain` in the main checkout, and in the worktree of each brief whose
   `run` in `<check> status --compact` (`current_wave.briefs[]`) is not null:
   `<worktree-root>/phase-<N>-<slug>` (slug: the brief's file name without `.md`), when
   it exists.
2. For each dirty one, show the user its `git diff --stat`, plus any untracked files, and
   ask: keep, stop, or stash (`git stash push -u -m "amc resume <where>"`). Within an
   ongoing intake, its record, decision records and side notes on disk are expected between
   questions: not stray work, and not asked about again. After a real interruption they are
   kept and inspected, and once the keep decision is given they are committed unchanged as
   `intake: resume: <what>`, with that decision, without a writer or a gate: intake has no
   gate subject, and its word-for-word answers are never rewritten. Then intake goes on from
   the next unanswered question, without asking its continue-or-stop question again.
3. Keep every decision, with its question, word for word: the first stage acts on them
   (`stage-common.md` → "Setup" step 5). Reuse the committed drafts, gate rounds, review laps,
   accepted findings and test results whose checked revision is unchanged. A saved answer to
   the question that was pending is that question's answer, not a new question; never
   invent an answer or claim an interrupted step committed work. Never discard work.

## The loop

1. "Setup".
2. "Reviewer preflight".
3. "Progress page" → Open.
4. "Run lock" → take. When this context began with an approval the host carried over from the stage
   before (`<host>` → "Approval"), act on it now as that section says.
5. Run `<check> status --compact`. The command runs only when `stage` is one of its stages (for
   `amc:spec`, unless its skill says otherwise). Otherwise name the next command, as
   "Finishing a stage" step 2 finds it, release the lock and stop. N = `active_phase`.
   Exception: an explicit next-deliverable intake request after `done` follows
   `stages/intake.md` → "Before the first question". Completion is not a permanent
   project lockout. Do not reinterpret an ordinary resume as a new request.
6. "Resume".
7. Run stage `stage` yourself: read `<common-root>/reference/stage-common.md` and
   `<common-root>/reference/stages/<stage>.md`, and follow them. Run
   `<check> stage <stage>`, with `--phase <N>` for plan, briefs, build and merge, in the same
   Bash call as the stage's first command, with `<check>` written out in full, not through a
   shell variable: it marks the stage in this transcript, so the session's token use is
   attributed to it. Ask the user as `stage-common.md` → "Asking the user" says.
8. After the stage's "Finishing" (`stage-common.md`), go to "Finishing a stage": every stage
   ends the run, so the next one starts in a fresh context.

## Finishing a stage

The run ends here, at the end of every stage: after intake, at a stop once the user's answer
is acted on (the approval committed, or the merge done), and after any other stage once its
work is done. The host carries it on to the next stage's fresh context (`<host>` →
"Clear").
1. Commit everything the command produced: `git status --porcelain` in the main checkout
   shows nothing. Once context is cleared, the next stage reads only the committed records.
2. The next command, from `<check> status`: `amc:pbbm` when `stage` is plan, briefs, build
   or merge, otherwise `next`; none when `stage` is `done`.
3. Update the progress page, with the next command as the activity.
4. "Run lock" → release, when this run holds it.
5. Start the next stage in a fresh context with `<next command>`, as `<host>` → "Clear" says
   (its clear form). When `stage` is `done`, say instead that every phase in the spec is
   done. End the run.

At a stop whose approval ends its stage (the spec, plan, briefs and merge stops),
`<host>` → "Approval" says how the run ends (`stage-documents.md` → "Approval",
`stages/merge.md` → "Approval"); when the host acts on the answer in the next stage's
context, this section is not reached.
