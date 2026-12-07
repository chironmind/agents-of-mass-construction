# AMC host: Claude Code

The host file for Claude Code: how each host action that the shared procedures name
(`<host>` → "<action>") is done in Claude Code. Every entry point in `skills/` names
this file on its `Host file:` line. The shared procedures (`session.md`, `stage-common.md`,
`stage-documents.md`, `settings.md`, `stages/*.md`) say what to do; this file says how, with
this host's tools.

## Plugin root

The entry point's `Plugin root:` line gives it, and its `Common root:` line gives the shared
files' root, `${CLAUDE_PLUGIN_ROOT}/../common` in place (`--plugin-dir` loads the plugin where it is, so
the folder next to it is there); in the marketplace package it is `${CLAUDE_PLUGIN_ROOT}/common`. Claude Code substitutes `${CLAUDE_PLUGIN_ROOT}` on both lines,
and `$ARGUMENTS` with the command's argument. Both are
substituted in `SKILL.md` and agent text only: not in files read later, and they are not Bash
environment variables. So the shared procedures use `<plugin-root>`, `<common-root>` and "the
command's argument, as its entry point gives it", and substitute the paths themselves before
running a command. Commands the shared procedures name `amc:<name>` are typed `/amc:<name>`
here (the skills in `skills/`); `<check> status` gives `next` in that form.

## Scratch

This session writes nothing under `/tmp`, the scratchpad directory Claude Code names
included: by default it is `/tmp/claude-<uid>/<project>/<session>/scratchpad`. Its
scratch is the folder `<check> temp` makes, as the procedures say; an `ArtifactData` read
returns its document inline when given no `out_dir`. No agent uses the scratchpad; each agent's file says what it may
write. Claude Code's own
files there, such as a background command's output, stay where it puts them and are read
there.

## Ask

AskUserQuestion, one question per call, two to four options, each a label and a
description. A free-text answer comes back as the answer's text or notes. `multiSelect: true`
where a question lets the user tick several (`settings.md`).

## Subagent

- An Agent call with `subagent_type` `amc:amc-<role>`: `amc:amc-writer`, `amc:amc-builder`,
  `amc:amc-checker`, `amc:amc-scout`, `amc:amc-designer`, `amc:amc-reviewer` (the plugin's `agents/`).
- It passes `model` and `effort` as the procedure gives them, and `description`
  as `<start>: <role> <model>/<effort>[ <brief>]`: `<start>` exactly as the procedure
  gives it (`amc <stage>[ phase <N>]`, or `amc intake`); `<role>` the agent's (`writer`,
  `checker`, `builder`, `scout`, `designer`, `reviewer`); `<model>` and `<effort>` the values it
  passes; `<brief>` the brief's `wave-<M>/<slug>` when the task is about one brief (its
  writer, checker or builder, a fix's too), otherwise nothing. For example
  `amc build phase 2: builder opus/high wave-3/parse-config`. Token use is attributed by
  `<start>`.
- Before a batch of two or more, or one the usage gate cut to fewer (`fits`), say one
  chat line: how many start, their role, model and effort, and what they work on (a
  wave, or a document); after `fits`, also how many wait and which window held them.
- Parallel subagents are spawned in one message, one Agent call each.
- Don't use the Agent tool's worktree isolation: it starts from the default branch, not the
  phase branch. The build stage creates each worktree itself.

## Continue a subagent

SendMessage, with the agent id from the Agent result as `to`. SendMessage is deferred: load
it with ToolSearch, `select:SendMessage`. A finished subagent resumes from its transcript and
returns a new final message.

## Review lap

- **Who reviews.** `claude_reviewer` from the settings: `fallback` or `always`. With `always`,
  every lap is the Claude reviewer's, reason `setting: always`; the Codex preflight and
  `budget --codex-laps` are not run. With `fallback`, Codex takes each lap; the Claude reviewer
  takes a lap for the first of these that holds, one reason per lap:
  1. the preflight failed (`codex --version` or `codex login status`): then every lap of the
     run is the Claude reviewer's, with no `budget --codex-laps`; reason
     `Codex cannot run: <failed command and exit>`;
  2. `<check> budget --codex-laps 1` prints `stop:`: no `codex exec` runs; reason
     `usage stop: <stop line>`;
  3. the lap's `codex exec` exits non-zero; reason `Codex cannot run: <failed command and exit>`.

  An invalid reply or metadata stays a blocker (`stage-common.md` → "Review lap", step 3),
  never a trigger.
