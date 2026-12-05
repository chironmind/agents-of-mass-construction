---
type: plan
summary: v1.2 from demo run 1 - one command per phase with a fresh agent per stage, models per role, usage measured and gated, risk check before review, terse docs, PROPOSALS.md, and a clean project-t restart.
status: approved
---

# AMC v1.2 plan: lessons from demo run 1

## Context

Demo run 1 (project-t, AMC v1.1, 2026-11-01 10:14 to 11-02 10:49) built all three phases,
but the records show where the cost went:
- **Orchestrator: 163M of 189M Claude tokens (86%).** One session ran each phase. Its
  context grew from 47K to about 500K, and all 547 turns re-read it. The orchestrator also
  read every document, diff and source file itself (RULE-11) and ran CLI probes itself.
- **Writers: 1.32M output tokens.** They ran on Fable because `amc-writer` sets no model
  and the user's default is `fable`. That is 7 times the builders' 0.18M. There were 5,400
  lines of docs against 5,600 lines of code. Every plan landed at 299–300 lines and every
  hurdle report at 149: the caps acted as targets. The phase 1 plan's source list was cut
  to fit.
- **The hurdle check ran after Codex's laps.** All 4 checks led to edits Codex hadn't
  seen, and 5 extra laps.
- **Other faults:**
  - `summary.md` writes by subagents were refused 5 times.
  - The fix builder's ancestor check failed twice.
  - 12 project-t ideas were written into AMC's own `IDEAS.md`.
  - The progress page's link was never shown again after the phase 1 `/clear`.
  - Two 5-hour limits and the Fable limit cut off writers mid-task.
  - Six laps ended "ready with edits" with weak tests left unfixed.

The maintainer reviewed the run and decided the changes below (interview record at the
end). The archive audit, verified by spot checks, showed that several were features of the
earlier attempts that the restart dropped:
- models per role (`archive/initiative/plugin:…/models.json`);
- `amc init`;
- `amc run` / `amc resume`;
- clearing at stage boundaries (old roadmap row 71 measured the same 470–485K-per-call
  problem);
- usage gates (rows 78 and 112);
- "nothing merges with a flagged finding open".

RULE-25 applies: plan mode, a Codex review of this plan, then approval. The approval
includes Charter Draft 5 (step 1). After v1.2, demo run 2 starts from a fresh project-t
(step 11) and is compared with run 1.

## Facts this plan relies on (checked 2026-11-02, Claude Code 2.1.316, Codex 0.165.0)

- **Subagents** (docs, sub-agents):
  - They can spawn subagents up to 3 layers below the main conversation.
  - They don't get AskUserQuestion.
  - Background subagents get a smaller built-in tool set: "such as Read, Grep, Glob, Bash,
    Edit, Write, WebFetch", and every MCP tool.
  - `model` accepts `sonnet`, `opus`, `haiku`, `fable`, a full id or `inherit`. Precedence
    runs: per-invocation parameter, then frontmatter, then `CLAUDE_CODE_SUBAGENT_MODEL`,
    then the main model.
  - Deny rules in settings apply to subagents too.
- **Status line** (docs, statusline):
  - Its stdin JSON carries `rate_limits.five_hour.used_percentage`,
    `rate_limits.seven_day.used_percentage` and `…resets_at`, plus
    `context_window.used_percentage`.
  - `rate_limits` appears only for Pro, Max and Ultra plans, and only after the first API
    response.
  - `refreshInterval` (seconds) keeps the script running while the main session waits on
    background subagents.
  - No other documented way exposes plan usage to a script.
- **Codex session files**, `~/.codex/sessions/YYYY/MM/DD/*.jsonl`: `session_meta.cwd`, and
  `token_count` events with `total_token_usage` and `rate_limits.primary.used_percent`
  (`window_minutes` 10080 is the weekly window).
- **Claude transcripts**, `~/.claude/projects/<slug>/<session>.jsonl`:
  - Subagents are in `<session>/subagents/agent-*.jsonl`, with a `.meta.json` holding
    `agentType`, `model`, `effort` and `description`.
  - Usage is per assistant message; deduplicate by message id.
- **Read deny rules** (docs, permissions) cover:
  - Claude's file tools (best effort for Grep and Glob);
  - Bash `cat`, `head`, `tail`, `sed`, `tee` and redirects.

  They don't cover `grep -r` or scripts. `Read(archive/**)` matches `archive` at any depth.
