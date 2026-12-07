---
type: brief
summary: Add `claude-meta` to the Claude host script (a Claude reviewer lap's model and effort from its subagent transcript, for `review --meta`) and `reviewer` to the usage gate's roles, with tests.
phase: 2
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [claude/scripts/amc_host.py, claude/tests/test_usage.py]
test: "python3 -m unittest claude.tests.test_usage.ClaudeMeta claude.tests.test_usage.BudgetCommand"
status: approved
---

# claude-lap-metadata

## Task

In `claude/scripts/amc_host.py` add the host command `claude-meta --agent <id> --out <file> [--root R]`
and add `reviewer` to `BUDGET_ROLES`. In `claude/tests/test_usage.py` add class `ClaudeMeta` and a
`BudgetCommand` test. Nothing else changes; no docs, agent or settings work (other briefs).

## Context

Plan: `docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md` → `### Design` ("Metadata",
"Usage gate"), `### Rows` row 3, `### Lookups (2026-12-07)` lookup 6. Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `### Same-vendor reviewer`.

Source, as now:
- `claude/scripts/amc_host.py:1-20` docstring: lists host commands; add a `claude-meta --agent ID --out FILE` entry after `codex-meta` (a Claude reviewer lap's metadata for `review --meta`: provider, agent id, and the model and effort its subagent transcript records).
- `:45` `BUDGET_ROLES = ("design_writer", "writer", "checker", "scout", "builder")`: append `"reviewer"`. `cmd_budget` (`:446-502`) needs no change: `--role reviewer --count 1` goes the Claude path, prints `unknown: claude_five_hour (not read); claude_weekly (not read)`, exit 0, appends a ledger record.
- `:55-61` `_usage_paths()["claude_projects"]` (env `AMC_CLAUDE_PROJECTS`) and `:117-118` `claude_slug(root)`: reuse both. `_json_lines` (`:96`) yields the dicts of a jsonl file.
- Model on `codex_lap_meta` and `cmd_codex_meta` (`:~519-545`), then `register` (`:543-559`): add parser `claude-meta` with `--agent` (required), `--out` (required), `--root` (default `.`, as `usage` has), and return it in the dict. No option for a projects path: the env variable only.

Behaviour of `claude_lap_meta(projects, root, agent_id)`:
- `agent_id` must match `[0-9A-Za-z]{8,}` (no path separators), else `CheckError`.
- Files: `Path(projects) / claude_slug(root)` → glob `*/subagents/agent-<id>.jsonl`; none: `CheckError` naming the id. If several, use the last in sorted order.
- Transcript shape (lookup 6): line 1 is a `user` record; `attachment`, `api-request*`, `data-flow-records` records have no `message.model`; the first record with `type: assistant` has top-level `effort` (string) and `message.model` (string); later assistant records follow. Take `message.model` and `effort` from the first `assistant` record only (a later one never fills a gap: `FAIL`, never a guess).
- Return `{"provider": "claude", "session_id": <id>, "model": ..., "effort": ...}`. Missing model or effort: `CheckError(f"{file}: the transcript records no {' or '.join(missing)}")`, `missing` listing `model` and/or `effort` in that order, as `codex_lap_meta` does (`:513-531`).
- `cmd_claude_meta`: write `json.dumps(meta, indent=1) + "\n"` to `--out`, print the path, return `[]`.

Test fixture (`claude/tests/test_usage.py`; `CodexMeta` at `:512-555`, `TempDir` `:30-50`, `UsageFixture` `:95-113` gives `self.root`, `self.claude`, `self.folder`, `self.jl`; `run()` `:25`): class `ClaudeMeta(UsageFixture)`; transcripts written under `self.folder / "sess1" / "subagents" / f"agent-{id}.jsonl"` with `self.jl`. Pass `--root self.root`. Fixture lines copy the real shape with made-up values: a `user` record; an `attachment` record with no `message`; the first `assistant` record with `type`, `agentId`, `isSidechain: true`, `sessionId`, `version`, `effort: "xhigh"`, `perTurnEffort`, `requestedModel`, `message: {role, model: "claude-test-model-a", content, usage}`; then a later assistant record with `model: "claude-test-model-b"`, `effort: "low"`. Made-up agent id such as `a1b2c3d4e5f60718`. Read no real transcript; the tests do not depend on the installed Claude Code.

## Tests that pin this behaviour

- `claude/tests/test_usage.py:472-482` (`BudgetCommand`: `--role` values, `nope` refused): stays true; `reviewer` is now valid.
- `claude/tests/test_usage.py:512-555` (`CodexMeta`, incl. hidden path options refused): model for `ClaudeMeta`; unchanged.
- `claude/tests/test_host_layer.py:320-327` (Layout names `codex-meta`) and `:294-296` (`ReviewLap`): not in this brief's files; row review-lap-fallback (wave 3) owns them; they stay green here.
- `codex/tests`, `common/tests`, `tools`: none pin `BUDGET_ROLES`, `--role` or `codex-meta` (checked with `git grep`).

## New names

- `claude_lap_meta(projects, root, agent_id)` in `claude/scripts/amc_host.py`: the metadata dict from a subagent transcript.
- `cmd_claude_meta(args)` in `claude/scripts/amc_host.py`: the command; writes `--out`.
- host command `claude-meta` with flags `--agent`, `--out`, `--root`.
- `"reviewer"` in `BUDGET_ROLES`.
- Test class `ClaudeMeta` in `claude/tests/test_usage.py`, with tests:
  - `test_reads_the_first_assistant_record`: `claude-meta` exits 0; the output equals `{"provider": "claude", "session_id": <id>, "model": "claude-test-model-a", "effort": "xhigh"}` (the first assistant record, not the later `-b`/`low`), written by hand from the fixture; `core.validate_meta(meta)` passes.
  - `test_no_file_fails`: unknown id exits 1, the output contains the id, no output file.
  - `test_several_files_use_the_last_sorted`: two sessions (`sess1`, `sess2`) hold `agent-<id>.jsonl` with different models; the model of the `sess2` file is expected.
  - `test_no_model_or_no_effort_fails`: (a) the first assistant record lacks `effort`, a later one has it: exit 1, output contains `records no effort`; (b) the first assistant record lacks `message.model`, a later assistant record has a `model` and `effort`: exit 1, output contains `records no model`; each writes no output file.
  - `test_bad_agent_id_is_refused`: `../x` and a short id exit 1, no output file.
  - `test_hidden_path_options_are_refused`: first the valid call `claude-meta --agent <id> --out <file> --root self.root` on a fixture transcript exits 0 and writes the file (fails before the change); then the same call plus `--claude-projects <dir>` raises `SystemExit`.
- In `BudgetCommand`: `test_reviewer_role_is_unknown_and_logged`: `--role reviewer --count 1` gives `(0, UNKNOWN)`, appends one ledger record with `kind` `claude`, `role` `reviewer`, `count` 1, `admitted` true.
