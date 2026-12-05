---
type: plan
summary: v1.1 additions before the demo - repo AGENTS.md/CLAUDE.md, context clearing per phase, a live progress page, and a per-model-release hurdle check.
status: approved
---

# AMC v1.1 plan: setup, context clearing, progress page, hurdle check

## Context

v1 is built on `v1-build` (PR #225); the demo has not started. Before it starts, the
maintainer asked for: (1) repo setup files, AGENTS.md and CLAUDE.md; (2) clearing context
between phases; (3) a visual progress view, because "humans are visual creatures"; (4) a
fixed list of hurdle questions, answered after planning, that is maintained with every
model release; for example, safeguards that block work mid-project. "Make everything
configurable" is deferred (interview record). `PARKED.md` was removed at the maintainer's
request (commit `6f9c06e2`); this plan creates no ideas file. RULE-25 applies: plan mode, then a Codex review
of this plan (≤2 laps), then approval. Items (2)–(4) serve no current charter rule, so the
maintainer's approval of this plan includes the charter amendments in step 0.

## Facts this plan relies on (checked 2026-11-01, Claude Code 2.1.316)

- Context can't be cleared programmatically: the user types `/clear`.
- Artifacts are documented, but gated: Pro, Max, Team or Enterprise, logged in to
  claude.ai, on the Anthropic API provider. This account qualifies, since this session has
  the Artifact tool. The `db` capability gives the page live data: `claude.use("db")`,
  `onSnapshot`. Claude writes the data with `ArtifactData`, and the page is published once.
- No variable exposes the session's model id. The orchestrator takes it from its own
  system prompt.
- Subagents can't use AskUserQuestion. Nesting is allowed but not needed here.

## Step 0 — Charter Draft 3 and glossary (maintainer change, its own commit)

- **RULE-21 amended:** "…A script is written only where the answer must be the same every
  time, such as validating Codex's verdict, comparing a diff against a brief's files, or
  reading the project's state for its progress page…"
- **RULE-22:** the layout gains `docs/hurdles.md` and `docs/phase-N/hurdles.md`.
- **New rules:**
  - **RULE-27 Context is cleared between phases.** Every stage reads what it needs from the
    committed records, never from an earlier conversation. When a phase merges into main,
    the orchestrator asks the user to clear the context before the next phase. A setting
    moves this to every stage, or turns it off.
  - **RULE-28 Progress is visible.** Each project has a progress page: a private claude.ai
    artifact showing the stages, phases, waves, briefs, review laps, hurdles and what is
    happening now. It is updated after every step from the committed records (frontmatter
    and git). Where artifacts are not available, the orchestrator says so once and carries
    on without it.
  - **RULE-29 Hurdles are checked before approval.** After the spec's review, and after
    each plan's review, a subagent answers the plugin's hurdle questions by inspecting the
    project and this machine. The user sees the answers before approving. A suggested
    mitigation changes the project's design; it never works around a safeguard.
  - **RULE-30 Each release is a review point.** The hurdle questions name the model and the
    Claude Code release they were written for. With each new model or Claude Code release,
    the maintainer updates the questions and rechecks the facts and procedures the plugin
    relies on, because a release can change what works best. The orchestrator warns the
    user when it runs on a model the questions were not written for.
- **Glossary:** add *progress page*, *hurdle questions* and *hurdle report*. Widen
  *settings file* to cover `clear_context` and `progress_url`.

## Step 1 — Repo setup

- **`AGENTS.md`** (self-contained, about 80 lines; `CHARTER.md` stays the authority):
  - what the repo is, and that the plugin root is the repo root;
  - the folder map, and the commands (tests, `claude plugin validate .`,
    `claude --plugin-dir . plugin details amc`, loading the plugin into a project);
  - how changes are made: RULE-25 until v1, with records in `docs/supporting/<work>/`;
  - conventions: stdlib Python, frontmatter, rule citations, commit messages naming their
    source;
  - **verified facts with their dates**: worktree isolation starts from the default
    branch; agents are named `amc:amc-*`; substitution happens only in skill and agent
    text; `--output-schema` is accepted; the branch-ref conflict; artifacts are gated;
  - **a release checklist (RULE-30)**: update the hurdle questions, re-run the
    verified-fact probes, and look for steps a new capability makes simpler.
- **`CLAUDE.md`**: a thin pointer. Read `AGENTS.md` and `CHARTER.md`. Then the Claude Code
  specifics: plan mode for non-trivial work, AskUserQuestion, and the Artifact tool for the
  progress page.

## Step 2 — Context clearing (RULE-27)

- `defaults.json` gets `"clear_context": "phase"`, with the values `phase`, `stage` and
  `off`.
- `reference/orchestrator.md` gets a new section, **Finishing a stage**: commit everything,
  update the progress page, then name the next command. With `stage`, or with `phase` once
  `/amc:merge` has merged a phase, tell the user to run `/clear` first, since every record
  is committed. Each skill's last step points to that section.

## Step 3 — State snapshot (RULE-21, RULE-28)

- `amc_check.py status [--activity "<text>"] [--out F]` writes JSON from the committed
  records: frontmatter, plus git for what files cannot show (whether `amc/phase-<N>` exists,
  and whether `main:docs/phase-<N>/summary.md` exists, the same completion test as
  `/amc:plan`). It contains:
  - the project name and the spec's summary and status;
  - the intake question count;
  - per phase: plan status, briefs by wave (title, status, model, effort), the lap count
    and last verdict per review subject, and the hurdle report's risk counts;
  - the current stage and the next command;
  - `activity` and `generated_at`.
- Unit tests run against a fixture project in a temp dir.

## Step 4 — Progress page (RULE-28)

- **`templates/progress.html`**, written after loading the `artifact-design` skill. It is a
  compact, self-contained page with light and dark themes, phone-width safe, and RULE-28
  cited in a comment. It reads `state/current` through `claude.use("db")` with
  `onSnapshot`, and shows the pipeline, the current phase's waves board, the review laps,
  the hurdles and the activity line. With no data yet it shows an empty state.
- **Procedure in the reference:**
  - At intake, after the Codex preflight: if `amc.json` already has `progress_url`
    (a resumed intake), reuse it. Otherwise, if the Artifact tool is available, read the
    template whole, publish it unchanged (no quickstart, no redesign) with
    `capabilities: {db: {rules: [{path: "state", read: "view", write: "owner"}]}}`, store
    the URL in `amc.json` as `progress_url`, and commit it. If the tool isn't available,
    say so once and set `progress_url: null`.
  - After every step (a commit, a stage start, builders spawned, a lap done, a blocker),
    and only when `progress_url` is set and `ArtifactData` is available: run
    `status --activity …` to a temp file, then `ArtifactData` `set` collection `state`,
    doc `current`, from that file. Otherwise skip silently, as RULE-28 says.

## Step 5 — Hurdle check (RULE-29, RULE-30)

- **`reference/hurdle-questions.md`** has the frontmatter `model: claude-opus-5-5`,
  `claude_code: 2.1.316`, `codex: 0.165.0`, `reviewed: 2026-11-01`. The initial questions:
  1. **Safeguards:** will the subject matter, or content the project fetches, stores or
     generates (including test fixtures), likely trigger a model safeguard or refusal
     mid-build or mid-review, even though the project is benign? Name where, and a design
     choice that avoids depending on that content (for example, neutral synthetic fixtures).
  2. Do tests or reviews need live network access or real third-party content? Codex
     reviews run read-only and sandboxed.
  3. Which secrets or accounts are needed, where do they live, and can tests run without
     them (RULE-17)?
  4. Will any step need something an agent sandbox may block: GPU, network, writing outside
     the repo, servers, a browser, ports?
  5. Is any assumed command, runtime or library missing on this machine? Check
     executables with `command -v`, and libraries with the ecosystem's read-only listing
     (for example `python3 -m pip show`, `uv pip list`, `npm ls`).
  6. Is any brief too large for one subagent's context, or any build or test longer than
     5 minutes?
  7. Will parallel briefs compete for a port, a database file, a cache or a rate-limited API?
  8. Do terms or licences restrict fetching, storing or republishing the content, which
     matters if the project is published?
  9. Does the plan rely on a tool behaviour that `AGENTS.md` lists as verified for an older
     release?
- **`agents/amc-scout.md`**:
  - tools: Read, Glob, Grep, Bash, Write;
  - inspects only, with read-only commands, and writes only its report;
  - for each question it gives a risk level (high, medium, low or none), its evidence, and
    a mitigation, never a way around a safeguard.
- **`templates/hurdles.md`**. `amc_check.py` gains the `hurdles` type, and a cap of 150
  lines is added to `defaults.json`.
- **Spec and plan skills:** after the Codex laps, and before approval:
  1. commit everything the stage has produced so far (the draft, the glossary, the lap files)
     as `<stage>[ phase <N>]: draft for hurdle check`, so the tree is clean;
  2. spawn `amc:amc-scout` to write `docs/hurdles.md` or `docs/phase-N/hurdles.md`, then
     run the stray check: `git status` may show only the report;
  3. gate (frontmatter and caps);
  4. put the high and medium answers in the approval question;
  5. if the questions file's `model` differs from the running model, warn (RULE-30).

## Verification

- `python3 -m unittest discover -s tests`. The tests cover the status snapshot, the
  `hurdles` type and the charter citations, which now include RULE-27–30.
- `claude plugin validate .` passes. `plugin details` lists six skills and three agents.
- One real publish of `progress.html` as a private test artifact, then one `ArtifactData`
  `set` of a fixture snapshot and a `list` of `state`. Report the URL so the user can see
  it render; delete the artifact if the user wants.
- The demo exercises the rest: context clearing at merge, live updates and real hurdle
  reports.

## Interview record (2026-11-01, word for word)

- User request: "So next, before we start our demo project I think this repo needs some
  set up, we have no agents.md, no Claude.md and there are certain things that are missing
  from what you did that I would have liked to be done. For example I think that we should
  clear context between each phase to free up context. Nothing should be hard coded,
  everything should be configurable . We need artifacts to show progress of the project, so
  for our project-t we need an artifact to show us where the project stands visually at
  any given time. Humans are visual creatures, so being able to see something happen will
  mean more than looking at a log stream. And finally, each new model brings new problems
  with the new solutions, so after planning Claude should have a list of hard coded
  questions it answers to give the user information about their projects and what hurdles
  it may forsee. For example, currently a lot of people are having issues with the overly
  strict safeguards that exists that stops them doing work mid or end of project because
  it triggered a warning, even if that warning is unrelated and there is no way around it.
  The plan mode should inspect the project to determine whether or not it thinks it'll run
  into an issue. These questions will need updating with every model release as will how
  things are done as an update may improve what we're doing."
- Q "Context clearing… Which boundary should clear context by default?" A: "Every phase"
- Q "'Nothing hard coded.'… What becomes configurable?" A: "Maybe we skip this one for now"
- Q "The visual progress view for a project like project-t: where should it live?…"
  A: "claude.ai Artifact"
- Q "Hurdle questions… When should they run?…" A: "After spec and each plan (Recommended)"

## Codex review of this plan

- **Lap 1: "not ready", 5 blocking findings, all accepted.** (1) The scout's stray check
  would trip on the spec stage's uncommitted glossary, so stage work is committed first;
  (2) frontmatter alone can't tell awaiting-merge from merged, so the snapshot also uses
  git and RULE-28 says "committed records"; (3) updates must skip when no page exists;
  (4) a resumed intake must reuse the page, not publish a second one; (5) `command -v`
  can't see libraries.
- **Lap 2 (final): "ready".** All five lap-1 findings were RESOLVED, and the changes
  introduced no new findings.

**PARKED.md exchange (word for word)**
- User: "Why have you created a parked.md I thought we had another file that held a list
  of things we could do"
- User: "The precut orchestrator created another file at root, I'm on my phone so can't
  list file, can you run an ls -l at root soni can tell you which file to put it into"
- User: "I told you not to create parked.md, I don't like that name, I'm going to have a
  look into this myself. Ignore this"
- User: "Remove parked.md, I don't know how many different ways I need to say that I do not
  want that file!" → removed in `6f9c06e2`, with the writer and reference lines that
  wrote to it.
- User: "Regarding the PARKED.md undo what I told you to do, bring it back but give it a
  better name that parked I really don't like it, and bring rule 24 back" → restored as
  `IDEAS.md`; RULE-24 (never removed) reworded to name it; glossary *parked list* became
  *ideas list*; the writer and reference lines restored with the new name.
