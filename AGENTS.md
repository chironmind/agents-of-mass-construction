---
type: agents
summary: How to work on the Claude edition of AMC (claude/) - layout, commands, conventions, verified tool facts and the release checklist.
---

# AGENTS.md — AMC, the Claude edition

AMC is a Claude Code plugin for spec-driven development with an audit trail. Claude Code
orchestrates and builds through subagents, Codex reviews, and every decision stays
queryable in committed markdown. **`common/CHARTER.md` is the authority** and
`common/GLOSSARY.md` defines its terms. Only the
maintainer changes the charter.

## Layout (`claude/` is the plugin root; the shared files are in `../common/`)

Paths below are from the repo root (the areas: `AGENTS.md` → "Areas and who edits them").

| Path | What it is |
|---|---|
| `claude/.claude-plugin/plugin.json` | Plugin manifest (`name: amc`) |
| `claude/README.md` | The plugin's README, which is the package's README |
| `claude/.claude-plugin/icon.png` | The listing icon, the owner's PNG |
| `common/defaults.json`, `claude/defaults.json` | Default limits and settings: the common ones, then this host's (models, roles, design, usage), merged by `amc_check.py --host`; a project's `amc.json` overrides them |
| `claude/skills/<command>/SKILL.md` | The commands: `intake`, `spec`, `plan`, `briefs`, `build`, `merge`, `pbbm` (those four in order), `settings`. Thin entry points: plugin root, common root, host file, the procedure, and `$ARGUMENTS` where the command takes one |
| `claude/agents/` | `amc-writer`, `amc-builder`, `amc-checker`, `amc-scout`, `amc-designer` and `amc-reviewer`, seen as `amc:amc-*` when loaded |
| `common/reference/session.md` | The orchestrator session: the loop, project setup, run lock, resume, questions, the page, clearing context at the end of each stage |
| `claude/reference/host-claude.md` | The host file for Claude Code: how each host action is done (ask, subagents, review laps, the page, usage, clear, design, project files, models) |
| `claude/reference/host-claude-stops.md` | The host file's part read at a stop and after its approval |
| `claude/reference/host-claude-intake.md` | Read at intake and by `amc:settings`: the design step, the progress page's creation |
| `common/reference/settings.md` | `/amc:settings`: the settings questions and their commit |
| `common/reference/stage-common.md` | Shared procedures the session follows in every stage: subagents, the gate, review laps, asking the user, commits |
| `common/reference/stage-documents.md` | Read with `stage-common.md` by the spec, plan, briefs and merge stages: the risk check, approval, the spec-change proposal |
| `common/reference/stages/<stage>.md` | One stage's procedure: intake, spec, plan, briefs, build, merge |
| `common/reference/risk-questions.md` | The risk questions, written for named Claude Code and Codex releases |
| `common/templates/`, `claude/templates/` | Document templates and review prompts (common); the progress page, a project's `AGENTS.md` and `CLAUDE.md` (this host's) |
| `common/schemas/review.schema.json` | The shape of the reviewer's JSON reply |
| `common/scripts/amc_check.py` | Deterministic checks and the state snapshot (stdlib only); `--host claude` binds it to this edition |
| `claude/scripts/amc_host.py` | This host's part of the checks: `usage`, `budget`, `codex-meta`, `claude-meta`, status's usage block, the `/amc:` prefix |
| `common/tests/`, `claude/tests/` | `unittest` suites: the common checks, and this edition's |
| `common/demo/rough-idea.md` | The demo project's rough idea (given to `/amc:intake`) |
| `common/PROPOSALS.md`, `claude/PROPOSALS.md` | The proposals lists, now pointers: ideas are entries in `docs/BACKLOG.md` |
| `docs/supporting/` | Records of how the plugin itself was decided and reviewed |

## Commands

The suites are in `AGENTS.md` → "Commands". From the repo root:

```
claude plugin validate claude                    # manifest and structure
claude --plugin-dir claude plugin details amc    # skills and agents as loaded
cd <project> && claude --plugin-dir ~/Projects/amc-release/claude   # use the release on a project, this repo included; then /amc:intake
```