- **Preflight.** `codex --version` and `codex login status`; both must succeed. A preflight
  result is never reused: it runs at the start of every run. Under `always` this host names
  no preflight. Under `fallback` a failed preflight is not a stop (`session.md` → "Reviewer
  preflight"): the run tells the user what failed and that the Claude reviewer takes the laps,
  and goes on.
- The usage gate for a Codex lap: `<check> budget --codex-laps 1`.
- A lap, with the filled prompt in `$P`, from `<dir>` (the project root, or the brief's
  worktree for a change):
  `codex exec --json -s read-only -C <dir> -m gpt-6-astra -c model_reasoning_effort=xhigh -c model_context_window=500000 --output-schema <common-root>/schemas/review.schema.json -o "$P.json" - < "$P" > "$P.events"`
  The reply is `$P.json`. The Codex session id is the output of
  `head -1 "$P.events" | python3 -c 'import json,sys; print(json.load(sys.stdin)["thread_id"])'`.
  Then the lap's metadata: `<check> codex-meta --session <id> --out "$P.meta.json"`, which
  reads the model and effort the lap ran with from Codex's session file; on
  `FAIL`, ask the user (a blocker) with that line. This host keeps no other lap records.
- Every lap is a fresh session. Continuing a reviewer session is not available in this
  edition.
- A lap past the limit needs only the user's recorded answer (`stage-common.md` → "Review
  lap", step 6). This host keeps no record for it.
- **The Claude reviewer.** A fresh `amc:amc-reviewer` Agent call per lap ("Subagent": role
  `reviewer` in its `description`, model and effort from `roles.reviewer`), never continued,
  never the orchestrator or an agent that wrote, built or checked the work. Its task gives the
  filled prompt `$P`, the directory under review (`<dir>`: the project root, or the brief's
  worktree for a change), the reply path `$P.json` and
  `<common-root>/schemas/review.schema.json`. It writes only `$P.json` and ends with
  `reply: <path>`.
- **Said and recorded.** One chat line per Claude lap:
  `Claude reviewer takes lap <k> of <subject>: <reason>`. The lap's metadata is
  `<check> claude-meta --agent <id> --out "$P.meta.json"`, `<id>` being the `agentId:` in the
  Agent result's text; on `FAIL`, ask the user (a blocker) with that line. The `--summary` of
  `<check> review` starts `Claude reviewer (<reason>): `. Reasons: `setting: always`,
  `Codex cannot run: <failed command and exit>`, `usage stop: <stop line>`.
- **Usage gate for a Claude lap.** `<check> budget --role reviewer --count 1`, run in place of
  `budget --codex-laps 1`: it prints `unknown …`, exits 0 and appends the ledger record.
- **Neither can review.** When the Agent call fails or leaves no `$P.json`, the run saves its
  work and stops (`stage-common.md` → "Stopping").

## Versions

`claude --version` and `codex --version`: `checked_with` is
`Claude Code <x>, Codex <y>` from their output.

## Progress page

The page is a claude.ai artifact. Artifacts need a Pro, Max, Team or Enterprise plan, a
claude.ai login and the Anthropic API provider; `claude -p` offers neither Artifact nor
ArtifactData. The page names the active deliverable and lists the finished ones, and says
when the status it shows was generated.
- **Available**: the session has the Artifact tool. The page's address is `progress_url` in
  `amc.json`; when it is missing or null, or the page is not available, Open and Update are
  skipped silently.
- Create, at project setup, and Publish: `host-claude-intake.md` → "Create the progress page".
- **Open**: at the start of every loop command's run, Artifact `action: "open"` with `url` =
  `progress_url`, and put the link in the first line of your first message to the user.
- **Update**: `ArtifactData` is deferred: load it with ToolSearch (`select:ArtifactData`).
  If it cannot be loaded, the update is skipped. `ArtifactData` `set` with `url` =
  `progress_url`, `collection: "state"`, `doc_id: "current"`, `file_path` = the status file,
  and `if_version` = the version your last write returned. In a fresh context, `get` that
  document first to learn its version. If it does not exist yet, create it without
  `if_version`. If a write is refused because the version moved, `get` it and retry once.

## Usage

- Claude's 5-hour and weekly windows are unknown: AMC reads and writes nothing for them and
  changes nothing in `~/.claude`.
- Notice, once per run (the first time the usage gate runs in a run): when
  `~/.claude/settings.json`'s `statusLine` command names `amc_statusline.py`, tell the user once
  that AMC no longer uses it, and that deleting that `statusLine` key and
  `~/.claude/amc-usage.json` removes it; AMC changes neither. Read only that one key of that
  file; if the file or key is missing or unreadable, say nothing.
- The usage gate (`stage-common.md` → "Usage gate"): for a batch,
  `<check> budget --role <role> --count <n>`; before a review lap, `<check> budget --codex-laps 1`
  for a Codex lap and `<check> budget --role reviewer --count 1` for a Claude lap ("Review lap"
  says which).
  It prints `ok`, `unknown …` (the windows it could not read),
  `fits <k> of <n>: <window> <pct>% resets <time>` (only k of the batch fit that window; exit 0)
  or `stop: <window> <pct>% resets <time>` (exit 1). A role's cost per launch, or a lap's, is
  the settings' `usage.default_lap_pct` until 10 of its launches or laps
  are measured on that window. A measurement whose next ledger record came more than 5 hours
  later is not counted.
- `<check> budget` reads its own ledger and Codex's
  session files under `~/.codex/sessions/`. `<check> usage [--from T] [--to T]`, the token report, runs only when
  the user asks; it also reads the session transcripts under `~/.claude/projects/`.
- `<check> claude-meta` reads one file, the reviewer subagent's `agent-<id>.jsonl` under
  `~/.claude/projects/<slug>/*/subagents/`, as `stage-common.md` → "Run boundary" allows: "the
  reviewer's session files, for the usage gate and a lap's metadata".

## Approval

At the spec, plan, briefs and merge stops, the approval is asked as `host-claude-stops.md` → "Approval". A wave
stop and every other question use "Ask".

## Clear

Only the user can clear context: no tool, hook or skill field does it. Plan mode's approval
can clear it and carry on in one answer, when the project's settings have the clear option
("Project files"). So each stage ends this way, once its work is committed
and the run lock released (`session.md` → "Finishing a stage"). There are two forms:
**clear**, after a stage with nothing to ask, and **approve**, at a stop whose approval ends
its stage (`stage-documents.md` → "Approval"): there the dialog is the stop's question.
1. Tell the user in one chat line, before the dialog: in the terminal, pick
   `Yes, clear context …` to go on to `<next command>` in a fresh context (approve form:
   "to approve and go on"); through Remote Control, which lacks that option, approve,
   then type `/clear` and `<next command>`; if the phone does not show the approval, it
   is waiting at the computer.
2. Load EnterPlanMode and ExitPlanMode with ToolSearch (`select:EnterPlanMode,ExitPlanMode`)
   and call EnterPlanMode.
3. Write the plan file plan mode names. Clear form:
   ```
   # Next: <next command>
   <one line: the stage just finished, and the stage that comes next>
   Deliverable: <id, or none>
   Plugin root: <absolute plugin root>
   Common root: <absolute common root>
   Host file: <absolute plugin root>/reference/host-claude.md
   On approval: read <common root>/reference/session.md and follow "The loop" for
   <next command> from step 1; after its "Setup", check the Deliverable line as the host
   file's "Clear" says. If the amc:amc-* agents are not available, tell the user to
   restart with plain `claude` (marketplace install, `amc@amc`) or `claude --plugin-dir
   <plugin root>` (local copy) and type <next command>.
   ```
   `Deliverable:` is the `id` from `<check> context` (`none` before the first deliverable):
   the scope this stage ran in. The fresh context compares it with
   its own `<check> context` right after "Setup". If either differs, it tells the user both
   values, changes nothing and stops: clearing context never changes the scope.
   The approve form is `host-claude-stops.md` → "Approve form".
4. Call ExitPlanMode. `Yes, clear context …`: the fresh context follows the plan file.

Any other answer:
- A `Yes` that keeps context. Clear form: say exactly: type `/clear`, then `<next command>`.
- `No, keep planning`. Plan mode stays on, so nothing can be written or committed. Clear
  form: say exactly: type `/clear`, then `<next command>`.
- Plan mode declined or not loaded, or no clear option in the settings. Clear form: say
  exactly: type `/clear`, then `<next command>`.

The next stage never starts in this context. A wave stop's continue (`stages/build.md`): go to
`stage-common.md` → "Finishing", and the run ends, so the next wave starts in a fresh context
after the user's clear (clear form, with `/amc:pbbm`); without a wave stop, the next wave
goes on in this context.

## Deliverable boundary

This host saves nothing between runs outside its committed records. An approval asked in plan
mode's dialog is not saved: its document stays `draft`, and the stop is asked again. The
progress page's question is not a record. The stop handoff is a committed record. A review lap
that was interrupted before it was recorded is run again ("Review lap").

When `stage` is `done`, `<check> status` gives `next_deliverable`: say that every phase in
the spec is done, and that `/amc:intake <idea>` starts the next deliverable. A finished
deliverable is never reopened (`stages/spec.md`).

## Design

The design step's host actions are `host-claude-intake.md` → "Design".

## Project files

- The host's pointer file is `CLAUDE.md`, from `<plugin-root>/templates/project-claude.md`:
  it points to `AGENTS.md` and adds what only Claude Code needs.
- A root inside Claude Code's `plugins/cache/` (a marketplace install) never has its resolved
  path written into a project file: setup writes the literal text `<installPath of amc@amc in
  claude plugin list --json>` for `<plugin-root>` and `<that installPath>/common` for
  `<common-root>`, and the agent resolves it when it runs a command. A local copy's
  (`--plugin-dir`) roots are the absolute paths.
- The project settings: `.claude/settings.json` at the project root has
  `"showClearContextOnPlanAccept": true`, which adds the `Yes, clear context …` option to plan
  mode's approval that each stage ends with ("Clear"). Add the key, keeping every other key;
  create the file if it is missing. The user's `~/.gitignore_global` ignores only
  `settings.local.json`, so the file commits.
- Denied paths: the paths in the project's `.claude/settings.json` `permissions.deny` rules.
  Claude Code refuses any Bash command that names one, even to
  exclude it, without saying which rule did it. The session reads, lists and searches none
  of them, and every subagent's task names them (`stage-common.md` → "Hand-in").

## Settings

This host's own settings are `claude_reviewer` and `roles.reviewer`, asked as `settings.md` →
"The questions" step 1 says: offered as `reviewer` in "Which to change"; then one question
each, the current value first, ` (Recommended)` on the default:
- "Who reviews each lap?": `fallback`, the default (Codex; the Claude reviewer when Codex
  cannot run or the usage gate stops it), or `always` (the Claude reviewer every lap; Codex
  neither checked nor run).
- "The Claude reviewer's model and effort": `roles.reviewer` from the settings' `models` and
  `efforts`; default `opus`/`xhigh`.

They are written as `settings.md` → "Write the settings" says: only a changed key,
`claude_reviewer` at `amc.json`'s top level, `reviewer` under its `roles`; `<check> settings`
validates them. This host has no overlay on `<check> settings`: the progress page's
`progress_url` is written by project setup ("Progress page"), never asked.

## Models

Models are named by alias. A brief's `model` is `sonnet` or `opus`. The role models in the
settings (`roles`) are aliases from `defaults.json` `models`.
