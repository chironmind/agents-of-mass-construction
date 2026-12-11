# AMC charter

Release 3, 2026-11-23. Common to both editions of AMC: the Claude Code edition (`claude/`) and the
Codex edition (`codex/`). Each edition's addendum (`claude/CHARTER.md`, `codex/CHARTER.md`) says
how its host meets a rule here; an addendum adds no rule and never contradicts this page. Only the
maintainer changes this page and the addenda.

## Why this exists

This plugin exists to keep an audit trail and drive spec-driven development when building complex
projects with AI, so that every decision stays queryable. When anyone later asks what was done and
why, an agent can find the answer in the project's documents. It also fills in the gaps and
provides barriers to AI agents in cases where they normally fall short.

The test for what stays: a rule, step or piece of code stays only if a real run needs it to keep
the audit trail or to drive spec, plan, briefs, build and review, or if it is a barrier. Anything
else names the incident that justifies it, or it goes.

## Who does what

- **RULE-1 The orchestrator.** It is one host session that runs each stage itself, following the
  stage's procedure. It gives every document, check and brief to a subagent and has each result
  checked before review; it never reads a whole document, diff or source file itself. It alone
  talks to the user. Every answer is recorded word for word, with its question, in the commit or
  record that acts on it and in a decision record.
- **RULE-2 Subagents.** They write each document and build each brief, with only what the task
  needs in their context, so the work stays focused and the orchestrator's context small. A task
  carries its facts, by path and line range, and names what must not be read: hand-in over
  read-in. Each role runs on the model its provider documents as best suited to it, as the
  addendum names; each role's model and effort is a setting.
- **RULE-3 The reviewer.** It is independent of the orchestrator and of the agents that wrote,
  built or checked the subject; no one reviews their own work. Prefer the other provider, for its
  different training; the addendum names the reviewer and how a lap runs. Each lap records the
  reviewer's provider, model, effort and session, as the host reports them. A reviewer is
  required: when none can run, the work is saved and the run stops.
- **RULE-4 The user.** The user answers the intake questions, chooses settings when the defaults
  don't suit, and approves at the stops the settings name: any of each plan, brief set, wave and
  phase merge. The user is asked only where `common/reference/session.md` → "Asking the user"
  lists, or for a blocker the orchestrator cannot resolve. A question is concrete, with the facts
  needed to decide in it or in the progress view, never only as a file path.

## The stages

- **RULE-5 Intake.** Intake starts one deliverable. The user is interviewed one question at a
  time, with options to pick from; each question and answer is recorded word for word in the
  deliverable's intake record, any secret replaced by a placeholder first. When the project has a
  user interface and the settings allow one, a design step, the host's (its addendum), closes the
  interview, recorded the same way; the approved design is saved with the deliverable, and the
  spec and the briefs that touch the interface use it.
- **RULE-6 Spec.** Each deliverable has its own spec: goals, non-goals, constraints, its phases,
  the commands that check the code (tests, linting, type checks) and, optionally, those that check
  documents, and its intake decisions, each pointing to the question it came from. The project's
  glossary starts here and stays shared. The reviewer reviews each spec; the user approves it.
- **RULE-7 Plan.** Written for the next phase only, when that phase starts. It splits the phase
  into waves of briefs and says which can run in parallel, and ends with a table, one line per
  brief: its wave, its title and the files it touches. A brief's files include every existing test
  that pins the behaviour it changes, so a shared test shapes the waves. The reviewer reviews the
  plan. The user approves it at a stop; otherwise it is approved once the review passes.
- **RULE-8 Briefs.** One short task per brief. Frontmatter states the model, the effort, the wave,
  what it depends on, the files it may change, the test that proves it is done, and its status:
  draft, approved or merged. The brief's writer checks the plan's test list against the code; a
  missing test is added to the plan as a small correction. Briefs in one wave introduce no shared
  new name. A fake in a test copies the real signature or accepts any extra arguments. The
  reviewer reviews the phase's briefs as one set; the user approves it at a stop, from the plan's
  table, or it is approved once the review passes.
- **RULE-9 Build.** The orchestrator runs the waves. Briefs that depend on others run in order;
  independent briefs run in parallel, each in its own worktree. Before review a change must pass
  its brief's test and the project's checks, and stay within the files its brief allows. A fix
  starts by merging the phase's branch into the brief's branch. A change whose review has passed
  merges into the phase's branch; the next wave starts once the whole wave has merged.
