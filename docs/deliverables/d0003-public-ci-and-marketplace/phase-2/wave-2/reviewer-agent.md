---
type: brief
summary: Adds the amc:amc-reviewer subagent file (the Claude reviewer, read-only by its tools line and text), names it in host-claude "Subagent" and claude/AGENTS.md "Layout", with a ReviewerAgent test class.
phase: 2
wave: 2
model: sonnet
effort: medium
depends_on: [wave-1/reviewer-wording]
files: [claude/agents/amc-reviewer.md, claude/reference/host-claude.md, claude/AGENTS.md, claude/tests/test_host_layer.py]
test: "cd claude/tests && python3 -m unittest test_host_layer.ReviewerAgent test_host_layer.References test_host_layer.SmallItems test_host_layer.AgentReplies test_host_layer.Deliverables test_host_layer.ReviewLap.test_the_removed_route_is_named_nowhere"
status: approved
---

# reviewer-agent

## Task

Create `claude/agents/amc-reviewer.md`, the Claude reviewer (plan → `### Rows`, row 4), add it
to the host file's "Subagent" and the Layout's agents row, and pin it with a new test class
`ReviewerAgent` in `claude/tests/test_host_layer.py`. Nothing here wires it into "Review lap"
(wave 3's row); the file and its names only.

## Context

- Model the file on `claude/agents/amc-scout.md` (37 lines: frontmatter `name`, `description`,
  `tools: Read, Glob, Grep, Bash, Write`; task paragraph; the paths paragraph, lines 12-15;
  read-only bullet, lines 17-23) and `claude/agents/amc-checker.md` (`tools: Read, Bash`; the paths
  paragraph, lines 10-13; its read-only bullet, lines 67-70). Copy the paths paragraph word for
  word; it contains "the output of `pwd`".
- Frontmatter: `name: amc-reviewer`; `description` is one line, says it reviews one lap of one
  document, brief set or change in Codex's place and returns a reply file, and ends "not for
  general use" (as scout: "Spawned by …; not for general use."); `tools: Read, Glob, Grep, Bash,
  Write`. No `permissionMode`, `hooks` or `mcpServers` (plugin subagents ignore them: plan →
  `### Lookups (2026-12-07)`, lookup 2). No `model` or `effort` line: the session passes them
  from `roles.reviewer`.
- Body, terse, for an agent (plan → `### Design`, "The Claude reviewer" and "Read-only by text"):
  - Your task gives four paths: the filled prompt `$P`, the directory under review (the project
    root, or the brief's worktree), the reply path `$P.json`, and the schema
    `<common-root>/schemas/review.schema.json`. The prompt is your authority: read what it lists,
    nothing else.
  - "This worktree" in the prompt means the directory your task gives; run git as
    `git -C <dir>`; never `cd` there.
  - Bash only for read-only commands (`git -C <dir> diff|show|log|grep`, `grep -rn`, `ls`). Run no
    test suite, check or build; edit, move, delete or install nothing.
  - Your only write is the reply `$P.json`: one JSON object valid against the schema (keys
    `verdict`, `resolved`, `findings`; `common/schemas/review.schema.json` has the enums and
    required keys: do not restate them beyond the key names). Write nothing else, anywhere.
  - Write nothing under `/tmp`, the scratchpad directory Claude Code names included (this exact
    phrase: `test_the_session_and_every_agent_keep_scratch_out_of_tmp` requires "`/tmp`" and "the
    scratchpad directory Claude Code names" in every agent file).
  - Never cite a fixed record path (`docs/spec.md`, `docs/phase-<N>`, `docs/supporting/...`):
    `Deliverables.test_record_paths_come_from_the_shared_context` fails on those patterns
    (`claude/tests/test_host_layer.py:112-118`).
  - Any `file.md` → "Section" citation in the file must resolve (`References`, lines 55-70).
  - Write this as the file's last sentence, word for word: "End with exactly one line
    `reply: <path>`, the `$P.json` path as your task gave it, and nothing after." (an instruction,
    not a literal `reply: <path>` line).
  - Never use the words `codex-review`, `codex-qualify`, `amc_codex_review`, `amc_codex_rpc`,
    `claude-app-server-v1` or `reviewer_cwd` in the file:
    `ReviewLap.test_the_removed_route_is_named_nowhere` scans every file under `claude/agents`
    (`claude/tests/test_host_layer.py:300-310`).
- `claude/reference/host-claude.md:37-47` "Subagent": line 39-40 lists the types; add
  `amc:amc-reviewer`. Lines 43-44 list the roles in `<role>`: add `reviewer`. Do not touch any other
  section (wave 3 edits "Review lap", "Usage", "Settings").
- `claude/AGENTS.md:23` Layout `claude/agents/` row: add `amc-reviewer` to the list
  ("`amc-writer`, `amc-builder`, `amc-checker`, `amc-scout`, `amc-designer` and `amc-reviewer`").
  Leave the `amc_host.py` row to wave 3.
- Tests, `claude/tests/test_host_layer.py` (wave 1's reviewer-wording changed it, and the plan's
  line numbers moved: re-read before editing). Add class `ReviewerAgent(unittest.TestCase)`
  after `AgentConventions` (that class ends just before `ReviewLap`, around line 281), with a
  helper reading `claude/agents/amc-reviewer.md`. Expected values come from the plan's row 4 and
  risks.md → `## 2. Live content and sandbox limits`, not from the file:
  - the file exists; frontmatter has `name: amc-reviewer` and a `description` ending
    "not for general use.";
  - the `tools:` line equals `Read, Glob, Grep, Bash, Write` exactly, so it has no `Edit`
    (assert `"Edit"` not among its comma-split items);
  - the whitespace-collapsed text names `$P.json` as the only write (assert a sentence like "only
    write is the reply `$P.json`");
    the no-`Edit` check is scoped to the `tools` line (comma-split items, above); the whole
    collapsed text is checked only for `NotebookEdit` and for the case-sensitive token `Edit`
    as a word (regex `\bEdit\b`), so write no capitalised "Edit" in the body (lowercase "edit" is
    fine);
  - the collapsed text contains each of: "the output of `pwd`", `git -C <dir>`, "never `cd`",
    `<common-root>/schemas/review.schema.json`, "Bash only for read-only commands", "`/tmp`",
    "the scratchpad directory Claude Code names", "the filled prompt", "the directory under
    review", "the reply path", "The prompt is your authority: read what it lists, nothing
    else", and the keys `verdict`, `resolved`, `findings`;
  - the `description` line also contains "reviews one lap" and "reply file";
  - the collapsed text, stripped, ends with the sentence "End with exactly one line
    `reply: <path>`, the `$P.json` path as your task gave it, and nothing after.";
  - it has no `permissionMode`, `model:` or `effort:` frontmatter line;
  - the collapsed `host-claude.md` "Subagent" section contains `amc:amc-reviewer` and, in the
    `<role>` list, the backticked "`reviewer`" (the bare word is a substring of
    `amc:amc-reviewer`, so it proves nothing); the Layout's agents row contains `amc-reviewer`.
  - Also extend `SmallItems.test_the_session_and_every_agent_keep_scratch_out_of_tmp`'s subset
    (around line 394-397) with `"amc-reviewer"`, and the `AgentReplies.test_the_agents_give_repo_relative_paths`
    name list (around line 198) with `"amc-reviewer.md"`. The plan's row 4 says only that the glob
    tests "then cover the new file"; this extension is a choice the plan leaves open and this
    brief makes. It fits the design for `AgentReplies` (a named list, not a glob); for
    `SmallItems` it is redundant (the glob loop covers the file) but harmless.
  - Prove each assertion fails without the task (counterexample: absent file, `Edit` added to
    `tools`). No test ends in `rm`.
- The test command names `ReviewerAgent` by dotted name, so it fails when the class is missing
  (`-k` would pass with zero tests).
- The ADDENDUM test and wave 1's wording are already in place; do not edit the `ADDENDUM` constant.
  `ReviewLap` still asserts "No fallback reviewer": leave it for wave 3.
- This row removes none of the phrases in plan → `### Lines that stay` and runs no leftover check.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py`: `ReviewLap.test_the_removed_route_is_named_nowhere` (the agent
  file must not use the removed route's words), `References` (every `file → "Section"` in agents resolves),
  `AgentReplies.test_the_agents_give_repo_relative_paths` (named agent list; "the output of `pwd`"),
  `SmallItems.test_the_session_and_every_agent_keep_scratch_out_of_tmp` (every agent carries the
  `/tmp` and scratchpad lines), `Deliverables.test_record_paths_come_from_the_shared_context` (no
  fixed record paths in any agent), `ReviewLap.test_the_layout_names_the_host_script_and_its_commands`
  (Layout section only; unaffected). All in `files`.
- No test under `common/tests`, `codex/tests` or `tools` pins the agent list: `git grep` for
  `amc-checker`, `agents/` finds only `codex/tests/test_host_layer.py:82` (Codex's own agents
  folder, unrelated) and `common/tests/test_amc_check.py:124` (document types, unrelated).

## New names

- `claude/agents/amc-reviewer.md`: the Claude reviewer subagent, seen as `amc:amc-reviewer`.
- `ReviewerAgent` (class in `claude/tests/test_host_layer.py`): pins the agent file, its tools
  line, its single write, and its two named places.