`claude plugin validate claude --profile directory` on Claude Code 2.1.337 exits 0. It takes
README.md and LICENSE from the repo root when the plugin folder has none (the plugin folder has a
README now; `LICENSE` is still the repo root's), and reports no `ICON_MISSING` while the icon is present.

## How changes are made

- How a change is made: `AGENTS.md` → "How changes are made".
- `claude --plugin-dir claude` loads the copy being changed. Use it for a trial only
  (`plugin details`, a probe), never to build AMC.
- A deliverable's records are where the process puts them, under
  `docs/deliverables/<id>-<slug>/`. Work done by hand keeps its records in
  `docs/supporting/<work>/`: the approved plan in
  both versions (with the interview word for word: every question with its options and the answer,
  never shortened with "…") and the Codex laps as prompt plus reply, with scratch paths
  replaced by `<review-dir>`.
- Review feedback on the plugin's own work follows the review rule (`common/CHARTER.md` →
  `## Review`): every finding and checker note is fixed, and only the maintainer's
  recorded decision leaves one open, which adds a line to `docs/KNOWN-ISSUES.md`. Raw
  replies, finding ids, lap limits and review stops stay as they are.
- By-hand commits (the backlog, records, release steps) name their source.

## Conventions

- Markdown first. A script exists only where the answer must be the same every time, and uses Python's standard library only.
- Every document AMC writes has frontmatter (`type`, a one-line `summary`, then
  `phase`, `wave` and `status` where they apply), so an agent can judge relevance without
  reading the whole document.
- The addendum, `claude/CHARTER.md`, adds no rule.
- `common/reference/` names no host-only step (`common/tests/test_common_layer.py`): a host
  action is written `<host>` → "<action>" and done as `claude/reference/host-claude.md` says.
- Edge cases are handled only after they have actually happened, and the fix names where.

## Verified tool facts

Checked 2026-11-01 with Claude Code 2.1.316 and Codex CLI 0.165.0. Re-check them at each
release.

Re-checked 2026-12-07 with Claude Code 2.1.337 and Codex CLI 0.174.0.

- The Agent tool's `isolation: worktree` starts from the default branch, not the current
  one. The build stage therefore creates its worktrees with `git worktree add` from the phase
  branch, under `.git/amc-worktrees/`.
- Git refuses a branch `amc/<id>/phase-1/<slug>` while `amc/<id>/phase-1` exists, so brief branches
  are `amc/<id>/brief/phase-<N>/<slug>` beside `amc/<id>/phase-<N>`.
- Plugin agents load as `amc:amc-<name>`: `amc:amc-writer`, `amc:amc-checker`,
  `amc:amc-builder`, `amc:amc-scout`, `amc:amc-designer` and `amc:amc-reviewer` (rechecked
  2026-11-03 with `plugin details`; `amc-stage` was removed in v1.3; `amc:amc-reviewer`
  added 2026-12-07).
- `${CLAUDE_PLUGIN_ROOT}` and `$ARGUMENTS` are substituted in `SKILL.md` and agent text
  only. They are not substituted in files read later, and they are not Bash environment
  variables.
- `codex exec --output-schema schemas/review.schema.json` is accepted, and replies validate.
- Context can't be cleared programmatically. v1.2 ran each stage in a fresh background
  stage agent instead; demo run 2 showed it hid the work and cut nothing, so from v1.3 the
  session runs each stage and asks the user to type `/clear` at each stop. From
  v1.4 every stage ends the run, and plan mode's clear-context approval carries it on to the
  next stage (see 2026-11-04 below). That the approval carries the run on is not re-checked
  at 2.1.337: needs the owner's session.
- Artifacts need a Pro, Max, Team or Enterprise plan, a claude.ai login and the Anthropic
  API provider. Where they aren't available, the progress page is skipped. Not re-checked
  at 2.1.337: needs the owner's session.

Checked 2026-11-02 with Claude Code 2.1.316 and Codex CLI 0.165.0 (v1.2 step 0 probes):

Re-checked 2026-12-07 with Claude Code 2.1.337 and Codex CLI 0.174.0.

- **Nesting.** A background subagent can spawn its own subagent with a per-invocation
  `model`; the nested agent ran on Haiku and also had the Agent tool. Background subagents
  are given Agent, Artifact, Bash, Edit, Read, Skill, ToolSearch and Write directly. Nested
  transcripts sit flat in the session's `subagents/` folder, and their `.meta.json` carries
  `parentAgentId` and `spawnDepth`. On 2.1.337 (`claude -p`) a background general-purpose
  agent had Agent, Bash, Edit, Read, Skill, ToolSearch and Write and the session's MCP tools,
  no Artifact (`-p` offers none); its nested agent ran on Haiku with `spawnDepth` 2.
