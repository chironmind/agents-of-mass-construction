---
type: log
summary: Pre-review gate of phase-3/wave-1/remove-deferral-from-the-agents-and-the-build-stage: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-3/wave-1/remove-deferral-from-the-agents-and-the-build-stage

## Round 1 (full)

- Checked: `97ad614d`
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `97ad614d`, all pass): the brief's `test`, as written with `$D` written out as its value, `~/Projects/amc-probes/remove-deferral-from-the-agents-and-the-build-stage` (21, 6 and 19 tests, OK); `python3 -m unittest discover -s common/tests` (156 tests, OK); `python3 -m unittest discover -s claude/tests` (64 tests, OK); `python3 -m unittest discover -s tools` (32 tests, OK); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-3` (ok). The spec's checks ran with `TMPDIR` under `~/Projects/amc-probes/`.
- The `W/` paths in the reply below are the change's worktree, `~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-agents-and-the-build-stage`. Its `read:` line holds every path of the task's `Must read:`.
- Disposition (orchestrator, 2026-11-24): pass, no note. The gate passes.

I found no notes. The change matches the brief's six edits, and the rest of the text it touches still agrees with itself.

- **Agents:** the review policy, triage, deferral and "readiness" wording is gone from the builder, checker and writer.
  - The checker's tag line is now "Tag each note by its severity:". It has `[blocking]` and `[minor]` defined as the brief says, with "A minor note is fixed too".
  - The candidate issue's five parts, including origin, are unchanged.
- **Build stage:** `stages/build.md` loses the "Adoption check" step. The `fixing` marker, the Report parenthetical, steps 5 and 6 and "Phase branch first" are reworded as the brief says.
  - The Report line names (`commits:`, `test:`, `checks:`, `permission:`, `unsettled:`) are unchanged.
  - Step 6 now cites `stage-common.md` → "Review lap" step 8 by name only.
  - That step still carries the old readiness text at this commit. The brief says another wave rewrites it.
- **Template:** the `project-agents.md` known-issues line is reworded as the brief says and keeps no fixed record path.
- **Test:** `claude/tests/test_host_layer.py` renames the checker test to `test_the_checker_tags_each_note_by_severity` and pins "Tag each note by its severity:" and "breaks behaviour that worked". The only S1 term left in it is the `assertNotIn("release-readiness-v1", …)` line.
- **Leftover check:** I ran the brief's grep over the six files. It returns only that `assertNotIn` line, and the "selected blocker", "effective readiness" and "authorized" grep returns nothing.

read: W=~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-agents-and-the-build-stage; W/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-agents-and-the-build-stage.md, W/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, W/docs/deliverables/d0001-release-3-cleanup/spec.md, W/common/CHARTER.md, W/docs/GLOSSARY.md, diff, W/claude/agents/amc-builder.md, W/claude/agents/amc-checker.md, W/claude/agents/amc-writer.md, W/claude/templates/project-agents.md, W/claude/tests/test_host_layer.py, W/common/reference/stages/build.md; also read W/common/reference/stage-common.md ("Review lap") and `git show f7e6c6cb^:common/reference/stages/build.md` (the model text).

pass
