# AMC charter

Codex edition 0.1, 2026-11-04; adapted from Claude charter draft 7 under the maintainer's implementation instruction. Only the maintainer changes this page. Every rule in the plugin names
the rule here that it serves, by its id. An id is never reused, even after its rule is
retired.

## Why this exists

This Codex plugin exists to keep an audit trail and drive spec-driven development when
building complex projects with AI, so that every decision stays queryable. When anyone later
asks what was done and why, an agent can find the answer in the project's documents.

## Who does what

- **RULE-1 The orchestrator** is one Codex session that runs each stage itself,
  following the stage's procedure. It gives every document, check and brief to a subagent
  and has each result checked before it goes to review; it never reads a whole document,
  diff or source file itself. It checks usage before each batch of subagents or Claude laps
  (RULE-32), and it is the only part that talks to the user. Every answer is recorded word
  for word, with its question, in the commit or record that acts on it.
- **RULE-2 Subagents** write each document and build each brief. Their context holds only
  what the task needs, which keeps the work focused and the orchestrator's context small.
  A subagent's task carries the facts it needs, by path and line range, and names what it
  must not read: hand-in over read-in.
- **RULE-3 Claude** reviews Codex-built documents and code. Opposite-provider review is required; without Claude, stop. Historical reviews retain their actual provider.

- **RULE-4 The user** answers intake questions, chooses settings when the defaults don't
  suit, and approves at the points in RULE-13.

## The stages

- **RULE-5 Intake.** The user is interviewed one question at a time, with options to pick
  from. Each question and answer is recorded word for word in the intake record, in
  `docs/supporting/`, with any secret replaced by a placeholder first (RULE-17). Saved design inputs (RULE-34) are recorded in the interview.
- **RULE-6 Spec.** Goals, non-goals, constraints, the phases, the commands that check the
  code (tests, linting, type checks) and, optionally, the commands that check documents,
  and the decisions from intake, each pointing to the question it came from. The project's
  glossary starts here. Claude reviews the spec, and the user approves it.
- **RULE-7 Plan.** Written for the next phase only, when that phase starts. It splits the
  phase into waves of briefs and says which can run in parallel. It ends with a table, one
  line per brief: its wave, its title and the files it touches. A brief's files include
  every existing test that pins the behavior it changes, found when the plan assigns files
  and waves, so a shared test shapes the waves. Claude reviews the plan. The user approves
  it at a stop (RULE-13); otherwise it is approved once Claude's review passes.
- **RULE-8 Briefs.** One short task per brief. Frontmatter states the model, the effort, the
  wave, what it depends on, the files it may change, the test that proves it is done, and
  its status: draft, approved or merged. The brief's writer checks the plan's test list
  against the code; a missing test is added to the plan as a small correction (RULE-16).
  Briefs in one wave introduce no shared new name. A fake in a test copies the real
  signature or accepts any extra arguments. Claude reviews the phase's briefs together as
  one set. The user approves the set at a stop, from the plan's table, opening a brief only
  when something looks off; otherwise the set is approved once Claude's review passes.
- **RULE-9 Build.** The orchestrator runs the waves. Briefs that depend on others run in
  order. Independent briefs run in parallel, each in its own worktree. Before Claude reviews
  a change, it must pass its brief's test and the project's checks, and stay within the
  files its brief allows. A fix for a review finding starts by merging the phase's branch
  into the brief's branch. A change with no open blocking finding merges into the phase's
  branch, and the next wave starts once the whole wave has merged.
- **RULE-10 Closeout and merge.** Each phase ends with one closeout file, with a short entry
  per brief: what was built, why, the review findings that changed something, and any
  finding the user chose to leave unfixed. Notes from before the first phase, such as the
  spec review's, go into phase 1's closeout. The project's checks run again on the phase's
  branch, because changes that passed alone can break each other, and must pass before the
  phase merges into main; the user approves the merge at a stop. A failure is fixed by a new
  brief, added to the plan as a change under RULE-16 and built under RULE-9.

## Rules

- **RULE-11 Work goes back a limited number of times, and checks converge.** Before a
  draft's or change's first review lap, a checker subagent reads all of it against its
  inputs, this charter and the glossaries. Each note is blocking, when it contradicts an
  input, the charter or a glossary, or would leave the next agent unable to act, or else
  minor. Only an open blocking note sends the work back, to a fresh subagent with the open
  notes. Every later check, including the one after a fix for a review finding, reads only
  the open notes and the fix's diff. A minor note never sends work back: the next subagent
  that revises the work fixes it, and any still open are named at approval. Each check's
  notes are committed word for word. After two send-backs by default with a blocking note
  still open, the work never goes to review: it goes to the user as one plain question,
  with what failed and what each attempt changed: one more attempt, accept it with the
  open notes recorded, or stop. The commands run before the checker (tests, checks, the
  diff check, document checks) must pass; accepting covers checker notes only.