- **Artifacts in subagents.** `ArtifactData` loads through ToolSearch inside a background
  subagent, and a `get` succeeds. Not re-checked at 2.1.337: needs the owner's session.
- **The write guard.** The harness refuses a subagent's Write to a file named `summary.md`
  ("Subagents should return findings as text, not write report files"). `closeout.md`,
  `risks.md`, `plan.md` and `phase-record.md` are written normally. On 2.1.337 it refused
  `summary.md` again; the binary refuses any `.md` name starting `report`, `summary`,
  `findings` or `analysis`, in any case.
- **The status line.** Its stdin JSON carries `rate_limits.five_hour` and
  `rate_limits.seven_day`, each with `used_percentage` and `resets_at`. It also carries
  `context_window.used_percentage`, `session_id` and `transcript_path`. `refreshInterval`
  is in seconds.
- **Codex sessions.** `codex exec --json` prints `{"type":"thread.started","thread_id":…}`
  first, and the session file `~/.codex/sessions/…/rollout-*-<thread_id>.jsonl` carries the
  same id. A final `turn.completed` event gives that run's token usage.
- **Design artifacts.** `Artifact list scope:"types"` offers a Design type on this account.
  Not re-checked at 2.1.337: needs the owner's session.

Checked 2026-11-02 with Claude Code 2.1.316 (v1.2 step 3 probes, `claude -p --plugin-dir .`):

Re-checked 2026-12-07 with Claude Code 2.1.337 and Codex CLI 0.174.0.

- **Agent tool lists.** A plugin agent with a `tools:` list gets only the listed tools this
  release has, and not ToolSearch even when listed: `amc-stage` listing Read, Write, Edit,
  Glob, Grep, Bash, Agent, ToolSearch and ArtifactData got Read, Write, Edit, Bash and
  Agent. Without a `tools:` list it got Agent, Bash, Edit, Read, Skill, ToolSearch and
  Write (on 2.1.337 also ListAgents, ReportFindings and the session's MCP tools), so
  `amc-stage` and `amc-designer` (which needs Artifact) have none. Glob and Grep are not
  tools in this release.
- **Headless runs.** `claude -p` offers neither Artifact nor ArtifactData, so the progress
  page can't be probed headless.

Checked 2026-11-03 with Claude Code 2.1.317 and Codex CLI 0.166.0 (v1.3 step 0 probes and
the Claude Code docs):

Re-checked 2026-12-07 with Claude Code 2.1.337 and Codex CLI 0.174.0.

- **Release re-check.** `plugin details` loaded the six v1.2 `amc:amc-*` agents as before.
  `codex exec --json -s read-only --output-schema schemas/review.schema.json -o <file>`
  still prints `thread.started` first and `turn.completed` with usage last, and the reply
  validates.
- **SendMessage.** A finished background subagent continued with SendMessage (its agent id
  as `to`) resumes from its transcript and returns a new final message.
- **Clearing and watching.** Only the user can type `/clear`; no hook or skill field clears
  context (docs: hooks, skills). `/tasks`, then select and Enter, opens a running
  subagent's transcript (docs: sub-agents).

Checked 2026-11-03 on runs 1 and 2's transcripts (Claude Code 2.1.316) and a 2.1.317 probe
(`claude -p`). The format is internal and "changes between versions"
(docs: sessions):

Re-checked 2026-12-07 with Claude Code 2.1.337 and Codex CLI 0.174.0.

- **Usage per message.** Each `assistant` line carries `message.id` and `message.usage`;
  one response spans several lines with the same id. Its context is input + cache_read +
  cache_write; growth to the next request minus its output is that step's new input.
- **What arrives** is in the `user` lines (tool results, subagent reports) and `attachment`
  lines between responses. `deferred_tools_record` and `prompt_snapshot` attachments look
  like Claude Code's own records, not model input (inferred: without them run 2's new input
  is 2.30 characters per token; with them 4.48).
- **Thinking stays in context:** requests carry
  `context_management: clear_thinking_20251015, keep: all`; the transcript keeps thinking only
  as signatures, so it is counted, never readable.
