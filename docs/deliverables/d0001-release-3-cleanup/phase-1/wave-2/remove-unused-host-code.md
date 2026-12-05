---
type: brief
summary: Remove the Claude host's unused code (S8 cli_version, S9 hidden path options, S15 resolve_deliverable_boundary) with its tests and the texts naming them, then run the leftover check.
phase: 1
wave: 2
model: sonnet
effort: medium
depends_on: [wave-1/remove-the-demo-tools]
files: [claude/scripts/amc_host.py, claude/tests/test_usage.py, claude/tests/test_takeover.py, claude/tests/test_host_layer.py, claude/reference/host-claude.md, claude/AGENTS.md]
test: "mkdir -p ~/Projects/amc-probes/unused-host && export TMPDIR=~/Projects/amc-probes/unused-host && python3 -m unittest discover -s claude/tests -p 'test_usage.py' && python3 -m unittest discover -s claude/tests -p 'test_takeover.py' && python3 -m unittest discover -s claude/tests -p 'test_host_layer.py' && python3 tools/backlog.py check"
status: merged
---

# Remove unused host code

## Task

Remove three pieces of the Claude host's unused code, keep its behaviour otherwise, and fix
every test and text that names them. Items from the plan's `### What each item removes`
(`phase-1/plan.md`): S8, S9 and S15. No behaviour changes except the three removals.

## Context

Line numbers are at the phase branch before this brief; brief 1 (merged first) edits only
`claude/AGENTS.md` and `test_host_layer.py:215` among these files, so re-find lines by name.

**S8: `cli_version`.** In `claude/scripts/amc_host.py` `codex_lap_meta` (610-633), drop the
`session_meta` branch (621-622) and `"cli_version" in meta` from the early break (627). The
`turn_context` branch stays: `meta` holds `provider`, `session_id`, `model`, `effort`.
`validate_meta` (`common/scripts/amc_check.py:734`) never reads `cli_version`. Codex never calls
`codex_lap_meta` (its `cli_version` names are its own); do not touch `codex/`.

**S9: hidden path options.**
- Drop `--claude-projects`, `--codex-sessions`, `--claude-usage` from `register` (`amc_host.py:702-703, 709-711, 716`). `budget --now` (712) is not a path option and stays, so `argparse` stays imported.
- `_usage_paths` (63-70) loses its `args` parameter and the `getattr` branch: it reads `AMC_CLAUDE_PROJECTS`, `AMC_CODEX_SESSIONS`, `AMC_CLAUDE_USAGE`, else the default. Reword its docstring (64) to name only the `AMC_*` variables. Its callers drop the argument: `cmd_usage` (464), `cmd_budget` (552), `cmd_codex_meta` (636). The callers at 389-500 take `paths` already.
- Outside the tests only `claude/demo/restart.py` and `audit.py` passed the options; brief 1 deleted them.
- `claude/tests/test_usage.py` passed them at 143-145 (`UsageFixture.paths`, used by `budget`), 178-179, 194, 303, 476 and 573. Move these to the `AMC_*` variables: `TempDir.setUp` (32-43) already patches the three to empty paths with `mock.patch.dict(os.environ, …)`. `UsageFixture.setUp` (89-101) and `CodexMeta` set them again to `self.claude`, `self.codex`, `self.snap` and `self.dir / "codex"`. Assign into `os.environ` after `super().setUp()`: the patch restores the old values at `tearDown`. `run` (25-28) calls `core.main` in process, so the environment applies. Then `UsageFixture.paths` and its `*self.paths()` use go; `budget` keeps `--now`.
- Add the test in `test_usage.py` that pins the removal (else the suite passes with the options left): `test_hidden_path_options_are_refused` in `CodexMeta`, asserting with `assertRaises(SystemExit)` that `run("usage", "--root", self.dir, "--claude-projects", self.dir)`, `run("budget", "--root", self.dir, "--claude-usage", self.dir)` and `run("codex-meta", "--session", "x", "--out", self.dir / "m.json", "--codex-sessions", self.dir)` each fail (`argparse` rejects the unknown option; `run` calls `core.main` in process).

**S15: `resolve_deliverable_boundary`.** Drop it from `amc_host.py` (687-692) and its docstring entry (22-23). `deliverable-resolve` through this host then refuses in `Lifecycle.resolve_boundary` (`common/scripts/amc_context.py:512-517`) with `Host lacks resolve_deliverable_boundary` (exit 1, as `test_takeover.py:182` expects of a refusal). Do not touch `common/` or Codex's hook (`codex/scripts/amc_host.py:152`). `COMMAND_PREFIX` stays (used at 669, 678).
- `test_usage.py` `Boundary` (499-553): drop its `resolve` helper (515-518) and the `assertRaisesRegex(ValueError, "holds nothing that can be withdrawn")` check (541-545), keeping the pending assertions beside it; reword its docstring (500-501) so it no longer says nothing can be withdrawn through a hook.
- `test_takeover.py:182-184` (`test_an_unfinished_brief_refuses_in_either_direction`): the exit stays 1, the message becomes `Host lacks resolve_deliverable_boundary`; the pending set after it is unchanged. This pins the refusal now.
- `claude/reference/host-claude.md` → `## Deliverable boundary` (286-288) says "always refuses": say so by the missing hook ("This host has no withdrawal hook, so …`<check> deliverable-resolve` through this host always refuses") without naming the function. `test_host_layer.py:106` needs "always refuses", "deliverable-resolve" and "next_deliverable" in that section and stays.
- "the two deliverable boundary hooks" becomes "the deliverable boundary hook" at `claude/AGENTS.md` → `## Layout` (35), `claude/reference/host-claude.md` → `## Host-specific files` and `test_host_layer.py:236`.
- `claude/AGENTS.md` → `## Verified tool facts` (242) says `codex-meta` reads the CLI version in `session_meta`: reword so it names only `model` and `effort`.

