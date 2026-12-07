---
type: brief
summary: Claude host text for the Claude reviewer's laps (triggers, preflight, usage gate, claude-meta, settings questions), the common preflight and usage-gate lines, Layout and tool-fact entries, and the tests that pin them.
phase: 2
wave: 3
model: opus
effort: high
depends_on: [wave-1/reviewer-wording, wave-1/reviewer-settings, wave-1/claude-lap-metadata, wave-2/reviewer-agent]
files: [claude/reference/host-claude.md, common/reference/session.md, common/reference/stage-common.md, claude/AGENTS.md, claude/tests/test_host_layer.py]
test: "cd claude/tests && python3 -m unittest test_host_layer.ReviewLapFallback test_host_layer.ReviewLap test_host_layer.References test_host_layer.HostFile && cd ../../common/tests && python3 -m unittest test_common_layer"
status: approved
---

# review-lap-fallback

## Task

Make the Claude host's procedure text let the Claude reviewer (`amc:amc-reviewer`) take a review lap, as `docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md` → `### Design` says; tests pin it. Text and tests only: no script, schema or agent change (waves 1 and 2 did those).

## Context

Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `### Same-vendor reviewer`. Wave 1 and 2 merged before this builds: they changed `claude/tests/test_host_layer.py`, `claude/reference/host-claude.md` and `claude/AGENTS.md`. Line numbers below are as of now; reread each range on the phase branch before editing. `claude/CHARTER.md` and the `ADDENDUM` constant (`claude/tests/test_host_layer.py:217-225`) already hold the approved wording; do not edit them.

Now available (earlier waves, only used here): `<check> claude-meta --agent <id> --out "$P.meta.json"` (reads `agent-<id>.jsonl`; writes `{"provider": "claude", "session_id", "model", "effort"}`; `FAIL` when file, model or effort is missing); `<check> budget --role reviewer --count 1` (prints `unknown: claude_five_hour (not read); claude_weekly (not read)`, exit 0); `claude_reviewer` (`fallback` default | `always`) and `roles.reviewer` (default `opus`/`xhigh`) in `amc.json`; `claude/agents/amc-reviewer.md`. `<check> review` already takes provider `claude` (`common/scripts/amc_check.py:647-671`) and writes `reviewer: claude`, `claude_session:`, `reviewer_model:`, `reviewer_effort:`, `# Claude lap <k>`; no common code changes.

### 1. `claude/reference/host-claude.md` → `## Review lap` (62-80)