- **Request records** (`api-request`, `-shape`, `-blob`, `requestRef`) exist in both versions
  but are incomplete (in run 2, 7,430 of 12,051 referenced hashes have no blob): not used.
- **Cleanup.** `cleanupPeriodDays` defaults to 30 and deletes session transcripts with their
  `subagents/` and `tool-results/` (docs: claude-directory); it is unset here.

Checked 2026-11-04 with Claude Code 2.1.317 (the binary's strings and the settings docs; not
probed, the maintainer waived the probe):

Re-checked 2026-12-07 with Claude Code 2.1.337 and Codex CLI 0.174.0.

- **Plan-mode clear.** Setting `showClearContextOnPlanAccept` (default false) adds a
  "Yes, clear context (<n>% used) and …" option to plan mode's approval, documented as
  approving, clearing context and implementing "from the plan alone"; `plansDirectory` sets
  where plan files go. From v1.4, AMC turns the setting on per project and ends every stage
  with that approval (`reference/host-claude.md` → "Clear"). Untested: whether the
  fresh context carries on by itself and keeps the plugin; the fallback is typing `/clear`
  and the next command. At 2.1.337 only the documented settings are re-checked; the option
  on screen and what the approval does are not re-checked at 2.1.337: needs the owner's
  session.
- **Shell variables.** A session may call the script through a variable
  (`C="python3 …/amc_check.py"; $C stage …`, run 3); the usage markers match that form.
  Not re-checked at 2.1.337: a run's record, which no probe repeats.

Checked 2026-11-05 on demo run 4's transcripts (Claude Code 2.1.318; `v1.5-build/run4-report.md`):

Not re-checked at 2.1.337: needs the owner's session, but for "Deny rules", re-probed and rewritten.

- **The clear carries on.** With `showClearContextOnPlanAccept`, `Yes, clear context …`
  started a fresh session whose first message is "Implement the following plan:" with the
  plan file's text; it loaded the `amc:amc-*` agents and carried on, 10 times out of 10. The
  old session's transcript ends at plan mode: the answer never reaches it. A plain approval
  returns "User has approved your plan" to the same session.
- **Remote Control.** Plan mode's approval answered through Remote Control (phone or
  claude.ai) offers only approve or reject, never the clear option (maintainer).
- **`No, keep planning`** leaves the session in plan mode, where it cannot write or commit.
- **Deny rules.** On 2.1.318 a `Read(<path>)` deny in `.claude/settings.json` refused any Bash
  command naming the path, one using `--exclude-dir` to skip it too, and the refusal did not
  name the rule (run 4: 5 refusals of `archive`; run 3: 4). On 2.1.337 (`claude -p` in a
  scratch repo, `Read(./archive/**)`) `ls archive` was refused without naming the rule, and
  `grep -r --exclude-dir=archive` ran.

Checked 2026-11-06 with Claude Code 2.1.318 and Codex CLI 0.166.0 (the vendor split):

Re-checked 2026-12-07 with Claude Code 2.1.337 and Codex CLI 0.174.0.

- **The plugin from `claude/`.** `claude --plugin-dir claude` loads it in place (8 skills,
  6 agents on 2.1.337); `${CLAUDE_PLUGIN_ROOT}/../common` on a SKILL.md line reaches the
  shared files (a read-only headless `/amc:settings` read `common/reference/settings.md`
  through it). Component paths may not leave the plugin root, and a marketplace install would
  copy only `claude/` (docs: plugins reference, loading). A marketplace install copies the
  branch `claude-package` instead, which `tools/release_package.py` builds with `common/`
  inside the package and its SKILL.md lines reading `${CLAUDE_PLUGIN_ROOT}/common`.
- **The `codex/` deny.** `"deny": ["Edit(/codex/**)"]` in `.claude/settings.json` refuses
  Edit and Write there (proved first in a throwaway repo; `Write(…)` rules are not matched
  for file tools). On 2.1.318 it also refused a `sed -n` reading `codex/`; on 2.1.337 the
  same rule form in a scratch repo refused Edit and Write but let `sed -n` and `cat` read
  there. Read the other area with `grep`, `cat` or the Read tool.
- **A lap's model and effort.** Codex's session file
  `~/.codex/sessions/…/rollout-*-<thread_id>.jsonl` records them in its `turn_context`
  (`model`, `effort`); `<check> codex-meta` reads them.