**Rules for the builder.**
- No other test is weakened, skipped or deleted: only those that exist for removed code (`test_usage.py` 541-545) change as above. `CodexMeta`'s fixture (481) keeps `cli_version` in its session file and line 486 then asserts `meta` drops it (`{"provider", "session_id", "model", "effort"}`); `core.validate_meta(meta)` stays.
- Code your change leaves without a caller is deleted.
- `docs/BACKLOG.md` is not in `files`: B20's `### Touches` item `resolve_deliverable_boundary` (line ~798) was dropped by brief 1, and `_usage_paths`, `codex_lap_meta`, `cmd_codex_meta` and `register` still exist, so `python3 tools/backlog.py check` passes. Read-only on `codex/`.
- Run the suites with `TMPDIR=~/Projects/amc-probes/<dir>` (never `/tmp`); remove the folder after.

## Tests that pin this behaviour

- `claude/tests/test_usage.py`: hidden path options at 143-145, 178-179, 194, 303, 476, 573; `cli_version` in `CodexMeta` (481, 486); `resolve_deliverable_boundary` at 516 and its refusal at 541-545 (`Boundary`); new `test_hidden_path_options_are_refused` pins S9 (`SystemExit` on each removed option).
- `claude/tests/test_takeover.py:182-184`: the refusal text of `deliverable-resolve` through this host.
- `claude/tests/test_host_layer.py:106` ("always refuses" in `host-claude.md`) and `:236` ("the two deliverable boundary hooks"; `ReviewLap`; `section()` reads `claude/reference/host-claude.md` → `## Host-specific files`, not `claude/AGENTS.md`).
- No other test: `git grep -n "claude-projects\|codex-sessions\|claude-usage\|cli_version\|resolve_deliverable_boundary" -- common claude/tests tools codex/tests` finds only the above, `common/tests/fixture_host/scripts/amc_host.py:7` (the common test host's own hook, stays) and, after brief 1, nothing in `claude/tests/test_audit.py` or `test_restart.py`.

## New names

- `test_hidden_path_options_are_refused` (`claude/tests/test_usage.py`, class `CodexMeta`).

## Leftover check (last step, after the test above)

`git grep -n` over `common`, `claude`, `codex`, `tools`, `AGENTS.md`, `CLAUDE.md` and `docs/` less the records (`docs/supporting`, `docs/deliverables`, `docs/deliverables.md`) for: `resolve_deliverable_boundary`, `--claude-projects`, `--codex-sessions`, `--claude-usage`, `_usage_paths(args`, `two deliverable boundary hooks`; and `cli_version` over `claude` and `common` only (Codex's is its own).

Only these hits stay:
- `common/scripts/amc_context.py:516-517` (the common call and its refusal text);
- `common/tests/fixture_host/scripts/amc_host.py:7` (the common test host's hook);
- `codex/scripts/amc_host.py:152` (Codex's hook);
- root `AGENTS.md` → `## Deliverable boundary hooks`;
- `claude/tests/test_usage.py:481` (the session fixture's `cli_version`, which the test asserts the meta drops);
- `--claude-projects`, `--codex-sessions` and `--claude-usage` in `claude/tests/test_usage.py`, only in the lines of `CodexMeta`'s `test_hidden_path_options_are_refused` that assert each is refused (S9's pin);
- `resolve_deliverable_boundary` in `claude/tests/test_takeover.py`, only in the line of `test_an_unfinished_brief_refuses_in_either_direction` that asserts `deliverable-resolve` is refused with "Host lacks resolve_deliverable_boundary" (S15's pin);
- `docs/BACKLOG.md`'s B20 line naming `resolve_deliverable_boundary` only if brief 1 left it (then it is a blocker to report, not an edit: that file is not in `files`).

Any other hit in this brief's files is removed (`amc_host.py`'s docstring (22-23), `test_usage.py:516`, and "the two deliverable boundary hooks" at `claude/AGENTS.md:35`, `claude/reference/host-claude.md:375` and `test_host_layer.py:236`); the lines listed above stay. Any other hit, `codex/` included, is a blocker in the builder's report, never edited.
