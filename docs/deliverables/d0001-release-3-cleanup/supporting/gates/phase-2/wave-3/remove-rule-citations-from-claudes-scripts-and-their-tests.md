---
type: log
summary: Pre-review gate of phase-2/wave-3/remove-rule-citations-from-claudes-scripts-and-their-tests: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-2/wave-3/remove-rule-citations-from-claudes-scripts-and-their-tests

## Round 1 (full)

- Checked: `8043606b`
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `8043606b`, all pass): the brief's `test`, exactly as written (64 tests, OK; the grep finds nothing); `python3 -m unittest discover -s common/tests` (156 tests, OK); `python3 -m unittest discover -s claude/tests` (64 tests, OK); `python3 -m unittest discover -s tools` (32 tests, OK); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-2` (ok).
- The paths in the reply below are relative to the change's worktree, `.git/amc-worktrees/d0001/phase-2-remove-rule-citations-from-claudes-scripts-and-their-tests`. Its `read:` line holds every path of the task's `Must read:`.
- Disposition (orchestrator, 2026-11-24): pass, no note. The gate passes.

The change is comment, docstring and help-text edits only, and I found nothing to note.

- Every `RULE-<n>` id and `(RULE-…)` list is gone from the five files. I checked against the brief's hit list line by line.
- Where an id stood for a subject, the text says it in words, as the brief asks (for example "the usage gate reads" in `amc_statusline.py`).
- The `D25`, `contracts C1` and `docs/supporting/deliverables-claude/plan.md` labels are kept, as the brief says.
- The column alignment of the module docstring in `~/Projects/amc/.git/amc-worktrees/d0001/phase-2-remove-rule-citations-from-claudes-scripts-and-their-tests/claude/scripts/amc_host.py` stays readable.
- No code or test logic changed. No test was weakened, skipped or removed, and no fake was touched.
- `git grep -nE 'RULE-[0-9]+' -- claude/scripts claude/tests` still hits only `claude/tests/test_host_layer.py`. That file belongs to another wave-3 brief and its leftovers are listed in the plan's leftover checks (brief 8 row). None is in this brief's files.
- No glossary term is misused and no citation uses line numbers.

read: docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-scripts-and-their-tests.md, docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, docs/deliverables/d0001-release-3-cleanup/spec.md, AGENTS.md, docs/GLOSSARY.md, diff, claude/scripts/amc_host.py, claude/scripts/amc_statusline.py, claude/tests/test_amc_statusline.py, claude/tests/test_takeover.py, claude/tests/test_usage.py

pass
