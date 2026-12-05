---
type: evidence
summary: Local source checks and disposable fixtures used to investigate Claude's plan findings without changing either plugin.
status: observed
---

# Investigation of lap 1 suggestions

Date: 2026-11-04. AMC baseline `a66aa4df3c6da828f5959b27de6f190b92a39170`;
Claude Code 2.1.318. All mutations for the checks below were under `<probe-dir>` in `/tmp`.
The original plugin, original tests, Git state and the project-t project were not modified.
This is focused planning evidence, not completion of the implementation plan's Step 0.

## Source findings

- `CHARTER.md`, RULE-6/7: spec defines phases; each plan divides an existing phase into
  waves/briefs. `scripts/amc_check.py:project_status` obtains phase names from spec
  frontmatter. L1-3's claim that phases only appear later was incorrect.
- `reference/stages/build.md`, Markers and Waves: resume depends on existing run markers,
  and dispatch takes model/effort directly from each brief. A new sidecar alone cannot make
  the unchanged Claude host use different model bindings.
- `reference/stage-common.md`, Stopping: `docs/supporting/handoff.md` is the existing
  checkpoint record. `project_status`, `_phase` and `_stage` reconstruct progress from
  the existing spec, branch, brief, review and marker state; new handoff semantics alone
  do not change those decisions.
- `scripts/amc_check.py:validate_settings` closes the set of settings keys but permits
  empty `stops` and project-selected model/effort lists. `check_fields` checks brief
  model membership, so historical values need to remain valid after a host switch.
- `check_fields`, `_reviews` and `read_open_findings` can preserve additional review
  Markdown fields. `validate_reply` rejects additional JSON response keys. Review identity
  belongs outside that JSON. The current Codex-only session attribution code is not a
  general cross-host historical audit, even when new fields parse correctly.
- `tests/test_host_layer.py` scans the root's named component directories, not arbitrary
  nested package directories. Whether the CLI agrees was checked below.

## Disposable record checks

Imported the unchanged `scripts/amc_check.py` using `python3 -B` and used temporary files.

| Check | Observed result |
|---|---|
| Add top-level `reviewer` to a copy of current settings | Rejected, as expected. |
| Set `stops: []` in otherwise valid settings | Accepted. |
| Put a separate `amc-codex.json` beside an empty `amc.json` | Existing `load_settings` returned unchanged defaults. |
| Add `reviewer: claude` and `claude_session: fixture-session` to a valid review Markdown file | `check_fields` returned no problems. |
| Read that record through `_reviews` | Returned spec subject, one lap, verdict `ready`. |
| Read its empty `Open findings` section | Returned an empty list. |
| Add `reviewer` to an otherwise valid structured review JSON object | Rejected, as expected. |

The synthetic record was `docs/supporting/reviews/spec/lap-1.md` in the temporary project:

```markdown
---
type: review
summary: Synthetic provider metadata fixture.
lap: 1
verdict: ready
reviewer: claude
claude_session: fixture-session
---

# Claude lap 1

## Open findings

None.
```

## Nested package isolation

Copied `.claude-plugin/`, `skills/`, `agents/`, `reference/`, `templates/`, `tests/`,
`CHARTER.md`, `GLOSSARY.md` and `defaults.json` into `<probe-dir>/claude-root`. Added only
a dummy `codex/plugin.json` and `codex/skills/probe/SKILL.md`; the skill had no action.

From that copy:

```text
python3 -B -m unittest discover -s tests -p test_host_layer.py
Ran 6 tests: OK

claude plugin validate <probe-dir>/claude-root
exit 0; validation passed with warnings

claude --plugin-dir <probe-dir>/claude-root plugin details amc
exit 0
Skills (8): briefs, build, intake, merge, pbbm, plan, settings, spec
Agents (5): amc-builder, amc-checker, amc-designer, amc-scout, amc-writer
Hooks (0), MCP servers (0), LSP servers (0)
```

The nested dummy skill did not appear in Claude's inventory. Directory-submission checks
reported the expected missing README/license/icon and author metadata in this local copy;
they do not fail the default local validator. This does not prove installed-cache isolation
or package size, and the copy was not installed into global configuration.

## Requested model and effort

The installed CLI accepts a full model name and effort `xhigh`. Current
[model configuration documentation](https://code.claude.com/docs/en/model-config) lists
Opus 5.5 as supporting that level. Following laps pin `claude-opus-5-5` and `--effort xhigh`;
the child process also sets `CLAUDE_CODE_EFFORT_LEVEL=xhigh` to avoid an inherited lower
user override. Managed effort caps are not bypassed. Runtime evidence is recorded per lap.

## Follow-up investigation after lap 2

Using the unchanged `check_fields`, a synthetic merged brief with `model:
codex-fixture-model` and `effort: xhigh` was rejected by the default model allowlist.
Adding only `codex-fixture-model` to the project model list made the same untouched brief
pass. `validate_settings` accepted that list while Claude's active role settings remained
unchanged. This confirms that retaining historical values does not require modifying
Claude's plugin or assigning historical Codex models to future Claude tasks. Runtime
dispatch and full historical-status qualification still belong to the planned fixture run.