- **RULE-12 Reviews stop.** At most five Claude laps per document, brief set or change by
  default. From the third lap, a lap checks only the earlier findings and the fix's diff.
  Only a finding that would change behavior blocks, and laps stop when no blocking finding
  is open; a minor finding left open never starts a lap. Every open minor finding is then
  fixed before approval or merge, without another lap, and the checks run again. A minor
  finding is left unfixed only by the user's recorded decision. A blocking finding still
  open after the last lap comes to the user as one plain question: accept it as is, apply a
  proposed fix, or run one more lap. This limit and RULE-11's are settings the user can
  change.
- **RULE-13 The user is asked only** during intake or settings, at spec approval, at configured stops (plan, briefs, wave, merge), for scope changes, usage stops, dirty work or a held lock, and unresolved blockers. The question includes what the user needs to decide. A recorded one-shot grant tied to the approved spec hash, authorised phases and local merge sets effective stops to none in the Codex overlay. Shared stops are unchanged. It never waives scope decisions, checks, review, host permissions or blockers. Silence is not approval.

- **RULE-14 Words mean one thing.** The plugin's terms are defined in its `GLOSSARY.md`,
  which every agent is given. Each project keeps its own terms in `docs/GLOSSARY.md`, so a
  question about a word is answered there, not guessed from context. An agent that
  introduces a term adds it.
- **RULE-15 Commits name their source.** A commit that implements a brief includes the
  brief's path, so any line leads back through the brief and the phase closeout to the
  decision behind it. Any other commit names its stage, and its phase when the stage
  repeats per phase.
- **RULE-16 Approved documents change in three ways.** A small correction keeps the
  meaning and is noted in the phase closeout. Any other change goes to the user as one plain
  question and is recorded in the phase closeout. A change to goals, non-goals or phases goes
  back through the spec stage, with its review and approval. The first two never start a
  new Claude lap.
- **RULE-17 Secrets stay out.** Keys and tokens never go into commits, logs or
  `docs/supporting/`. Claude checks for this in review.
- **RULE-18 Records are committed markdown,** laid out as in RULE-22. Raw review exchanges
  are kept in `docs/supporting/`. After the demo project, the maintainer decides whether
  the plugin keeps them. Anything not committed is lost when a host clears old
  transcripts.
- **RULE-19 Documents stay short and are written for agents.** They are terse, with no
  prose written for human readers. Starting caps, checked by a script: spec 400 lines,
  plan 300, brief 150, closeout 200. A cap is a limit, not a target. A draft over its cap is
  tightened first, then split, for example a brief into two as a small correction under
  RULE-16; content is never dropped to fit. The templates stay small, because a template
  sets the floor for every document.
- **RULE-20 The plugin starts small.** An edge case in the plugin's own rules or scripts is
  handled only after it has actually happened, and the fix names where it happened. How a
  project built with the plugin starts is the user's choice.
- **RULE-21 Markdown first.** Skills, agents and prompts carry the process. A script is
  written only where the answer must be the same every time, such as validating Claude's
  verdict, comparing a diff against a brief's files, reading the project's state for its
  progress page, or measuring token use and usage limits. Scripts use Python's standard
  library only.

## Where records live

- **RULE-22 The layout shows the order of the work.** A brief's folder tells you its phase
  and wave.

```
AGENTS.md              how the project is built, for any agent (RULE-35)
CLAUDE.md              existing Claude pointer retained on takeover
docs/
  spec.md
  GLOSSARY.md
  PROPOSALS.md         the project's proposals list (RULE-24)
  KNOWN-ISSUES.md      the project's accepted limitations (RULE-36)
  risks.md             the risk report for the spec (RULE-29)
  design/              the approved design, when the project has one (RULE-34)
  supporting/          the intake record, checker notes, logs, raw review exchanges, notes for AMC
  phase-1/
    plan.md
    risks.md           the risk report for this phase's plan
    closeout.md
    wave-1/
      <brief>.md       one file per brief
    wave-2/
      ...
```

- **RULE-23 The supporting folder is for "why" questions.** Agents do not read it by
  default, because its detail can distract or mislead the work. A subagent may look there
  when its brief refers to something discussed but lacks the detail, rather than stopping
  to ask. If subagents read it often and their work suffers, a hook will block it.
- **RULE-35 The project says how it is built.** Setup adds an identifiable AMC section to `AGENTS.md`, preserving the owner's text and recording permission before adding to an existing unmarked file. Keep existing `CLAUDE.md` pointers; do not invent `CODEX.md`. Host transition changes only AMC's guidance section. A reviewer's supplied prompt is its authority.