- **RULE-10 Closeout and merge.** Each phase ends with one closeout file, a short entry per brief:
  what was built, why, the review findings that changed something, and any finding the user chose
  to leave unfixed; phase 1's also holds the notes from before it, such as the spec review's. The
  project's checks run again on the phase's branch, because changes that passed alone can break
  each other, and must pass before it merges into main, which the user approves at a stop; a
  failure is fixed by a new brief, a change under RULE-16. A deliverable is complete once its
  approved spec and every phase's closeout are on main.

## Review

- **RULE-11 Checks come before review.** Before a draft's or a change's first review, and on every
  fix, a checker reads the work against its inputs, this charter and the glossaries; a blocking
  note (RULE-12) sends the work back before review, and every note is fixed as a finding is. A fix
  shows the original failure with a test, or with the code path where none can run, and keeps what
  worked; one that breaks it is fixed, narrowed or reverted. After the send-back limit, the user
  is asked once, with a concrete choice. Required tests and checks must pass; accepting a note
  never turns a failed check into a pass. Notes are committed word for word, with their evidence
  and the limits of what was verified.
- **RULE-12 Every finding is fixed.** A finding is blocking when it stops the deliverable or its
  next stage, breaks a constraint of the spec, or breaks behaviour that worked; any other is
  minor. Each one, blocking or minor, is fixed before its subject is approved or merged; it stays
  open only by the user's own recorded decision on it, which lists it as a known issue. Any fix,
  minor included, gets another lap until a lap finds nothing or the lap limit (five by default) is
  reached; from the third lap, a lap reads only the earlier findings and the fix's diff. Every fix
  passes its gate first: for a document, the checks for documents; for a change, the brief's test
  and the project's checks; for both, a checker reading the fix's diff. After the limit, minor
  fixes get the checks only and are reported as not re-reviewed, and the user is asked once about
  the blockers left: accept them, have them fixed with no further review, or allow one more lap. A
  bookkeeping change never causes a lap. The user may stop reviews or change the limits. Nothing
  is downgraded in silence or called fixed while open.
- **RULE-13 Known issues are the user's decisions.** `docs/KNOWN-ISSUES.md` holds what the user
  decided to leave open, each line with its date, the issue, where it is, why it stays, when to
  revisit it, and the decision record. Only the user's recorded decision adds a line or moves one
  into a spec, a plan or a change under RULE-16. Fixing an issue removes its line; git keeps its
  history. The closeout says what each open issue means in practice.

## The audit trail

- **RULE-14 Words mean one thing.** The plugin's terms are defined in its glossaries
  (`common/GLOSSARY.md`, and each edition's for its host's terms), which every agent is given.
  Each project keeps its own terms in `docs/GLOSSARY.md`, so a question about a word is answered
  there, not guessed from context. An agent that introduces a term adds it.
- **RULE-15 Commits name their source.** A commit that implements a brief includes the brief's
  path, so any line leads back through the brief and the phase closeout to the decision behind it.
  Other commits name their stage, and their phase when it repeats; history is not rewritten.
- **RULE-16 Approved documents change in three ways.** A small correction keeps the meaning and is
  noted in the phase closeout. Any other change goes to the user as one plain question and is
  recorded in the phase closeout. A change to goals, non-goals or phases goes back through the
  spec stage, with its review and approval. The first two never start a new review lap.
- **RULE-17 Secrets stay out.** Keys and tokens never go into commits, logs or the supporting
  folder. The reviewer checks for this in review.
- **RULE-18 Records are committed markdown.** They are laid out as RULE-19 says. Raw review
  exchanges, and a decision record of every question, its options and the answer, are kept in the
  supporting folder of the deliverable, or of the project for a project-wide question. Anything
  not committed is lost when the host clears old transcripts.
- **RULE-19 The layout shows the order of the work.** The hierarchy is project, deliverable,
  phase, wave, brief; one deliverable is active at a time. There is one layout, a folder per
  deliverable below the project's shared context (`common/reference/session.md` → "Setup"), so a
  brief's folder tells you its deliverable, phase and wave. Starting a deliverable is one commit;
  earlier deliverables keep their folders. Each edition adds its own host files (its addendum).
