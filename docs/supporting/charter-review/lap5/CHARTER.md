# AMC charter

Draft 1, 2026-10-31. Only the maintainer changes this page. Every rule in the plugin names
the rule here that it serves, by its id. An id is never reused, even after its rule is
retired.

## Why this exists

This Claude Code plugin exists to keep an audit trail and drive spec-driven development when
building complex projects with AI, so that every decision stays queryable. When anyone later
asks what was done and why, an agent can find the answer in the project's documents.

## Who does what

- **RULE-1 The orchestrator** is one Claude Code session. It runs the stages, gives each
  task to a subagent, and checks the result before it goes to review.
- **RULE-2 Subagents** write each document and build each brief. Their context holds only
  what the task needs, which keeps the work focused and the orchestrator's context small.
- **RULE-3 Codex** reviews. It is trained differently, so it brings a different perspective
  from Claude's. Codex is required in v1: without it, the plugin stops and says so.
- **RULE-4 The user** answers intake questions and approves at the points in RULE-13.

## The stages

- **RULE-5 Intake.** The user is interviewed one question at a time, with options to pick
  from. Each question and answer is recorded word for word in the intake record, in
  `docs/supporting/`, with any secret replaced by a placeholder first (RULE-17).
- **RULE-6 Spec.** Goals, non-goals, constraints, the phases, the commands that check the
  code (tests, linting, type checks), and the decisions from intake, each pointing to the
  question it came from. The project's glossary starts here. Codex reviews the spec, and
  the user approves it.
- **RULE-7 Plan.** Written for the next phase only, when that phase starts. It splits the
  phase into waves of briefs and says which can run in parallel. It ends with a table, one
  line per brief: its wave, its title and the files it touches. Codex reviews the plan, and
  the user approves it.
- **RULE-8 Briefs.** One short task per brief. Frontmatter states the model, the effort, the
  wave, what it depends on, the files it may change, the test that proves it is done, and
  its status: draft, approved or merged. Codex reviews the phase's briefs together as one
  set. The user approves the set from the plan's table, opening a brief only when something
  looks off.
- **RULE-9 Build.** The orchestrator runs the waves. Briefs that depend on others run in
  order. Independent briefs run in parallel, each in its own worktree. Before Codex reviews
  a change, it must pass its brief's test and the project's checks, and stay within the
  files its brief allows. A change with no open blocking finding merges into the phase's
  branch, and the next wave starts once the whole wave has merged.
- **RULE-10 Summary and merge.** Each phase ends with one summary file, with a short entry
  per brief: what was built, why, the review findings that changed something, and the
  findings left unfixed and why. Notes from before the first phase, such as the spec
  review's, go into phase 1's summary. The project's checks run again on the phase's branch,
  because changes that passed alone can break each other, and must pass before the user is
  asked to approve merging it into main. A failure is fixed by a new brief, added to the
  plan as a change under RULE-16 and built under RULE-9.

## Rules

- **RULE-11 Work goes back a limited number of times.** Before every review lap, including
  after fixes, the orchestrator reads the whole draft or change, not only what changed,
  against the rest of it, this charter and the glossary. Work that is not ready goes back
  to a fresh subagent with the orchestrator's notes, at most twice by default. After that,
  it goes to review as it is, or to the user as a blocker.
- **RULE-12 Reviews stop.** At most two Codex laps per document, brief set or change by
  default. Only a finding that would change behavior blocks. Minor findings go into the
  phase summary unfixed. A finding still open after the last lap comes to the user as one
  plain question: accept it as is, apply a proposed fix, or run one more lap. This limit and
  RULE-11's are settings the user can change.
- **RULE-13 The user is asked only** during intake, at the spec, the plan, the brief set,
  each phase's merge into main, for a change under RULE-16, and for a blocker the
  orchestrator cannot resolve.
- **RULE-14 Words mean one thing.** The plugin's terms are defined in its `GLOSSARY.md`,
  which every agent is given. Each project keeps its own terms in `docs/GLOSSARY.md`, so a
  question about a word is answered there, not guessed from context. An agent that
  introduces a term adds it.