- **The harness refuses a subagent Write to `summary.md`** ("Subagents should return
  findings as text, not write report files"). This was observed 5 times in run 1. Which
  names pass is not yet known (step 0).

## Step 0: probes (results go to `AGENTS.md` "Verified tool facts", dated)

1. A background `amc:` agent spawns another `amc:` agent with a per-invocation model and
   gets its result back. This means depth 2, with Agent available in background subagents.
2. Whether `ArtifactData` (a deferred built-in tool) works inside a background agent.
3. Where nested subagent transcripts are stored, and how they link to their parent. This
   is needed for per-stage token attribution.
4. Which document names a subagent may Write: `summary.md`, `closeout.md`, `risks.md`,
   `plan.md`. Probe in a scratch git repo.
5. A status-line script receives `rate_limits` on this account. Write it to a scratch file
   once.
6. `Artifact list scope:"types"` lists a Design type for this account. This is needed for
   step 9.
7. How to get the session id of one `codex exec` run: its stderr header, or `--json`
   events. This is needed so each lap records its Codex session (steps 5 and 7).

**If probe 1 fails, stop.** Bring the agreed fallback to the maintainer before step 1: one
session, with a clear at each stop. If probe 2 fails, only the orchestrator session
updates the page, at stage boundaries and questions.

## Step 1: Charter Draft 5 and glossary (maintainer change, its own commit)

**Rules amended:**
- **RULE-1.** The orchestrator is one Claude Code session that runs each stage in a fresh
  *stage agent*. The session:
  - starts the stage agents, checks usage before each, relays their questions to the user,
    and records answers;
  - is the only part that talks to the user.

  A stage agent gives each task to a subagent.
- **RULE-2.** Adds: a subagent's task carries the facts it needs, by path and line range,
  and names what it must not read ("hand-in over read-in").
- **RULE-7 / RULE-8 / RULE-10.** "The user approves" becomes "the user approves at a stop
  (RULE-13); otherwise it is approved once Codex's review passes".
  - RULE-7 adds the *test-footprint census*: each brief row's files include every existing
    test that pins the behaviour it changes. This is done when the plan assigns files and
    waves, so a shared test shapes the waves.
  - RULE-8 adds:
    - the brief writer checks the census against the row. A missing test is a RULE-16
      small correction to the plan before the set is reviewed;
    - briefs in one wave introduce no shared new name;
    - a test's fake copies the real signature or accepts `**kwargs` (*test-double rule*).
- **RULE-9.** Adds: a fix for a review finding starts by merging the phase branch into the
  brief's branch.
- **RULE-11.** A *checker* subagent, not the orchestrator, reads the whole draft or change
  against its inputs, this charter and the glossaries. It does this before every lap.
- **RULE-12.** At most five Codex laps by default.
  - From lap 3, a lap checks only the earlier findings and the fix's diff.
  - Laps stop when no blocking finding is open. An earlier minor finding that Codex reports
    NOT RESOLVED stays minor and starts no lap.
  - All open minor findings are then fixed before approval or merge, without another lap,
    and the gate runs again.
  - A minor finding left unfixed needs the user's recorded decision.
- **RULE-13.** The user is asked during intake, at the spec, and at the *stops* the
  settings name: `plan`, `briefs`, `wave` or `merge`, default `plan` and `merge`. Also for a
  RULE-16 change, a blocker, or a usage stop. Anything the user must read to decide is in
  the question or on the progress page, never only a file path.
- **RULE-19.** Documents are written for agents: terse, no prose for humans. A cap is a
  limit, not a target. A draft over its cap is tightened, then split, for example a brief
  into two (a RULE-16 small correction). Content is never dropped to fit.
- **RULE-22.** The layout changes:
  - `risks.md` replaces `hurdles.md`;
  - the summary file is renamed if probe 4 requires it;
  - adds `docs/PROPOSALS.md`.
- **RULE-24.** Ideas that serve no rule are proposed, not built: a project's in
  `docs/PROPOSALS.md`, the plugin's in its `PROPOSALS.md`. During a run, agents never write
  to the plugin's folder. A problem with AMC itself goes to the project's
  `docs/supporting/amc-notes.md`, for the maintainer.
- **RULE-27.** Each stage starts in a fresh stage agent and reads only committed records,
  so context is cleared at every stage without `/clear`.
- **RULE-28.** The page is opened at the start of every run. It also shows:
  - token use;
  - the document or question awaiting the user, rendered so a phone can read it;
  - the project's proposals.
- **RULE-29.** The risk check replaces the hurdle check.
  - It runs after a spec or plan is drafted and before Codex's first lap.
  - A fresh writer applies the mitigations the report recommends, and the approval
    question lists them so the user can drop any. In run 1 the user took every one.
  - Setting `risk_check`: `spec-and-plans` (default), `spec` or `off`.
- **RULE-30.** The risk questions name the Claude Code and Codex releases they were
  written for, not a model. There is no model warning.

**New rules:**
- **RULE-31 Models are set per role**, by family alias, following Anthropic's
  guidance. Opus is the default for coordination and design. Sonnet is for everyday writing,
  checking and inspection. A brief picks Sonnet or Opus for its builder. Fable only by
  override. No rule names a model version.
- **RULE-32 Usage is measured and gated.**
  - Token counts per stage, role and model come from the transcripts and Codex's session
    files, shown on the progress page.
  - Before each batch of subagents or Codex lap, the orchestrator checks Claude's 5-hour
    and weekly windows and Codex's weekly window against the settings. If the batch won't
    fit, it stops.
  - A stop saves the work: commit work in progress, write a handoff note, and print the
    one-line resume command.
- **RULE-33 One command runs a phase.** `/amc:phase` runs plan, briefs, build and merge,
  pausing only at stops.
  - A run lock prevents two runs at once.
  - Per-brief markers let an interrupted run resume where it stopped.
  - Uncommitted work found at resume goes to the user, never discarded.
- **RULE-34 An optional design step.** When a phase's plan has a user interface and the
  setting allows, the user is offered a Claude Design artifact before the briefs. The
  approved design is saved into the phase's folder for the builders.

**"Not in v1":** remove "Token and cost accounting".

**Glossary:**
- Rename *hurdle questions* to *risk questions*, *hurdle report* to *risk report*, and
  *ideas list* to *proposals list*.
- Add *stage agent*, *checker*, *stop*, *usage gate*, *handoff note*, *run lock*, *run*
  and *maintainer notes*.
- Rewrite the entries that would contradict Draft 5:
  - *finding*: minor findings are fixed before approval or merge, not left unfixed;
  - *lap*: five by default, scoped from lap 3;
  - *orchestrator*: the session plus its stage agents;
  - *send-back*: after the checker's notes;
  - *status*: approved at a stop, or once review passes;
  - *stage*: run by `/amc:phase`, with `/amc:init` before intake;
  - *summary*: the file name from probe 4;
  - *user*: approves at stops.
- Widen *settings file* to `stops`, `roles`, `risk_check`, `design` and `usage`.

## Step 2: settings, `/amc:init`, status line

- **`defaults.json`:**
  - `review_laps: 5`
  - `stops: ["plan", "merge"]`
  - `risk_check: "spec-and-plans"`
  - `design: "ask"`
  - `usage: {claude_five_hour_max: 90, claude_weekly_max: 95, codex_weekly_max: 95,
    default_spawn_pct: 2, default_lap_pct: 1, save_reserve_pct: 3}`. The defaults are
    starting values; they are replaced by the measured log after the first batches.
  - `roles`: `stage` opus/high, `design_writer` (spec, plan) opus/high, `writer` (briefs,
    summary, glossary) sonnet/medium, `checker` sonnet/medium, `scout` sonnet/medium.
    Effort levels follow Anthropic's guidance: high for intelligence-sensitive work,
    lower for routine subagents.
  - `caps.risks: 150`
  - Drop `clear_context`.
- **`amc_check.py` `load_settings`** validates keys and values against a closed list, and
  a `settings` subcommand prints the merged result.
- **New skill `skills/init/SKILL.md` (`/amc:init`)**, run once before intake. It asks, one
  AskUserQuestion each:
  - stops (multi-select);
  - review laps;
  - risk check;
  - design step;
  - whether to install the status line, only if `statusLine` is unset. It writes it to
    `~/.claude/settings.json` with consent.

  Then it writes the choices explicitly to `amc.json` and creates the progress page (moved
  here from intake), and commits `init: settings`. It warns when `merge: pr` has no merge
  stop, since that pushes without asking.
- **New `scripts/amc_statusline.py`** (stdlib):
  - reads stdin;
  - atomically writes `rate_limits`, `context_window` and the time to
    `~/.claude/amc-usage.json`;
  - prints `5h 23% · week 41% · ctx 8%`;
  - is installed with `refreshInterval: 60`.

## Step 3: one command, stage agents, resume

- **New skill `skills/phase/SKILL.md` (`/amc:phase`)**, the orchestrator session.
  1. Settings.
  2. Codex preflight.
  3. Artifact `open` on `progress_url`, and the link in its first line.
  4. Take the run lock (`.git/amc-run.lock`; if held, show it and ask).
  5. `amc_check status` gives the stage and phase.
  6. Loop:
     - run the usage gate, then spawn `amc:amc-stage` with the `roles.stage` model, the
       plugin root, the stage, the phase and the settings;
     - on return:
       - `done`: go to the next stage, or ask at a stop;
       - `needs-user`: AskUserQuestion with the agent's question and options, then a
         fresh stage agent gets the answer word for word;
       - `blocked`: ask;
       - `usage-stop`: print the resume line and release the lock.
  7. An approval at a stop runs `amc_check approve <doc> --message "…"`: it sets
     `status: approved` and commits. This is deterministic, under RULE-21.
- **`/amc:spec` uses the same loop for the spec stage.** `/amc:intake` stays in the
  session, because it is interactive. `/amc:plan`, `/amc:briefs`, `/amc:build` and
  `/amc:merge` are removed; their procedures move to `reference/stages/{spec,plan,briefs,build,merge}.md`.
- **New agent `agents/amc-stage.md`.** Tools: Read, Write, Edit, Glob, Grep, Bash, Agent,
  plus ArtifactData if probe 2 passes. It runs one stage's procedure up to the next stop or
  blocker. It returns a fixed short report: outcome, question and options, commits, and an
  activity line.
- **`reference/orchestrator.md` is split** into `reference/session.md` (the loop, the gate,
  the lock, questions, the page) and `reference/stage-common.md` (the gate, checker, Codex
  lap, send-back, commits, hand-in, stopping).
- **Stopping**, in `stage-common`:
  1. write `docs/supporting/handoff.md` (`type: log`: done, in flight, next);
  2. commit it with the work in progress, as `wip: <stage> phase <N>: <what>`;
  3. builders commit their own work in their worktrees;
  4. check `git status --porcelain` is empty, then return `usage-stop`.
- **Build markers.** `amc_check.py mark <phase> <slug> <state>` writes
  `.git/amc-runs/phase-<N>/<slug>.json`. The states are `building`, `gate`, `lap-<k>`,
  `fixing` and `merged`.
- **Resume:**
  - before any agent is dispatched, check `git status --porcelain` in the main checkout
    and in every brief worktree that has a marker;
  - for each dirty one, show the user its diff summary and ask: keep or stash. A kept
    brief worktree goes to a fresh builder. A kept main checkout (document edits) goes to
    the stage agent for its stage, which sends it to a fresh writer and the gate;
  - only then does the build stage continue each brief from its marker.

## Step 4: checker, hand-in, writers, templates

- **New `agents/amc-checker.md`** (role `checker`; Read, Grep, Glob, Bash read-only).
  - Before every lap, it reads the whole draft or change against its inputs, the charter
    and both glossaries.
  - It returns `pass` or numbered notes.
  - The stage agent no longer reads whole documents.
- **`amc-writer`:**
  - writes terse, agent-facing text;
  - over the cap: tighten, then propose a split in its final message, never drop content;
  - gets the project's `docs/PROPOSALS.md`, never the plugin's;
  - writes AMC problems to `docs/supporting/amc-notes.md`.
- **Roles.** The design writer handles the spec and plans; the writer handles briefs,
  summaries and the glossary.
- **The plan writer does the test-footprint census** (RULE-7): it greps the tests for the
  behaviour each row changes, and lists them in that row's files before assigning waves.
  The brief writer checks it.
- **`amc-builder`:**
  - test-double rule;
  - keeps its ancestor check, now valid because of the RULE-9 merge step.
- **Templates** are cut to the fields agents need.
  - `brief.md` gains `Tests that pin this behaviour` (the census) and `New names` (the
    collision guard).
  - The briefs stage rejects two briefs in a wave that declare the same new name.

## Step 5: review loop

- **Review templates:** lap 2 is a full re-read. From lap 3 the prompt scopes Codex to the
  earlier findings and `git diff` of the fix.
- **After the last lap**, a fresh writer or builder fixes the minor findings. The gate
  runs, and the fixes are committed as `<subject>: fix minor findings of lap <k>`. There is
  no new lap.
- **Build:** before any fix builder, run `git merge --no-ff amc/phase-<N>` in the brief's
  worktree.
- **The spec gains an optional `doc_checks` field:** commands that check documents, such
  as `uv run ruff format --check docs`, taken from intake. Each stage runs them on the
  documents it commits. This catches documents that break the project's checks, such as
  ruff formatting Python blocks inside markdown (`IDEAS.md`, 2026-11-01). The full
  `checks` still run only at build and merge.
- **Open findings get stable ids across laps.** Each lap file ends with `## Open
  findings`: every finding still open after that lap, with a stable id `L<lap>-<n>` and
  its original severity. That includes ones carried from earlier laps.
  - The next lap's prompt lists those open findings numbered 1..k, in that order.
  - `amc_check review --previous <lap file>` maps Codex's `resolved` numbers back to the
    stable ids through that order.
  - It counts open blocking findings as new BLOCKING ones plus carried BLOCKING ones marked
    NOT RESOLVED. Carried MINOR ones marked NOT RESOLVED stay on the minor list.
  - A test carries one finding unresolved through three laps.
- **`amc_check review` also takes `--codex-session <id>`** (probe 7) and writes it into
  the lap frontmatter, for step 7.

## Step 6: risk check

- **Rename the files:**
  - `reference/hurdle-questions.md` becomes `reference/risk-questions.md`; its frontmatter
    keeps `claude_code`, `codex` and `reviewed`, and drops `model`;
  - `templates/hurdles.md` becomes `templates/risks.md`;
  - the `amc_check` type `hurdles` becomes `risks`;
  - the `status` key `hurdles` becomes `risks`.
- **The risk report's frontmatter replaces `questions_for` and `answered_by`** with:
  - `questions_for`: the questions file's `claude_code` and `codex` releases;
  - `checked_with`: the installed `claude --version` and `codex --version`.

  The template, the scout's hand-off, `amc_check`'s required fields and the tests change
  together. A difference between the two lines is reported in the risk report as risk
  question 9, the tool-facts question, not as a warning.
- **Order in the spec and plan procedures:** draft, gate, risk check, mitigations applied
  by a fresh writer, gate, Codex laps, then the stop.

## Step 7: usage

- **`amc_check.py usage [--root .] [--from T] [--to T]`** reads the project's Claude
  transcripts: the session plus subagents, nested ones included, per probe 3.
  - **Run window:** by default it starts at the time of current `main`'s root commit, so
    one run is measured. `--from` and `--to` select an earlier run, such as run 1 for
    `RUN.md`.
  - **Codex:** it takes the session ids recorded in the lap files' frontmatter, so each
    lap is attributed exactly. Other Codex sessions in the same `cwd` are listed apart, as
    unattributed.
  - **Attribution:** Claude use goes to a stage through the stage agents' descriptions
    (`amc <stage> phase <N>`), and to a role through `agentType`.
  - **Output:** input, cache write, cache read and output tokens by stage, role and model;
    Codex tokens per lap; and the latest Codex weekly %.
- **`amc_check.py budget --role <role> --count <n>` (Claude) or `--codex-laps <n>`** is
  the admission check.
  - It reads `~/.claude/amc-usage.json` (if under 10 minutes old) and the newest Codex
    `rate_limits`. A snapshot whose `resets_at` has passed counts as expired, which means
    `unknown`.
  - **Estimate:** the median % one spawn of that role, or one lap, cost in earlier batches,
    from `.git/amc-usage-log.jsonl`. Each batch's before and after % is appended there.
    Without history it uses `usage.default_spawn_pct` and `usage.default_lap_pct` (settings).
  - It admits the batch only if current % plus the estimate plus `usage.save_reserve_pct`
    stays under the window's maximum.
  - Prints `ok`, or `stop: <window> <pct>% resets <time>` with exit 1. `unknown` proceeds,
    with a note.
  - Tests cover: a below-ceiling snapshot whose batch doesn't fit; an expired snapshot
    after a reset; and no data.
- **`status`** includes `usage`.

## Step 8: progress page

- **`templates/progress.html`** is reworked after loading the `artifact-design` skill. It
  gains:
  - a **tokens** panel, by stage and role, with Claude 5-hour and weekly % and Codex weekly
    %;
  - an **awaiting you** panel, rendering markdown the stage agent puts in
    `state.awaiting`;
  - a **proposals** panel, from `docs/PROPOSALS.md`.

  It stays phone-safe.
- **Updates** happen at:
  - stage start and end;
  - each question;
  - each wave start and end;
  - each lap verdict.

  Each update is batched with other tool calls, not a turn of its own.

## Step 9: optional design step (RULE-34)

- **The plan template gains `ui: yes|no`.**
- **With `ui: yes` and `design: ask`,** the plan stage returns a question. On "yes" the
  session:
  1. creates a Design artifact from the plan's UI section (Artifact `quickstart`
     `intent: "design"`);
  2. gives the user the link;
  3. on "done", reads it and commits it as `docs/phase-<N>/design/` with its URL in the
     plan.
