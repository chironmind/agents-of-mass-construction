---
type: brief
summary: Make the progress page show a review's raw verdict only and say the user's own decisions go in KNOWN-ISSUES, pin that, then run the phase's four leftover searches over the whole tree.
phase: 3
wave: 4
model: sonnet
effort: medium
depends_on: [wave-1/restore-the-review-rule-in-stage-common, wave-1/remove-deferral-from-the-stage-files, wave-1/remove-deferral-from-the-agents-and-the-build-stage, wave-1/remove-deferral-from-the-templates, wave-1/remove-deferral-from-the-glossary-and-the-claude-guide, wave-2/remove-the-adoption-check-and-readiness-md, wave-2/write-codex-handoff-1, wave-3/remove-the-readiness-code-from-the-check-script, wave-3/write-codex-handoff-2]
files: [claude/templates/progress.html, claude/tests/test_host_layer.py]
test: "mkdir -p ~/Projects/amc-probes/update-the-progress-page-and-sweep-the-phase && export TMPDIR=~/Projects/amc-probes/update-the-progress-page-and-sweep-the-phase && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check; rc=$?; rm -rf ~/Projects/amc-probes/update-the-progress-page-and-sweep-the-phase; exit $rc"
status: merged
---

# Update the progress page and sweep the phase

## Task

1. In `claude/templates/progress.html`, show a review's raw verdict only, and say in the empty known-issues text that an issue the user decided to leave open goes in `docs/KNOWN-ISSUES.md`.
2. Pin it in `claude/tests/test_host_layer.py`.
3. Run searches S1 to S4 below over the whole tree and report every hit that is not a kept line.

## Context

Release 3 phase 3 removes the deferral machinery (`docs/GLOSSARY.md` → "deferral machinery"). Row 8 (wave 3) removed `effective_verdict`, `deferred_findings`, `accepted_findings` and `unsettled` from `status` in `common/scripts/amc_check.py`; the page still reads them. This brief builds after every earlier wave and both Codex changes, on `amc/d0001/phase-3`. Do not edit any other file. The test folder is outside the worktree (`.git/amc-worktrees/`), so a sandbox refusal shows at the first run.

Edits in `claude/templates/progress.html` (line numbers at HEAD, confirmed; recheck with `grep -n` before editing):
- `:234-235` comment ("A review's raw verdict stays as the reviewer gave it; under an adopted readiness policy, status adds the effective verdict and the deferred and accepted findings."): replace with one line saying the page shows the review's verdict as the reviewer gave it. No S1 term in it.
- `:236-244` `function verdictText(r)`: return `r.verdict || "?"` only. Remove the `effective_verdict`, `deferred_findings`, `accepted_findings` and `unsettled` lines (`:238-242`) and the `d`, `a` consts.
- `:245` `const verdictClass = r => VERDICT[r.effective_verdict || r.verdict];` becomes `VERDICT[r.verdict]`.
- Callers stay: `:406` (board chip, `verdictText(b)`, `verdictClass(b)`) and `:422` (reviews chip). `VERDICT` (`:227`) stays.
- `:581` in `renderKnown`: the empty-list text "No known issues. Deferred limitations and accepted risks go in docs/KNOWN-ISSUES.md." becomes "No known issues. An issue the user decided to leave open goes in docs/KNOWN-ISSUES.md." The rest of `renderKnown` (`:578-592`) is unchanged.
- No other line of the page holds an S1 term (`grep -n -i -E "readiness|review-policy|triage|polic|defer|adoption"` hits only `:234-235, 239-241, 581` now).

Test (`claude/tests/test_host_layer.py`; row 8 edited `:166-177` and removed the `importlib` import, so lines moved; find the class by `grep -n "test_the_progress_page_reads_the_deliverable_fields"`, now `:130`): add a method `test_the_progress_page_shows_the_raw_verdict_only` next to it. It reads `CLAUDE / "templates" / "progress.html"` and asserts `assertNotIn` for each of `effective_verdict`, `deferred_findings`, `accepted_findings`, `r.unsettled`, and `assertIn("VERDICT[r.verdict]", page)` and `assertIn("An issue the user decided to leave open goes in docs/KNOWN-ISSUES.md", page)`. These `assertNotIn` strings are the allowed S1 lines. Keep `:130-138` and `:245-252` (they read the page) passing.