- **RULE-20 The supporting folder is for "why" questions.** Agents do not read it by default,
  because its detail can distract or mislead the work. A subagent may look there when its brief
  refers to something discussed but lacks the detail, rather than stopping to ask.
- **RULE-21 The project says how it is built.** Project setup writes a short, marked AMC section
  in `AGENTS.md`, so any agent that opens the project knows it is built with AMC, where the
  records are, and which command continues the work; if `AGENTS.md` exists without one, the user
  is asked first. A host may add a pointer file (its addendum). The section gives reviewers no
  instructions: their prompt is their authority.

## Keeping it small

- **RULE-22 Documents stay short and are written for agents.** They are terse, with no prose for
  human readers. Each kind has a cap in lines, a setting a script checks; a cap is a limit, not a
  target. A draft over its cap is tightened first, then split, as a small correction; content is
  never dropped to fit. The templates stay small: a template sets every document's floor.
- **RULE-23 The plugin starts small.** This is about what gets built: an edge case in the plugin's
  own rules or scripts is handled only after it has actually happened, and the fix names where it
  happened. An idea needs no incident to be a backlog entry. How a project built with the plugin
  starts is the user's choice.
- **RULE-24 Markdown first.** Skills, agents and prompts carry the process. A script is written
  only where the answer must be the same every time, such as validating the reviewer's verdict,
  comparing a diff against a brief's files, reading the project's state for its progress, or
  measuring usage. Scripts use Python's standard library only.
- **RULE-25 Ideas that serve no rule are proposed, not built.** A project's proposals list is its
  `docs/PROPOSALS.md`, one line per idea with its date and why it is not planned; the plugin's
  ideas are its repository's backlog entries. Agents may add to a project's list but never take
  work from it; only the user, or for the plugin the maintainer, moves an idea off it. During a
  run, agents never write to the plugin's folders; AMC's own problems go in the project's
  `docs/supporting/amc-notes.md`, for the maintainer.
- **RULE-26 Each vendor owns its edition.** The repository has three areas: `common/`, shared, and
  `claude/` and `codex/`, one per edition. Claude changes only `common/`, `claude/`, the
  repository root and `docs/`; Codex only `common/`, `codex/`, the root and `docs/`; either may
  read the other's area. A `common/` change lands only when every edition's tests pass; when the
  other edition must adapt, its vendor does so on the same branch, from a handoff note.

## Context, progress and usage

- **RULE-27 Every stage starts in a fresh context.** Each stage reads what it needs from the
  committed records, never from an earlier conversation. At the end of each stage the session
  commits everything, so nothing a later stage needs is left uncommitted. Each stage's handoff
  names the active deliverable. How the next stage gets its fresh context is the host's.
- **RULE-28 Progress is visible.** It shows the stages, phases, waves, briefs, review laps, risks,
  the meters of the usage windows the addendum names, the document or question awaiting the
  user (readable on a phone), the proposals and known issues, and what is happening now; it
  computes and shows no token use. It comes from the committed records (frontmatter and git),
  names the active and completed deliverables, and the host shows it.
- **RULE-29 Risks are checked before review.** After a spec or a plan is drafted, and before the
  reviewer's first lap, a subagent answers the plugin's risk questions by inspecting the project
  and this machine; a fresh writer applies the mitigations its report recommends, which the
  approval question lists so the user can drop any. A mitigation changes the project's design; it
  never works around a safeguard. When the risk check runs is a setting.
- **RULE-30 Usage is checked.** Before each batch of subagents or review laps, the orchestrator
  checks the usage windows its edition's addendum names against the settings, reporting any it
  cannot read as unknown; a batch that would not fit is not started. A stop saves the work: it
  commits the work in progress with a handoff note and gives the one-line command that resumes it.
  Token use is reported only when the user asks.
- **RULE-31 One command runs a phase.** Plan, briefs, build and merge run in order for one
  deliverable from one command, pausing only for the questions RULE-4 allows and each stage's
  fresh context. A project-wide run lock keeps two runs from working at once. An interrupted run
  resumes from the committed records; uncommitted work found at resume goes to the user, never
  discarded. Another deliverable starts only at the user's request, and no approval carries over.
