---
type: brief
summary: Progress page's "Usage windows" panel shows one meter, Codex weekly; the two Claude meters and their labels go, and the page test asserts they are gone.
phase: 1
wave: 2
model: sonnet
effort: low
depends_on: [wave-1/test-temp-folder-in-project]
files: [claude/templates/progress.html, claude/tests/test_host_layer.py]
test: "T=\"$(python3 common/scripts/amc_check.py temp --label brief-test)\" && TMPDIR=\"$T\" python3 -m unittest discover -s claude/tests -k test_the_progress_page_reads_the_deliverable_fields"
status: draft
---

# progress-page-codex-meter

## Task

Make the progress page's "Usage windows" panel render one meter, "Codex weekly". Remove the two Claude meters. Tighten the page test so it fails before this change and passes after.

## Context

Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `## Decisions` → `### Run boundaries`. Plan: `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md` → `### Rows` 2 and `## User interface`. AMC no longer reads Claude's usage windows (brief claude-usage-windows-unknown drops them from `status`'s usage block, leaving `{"windows": {"codex_weekly": …}}`).

- claude/templates/progress.html:214: `const WINDOWS = [["claude_five_hour", "Claude 5-hour"], ["claude_weekly", "Claude weekly"], ["codex_weekly", "Codex weekly"]];`. Change it to `[["codex_weekly", "Codex weekly"]]`. Nothing else in the page names `claude_five_hour`, `claude_weekly`, "Claude 5-hour" or "Claude weekly" (`git grep`).
- Leave unchanged: the heading "Usage windows" (:200-203, `id="meters"`), `meter()` (:437-454), `renderMeters` (:459-462), the `.meters` CSS (:131-). Same layout and look; the grid's `auto-fit` copes with one meter. No new interaction.
- Test: claude/tests/test_host_layer.py:142 (inside `test_the_progress_page_reads_the_deliverable_fields`, :132-148, class `Deliverables`) holds `for meters in ('id="meters"', "Claude 5-hour", "Claude weekly", "Codex weekly", "Usage windows"): self.assertIn(meters, page)`. Change it to require only `'id="meters"'`, `"Codex weekly"`, `"Usage windows"`, and add a loop asserting `assertNotIn` for `"Claude 5-hour"`, `"Claude weekly"`, `"claude_five_hour"`, `"claude_weekly"` (expected values: plan row 2, not the page). Before the page edit the new asserts fail; confirm by running the test first.
- `TMPDIR` for every run is the test temp folder (`python3 common/scripts/amc_check.py temp --label brief-test`, with `--root <worktree>` in a worktree); write nothing under `/tmp`.
- Codex's own page (codex/templates/progress.html) is Codex's area: do not touch it.
- Leftover check (`docs/GLOSSARY.md` → "leftover check") over `common claude codex tools docs AGENTS.md CLAUDE.md` for `Claude 5-hour`, `Claude weekly`, `claude_five_hour`, `claude_weekly` may return only `### Lines that stay` in the plan (the plan → `### Lines that stay`: shared key list common/scripts/amc_check.py:202-203, common/tests/fixture_host/defaults.json:5-6, common/tests/test_amc_check.py:1387 and :1401, Codex's usage gate codex/defaults.json:22-25 and codex/scripts/amc_usage.py:334-340, and files other briefs change: amc_host.py, test_usage.py, host-claude.md, claude/defaults.json, `docs/deliverables/` records, claude/CHARTER.md RULE-30). Any other hit in the files this brief may change is yours to remove.
- Run `checks` from the spec's frontmatter that touch your files: `python3 -m unittest discover -s claude/tests` (with `TMPDIR` as above).

## Tests that pin this behaviour

- claude/tests/test_host_layer.py:142: asserts both Claude labels are present (changed here, in `files`).
- claude/tests/test_host_layer.py:135, :149, :278: read the page for other strings (deliverable fields, verdict, plan summary); not about meters, unchanged.
- No other test file names the labels (`git grep` over claude/tests common/tests tools codex/tests: test_usage.py and test_amc_statusline.py test scripts, not the page; codex/tests/test_sites.py:148 uses Codex's own template).

## New names

none