- **RULE-15 Commits name their source.** A commit that implements a brief includes the
  brief's path, so any line leads back through the brief and the phase summary to the
  decision behind it. Any other commit names its stage, and its phase when the stage
  repeats per phase.
- **RULE-16 Approved documents change in three ways.** A small correction keeps the
  meaning and is noted in the phase summary. Any other change goes to the user as one plain
  question and is recorded in the phase summary. A change to goals, non-goals or phases goes
  back through the spec stage, with its review and approval. The first two never start a
  new Codex lap.
- **RULE-17 Secrets stay out.** Keys and tokens never go into commits, logs or
  `docs/supporting/`. Codex checks for this in review.
- **RULE-18 Records are committed markdown,** laid out as in RULE-22. Raw review exchanges
  are kept in `docs/supporting/`. After the demo project, the maintainer decides whether
  the plugin keeps them. Anything not committed is lost when Claude Code clears old
  transcripts.
- **RULE-19 Documents stay short.** Starting caps, checked by a script: spec 400 lines,
  plan 300, brief 150, summary 200. A document that needs more is doing too much. The
  templates stay small, because a template sets the floor for every document.
- **RULE-20 The plugin starts small.** An edge case in the plugin's own rules or scripts is
  handled only after it has actually happened, and the fix names where it happened. How a
  project built with the plugin starts is the user's choice.
- **RULE-21 Markdown first.** Skills, agents and prompts carry the process. A script is
  written only for a check that must give the same answer every time, such as validating
  Codex's verdict or comparing a diff against a brief's files. Scripts use Python's
  standard library only.

## Where records live

- **RULE-22 The layout shows the order of the work.** A brief's folder tells you its phase
  and wave.

```
docs/
  spec.md
  GLOSSARY.md
  supporting/          the intake record, logs, raw review exchanges
  phase-1/
    plan.md
    summary.md
    wave-1/
      <brief>.md       one file per brief
    wave-2/
      ...
```

- **RULE-23 The supporting folder is for "why" questions.** Agents do not read it by
  default, because its detail can distract or mislead the work. A subagent may look there
  when its brief refers to something discussed but lacks the detail, rather than stopping
  to ask. If subagents read it often and their work suffers, a hook will block it.

## Keeping it small

- **RULE-24 Ideas that serve no rule are parked.** `PARKED.md` holds ideas that are not
  planned, one line each with its date and why it was parked. Agents may add to it but
  never take work from it. Only the maintainer moves an idea off it.
- **RULE-25 The plugin is not built with its own process until v1 is done.** It is built
  with ordinary Claude Code plan mode and a Codex review of the plan under RULE-12, then
  tried on other projects. After v1, the plugin may be used for its own changes.
- **RULE-26 The demo project** is the AI news reader, in its own repository. It fetches the
  latest AI news from several sources and shows it in a local browser as a personal
  newspaper. It shows AMC in action and may be published alongside the plugin, with secrets
  and API keys kept out.

## Not in v1

- Codex or any other host orchestrating or building.
- Reviewers other than Codex, until there is demand.
- Token and cost accounting.
- Sandboxing and layered boundary guards beyond the diff check.
- Release, deployment, performance testing and monitoring stages for projects.
- Marketplace distribution. The plugin loads locally.
- Platforms other than Linux. v1 is tested on Linux only.
- Code from earlier attempts. It stays in git history for reference only.

## v1 is done when

1. The demo project goes from a rough idea to a working app through every stage above.
   Working means it meets the goals in its own spec, as the user judges them.
2. After the build, the user asks a real "why was this done?" question without warning. A
   fresh session with no memory answers it from the committed records alone, and explains
   a project term from the glossary.
3. Every document stayed within its cap, and no limit's setting was raised to finish. Each
   extra lap the user chose under RULE-12 is listed in the phase summary with its reason.