- **Briefs that touch UI files** list the design as an input.
- **If probe 6 finds no Design type,** the step says so once and is skipped.

## Step 10: PROPOSALS, notes, small fixes

- **`IDEAS.md` becomes `PROPOSALS.md`.**
  - Its 3 AMC lines are resolved here: the summary name (step 0/1), the docs check (step 5)
    and the `log` type below. They are deleted with a pointer to this plan.
  - The 12 project-t lines go to project-t's archive (step 11).
- **`amc_check` gains `type: log`** for orchestrator records in `docs/supporting/`.
- **Housekeeping:** update `AGENTS.md` (layout, verified facts, release checklist using
  risk questions), `CLAUDE.md` (PROPOSALS.md, `/amc:phase`) and the RULE-citation test
  (RULE-31–34).

## Step 11: project-t restart (in `~/Projects/project-t`, after v1.2 merges)

1. Tag `run-1/amc-v1.1` at `main` (`5e21a71`). Rename branches `amc/phase-{1,2,3}` to
   `run-1/amc-phase-{1,2,3}`, so run 2 won't mistake them for its own phases.
2. Build `archive/amc-v1.1/`:
   - `git archive 5e21a71` (tracked files);
   - `site/` and `data/store.sqlite` (run 1's output);
   - `claude-memory/` (the 3 notes);
   - `PROPOSALS.md` (the 12 lines);
   - `RUN.md`: run 1's metrics from `amc_check usage`, the same figures this review
     measured.
3. Fresh history: `git switch --orphan fresh`, then add:
   - `archive/` and its `README.md` (one folder per AMC release);
   - `.claude/settings.json` with `permissions.deny: ["Read(archive/**)", "Edit(archive/**)"]`.

   Commit `archive: demo run 1 (AMC v1.1)`. Verify the tag resolves, then
   `git branch -M fresh main`. **The only ref overwrite: the old `main` survives as the
   tag.**
4. Remove the untracked build leftovers (`.venv`, caches, `data/` and `site/`, now in the
   archive). Delete the 3 memory notes from `~/.claude/projects/-home-user-Projects-project-t/memory/`
   after checking the copies. **I'll confirm with you before running this step**, because
   there are no backups.
5. AMC gets `demo/rough-idea.md`, run 1's rough idea word for word. `/amc:intake` accepts
   a file path as its argument. Run 2 starts with `cd ~/Projects/project-t && claude
   --plugin-dir ~/Projects/amc`, then `/amc:init`, then
   `/amc:intake ~/Projects/amc/demo/rough-idea.md`.
6. Codex review prompts already restrict reading to named files. The scout is told to skip
   `archive/`.

## Critical files

- `CHARTER.md`, `GLOSSARY.md`, `AGENTS.md`, `CLAUDE.md`, `defaults.json`
- `skills/{init,phase}/SKILL.md` (new); `skills/{spec,intake}/SKILL.md` (changed);
  `skills/{plan,briefs,build,merge}` (removed)
- `agents/amc-{stage,checker}.md` (new); `agents/amc-{writer,builder,scout}.md`
- `reference/session.md`, `reference/stage-common.md`, `reference/stages/*.md`,
  `reference/risk-questions.md`
- `templates/{brief,plan,spec,summary,risks,progress.html,review-*}`, `PROPOSALS.md`
- `scripts/amc_check.py` (`settings`, `approve`, `mark`, `usage`, `budget`, `log`/`risks`
  types), `scripts/amc_statusline.py`, `tests/test_amc_check.py`
- Reuse:
  - `load_settings`, `parse_frontmatter`, `Source`, `_reviews`, `_stage` and
    `project_status` in `amc_check.py`;
  - `docs/supporting/v1.2-build/run1-usage/` (the scripts this review used), as the starting logic
    for `usage`.

## Work method

- **Branch:** `v1.2-build` from `main`, one signed commit per step, named
  `v1.2 step <n>: …`.
- **Records:** this plan, with its Codex laps, goes to `docs/supporting/v1.2-build/` in
  step 1.
- **PR:** opened and merged only on the maintainer's word.

## Verification

- `python3 -m unittest discover -s tests` passes. New tests use temp-dir fixtures:
  - settings validation;
  - `approve`;
  - `mark`;
  - `usage`, on a fixture transcript and Codex session tree, checking deduplication by
    message id, attribution to stage and role, the run window, and Codex sessions matched
    to laps;
  - `budget`: ok; stop; a below-ceiling batch that doesn't fit; an expired snapshot after
    a reset; and unknown;
  - `review --previous`: an earlier minor finding marked NOT RESOLVED doesn't count as
    open;
  - `risks` and `log` types;
  - the RULE-31–34 citations.
- `claude plugin validate .` passes. `claude --plugin-dir . plugin details amc` lists the
  skills init, intake, spec and phase, and the agents stage, checker, writer, builder and
  scout.
- Step 0's probes recorded with dates.
- Run `amc_check usage` against run 1's real transcripts. It must reproduce this review's
  figures: orchestrator about 163M, writers 1.32M output, Codex about 5.7M.
- Demo run 2 is the end-to-end test. Its page, tokens, stops and resume are shown on real
  data only, then compared with run 1 in `archive/amc-v1.1/RUN.md` and run 2's figures.

## Codex review of this plan

- **Lap 1: "not ready", 10 blocking findings, all accepted and fixed.**
  1. `budget` compared current % only. It now reserves the batch's measured estimate plus
     a save reserve.
  2. Running all checks before build would fail for want of code. It is now a spec
     `doc_checks` field, run on documents only.
  3. An unresolved earlier minor finding would have forced a lap. `review --previous`
     keeps its severity.
  4. `usage` couldn't separate runs or laps. It now has a run window, and Codex session
     ids are recorded per lap (probe 7).
  5. Resume ignored dirty brief worktrees. Every marked worktree is now checked, with the
     user asked to keep or stash.
  6. A Codex snapshot past its `resets_at` would block forever. It now counts as expired,
     meaning unknown.
  7. The census conflicted with brief files matching the plan row. It now runs at plan
     time.
  8. The handoff was written after the WIP commit. It is now committed with it, and a
     clean tree is checked.
  9. The glossary entries for finding, lap, orchestrator, send-back, status, stage,
     summary and user would contradict Draft 5. They are rewritten in step 1.
  10. `questions_for` lost its source. It now records releases (`questions_for` and
      `checked_with`).

- **Lap 2: "not ready".** All 10 lap-1 findings were RESOLVED, and 2 new blocking
  findings were fixed.
  1. Severity was lost for findings carried beyond one lap. Open findings now have stable
     ids `L<lap>-<n>`, listed per lap file, with a three-lap test.
  2. "Keep" sent main-checkout edits to a builder. Document edits now go to the stage
     agent and a writer.
- **Lap 3 (scoped to lap 2's findings and the changed text): "ready".** Both findings
  were RESOLVED, with no new findings.
- **Note:** a mistaken Codex run with a placeholder prompt was stopped within seconds,
  before lap 2. It is not a review lap.

## After approval (2026-11-02)

- **Step 0's probes all passed.** Results are in `AGENTS.md` under "Verified tool facts",
  dated 2026-11-02:
  - nesting with a per-invocation model works;
  - `ArtifactData` works inside a background agent;
  - nested transcripts carry `parentAgentId`;
  - the write guard blocks only `summary.md`;
  - the status line receives `rate_limits`;
  - `codex exec --json` gives the session id first;
  - a Design type exists.
- **Q** "…The file that ends each phase … needs a new name. Which one?" A: "closeout.md
  (Recommended)". The glossary term *summary* becomes *closeout* (RULE-10), so it is not
  confused with the frontmatter `summary` field.
- **`/amc:init` is optional (after step 2).** The maintainer, word for word: "amc/init is
  only run by the user if they want to change the defaults, id argue few people are going to
  change the defaults and if they do it's because they want something in particular, so it's
  an ad hoc command available for those who want, without forcing them to update json by
  hand. Does that make sense?" Then, to "…where should the status-line install offer
  live?…": "You misunderstood, there must ALWAYS be an AMC.json, the init command isn't to
  initialize the repo it is to modify the configuration away from its default settings, I'd
  assume that stays line being installed is part of the default offering. Now if you think
  we should run init at each set up, then I'm happy to change my answers. We'd just be
  forcing people to answer questions where defaults may suffice".
  - Intake's first run does the reference's "Project setup" with the defaults: it writes
    `amc.json`, installs the status line where none is set (`amc_statusline.py --install`),
    creates the progress page and commits `init: settings`. `/amc:init` asks the four
    settings questions and runs the same setup with the answers.
  - `status` has no `init` stage. Step 11's run 2 starts with `/amc:intake …`, without
    `/amc:init`.
- **`/amc:init` is renamed `/amc:settings`.** Q "What should the optional command that changes
  a project's settings be called? …" A: "/amc:settings (Recommended)". Commits are
  `settings: defaults` (intake's first run) and `settings: changed by user`. The glossary's
  *stage* entry now calls it an optional command, not a stage.
- **The stage commands stay, and the one command is `/amc:pbbm` (after step 3).** To "What
  should the one command … be called? …", the maintainer: "Well, I think that we should have
  kept plan, brief, build, merge, in case a user wanted to be granular out wanted to do a bit
  of work but not necessarily commit to everything then this command would just be an
  acronym for will the pbbm". Then, to "How should the restored /amc:plan … behave?":
  "Exactly how they used to run, I'm not sure I understand your question"; and to the name:
  "I told you we should call it `/amc:pbbm` an acronym for each stage it does as one
  plan/brief/build/merge. Did my last message not come through properly? Or do you disagree
  with the acronym?"
  - `/amc:plan`, `/amc:briefs`, `/amc:build` and `/amc:merge` each run only their stage, as in
    v1.1, now through the session loop in a fresh stage agent. `status` names them as `next`.
  - `/amc:phase` is renamed `/amc:pbbm`: plan, briefs, build and merge in order.
- **RULE-13 and RULE-4 don't list `/amc:init`'s questions.** Q "…How should this be
  handled?" A: "Leave for step 10".
- **The session moved to a fresh context after step 1.** This session's own context had
  reached 421K tokens (status line, probe 5), the same bloat this plan removes. Steps 2–11
  continue from the committed records.
- **The collision guard is about duplicated work (step 4).** Q "Step 4 adds a 'New names'
  list to each brief … Which one?" (frontmatter list plus a script, or a section judged by
  the checker). The maintainer: "The same new name? Are we sure this is what this is about ?
  I thought it was about something that was creating a new function in each brief that had
  the same brief rather than create in one and update in another, unless I am wrong of
  course". The archive's case (DECISIONS items 63 and 84, PR #208) was two parallel slices
  writing the same helpers. Q "You're right, the guard is about duplicated work. … Which
  one?" A: "Checker judges (Recommended)".
  - Each brief has `## New names`. In the briefs gate the checker gets every brief of the
    wave and flags the same thing created twice, under any name. A rename is a send-back;
    creating it in one brief and reusing it in another moves a brief to a later wave, a
    RULE-16 question. No script.
- **How `budget` estimates a batch (step 7).** Claude and Codex report whole percents, so
  one spawn usually moves the reading by 0% and a median would be 0.
  - Q "…Which estimate?" A: "Ratio of sums (Recommended)": the per-spawn cost is all the %
    change over that role's earlier batches ÷ all their spawns.
  - Q "…Where a batch ends…" A: "Next check ends it (Recommended)": each `budget` check logs
    the current %, and the change up to the next check is the previous batch's cost. No
    extra step.
- **A subagent builds the design (step 9).** Q "…who builds the Claude Design artifact? …"
  A: "Subagent builds it (Recommended)". The plan stage agent gives it to a fresh subagent,
  which creates and fills the Design from the plan's UI section and returns the link; the
  session only relays the link and the user's "done", and another subagent saves it to
  `docs/phase-<N>/design/` with its URL in the plan. This replaces step 9's "the session:
  1. creates … 3. reads it and commits it". Unverified until demo run 2: the Design flow
  inside a subagent.
- **RULE-4 and RULE-13 list every question (step 10).** Q "…Apply this wording?" A: "Apply
  as proposed (Recommended)":
  - RULE-4: "The user answers intake questions, chooses settings when the defaults don't
    suit, and approves at the points in RULE-13."
  - RULE-13 opens: "The user is asked only during intake, when they change the settings, at
    the spec, at the stops the settings name, for the design offer (RULE-34), for a change
    under RULE-16, for a usage stop (RULE-32), for a held run lock or uncommitted work found
    at resume (RULE-33), and for a blocker the orchestrator cannot resolve."
- **A consistency pass after step 10** (a fresh read-only agent over all plugin text) found
  11 points. Fixed: a `## User decision` broke the next lap's `--previous`; the approve
  option is always first; a goals change gives the options stop (resume `/amc:spec
  <change>`) or drop; a `fixing` marker without a lap file reruns the gate; the merge stop's
  options and its stop; the handoff summary names the stage; a session usage stop re-asks;
  the merge stage's RULE-16 commit prefixes; the glossary's *orchestrator* acts through its
  stage agents. Left under RULE-20: a spec revised during a phase is not merged into the open
  phase branch. Q on *run* ("…Which?") A: "One command (Recommended)": *run* is one
  command's execution, as RULE-28 and RULE-33 use it.

## Interview record (2026-11-02, word for word)

**Feedback after run 1:** "The run completed on project-t and I have a lot of questions
and feedback, which also gives the opportunity
- would be nice to have token consumption count, I go I. More detail below but we burnt a lot of tokens on something that should have been relatively simple
- codex needs to be 5 laps by default
- it didn't ask to clear after most stages it only does it on merge, I find this odd. Why only on merge? Context bloats whether we merge or not, and after every stage we have full docs so we should be able to clear. Does that also mean we're not committing after each stage?
- AMC init to set up the json config for the repo? We need to decide what can be configured. Should there be a remote control aware mode as certain things aren't possible via the phone because it asks me to read markdowns but I can't on the phone
- how to integrate Claude design into the flow, I think it would a have been useful when designing the website. Not always needed bit when it is, would be great to be able to use it
- it told me "the rules were written for opus 5.5 and I am fable 5.1" with the speed that things are being deployed we need to be model agnostic
- what is he hurdle.md , is that to check that it won't violate any policies? If that's the case I don't like the naming, I also wonder if we're running it too often? And if it should be optional and you turn it off and in in the config
- the briefs got cut because they were over the limit, but they should never be cut, if they're over then someone (the orchestrator) tries to reduce the wording rather than just cutting things off
- What is the best way to start the project-t repo fresh? Have the prompt in a file so that it is always the same thing and add to tell it not to look at the githistory but for every new test of AMC we need to delete everything to start fresh and then compare what was produced from one run to the other
- what is this `--advisor` command that they've come up with? Would it help here?
- do the sub agents follow a model pattern to do the things they're best at? Or does the orchestrator do most of the work, or launch sub agents on its model? For example what does AMC writer run on as a model?
- we burnt through my entire week of codex tokens today, it reset this morning and now I'm at 0% for the rest of the week, what happened? We really need to track and count tokens, and the should be logged in the artifact so that a human can see where money is going at a glance
- The harness refuses to let a subagent write a file named summary.md ("Subagents should return findings as text, not write report files"). The writer returned the content and I wrote it to disk verbatim. This will reoccur at every phase's merge stage unless the template's file name or the writer's method changes.
- The builder's check fails for a mitigation (?) builder after sibling briefs have merged; I merged the phase branch into the brief branch to proceed (recorded in the entry of the summary). Did we waste a codex lap?
- the plugin made changes in AMC from project-t, not sure how I feel about that
- "mitigation edits came back after codex review" what are these mitigation edits, why are we running briefs before it is done
- the orchestrator on Fable is devouring fable tokens, the orchestrator is only supposed to be doing minimal work but it feels like it is doing an incredible amount of work
- the artifact disappeared after phase 1
- do we need to call plan/brief/build/merge? Shouldn't they just naturally run after one another, unless some issue comes up? That to me feels like one command, I agree that intake and spec should be run separately but the plan/brief/build feel like we just slowing down the process for no clear reason
- apparently it kept adding things to AMC in idea.md but I can't read then from my phone
- I'm starting to wonder if the usage should be checked, twice during the session we hit the 5 hour window, which is fine, but work got lost because it was started, tokens were burnt, and then it got stopped due to lack of tokens, which means that post reset it'll repeat what was already done
- writing docs is burning a huge amount of tokens? Are you keeping things concise and to the point ? The only thing reading those docs are going to be AI agents, so no need for human readability
- lap 3 ended some briefs with ready with edits, the edits codex wanted were test fixes, I'm not sure why we didn't implement those, feels like we're introducing tech debt for the sake of it"

**Mid-review:** "To be clear I had to personally use one of my resets for codex so read
that as 101% rather than 0 to 1"

**Reply to the findings:** "I don't know why you're looking at project-p usage for the
project-t because the two didn't overlap. But nevermind, next time we'll pay more
attention. Let's forget about the advisor part. 1. Happy with all of the charter edits 2.
Why would it stop at either? What are the advantages or disadvantages 3. We had this
before the clear, and it's a shame that it was dropped, and concerns me about what else
was dropped. But yes we should use different models per role, Anthropic documents what
each model is best at, we should mimic that. 4. What do you mean? We also need a better
name than IDEAS.md Any other questions?"

The charter edits approved in point 1, as proposed:
- RULE-12 five laps;
- RULE-19 compress, don't cut;
- RULE-27 clear per stage;
- RULE-29 rename, run before review, optional;
- RULE-30 drop the model pin;
- token accounting into v1.

**Questions and answers:**
- Q "…Where should the new one-command phase run stop?" (options: Plan and merge / Plan
  only / Only on blockers / Keep all three)
  A: "Let's go with 1 by default but this should be configurable and users can decide
  which stages to stop at as some may want granular control and others may want to one
  shot it"
- Q "…What should the file be called?" A: "PROPOSALS.md (Recommended)"
- Q "…Should I check the archive for anything else v1 dropped before planning v1.2?"
  A: "Yes, before the plan (Recommended)"
- Q "…Where should it go?" (run 1) A: "We should have it in the project-t repo in an
  archived folder, what has changed from one release to another in a demonstrable way is
  as important as the documentation"
- Q "…What should happen to run 1's git history?" A: "Fresh history on main (Recommended)"
- Q "…Which [token rules] should come back in v1.2?" A: "Re-review cap from lap 3,Hand-in
  over read-in,A stop saves the work,Crash-safe resume"
- Q "…Which [brief rules] should come back in v1.2?" A: "Test-footprint census,Test-double
  rule,Name-collision guard"
- Q "…The new one-command phase can run in one of two ways. Which should it use?"
  A: "Fresh agent per stage (Recommended)"
- Q "…AMC would ship a small Python status-line script… OK?" A: "Yes, add the status line
  (Recommended)"
- Q "…What should it be called?" (hurdle check) A: "Risk check, risks.md (Recommended)"