Rewrite so it holds, in this order (keep the Codex lap command, `codex-meta` text and "Every lap is a fresh session"/"A lap past the limit" bullets as they are; reread, wave 2 may have touched the file):
- **Who reviews.** `claude_reviewer` from the settings: `fallback` or `always`. `always`: every lap is the Claude reviewer's, reason `setting: always`; the Codex preflight and `budget --codex-laps` are not run. `fallback`: Codex takes each lap; the Claude reviewer takes a lap for the first of these that holds, one reason per lap: (1) the preflight failed (`codex --version` or `codex login status`; then every lap of the run, no `budget --codex-laps`), reason `Codex cannot run: <failed command and exit>`; (2) `<check> budget --codex-laps 1` prints `stop:` (no `codex exec`), reason `usage stop: <stop line>`; (3) the lap's `codex exec` exits non-zero, reason `Codex cannot run: <failed command and exit>` (the plan's Design gives trigger 3 no reason; reusing trigger 1's string is this brief's choice). An invalid reply or metadata stays a blocker (`common/reference/stage-common.md` → "Review lap", step 3), never a trigger.
- **Preflight** bullet: under `always` this host names no preflight; under `fallback` a failed preflight is not a stop (see `common/reference/session.md` → "Reviewer preflight"); the run tells the user what failed and that the Claude reviewer takes the laps (words: "tells the user what failed", "Claude reviewer takes the laps").
- **The Claude reviewer.** Fresh `amc:amc-reviewer` Agent call per lap (`## Subagent` rules for `description`: role `reviewer`, model and effort from `roles.reviewer`), never continued, never the orchestrator or an agent that wrote, built or checked the work. Task: the filled prompt `$P`, the directory under review (project root, or the brief's worktree), the reply path `$P.json`, `<common-root>/schemas/review.schema.json`. It writes only `$P.json` and ends `reply: <path>`.
- **Said and recorded.** One chat line per Claude lap: `Claude reviewer takes lap <k> of <subject>: <reason>`. `--summary` of `<check> review` starts `Claude reviewer (<reason>): `, with `--meta` from `<check> claude-meta --agent <id> --out "$P.meta.json"` (`<id>` is the `agentId:` in the Agent result's text); on `FAIL`, ask the user (a blocker) with that line. Reasons: `setting: always`, `Codex cannot run: <failed command and exit>`, `usage stop: <stop line>`.
- **Usage gate** for a Claude lap: `<check> budget --role reviewer --count 1` (it prints `unknown …`, exit 0, appends the ledger record), run in place of `budget --codex-laps 1`.
- **Neither can review** (the Agent call fails, or no `$P.json`): the run saves its work and stops (`common/reference/stage-common.md` → "Stopping").
- Delete the last bullet "No fallback reviewer…" (79-80); no "fallback reviewer" phrase may remain in the file.

### 2. `host-claude.md` → `## Usage` (106-125)

- Line 116: the review-lap gate is `budget --codex-laps 1` for a Codex lap and `budget --role reviewer --count 1` for a Claude lap ("Review lap" says which).
- Add: `<check> claude-meta` reads one file, the reviewer subagent's `agent-<id>.jsonl` under `~/.claude/projects/<slug>/*/subagents/` (allowed: `common/reference/stage-common.md` → `## Run boundary`, "the reviewer's session files, for the usage gate and a lap's metadata"). Line 108-109 ("AMC reads … nothing for them") stays true; the new bullet is about the transcript read only.

### 3. `host-claude.md` → `## Settings` (208-211)

Replace "This host has no settings of its own to ask about" (keep the overlay clause and the `progress_url` sentence). The host's own settings are `claude_reviewer` and `roles.reviewer`, asked per `common/reference/settings.md` → "The questions" step 1 (unchanged; its "Roles" bullet keeps the four shared roles): offered as `reviewer` in "Which to change"; then one question each, current value first, ` (Recommended)` on the default: "Who reviews each lap?": `fallback` (Codex; the Claude reviewer when Codex cannot run or the usage gate stops it) or `always` (the Claude reviewer every lap; Codex neither checked nor run); "The Claude reviewer's model and effort": `roles.reviewer` from the settings' `models` and `efforts`, default `opus`/`xhigh`. Written as `settings.md` → "Write the settings": only a changed key, `claude_reviewer` at `amc.json`'s top level, `reviewer` under its `roles`; `<check> settings` validates. No phrase "no settings of its own" may remain.

### 4. `common/reference/session.md` → `## Reviewer preflight` (62-68)

Keep the one-Bash-call rule. Replace "If it fails, stop and tell the user that AMC v1 requires the reviewer and what failed. Do nothing else." with: if it fails, stop only when `<host>` → "Review lap" names no other reviewer for the failure; else tell the user what failed and who takes the laps, and go on. Keep "AMC v1 requires the reviewer" for the stop case. The Codex host names none (`codex/reference/host-codex.md` → "Review lap"), so its runs stop as before. Line 168's list entry stays.

### 5. `common/reference/stage-common.md` → `## Usage gate` (123-133)

After the `stop:` item add: "Before a review lap, `<host>` → \"Review lap\" says first whether another reviewer takes the lap; only when none can, follow \"Stopping\"." The role list (127) and other items stay. The `References` test needs `<host>` → "Review lap" to be a heading in both hosts (it is).

### 6. `claude/AGENTS.md`

- `## Layout`, the `claude/scripts/amc_host.py` row (36): add `claude-meta` after `codex-meta`.
- `## Verified tool facts` (83-): add a dated entry `Checked 2026-12-07 with Claude Code 2.1.337 (transcript facts: python3 over this repo's transcripts in ~/.claude/projects/<slug>/; docs facts: curl of Claude Code's docs, named per fact)`, matching the entries' style: each subagent has `<session>/subagents/agent-<id>.jsonl` and `agent-<id>.meta.json` (keys `agentType` e.g. `amc:amc-writer`, `model` alias, `effort`); assistant records hold `message.model` and top-level `effort`; the Agent result's text has `agentId: <id>`, the file's id; the first `assistant` record has top-level `type`, `agentId`, `isSidechain: true`, `sessionId`, `version`, `effort`, `perTurnEffort`, `requestedModel`; `attachment`, `api-request*` and `data-flow-records` records carry no `message.model`; plugin agents are `amc:<file name>`; plugin subagents ignore `hooks`, `mcpServers` and `permissionMode` frontmatter (docs: sub-agents), so `amc-reviewer`'s limit is its `tools` line and text; Opus 5.5 takes `low` to `max`, an unsupported level runs lower, so the lap records the effort from the transcript (docs: model-config). The entry carries lookups 1-3 and 6 by this brief's choice (the plan's row names lookup 1); its header covers both sources, so no split into two dated lines. Also add `amc:amc-reviewer` to the 2026-11-01 entry's list of plugin agents (lines 93-95), since wave 2 does not (its brief updates only the Layout row).

### 7. `claude/tests/test_host_layer.py`

- `ReviewLap` (283-): in `test_the_review_lap_is_one_command_with_the_reviewer_set_by_flags` (292-298) drop `"No fallback reviewer"` from the list; add `assertNotIn("fallback reviewer", lap)`. In `test_the_layout_names_the_host_script_and_its_commands` (323-328) add `` "`claude-meta`" ``. Leave `test_the_addendum_carries_the_approved_wording` and the `ADDENDUM` constant unchanged.
- New class `ReviewLapFallback(unittest.TestCase)` with the `section` helper (as `ReviewLap.section`, collapsing whitespace) and tests that assert, on the sections of `HOST` and the shared files, expected strings taken from this brief's Context (not from the files under test): in "Review lap": `claude_reviewer`, `setting: always`, the three triggers in order (see the order test below), the full reasons `Codex cannot run: <failed command and exit>` and `usage stop: <stop line>`, `Claude reviewer takes lap <k> of <subject>: <reason>`, `Claude reviewer (<reason>): `, `budget --role reviewer --count 1`, `claude-meta --agent <id> --out "$P.meta.json"`, `amc:amc-reviewer`, `Neither can review` ... "Stopping", and that an invalid reply or metadata is "never a trigger"; "Usage" names `budget --role reviewer --count 1` and `claude-meta`; "Settings" names "Who reviews each lap?", "The Claude reviewer's model and effort", `fallback`, `always`, `roles.reviewer`, `(Recommended)`, and lacks "no settings of its own"; `session.md` "Reviewer preflight" holds "names no other reviewer" and `stage-common.md` "Usage gate" holds the added sentence. Also assert `HOST` text has no "fallback reviewer" (case-insensitive) and every Claude-lap reason string above appears exactly as spelled (`setting: always`, `Codex cannot run: <failed command and exit>`, `usage stop: <stop line>`).
- Order test: in "Review lap", search from the start of the "Who reviews" bullet (it is first, per §1; the kept Codex bullets follow it, so none can match earlier). The first index of each exact string `codex --version`, `budget --codex-laps 1`, `` `codex exec` exits non-zero `` in that text is strictly increasing.
- Further tests, one assertion group each: the Claude reviewer bullet holds the four paths (`$P`, the directory under review, `$P.json`, `review.schema.json`) and `writes only`; the Who reviews bullet holds, for `always`, `not run` beside `budget --codex-laps`; the Preflight bullet holds `tells the user what failed` and `Claude reviewer takes the laps` (use those exact words in §1's text); `session.md` "Reviewer preflight" holds `AMC v1 requires the reviewer` and lacks `If it fails, stop and tell the user that AMC v1 requires the reviewer and what failed. Do nothing else.`; "Settings" holds `reviewer` in the "Which to change" text and `claude_reviewer` with `top level`; "Usage" holds `the reviewer's session files, for the usage gate and a lap's metadata`; `claude/AGENTS.md` "Verified tool facts" holds `Checked 2026-12-07`, `agentId:` and `amc:amc-reviewer`, and the 2026-11-01 entry's plugin-agent list holds `amc:amc-reviewer`. Nothing is left untested on purpose.
- A mutation check: each assertion above must fail if its phrase is removed; the builder shows one counterexample in the commit message.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py` (in `files`): `ReviewLap` 292-298 ("No fallback reviewer", `budget --codex-laps 1`), 323-328 (Layout lists `codex-meta`); `HostFile` 47-53 (host headings); `References` 55-76 (each `<host>` → "<section>" in `common/reference/` is a host heading; "Review lap", "Usage", "Settings" stay); `SmallItems` 389-398 and the agent-glob tests read the agent files only.
- `common/tests/test_common_layer.py:144-148`: `## Hand-in`, `## Run boundary`, `## Usage gate` stay in that order in `stage-common.md`; its section tests (150-205) read `## Run boundary` text, which this brief does not touch. Run in `test`; not in `files` (no edit).
- `codex/tests/test_host_layer.py` `References`: resolves `<host>` → "Review lap" and "Usage" in `codex/reference/host-codex.md`; the new `stage-common.md` sentence cites only "Review lap". Codex's area: no edit; the orchestrator runs the Codex suite at the merge question.
- "Reviewer preflight", "requires the reviewer", "settings of its own": no test beyond the new class.

## New names

- `ReviewLapFallback` (class, `claude/tests/test_host_layer.py`): pins the host text, the preflight line and the usage-gate sentence above.
- No new function, file, config key or flag: `claude-meta`, `claude_reviewer`, `roles.reviewer` and `amc-reviewer` come from earlier waves.

## Leftover check

After the edits: `git grep -n -i "fallback reviewer\|no settings of its own" -- . ':!docs'` (non-record files and `codex/`). It returns only:
- `codex/CHARTER.md`'s fallback reviewer, the Codex edition's own;
- `claude/GLOSSARY.md`'s "Codex" row only if wave 1 (reviewer-wording) did not land; after it, no hit;
- a test asserting a removed phrase is gone (`ReviewLap`'s and `ReviewLapFallback`'s `assertNotIn`).
`claude/CHARTER.md` and the `ADDENDUM` constant no longer hold "fallback reviewer"; any hit there is a regression.
Not covered, stay as they are: "Codex reviews" as the default reviewer's summary (`README.md`, `claude/.claude-plugin/plugin.json`, the opening paragraphs of `claude/AGENTS.md` and `AGENTS.md`).
