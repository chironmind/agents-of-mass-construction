---
type: plan
summary: Phase 2 (same-vendor-reviewer) - the Claude reviewer (amc:amc-reviewer, roles.reviewer on Opus at xhigh) takes a lap when Codex cannot run or the usage gate stops it, or every lap when claude_reviewer is always; claude-meta records its lap; the addendum wording for the maintainer; the Codex brief's coverage.
phase: 2
status: approved
ui: yes
---

# Phase 2 plan: same-vendor-reviewer

## Approach

Delivers spec → `## Phases`, same-vendor-reviewer, as decided in spec → `## Decisions` →
`### Same-vendor reviewer` (intake Q5, Q6) and `### Phases and Codex's half` (intake Q2-Q4).
Backlog `## B86 · A same-vendor reviewer, in a separate reviewer subagent`. The project's
`docs/GLOSSARY.md` → "Claude reviewer" already defines the role; no new term.
Documents are cited by section; line numbers are for code and tests only, at 13c86f5. An earlier
wave shifts them in `claude/tests/test_host_layer.py` (rows 1, 4, 5): briefs read them again.

### Incident the fallback answers

B86 → "What is known": in release 3's run a lap waited about 3 hours on Codex's weekly limit
(2026-11-29); intake Q5: Codex at 92% of its week. The owner's words (B86 → "Your words", F20):
"we need to consider self reviews when we're put of tokens". The "Codex cannot run" trigger has no
recorded incident of its own: it is the owner's choice in intake Q5's option ("When Codex can't run
or the usage gate stops it").

### Design

- **Who reviews.** `claude_reviewer` in `amc.json`: `fallback` (default) or `always`. With
  `always`, every lap is the Claude reviewer's, reason `setting: always`; the Codex preflight and
  `budget --codex-laps` are not run. With `fallback`, Codex takes each lap as now; the Claude
  reviewer takes a lap for the first of these that holds, one reason per lap: the preflight failed
  (`codex --version` or `codex login status`; then every lap of the run, no `budget --codex-laps`);
  `<check> budget --codex-laps 1` prints `stop:` (no `codex exec`); the lap's `codex exec` exits
  non-zero. An invalid reply or metadata stays a blocker (`common/reference/stage-common.md` →
  "Review lap", step 3), never a trigger.
- **Preflight.** `common/reference/session.md` → "Reviewer preflight" stops the run only when
  `<host>` → "Review lap" names no other reviewer for the failure; else it tells the user what
  failed and who takes the laps, and goes on. Under `always` this host names no preflight. The
  Codex host names none for a failed preflight (`codex/reference/host-codex.md` → "Review lap":
  "authentication error … is never a fallback trigger"), so its runs stop as before.
- **The Claude reviewer.** A fresh `amc:amc-reviewer` subagent per lap, never continued, never the
  orchestrator or an agent that wrote, built or checked the work (charter RULE-3; spec →
  `## Constraints`). Model and effort from `roles.reviewer`, default `opus`/`xhigh` in
  `claude/defaults.json`. Its task: the filled prompt `$P`, the directory under review (project
  root, or the brief's worktree), the reply path `$P.json`, `<common-root>/schemas/review.schema.json`.
  It writes only `$P.json` (keys `verdict`, `resolved`, `findings`), ends with `reply: <path>`.
- **Said and recorded.** One chat line per Claude lap:
  `Claude reviewer takes lap <k> of <subject>: <reason>`. The lap file records it with no common
  code change: `<check> review` already takes provider `claude` and writes `reviewer: claude`,
  `claude_session:`, `reviewer_model:`, `reviewer_effort:` and `# Claude lap <k>`
  (`common/scripts/amc_check.py:647-671`); its `--summary` starts `Claude reviewer (<reason>): `.
  Reasons: `setting: always`, `Codex cannot run: <failed command and exit>`, `usage stop: <stop line>`.
- **Metadata.** New host command `<check> claude-meta --agent <id> --out "$P.meta.json"`
  beside `codex-meta`: reads `agent-<id>.jsonl` under `~/.claude/projects/<slug>/*/subagents/`
  (`<slug>` from `claude_slug(root)`), takes the first assistant record's `message.model` and
  its `effort`, writes `{"provider": "claude", "session_id": <id>, "model", "effort"}`; no file,
  model or effort: `FAIL`, never a guess. The read is already allowed: stage-common →
  `## Run boundary` lists "the reviewer's session files, for the usage gate and a lap's metadata".
- **Usage gate.** `<check> budget --role reviewer --count 1` before a Claude lap: Claude's
  windows are never read, so it prints `unknown: claude_five_hour (not read); claude_weekly (not
  read)`, exit 0, and appends its ledger record (`claude/scripts/amc_host.py:446-502`). It is the
  lap's gate ("Before each review lap, check it for one lap"), named by `<host>` → "Usage";
  stage-common → "Usage gate"'s list of batch roles stays as it is.
- **Neither can review** (the Agent call fails, or no `$P.json`): stage-common → "Stopping".
- **Settings.** Asked by `claude/reference/host-claude.md` → "Settings", which unchanged
  `common/reference/settings.md` → "The questions" step 1 offers as the host's own; its "Roles"
  bullet keeps the four shared roles. Offered as `reviewer` in "Which to change"; then one question
  each, current value first, ` (Recommended)` on the default: "Who reviews each lap?", `fallback`
  (Codex; the Claude reviewer when Codex cannot run or the usage gate stops it) or `always` (the
  Claude reviewer every lap; Codex neither checked nor run); "The Claude reviewer's model and
  effort", `roles.reviewer` from the settings' `models` and `efforts`, default `opus`/`xhigh`.
  Written as settings.md → "Write the settings": only a changed key, `claude_reviewer` at
  `amc.json`'s top level, `reviewer` under its `roles`; `<check> settings` validates (row 2).
- **Not changed.** The prompts (`common/templates/review-*.md`) are provider-neutral; the usage
  report names a Claude reviewer's tokens `reviewer` from its `agentType`
  (`claude/scripts/amc_host.py:153-192`); `common/GLOSSARY.md` "reviewer", common RULE-3 allow it.
- **Read-only by text.** Plugin subagents ignore `permissionMode` (lookup 2): the reviewer is
  limited by its `tools` line and its file, as `amc-checker` is; row 4's test pins both. No stray
  check: no incident.

### Lookups (2026-12-07)

1. Claude Code 2.1.337, python3 over this repo's transcripts in `~/.claude/projects/<slug>/`:
   each subagent has `<session>/subagents/agent-<id>.jsonl` and `agent-<id>.meta.json` (keys
   `agentType` such as `amc:amc-writer`, `model` alias, `effort`); assistant records hold
   `message.model` (`claude-sonnet-5-5`, `claude-opus-5-5`) and top-level `effort`; the Agent
   result's text has `agentId: <id>`, the file's id (one session checked). Plugin agents are
   `amc:<file name>` on 2.1.337: risk report → `## 6. Tool facts`' mitigation, done.
2. `https://code.claude.com/docs/en/sub-agents.md` (curl): fields include `tools`, `model`,
   `effort`; "plugin subagents don't support the `hooks`, `mcpServers`, or `permissionMode`
   frontmatter fields"; `effort` per invocation needs v2.1.292 or later.
3. `https://code.claude.com/docs/en/model-config.md` (curl): Opus 5.5 takes `low` to `max`;
   an unsupported level runs lower, so the lap records the effort from the transcript.
4. `review_fallback` is pinned as an unknown `amc.json` key by
   `common/tests/test_amc_check.py:1415-1417` and `codex/tests/test_review_migration.py:276-283`
   (Codex keeps it in `amc-codex.json`), so the Claude key is a new name, `claude_reviewer`.
5. Codex couples to none of the common text or keys this phase touches: `git grep` of `codex/tests`
   and `codex/scripts` for `allowed: [`, `progress_url`, `stage-common`, `Usage gate`: none.
   `codex/scripts/amc_manage.py:112-127` calls common `validate_settings`, which only gains optional keys.
6. Claude Code 2.1.337, python3 printing only key names and the model and effort values of the
   three newest `agent-<id>.jsonl` under this repo's `~/.claude/projects/<slug>/*/subagents/`:
   line 1 is a `user` record; `attachment`, `api-request*` and `data-flow-records` records carry
   no `message.model`; the first `assistant` record has top-level `type`, `agentId` (the file's
   id), `isSidechain: true`, `sessionId`, `version`, `effort`, `perTurnEffort` and
   `requestedModel` (both equal to `effort` and `message.model` there), and `message` with `role:
   assistant`, `model`, `content`, `usage`; later assistant records follow (2 to 6 per file).

### Rows

1. **reviewer-wording.** `claude/GLOSSARY.md`, the "Codex" row: "The reviewer in this edition by
   default: each lap is a fresh read-only Codex session on a document, brief set or change; the
   Claude reviewer takes a lap when Codex cannot run or the usage gate stops it, or every lap when
   `claude_reviewer` is `always`." New row before "clear": "**Claude reviewer** | The subagent
   (`amc:amc-reviewer`) that reviews a lap in Codex's place: fresh for each lap, never the
   orchestrator or an agent that wrote, built or checked the work, on `roles.reviewer` (Opus at
   xhigh by default); the chat and the lap's summary say why it took the lap." `AGENTS.md`'s
   opening paragraph: "session and no other reviewer (`claude/CHARTER.md`)" becomes "session, or
   with the Claude reviewer when Codex cannot run, the usage gate stops it or the settings choose
   it (`claude/CHARTER.md`)". `claude/templates/progress.html`: see `## User interface`. Tests in
   `claude/tests/test_host_layer.py`.
2. **reviewer-settings.** `common/scripts/amc_check.py:177-218` `validate_settings`: top-level
   `claude_reviewer`, optional, `fallback` or `always` (as `progress_url` is optional);
   `roles` closed set gains `reviewer`. `claude/defaults.json`: `"claude_reviewer": "fallback"`,
   `roles.reviewer` `{"model": "opus", "effort": "xhigh"}`. Tests: `Settings` in
   `common/tests/test_amc_check.py:1389-1437` (fixture host): `always` passes, another value
   fails, `roles.reviewer` passes; new `claude/tests/test_settings.py`: `--host claude settings`
   gives `claude_reviewer` `fallback` and `roles.reviewer` opus/xhigh.
3. **claude-lap-metadata.** `claude/scripts/amc_host.py`: `claude-meta` (Design, above) in
   `register` (543-559), reusing `claude_slug` (117-118) and `_usage_paths` (55-61), no hidden
   path option; `BUDGET_ROLES` (45) gains `reviewer`; the docstring (1-20) names `claude-meta`.
   Tests in `claude/tests/test_usage.py`: a new `ClaudeMeta` class beside `CodexMeta` (512-555):
   reads model and effort, output passes `core.validate_meta`, no file or no effort fails, a hidden
   path option is refused; its fixture `agent-<id>.jsonl` is copied in shape from a real one
   (lookup 6: a `user` line, then an `attachment` line, then the first `assistant` record with
   those keys, then a later one), with made-up ids, models and efforts (risk report → `## 2. Live
   content and sandbox limits`); `BudgetCommand` (384-510): `--role reviewer --count 1` prints the
   unknown line, exit 0.
4. **reviewer-agent.** New `claude/agents/amc-reviewer.md`: `name: amc-reviewer`, a description
   ending "not for general use", `tools: Read, Glob, Grep, Bash, Write`; the task's four paths;
   the prompt is its authority, it reads only what the prompt lists; "this worktree" is the
   directory its task gives, git run as `git -C <dir>`; Bash only for read-only commands, no
   suite or check; writes only the reply `$P.json`, one JSON object valid against the schema; the
   paths paragraph with "the output of `pwd`"; nothing under `/tmp`, "the scratchpad directory
   Claude Code names" included; ends `reply: <path>`. `claude/reference/host-claude.md` → "Subagent"
   adds `amc:amc-reviewer` and role `reviewer`; `claude/AGENTS.md` → "Layout", the `claude/agents/`
   row, adds `amc-reviewer`. Tests in `claude/tests/test_host_layer.py`, among them: the agent's
   `tools` line has no `Edit`, and its text names `$P.json` as its only write (risk report → `## 2.
   Live content and sandbox limits`); its glob tests (`References`, `SmallItems` 389-398) then
   cover the new file.
5. **review-lap-fallback.** `claude/reference/host-claude.md` → "Review lap": the Design's
   "Who reviews" to "Neither can review", replacing its last bullet "No fallback reviewer…"; →
   "Usage": the reviewer's gate and `claude-meta`'s one read; → "Settings": the Design's
   "Settings", replacing "This host has no settings of its own to ask about" (the overlay clause
   stays). `common/reference/session.md` → "Reviewer preflight": the Design's "Preflight".
   `common/reference/stage-common.md` → "Usage gate", after the `stop:` item: "Before a review
   lap, `<host>` → \"Review lap\" says first whether another reviewer takes the lap; only when none
   can, follow \"Stopping\"." (true of Codex too: `codex/reference/host-codex.md` → "Usage");
   its role list stays. `claude/AGENTS.md` → "Layout", the `claude/scripts/amc_host.py` row, names
   `claude-meta`; → "Verified tool facts" gains a dated entry with lookup 1. Tests in
   `claude/tests/test_host_layer.py`: `ReviewLap` (280-325) drops "No fallback reviewer" and
   asserts each trigger and their order, the chat line, the summary prefix, `budget --role reviewer
   --count 1`, `claude-meta`, both settings questions and "Reviewer preflight"'s condition; the
   Layout test (320-325) asserts `claude-meta`.

Every brief's test names its new test class and fails when the class is missing (phase 1's
L1-3, four times); no test ends in `rm`.

### Tests that pin the rows

`git grep` over `common/tests`, `claude/tests`, `tools`, `codex/tests`:
- "No fallback reviewer", "no fallback reviewer": `claude/tests/test_host_layer.py:220`
  (`ADDENDUM`, the maintainer's edit, below) and `:294` (row 5).
- `roles`, `review_fallback`, unknown keys: `common/tests/test_amc_check.py:1403-1437` (row 2).
- `BUDGET_ROLES`, `--role`, `codex-meta`: `claude/tests/test_usage.py:472-482`, `:512-555`
  (row 3); the Layout's `codex-meta`: `claude/tests/test_host_layer.py:320-325` (row 5).
- Every agent file: `claude/tests/test_host_layer.py:55-76`, `:389-398` (row 4).
- `progress.html`: `claude/tests/test_host_layer.py:132-155`, `:380-387`, none on the review
  panel's labels (row 1); `AGENTS.md`'s "no other reviewer", the glossary's "Codex": no test.
- "preflight", "Reviewer preflight", "requires the reviewer", "session.md", "settings of its own":
  no test. `References` in `claude/tests/test_host_layer.py` and `codex/tests/test_host_layer.py`
  need each `<host>` → "<section>" in `common/reference/` to be a host heading: row 5 names only
  "Review lap", in both hosts.
So `claude/tests/test_host_layer.py` puts rows 1, 4 and 5 in three waves.

### Lines that stay

A brief's leftover check (`git grep -n -i` over the non-record files and `codex/`) covers only
the phrases its row removes. reviewer-wording: "fallback reviewer" (`claude/GLOSSARY.md`'s
"Codex" row), "no other reviewer" (`AGENTS.md`), "Codex reviews" and "No Codex review laps"
(`claude/templates/progress.html`). review-lap-fallback: "fallback reviewer"
(`claude/reference/host-claude.md` → "Review lap", `ReviewLap`'s list) and "no settings of its
own" (host-claude → "Settings"). Rows 2-4 remove none of them and run no leftover check. A check
returns only:
- `codex/CHARTER.md`'s fallback reviewer, the Codex edition's own;
- "Codex reviews" as the default reviewer's summary: `README.md`,
  `claude/.claude-plugin/plugin.json`, the opening paragraphs of `claude/AGENTS.md` and `AGENTS.md`;
- until review-lap-fallback (wave 3) lands, in reviewer-wording's check: host-claude → "Review
  lap"'s bullet "No fallback reviewer…" and "No fallback reviewer" in `ReviewLap`'s list in
  `claude/tests/test_host_layer.py`;
- until the maintainer's edit is applied: `claude/CHARTER.md`'s RULE-3, RULE-12 entry and
  the `ADDENDUM` constant in `claude/tests/test_host_layer.py`;
- a row's own tests asserting a removed phrase is gone.

### Wording for the maintainer

Only the maintainer changes the addenda (spec → `## Constraints`). Two entries of
`claude/CHARTER.md`, as whole replacements. Applying them also replaces the `ADDENDUM` constant in
`claude/tests/test_host_layer.py:217-222` with the new RULE-3, RULE-12 entry, in the same commit, so
`claude/tests` pass at every commit. Recommended before the briefs stage, so the briefs, their
checkers and the reviewer read the addendum the phase builds to.

The RULE-2 entry, adding the Claude reviewer to the Opus roles (common RULE-2: "Each role runs on
the model … the addendum names"):
```
- **RULE-2 Models.** Opus for writing the spec and plans, for the design and for the Claude
  reviewer, Sonnet for writing other documents, checking and inspecting, and Sonnet or Opus for a
  builder as its brief says, named by alias so new releases are picked up without a change. The
  session runs on the model the user starts it with; Opus is recommended. Fable is used only when
  the settings say so. No rule names a model version.
```
The RULE-3, RULE-12 entry:
```
- **RULE-3, RULE-12 The reviewer.** It is Codex by default. Each lap is a fresh read-only Codex
  session in the project's checkout, or in the brief's worktree for a change, started with the
  model, effort and context window the host file names; the lap records the session and the model
  and effort it ran with. When Codex cannot run or the usage gate stops it, the Claude reviewer
  takes that lap, and a setting can choose it for every lap: a fresh Claude subagent, never the
  orchestrator or an agent that wrote, built or checked the work, on its role's model and effort;
  the run says so in chat and the lap records it. No reviewer session is continued; when neither
  can review, the run saves its work and stops.
```

### Codex brief

`phase-2/codex-brief.md`, written with the briefs (`common/reference/stages/briefs.md` → "Draft"),
outside the table: `type: brief`, wave 1, a Codex model and effort from its model list, files
under `codex/` only, a `codex/tests` command requiring its new class by name; Claude edits nothing
in `codex/`. It covers Codex reviewing Codex (intake Q3) against spec → `### Same-vendor reviewer`:
- Already in place, kept: a fresh Codex fallback reviewer on a measured Claude usage stop or
  native quota refusal, `review_fallback: usage-only|never` and `reviewer_fallback`
  (`gpt-6.1-sol`/`xhigh`) in `amc-codex.json`, the announced provider and reason
  (`codex/reference/host-codex.md` → "Review lap"; `codex/codex-defaults.json`).
- Missing: a choice of the Codex reviewer for every lap, offered in its settings questions
  (`codex/reference/host-codex.md` → "Settings"), in `amc-codex.json`, never `amc.json`'s
  `review_fallback` (lookup 4).
- Missing: Claude unable to run (its preflight fails) as a trigger. Today "authentication
  error … is never a fallback trigger"; which failures count is Codex's to settle in its plan.
- The new common keys `claude_reviewer` and `roles.reviewer` are the Claude edition's; Codex
  neither reads nor offers them.
- Any `codex/CHARTER.md` RULE-3, RULE-12 wording goes to the maintainer.
Breakage is separate: the Codex suite runs on the phase branch before the merge question (spec
→ `## Checks`); a failure there needs a Codex handoff, not this brief.

## User interface

No design folder. One screen changes: the progress page's reviews panel (`claude/templates/progress.html`).
- **Content.** Heading `Codex reviews` (line 196) becomes `Reviews`; the empty state
  `No Codex review laps yet.` (line 390) becomes `No review laps yet.`. Each row stays: the
  subject, then a chip `<n> lap(s) · <verdict>`. Which reviewer took a lap is not shown: the
  status's `reviews` carries no reviewer, and the lap file records it.
- **Layout and interactions.** Unchanged: panel `h-rev` by the wave board, table `data`, no new control.
- **Files.** `claude/templates/progress.html` only (row 1).

## Waves

### Wave 1

reviewer-wording, reviewer-settings and claude-lap-metadata run in parallel: no file in common
(table below), and none needs another's code.

### Wave 2

reviewer-agent alone: it shares `claude/tests/test_host_layer.py` with rows 1 and 5.

### Wave 3

review-lap-fallback alone: its text runs `claude-meta` and `budget --role reviewer` (wave 1),
reads `claude_reviewer` and `roles.reviewer` (wave 1) and spawns `amc:amc-reviewer` (wave 2); it
shares `claude/tests/test_host_layer.py` with rows 1 and 4,
`claude/reference/host-claude.md` and `claude/AGENTS.md` with row 4.

## Briefs

| Wave | Title | Files |
|---|---|---|
| 1 | reviewer-wording | `claude/GLOSSARY.md`, `claude/templates/progress.html`, `AGENTS.md`, `claude/tests/test_host_layer.py` |
| 1 | reviewer-settings | `common/scripts/amc_check.py`, `common/tests/test_amc_check.py`, `claude/defaults.json`, `claude/tests/test_settings.py` (new) |
| 1 | claude-lap-metadata | `claude/scripts/amc_host.py`, `claude/tests/test_usage.py` |
| 2 | reviewer-agent | `claude/agents/amc-reviewer.md` (new), `claude/reference/host-claude.md`, `claude/AGENTS.md`, `claude/tests/test_host_layer.py` |
| 3 | review-lap-fallback | `claude/reference/host-claude.md`, `common/reference/session.md`, `common/reference/stage-common.md`, `claude/AGENTS.md`, `claude/tests/test_host_layer.py` |
