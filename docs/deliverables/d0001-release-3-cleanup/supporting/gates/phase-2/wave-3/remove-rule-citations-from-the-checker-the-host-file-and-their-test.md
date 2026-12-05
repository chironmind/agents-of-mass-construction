---
type: log
summary: Pre-review gate of phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test

## Round 1 (full, incomplete)

- Checked: `011c3ee9`
- Send-backs: 0 of 2, revision: draft
- Missing: every path of the task's `Must read:` in full. The checker's own reply says it read the brief, the diff and the touched files in part, and the plan, spec, charter, `AGENTS.md` and glossary only in their cited parts or through a grep: docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md, docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, docs/deliverables/d0001-release-3-cleanup/spec.md, common/CHARTER.md, AGENTS.md, docs/GLOSSARY.md, diff, claude/agents/amc-checker.md, claude/reference/host-claude.md, claude/tests/test_host_layer.py
- Commands (orchestrator, in the worktree at `011c3ee9`, all pass): the brief's `test`, exactly as written (64 and 156 tests, OK; the leftover grep count is 0); `python3 -m unittest discover -s common/tests` (156 tests, OK); `python3 -m unittest discover -s claude/tests` (64 tests, OK); `python3 -m unittest discover -s tools` (32 tests, OK); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-2` (ok).
- Disposition (orchestrator, 2026-11-24): incomplete; it raises no note. Round 2 runs as `full` with a fresh checker.

I did not read every file in full, so this does not meet the `Must read:` requirement. I read the brief, the diff and the touched files in part. For the plan, spec, charter, AGENTS.md and glossary I read only the cited parts or grepped them.

read: docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md, docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, docs/deliverables/d0001-release-3-cleanup/spec.md, common/CHARTER.md, AGENTS.md, docs/GLOSSARY.md, diff, claude/agents/amc-checker.md, claude/reference/host-claude.md, claude/tests/test_host_layer.py

- Every `RULE-<n>` id and `(RULE-…)` heading list is gone from the three files. Each removal drops a pure pointer or leaves a sentence that already says what the rule means.
- `git grep` finds only `claude/tests/test_host_layer.py:186` (`ADDENDUM`) and `:226` (the `assertNotIn` line), as the brief allows. Both are untouched.
- The pinned strings match their tests:
  - The checker bullet is "Tag each note, under `release-readiness-v1`:", and its test asserts the same string.
  - `## Scratch` matches its test.
  - `ReviewLap.section` now finds `\n## {name}\n`, and the host headings are exactly those titles.
- No test is weakened, skipped or removed. The Review lap, Clear and Deliverable boundary text the tests assert is intact, and `assertNotIn("legacy", …)` stays.
- The other `RULE-` hits are in files other briefs own: `stage-common.md`, `progress.html`, `amc_check.py` and others. They are not blockers for this change.

pass

## Round 2 (full)

- Checked: `011c3ee9`
- Send-backs: 0 of 2, revision: draft
- Commands: as round 1, unchanged at `011c3ee9`.
- The `W/` paths in the reply below are the change's worktree, `.git/amc-worktrees/d0001/phase-2-remove-rule-citations-from-the-checker-the-host-file-and-their-test`, as the checker's task named it. Its `read:` line holds every path of the task's `Must read:`, each read whole, as the task required.
- Disposition (orchestrator, 2026-11-24): pass, no note. The gate passes.

I found no new notes. The diff matches the brief on every point I checked.

- **Checker agent:** only RULE ids were removed. The bullet now reads "Tag each note, under `release-readiness-v1`:", and its test asserts that same string. `assertNotIn("legacy")` is kept.
- **Host file:** all `(RULE-…)` heading lists and inline ids are gone, and the titles are unchanged. The Review lap phrases, the Clear counts and the boundary kinds the tests assert are intact.
- **Test file:**
  - `ReviewLap.section` now looks for `\n## {name}\n`.
  - The scratch pin is `"\n## Scratch\n"`.
  - The docstrings lost their ids, and the one at line 196 keeps its `docs/supporting/reviewer-route-removal/plan.md` path.
  - `ADDENDUM` and the old-wording `assertNotIn` are untouched, as the brief requires.
- **Leftover check:** `git grep RULE-[0-9]+` over the three files returns only `claude/tests/test_host_layer.py:186` (`ADDENDUM`) and `:226` (the `assertNotIn` line), which are the two hits the brief allows.
- **Tests:** no test was weakened, skipped or deleted. `CharterCitations` is already gone.

read: W/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md, W/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, W/docs/deliverables/d0001-release-3-cleanup/spec.md, W/common/CHARTER.md, W/AGENTS.md, W/docs/GLOSSARY.md, diff, W/claude/agents/amc-checker.md, W/claude/reference/host-claude.md, W/claude/tests/test_host_layer.py

pass