The phase sweep (the "leftover check", `docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md` → `## Approach`, "Leftover check"). Run from the repo root with `git grep`; add no edit for a hit outside your two files, list it in your report as `unsettled: <file:line> <text>`.
- S1: `git grep -n -i -E "readiness|review-policy|triage|polic|defer|adoption" -- common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md`. Allowed lines (37 + test additions): all 10 of `common/scripts/amc_review_policy.py`; `amc_check.py`'s `import amc_review_policy` and its selection-receipt and `policy_config` check (6); `common/tests/test_amc_check.py`'s `policy_config` and the user's own "Defer" answers in the decision fixtures (8); `common/reference/stage-common.md`'s "recorded fallback policy" and "unknown-reading policy"; `AGENTS.md` lines naming the AMC section and known-issues list (`:32, 117, 258, 259` at the base); `CLAUDE.md:32`; `claude/reference/host-claude.md` deferred-tools lines (`:57, 110`); `claude/AGENTS.md` (`:78` the `claude-review-readiness/` folder, `:180`); `docs/GLOSSARY.md`'s "Codex-only review code" and "deferral machinery" rows; the `assertNotIn` lines of rows 3, 4 and 8 and of your test (row 4's are in `TemplatesFollowReviewRules` in `common/tests/test_common_layer.py`: "release-readiness-v1", "Project policy", "triage", "Under legacy", "Policy-deferred", "deferral", "polic"); row 8's class `MachineryGone`. Any other line is a hit.
- S2: `git grep -n -w -E "POLICY_PATH|POLICY|ROW|NEEDS|ORIGINS|_UNBOUND|readiness_adoption|readiness_triage|readiness_known_issue|readiness_effective|review_readiness|cmd_readiness|_review_hash|_bound_review_record|_saved_review_text|gate_complete|effective_verdict|deferred_findings|accepted_findings|resolved_findings|not_re_reviewed|POLICY_RECORD|LapNeedsThePolicy" -- common claude tools AGENTS.md CLAUDE.md`, plus `git grep -n "_readiness_" -- common claude tools` and `git grep -n -E "'unsettled'|r\.unsettled" -- common claude tools`: expect only `assertNotIn` lines of removed names, plus any `ORIGINS` or `POLICY` that belongs to code that stays (judge by reading the line; `amc_review_policy.py` is kept). Over `codex/`: `git grep -n -E "\b(check|amc_core)\.(POLICY_PATH|readiness_adoption|review_readiness|_review_hash|gate_complete|effective_verdict)\b|from amc_core import .*\b(POLICY_PATH|readiness_adoption|review_readiness|_review_hash)\b" -- codex`: nothing. Codex's own `POLICY` is not a hit.
- S3: `git grep -n -E "check\.(readiness_adoption|review_readiness|POLICY_PATH|_review_hash)\b" -- codex`: nothing.
- S4: `git grep -n -E "review-policy\.md|\.adopt\(\)|def adopt\(self\)|release-readiness-v1|amc-review-policy" -- codex`: nothing after Codex's second change. A hit means handoff 2 is incomplete: list it, do not edit `codex/`.

Also run `python3 -m unittest discover -s codex/tests` and report its result (read-only; never edit Codex's files).

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py:130-138` (`test_the_progress_page_reads_the_deliverable_fields`) and `:245-252` (`test_each_phase_line_shows_its_plan_summary`): read the page's other fields; neither reads `verdictText`, `verdictClass` or the empty known-issues text. They keep passing.
- Nothing else under `common/tests`, `claude/tests`, `tools` or `codex/tests` reads `progress.html` (`grep -rn "progress.html"`), `verdictText`, `verdictClass` or `renderKnown`. The new test above is the pin.

## New names

- `test_the_progress_page_shows_the_raw_verdict_only` in `claude/tests/test_host_layer.py`: asserts the page reads `r.verdict` alone and holds none of the removed status fields.