## Keeping it small

- **RULE-24 Ideas that serve no rule are proposed, not built.** A project's proposals list
  is its `docs/PROPOSALS.md`; the plugin's is its own `PROPOSALS.md`. Each holds one line
  per idea with its date and why it is not planned. Agents may add to a project's list but
  never take work from it. Only the user, or for the plugin the maintainer, moves an idea
  off it. During a run, agents never write to the plugin's folder: a problem with AMC
  itself goes into the project's `docs/supporting/amc-notes.md` for the maintainer.
- **RULE-36 Known issues are listed, not fixed by default.** A project's accepted
  limitations are in `docs/KNOWN-ISSUES.md`, one line each: its date, the issue and where it
  is, why it is not fixed now, and what would make it worth fixing. A line is added when the
  user leaves a finding unfixed (RULE-12) or approves a change that drops behaviour (RULE-16),
  and for any limitation an agent finds outside its task. Agents never take work from it:
  only the user moves an issue into work, through the spec, a plan or a RULE-16 change, and
  the work that fixes it removes its line.
- **RULE-25 The plugin is developed with a reviewed plan.** Codex-built changes and plans receive Claude review; Claude-built changes receive Codex review. Maintainer authority, review, implementation permission and demo acceptance remain separate. AMC-on-AMC and common-core extraction follow the two host demos.

- **RULE-26 The demo project** is the AI news reader, in its own repository. It fetches the
  latest AI news from several sources and shows it in a local browser as a personal
  newspaper. It shows AMC in action and may be published alongside the plugin, with secrets
  and API keys kept out.

## Context, progress and releases

- **RULE-27 Every stage starts in a fresh context.** It reconstructs its inputs from committed records. Guided execution saves and stops after each stage; the user starts a new session or the native controller starts a new thread. After explicit spec approval, one-shot execution uses that controller to start an independent thread per stage automatically. Resume/fork/compaction and fresh workers inside a growing parent do not count. The controller manages lifecycle and user decisions only; the model follows the same stage procedures in both modes.

- **RULE-28 Progress is visible.** Stream stage, worker, check and review activity in the native client or terminal, and show questions with relevant document summaries. State comes from committed records and Git. No Claude artifact substitute is required. Native progress displays do not replace the audit trail.

- **RULE-29 Risks are checked before review.** After a spec or a plan is drafted, and before
  Claude's first lap, a subagent answers the plugin's risk questions by inspecting the
  project and this machine. A fresh writer applies the mitigations the risk report
  recommends before review, and the approval question lists them so the user can drop
  any. A mitigation changes the project's design; it never works around a safeguard. A
  setting runs the risk check after the spec and each plan, after the spec only, or never.
- **RULE-30 Each release is a review point.** The risk questions name the Claude Code and
  Claude releases they were written for, not a model. With each new Claude Code or Claude
  release, the maintainer updates the questions and rechecks the facts and procedures the
  plugin relies on, because a release can change what works best.
- **RULE-31 Models and effort are explicit settings.** Codex roles use the configured model and effort; builders use their brief. The orchestrator and Claude reviewer use `amc-codex.json`. Record actual model/session identities and reject silent reviewer fallback. Do not infer equivalent model names on host takeover. The installed defaults name verified available releases and can be changed deliberately.

- **RULE-32 Usage is measured and checked.** Attribute native Codex usage to stage, role and model, and Claude usage to review laps. Deduplicate cumulative counters. Before each worker batch or review, check available account windows with timestamps, estimates and save reserve. Unknown or stale readings warn once and continue; an actual exhausted limit saves work and stops. Never infer account percentages from tokens. Raw transcripts stay private outside committed records. Unsupported historical attribution remains unknown.

- **RULE-33 One phase chain** runs plan, briefs, build and merge in order. One-shot repeats it only for phases covered by its recorded spec grant. A common run lock excludes concurrent stages. Resume uses committed records and brief markers, preserving dirty work. Host takeover uses the deterministic transition command only at a clean stage boundary or saved usage stop with no unfinished brief worktree. It records target bindings, prepares shared settings and guidance for the target, and invalidates any one-shot grant. Completion, spec changes and guided mode also invalidate the grant. The unchanged Claude plugin retains its native continuation rules.

- **RULE-34 Saved design is optional input.** Intake records supplied designs under `docs/design/`, and spec, plans and interface briefs cite them. This edition does not recreate Claude Design or artifacts. Choose optional OpenAI offerings only after the core demos.

## Not in v1

- Changes to the original Claude plugin.
- In-flight cross-host worktree takeover, automatic cross-vendor features, and shared-core extraction before demos.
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
   extra lap the user chose under RULE-12 is listed in the phase closeout with its reason.
