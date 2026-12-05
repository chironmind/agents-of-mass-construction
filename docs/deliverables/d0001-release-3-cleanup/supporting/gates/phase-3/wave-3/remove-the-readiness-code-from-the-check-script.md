---
type: log
summary: Pre-review gate of phase-3/wave-3/remove-the-readiness-code-from-the-check-script: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-3/wave-3/remove-the-readiness-code-from-the-check-script

## Round 1 (full)

- Checked: `74397dd3`
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `74397dd3`, all pass, with `TMPDIR` under `~/Projects/amc-probes/`): the brief's `test`, exactly as written (it includes the Codex suite); `python3 -m unittest discover -s common/tests`; `python3 -m unittest discover -s claude/tests`; `python3 -m unittest discover -s tools`; `claude plugin validate claude`; `python3 tools/backlog.py check`; `amc_check.py diff <brief> --base amc/d0001/phase-3 --repo <worktree>` (ok).
- Orchestrator note: the brief's line 93 says "Do not run `git add` or `commit`."; the builder committed its change (`74397dd3`), as the build stage requires (the gate checks the worktree's HEAD). The checker was told so. The builder's `unsettled:` line names `claude/templates/progress.html` (lines 238-245), left to plan row 10; the checker was asked to check that against the plan.
- The paths in the reply below are relative to the change's worktree. Its `read:` line holds every path of the task's `Must read:`.
- Disposition (orchestrator, 2026-11-24): pass, no note.

read: docs/deliverables/d0001-release-3-cleanup/phase-3/wave-3/remove-the-readiness-code-from-the-check-script.md (brief, full), docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md (Approach, S1-S4, rows 6, 8, 10 and briefs table), docs/deliverables/d0001-release-3-cleanup/spec.md (Decisions, start), docs/GLOSSARY.md (grepped for the two terms only), diff (all), common/scripts/amc_check.py, common/tests/test_amc_check.py, common/tests/test_deliverables.py, claude/tests/test_host_layer.py (changed regions and greps), claude/templates/progress.html (lines 231-246)

Checks I made:
- S2 over `common claude tools AGENTS.md CLAUDE.md`: the only hits are `claude/templates/progress.html:238, 239, 242, 245`. The brief and plan row 10 assign that file to row 10 (`:234-245`).
- Nothing else breaks before row 10 lands. The page reads those fields defensively: `arr()` returns `[]` for a missing field, and `r.effective_verdict || r.verdict` falls back to the raw verdict. The page then shows the raw verdict, which is row 10's target behaviour.
- S3 over `codex` returns nothing.
- S1 in the touched files leaves only the kept lines: the `review_policy` import, the receipt and `policy_config` check (`amc_check.py:723-736`), the "Defer" decision fixtures, and `MachineryGone`.
- The `assertNotIn("release-readiness-v1")` at `test_host_layer.py:182` is an existing line, not one the diff added.
- The helpers the removed code used (`APPENDIX`, `_review_bytes`, `_immutable_review_data`, `_open_findings_text`, `parse_frontmatter_text`, `VERDICTS`, `_git_ok`, `hashlib`, `NotCommitted`) all still have callers. No name was left without one.
- The four `MachineryGone` tests would fail without the task. Admission used to refuse without an adoption record, `status` used to add policy fields, `readiness` used to be a command, and a triage-shaped record used to take a different path in `issue_provenance`.
- The diff matches the brief's list. The `issue_provenance` docstring names no triage, so leaving it unchanged is correct.

pass
