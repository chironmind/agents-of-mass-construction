---
type: brief
summary: Add the optional amc.json key claude_reviewer (fallback|always) and the reviewer role to the settings validator, with the Claude host's defaults and tests.
phase: 2
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [common/scripts/amc_check.py, common/tests/test_amc_check.py, claude/defaults.json, claude/tests/test_settings.py]
test: "cd common/tests && python3 -m unittest test_amc_check.Settings.test_claude_reviewer_always_passes test_amc_check.Settings.test_claude_reviewer_other_values_fail test_amc_check.Settings.test_reviewer_role_passes test_amc_check.Settings.test_review_fallback_is_an_unknown_setting && cd ../../claude/tests && python3 -m unittest test_settings.ClaudeSettings"
status: approved
---

# reviewer-settings

## Task

`validate_settings` accepts a top-level `claude_reviewer` (`fallback` or `always`, optional) and a
`reviewer` role under `roles`. `claude/defaults.json` sets `"claude_reviewer": "fallback"` and
`roles.reviewer` to `{"model": "opus", "effort": "xhigh"}`. No other change.

## Context

Plan: `docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md` → `### Design` ("Who
reviews", "Settings") and `### Rows` row 2.

- `common/scripts/amc_check.py:177-218` `validate_settings`. The top-level closed set `top` is at
  179-180: add `claude_reviewer`. Add a check beside `progress_url` (217-218): when the key is present
  its value must be `fallback` or `always`, else
  `CheckError("amc.json: `claude_reviewer` must be one of ['fallback', 'always']")` (as 198-200 words
  it). A missing key stays valid (the common defaults do not set it, so `claude_reviewer` is absent
  from another host's settings). Any other value, including `null`, fails.
- Line 209: the `roles` closed set `{"design_writer", "writer", "checker", "scout"}` gains `reviewer`.
  The per-role check (210-216) already needs exactly `model` and `effort`, each from `models` / `efforts`.
- `claude/defaults.json` (12 lines): add `"claude_reviewer": "fallback"` as a top-level key and
  `"reviewer": {"model": "opus", "effort": "xhigh"}` after `scout` (line 10). Merge is recursive
  (`_merge`, 145-153), so the common defaults need no change. Do not edit `common/defaults.json`
  or `common/tests/fixture_host/defaults.json` (the fixture host has no `claude_reviewer`; tests there
  give it by `amc.json` override).
- `common/tests/test_amc_check.py:1389-1437` class `Settings` (fixture host; helpers `passes(override)`
  returns the parsed settings, `fails(override)` asserts exit 1 and `FAIL`). Keep
  `test_review_fallback_is_an_unknown_setting` (1415-1417) as is. In `Settings` add:
  - `test_claude_reviewer_always_passes`: `passes({"claude_reviewer": "always"})["claude_reviewer"] == "always"`;
    `passes({})` has no `claude_reviewer` key (fixture host).
  - `test_claude_reviewer_other_values_fail`: for each of `"sometimes"`, `"Always"`, `None`, `True`,
    `self.assertIn("amc.json: `claude_reviewer` must be one of ['fallback', 'always']", self.fails({"claude_reviewer": value}))`
    (`fails` returns the output; a different `CheckError` must not pass).
  - `test_reviewer_role_passes`: `passes({"roles": {"reviewer": {"model": "opus", "effort": "xhigh"}}})`
    gives `roles.reviewer == {"model": "opus", "effort": "xhigh"}`; `fails` for
    `{"roles": {"reviewer": {"model": "gpt", "effort": "xhigh"}}}` with `assertIn` of
    ``amc.json: `roles.reviewer.model` must be one of ['sonnet', 'opus', 'haiku', 'fable']`` (the fixture
    host's `models`; the text of 213-214 with `role` = `reviewer`), and for
    `{"roles": {"reviewer": {"model": "opus", "effort": "xhigh", "extra": 1}}}` with `assertIn` of
    ``amc.json: `roles.reviewer` must have exactly `model` and `effort``` (212).
- New `claude/tests/test_settings.py`, standard library only, docstring with
  `Run: python3 -m unittest discover -s claude/tests`. Copy the loader and `run` helper from
  `claude/tests/test_usage.py:10-30` (`core` loaded from `common/scripts/amc_check.py`,
  `core.set_host(CLAUDE)`, `run` passes `--host <CLAUDE>`), with a temp-dir `setUp` setting
  `AMC_CLAUDE_PROJECTS` and `AMC_CODEX_SESSIONS` to nonexistent folders under it (as test_usage.py:31-40).
  Class `ClaudeSettings`, tests with `run("settings", "--root", tmpdir)` and `json.loads(out)`:
  - default `claude_reviewer == "fallback"`, `roles.reviewer == {"model": "opus", "effort": "xhigh"}`
    (values from the plan, written as literals);
  - the four shared roles are unchanged (writer sonnet/medium, checker sonnet/medium, scout sonnet/medium,
    design_writer opus/high);
  - an `amc.json` of `{"claude_reviewer": "always"}` gives `always`, exit 0; of `{"claude_reviewer": "never"}`
    gives exit 1 and `FAIL`;
  - an `amc.json` of `{"roles": {"reviewer": {"effort": "max"}}}` gives opus/max (siblings kept).
- Not this brief: wording in `claude/reference/`, `claude-meta`, `BUDGET_ROLES` and the agent file (other
  briefs). The plan's `### Lines that stay`: this row removes no listed phrase and runs no leftover check.

## Tests that pin this behaviour

- `common/tests/test_amc_check.py:1403-1437` (`Settings`): defaults, nested override, `review_fallback`
  unknown, bad values, invalid file. In `files`; the new tests go there.
- `codex/tests/test_review_migration.py:276-283`: `review_fallback` stays an unknown `amc.json` key; this
  brief adds only `claude_reviewer`, so it is not affected. Codex's area: not editable, no change needed.
- `claude/tests/test_usage.py:424-426`: asserts `defaults["usage"]` keys only; unaffected.
- `common/tests/fixture_host/defaults.json`'s roles are not asserted by any test as a closed set; none other found
  by `git grep` over `common/tests`, `claude/tests`, `codex/tests`, `tools` for `roles`, `design_writer`,
  `validate_settings`, `review_fallback`.

## New names

- `claude_reviewer`: top-level `amc.json` key, `fallback` (default in `claude/defaults.json`) or `always`; who reviews each lap.
- `roles.reviewer`: the Claude reviewer's `model` and `effort`, default `opus`/`xhigh`.
- `common/tests/test_amc_check.py`: `Settings.test_claude_reviewer_always_passes`,
  `Settings.test_claude_reviewer_other_values_fail`, `Settings.test_reviewer_role_passes`.
- `claude/tests/test_settings.py`: new file with class `ClaudeSettings`.
