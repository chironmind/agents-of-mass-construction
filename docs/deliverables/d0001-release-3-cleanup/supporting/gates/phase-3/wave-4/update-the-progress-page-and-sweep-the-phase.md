---
type: log
summary: Pre-review gate of phase-3/wave-4/update-the-progress-page-and-sweep-the-phase: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-3/wave-4/update-the-progress-page-and-sweep-the-phase

## Round 1 (full)

- Checked: `20d96d67`
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `20d96d67`, all pass, with `TMPDIR` under `~/Projects/amc-probes/`): the brief's `test`, exactly as written (it runs `python3 -m unittest discover -s claude/tests`, `python3 -m unittest discover -s common/tests`, `python3 -m unittest discover -s tools`, `claude plugin validate claude` and `python3 tools/backlog.py check`, the spec's five checks); `amc_check.py diff <brief> --base amc/d0001/phase-3 --repo <worktree>` (ok).

Round 1 full: no new notes. I read the brief, the plan's "Leftover check", the project glossary, the whole diff, and both touched files. Findings:

**The change.**
- `progress.html` now has `verdictText(r)` returning `r.verdict || "?"` and `verdictClass` using `VERDICT[r.verdict]`.
- The empty known-issues text now reads "An issue the user decided to leave open goes in docs/KNOWN-ISSUES.md."
- The new test `test_the_progress_page_shows_the_raw_verdict_only` pins the four removed names, `VERDICT[r.verdict]` and the new text.
- Neither the `assertNotIn` nor the `assertIn` lines pass without the edit.
- The callers at `progress.html:397` and `:413` are unchanged.
- The change matches the brief.

**S1, which I reran.**
- It returns 56 lines. The allowed list gives 37: 10 (`amc_review_policy.py`), 6 (`amc_check.py`), 8 (`test_amc_check.py`), 2 (`stage-common.md`), 4 (`AGENTS.md`), 1 (`CLAUDE.md`), 2 (`host-claude.md`), 2 (`claude/AGENTS.md`) and 2 (`docs/GLOSSARY.md`).
- The 19 other lines are all allowed additions or the one unlisted line below:
  - `MachineryGone` in `test_amc_check.py` (13 lines, `:844-879`).
  - The `assertNotIn` lines in `test_common_layer.py:72, 81, 88` (3).
  - `test_host_layer.py:141` (this change's own test) and `:189` (an earlier row's `assertNotIn("release-readiness-v1")`).
  - `amc_check.py:452`, the hit below.
- So the builder's two hits are the only unexplained lines. The builder did not check the 37-line count, but it holds.

**`claude/AGENTS.md:178`** (`deferred_tools_record`) is not a leftover. It is the allowed `claude/AGENTS.md:180` at a moved line number. Wave 1 changed that file in commit `b73b3865` and shifted the line by 2. It names a Claude Code attachment, not the machinery.

**`common/scripts/amc_check.py:452`** is not a leftover of the deferral machinery.
- It sits in the docstring of `issue_provenance`.
- That function checks that a known-issues line links to a decision record holding the user's own answer. This is the user's-decision path that stays; the machinery is the readiness policy, triage and the `deferred` disposition.
- The text is older than this phase: it came from commit `71813b83`, "vendor-split step 4".
- It is not on the allowed list, which should have listed it, and it is outside the brief's files. Report it as `unsettled: common/scripts/amc_check.py:452`. Nothing here needs a fix.

**S2.** The only hits are the `assertNotIn` line at `test_host_layer.py:141`. The `_readiness_` and `'unsettled'` searches and the `codex/` search return nothing.

**S3 and S4.** Both return nothing.

I did not rerun `codex/tests`. The gate's `test` command passed.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-4/update-the-progress-page-and-sweep-the-phase.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/docs/GLOSSARY.md, diff, <worktree>/claude/templates/progress.html, <worktree>/claude/tests/test_host_layer.py

pass