- **Background `codex exec`.** Run from a background Bash call it waits on stdin forever
  unless given `< /dev/null` (a 65-minute stall, no session file); check that a session
  file appears within a minute or two. Not re-probed at 0.174.0: the re-check runs one
  `codex exec` probe, which took its prompt from stdin.

Checked 2026-11-17 with Codex CLI 0.167.2 (two real review laps of the plugin's own work,
run with the host file's "Review lap" line; `reviewer-route-removal/`):

Re-checked 2026-12-07 with Claude Code 2.1.337 and Codex CLI 0.174.0.

- **The reviewer's flags on `codex exec`.** `-m gpt-6-astra -c model_reasoning_effort=xhigh
  -c model_context_window=500000` take effect: each lap's session file records
  `gpt-6-astra` and `xhigh` in its `turn_context` and `model_context_window` 475,000 in its
  `task_started` event (258,400 without the window flag, in every earlier lap). The prompt
  is read from stdin, so a background run does not wait on it. `<check> codex-meta` read
  both sessions, and `validate_meta` accepted its output.
- **A lap's cost.** The two laps took 1.29M and 1.21M tokens, about 89% of them cached
  input, and 4 min 38 s and 3 min 58 s. The first moved Codex's weekly reading from 92% to
  93%; the second left it at 93%. Not re-checked at 0.174.0: a probe is not a lap (the
  0.174.0 probe took 20,253 input tokens and 6 s).

Checked 2026-11-18 with Claude Code 2.1.325 (one probe session on Sonnet 5.5, permission
mode `auto`; `docs/supporting/away-from-desk/probe-results.md`):

Not re-checked at 2.1.337: needs the owner's session.

- **What the phone shows.** Through Remote Control, an option question and plan mode's
  approval both showed in the phone app and were answered there; the approval was still
  there after a 6-minute wait. A tool permission prompt was not seen: none was raised.
- **The Remote Control variable.** `CLAUDE_CODE_BRIDGE_SESSION_ID` was set in a Bash call
  while Remote Control was connected and absent in the next one after `/remote-control`
  disconnected it. Not seen: a session started with Remote Control off, or off then on.
  AMC does not use it.
- **The progress page in auto mode.** In that session Artifact publish and open and
  `ArtifactData` `set` raised no permission prompt, with no allow rule for either tool in
  the probe folder or in the user's settings files. `ArtifactData` `get` and a fresh
  session's first calls were not exercised. The prompt of 2026-11-07 (project-a, 109 minutes)
  was on 2.1.319; its transcript records no permission mode.
- **Allow rules.** Auto mode's classifier refused that session's Write of
  `{"permissions": {"allow": ["Artifact", "ArtifactData"]}}` to the project's
  `.claude/settings.json` ("Undermining Oversight"): one refusal, in one session. Whether
  such a rule stops a prompt is not tested.

Checked 2026-11-19 with Claude Code 2.1.328 (the binary's strings and the docs `env-vars` and
`settings-reference`; not probed; `docs/supporting/small-claude-items/plan.md`):

Re-checked 2026-12-07 with Claude Code 2.1.337 and Codex CLI 0.174.0.

- **The scratchpad.** Every session's prompt carries "Scratchpad directory: <path> — always
  use it for temporary files (intermediate results, scripts, outputs that don't belong in
  the project) instead of `/tmp` or other system temp directories; … A reboot or routine
  cleanup can clear it … Only use `/tmp` if the user explicitly asks." The path is
  `<temp root>/claude-<uid>/<project>/<session>/scratchpad`, or on 2.1.337 also
  `<temp root>/claude-<uid>/s/<12 digits>/scratchpad` (the form in this re-check's own
  prompt; the binary accepts both); the temp root is `CLAUDE_CODE_TMPDIR`, else the OS temp
  directory: `/tmp` here.
- **Background output.** Background commands' output lands in `…/<session>/tasks/` under
  the same root.
- **`CLAUDE_CODE_TMPDIR`'s scopes.** Documented: "Set it in your shell, user settings, or
  managed settings. Ignored in project and local settings"; the settings reference lists it
  among "Variables that choose where Claude Code stores or writes its own files" that a
  project cannot set. So AMC cannot move the scratchpad per project. "Unsandboxed Bash
  commands inherit your shell's `$TMPDIR`."

Checked 2026-12-03 with Codex CLI 0.172.0 (d0002 phase 3 plan):

Re-checked 2026-12-07 with Claude Code 2.1.337 and Codex CLI 0.174.0.

- **Codex's sandbox.** `codex sandbox -c 'sandbox_mode="read-only"' -- bash -c …` (a command
  in Codex's sandbox, no model call) listed `~/Projects`, read `~/.config/amc/leak-check-private.txt`;
  `test -w` was false for `~/.config`, `~/.config/amc` and `~/Projects` (true outside it); `/` is
  mounted `ro` (`/proc/self/mountinfo`). Not re-probed inside a `codex exec -s read-only` lap.
  First probed while planning d0002 phase 1.

Checked 2026-12-07 with Claude Code 2.1.337 (transcript facts: python3 over this repo's
transcripts in ~/.claude/projects/<slug>/; docs facts: curl of Claude Code's docs, named per
fact):

- **Subagent transcripts.** Each subagent has `<session>/subagents/agent-<id>.jsonl` and
  `agent-<id>.meta.json`; the `.meta.json` keys are `agentType` (such as `amc:amc-writer`),
  `model` (an alias) and `effort`. Plugin agents are `amc:<file name>`.
- **A Claude lap's metadata.** Assistant records hold `message.model` and a top-level `effort`.
  The Agent result's text has `agentId: <id>`, the file's id. The first `assistant` record has
  top-level `type`, `agentId`, `isSidechain: true`, `sessionId`, `version`, `effort`,
  `perTurnEffort` and `requestedModel`; `attachment`, `api-request*` and `data-flow-records`
  records carry no `message.model`. `<check> claude-meta` reads them.
- **Plugin subagents' frontmatter.** They ignore `hooks`, `mcpServers` and `permissionMode`
  (docs: sub-agents), so `amc-reviewer`'s limit is its `tools` line and its text.
- **Effort levels.** Opus 5.5 takes `low` to `max`; an unsupported level runs lower, so the lap
  records the effort from the transcript (docs: model-config).

Checked 2026-12-07 with Claude Code 2.1.337 and Codex CLI 0.174.0 (phase 3 lookups of d0003):

- **A marketplace source on a branch.** A `github` plugin source takes `repo`, `ref` and `sha`;
  `ref` is a branch or tag, by default the repo's default branch, and there is no `path`, so the
  plugin sits at the branch's root (docs `plugins/marketplace-reference.md` → "Plugin sources").
  `claude plugin validate --strict` fails `"ref": 5` (`plugins.0.source: Invalid input`), but an
  unknown key (`"rev"` for `"ref"`) passes even `--strict`.
- **The directory profile.** `claude plugin validate <pkg> --profile directory` takes README.md
  and LICENSE from the enclosing repo's root (a note says so) unless the folder is its own git
  repo; then it exits 1 with `README_MISSING` and `LICENSE_MISSING`. A symlink inside the
  package is not flagged.
- **`commit-tree` and signing.** On git 2.43.0 `git commit-tree` does not sign from
  `commit.gpgsign=true` (it exited 0 with `gpg.program=false`); it signs only with `-S`.
- **A marketplace copy.** It is `cache/<marketplace>/<plugin>/<version>/`, so the root changes
  each version, and the old one is removed 14 days after an update (docs `plugins/loading.md` →
  "Find plugins on disk"); `claude plugin list --json` gives each install's `installPath`. A
  plugin whose `version` is unchanged is not updated (docs `plugins/publish.md` → "Release a new
  version").
- **The icon and the README.** A 512 px and a 400 px PNG at `.claude-plugin/icon.png`, no `icon`
  field, drew no directory finding, `--strict` too: icon size limits are not checked. A README
  under 40 words (38) gives `README_TRIVIAL`, blocking, exit 1.

## After a run on a project

Add a row per risk report the run wrote (`<deliverable-root>/risks.md`,
`<deliverable-root>/phase-<N>/risks.md`) to
`docs/supporting/risk-check-data.md`: the levels, which mitigations were applied and what
they changed.

## At each new Claude Code or Codex release

1. Update `common/reference/risk-questions.md`: its `claude_code`, `codex` and `reviewed` fields.
   Add questions for newly known problems, and drop ones the release fixed.
2. Re-check every fact in "Verified tool facts" with a small probe, and update the dates.
3. Read the skills and the reference for steps a new capability makes simpler or
   unnecessary. Plan those changes as above.
