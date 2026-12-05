---
type: log
summary: Pre-review gate of phase-2/brief/remove-the-rule-citation-tests: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): one minor note, G1-1. It goes to a fresh writer and is fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. Checked first: `grep -nE '\bre\.' common/tests/test_amc_check.py` finds only lines 1414 and 1418, both inside `CharterCitations`. No known-issues line is written.

I found one minor note on the brief. Wave, title and `files` match the plan's row. It creates no new name, and none of the other three wave-1 briefs creates anything it also creates. I read the facts it cites against the project's source files.

The brief's line numbers hold. `CharterCitations` is at `common/tests/test_amc_check.py` 1410-1428 and `claude/tests/test_host_layer.py` 273-301. Each is the last class before the `__main__` block. `import re` is at line 13 in the common file and line 12 in the Claude file. The leftover-check names match the current hits in both files only.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-the-rule-citation-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/stop-the-backlog-check-reading-touches.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-rule-citations-from-the-guides.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-the-rule-citation-tests.md:26 — The brief says "Other tests use `re` now … so it is expected to stay", and `## Task` says "Change nothing else". Evidence: code path. In `common/tests/test_amc_check.py` the only `re.` calls are in `CharterCitations` (lines 1414 and 1418), and no other `\bre\b` use exists. Once the class is deleted, `import re` (line 13) is unused. In `claude/tests/test_host_layer.py`, `re` is used elsewhere (lines 19, 28, 61 and others), so only the common file is affected. The brief's conditional ("remove it only if no other `re.` call is left") gives the builder the right action. But the stated expectation is false, and "Change nothing else" conflicts with the removal. A builder who trusts the expectation leaves a dead import, which the brief's `test` command does not catch. A checker reading the diff would likely note it as orphaned code. Origin: new in this work. — Change the line to say that in `common/tests/test_amc_check.py` the import is left unused and must be removed (the Claude file keeps it), and amend `## Task` to "Change nothing else except removing the then-unused `import re` in the common file".

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed G1-1. The checker finds it resolved and raises no new note: the gate passes. Nothing is deferred and no known-issues line is written.

G1-1 [minor] resolved

The diff makes both changes the note asked for. `## Task` now allows removing the unused `import re` in the common file. The Context line says the common file's only `re.` calls are in `CharterCitations` (1414, 1418), so the import must go, and that the Claude file keeps it. No new note on the changed lines.

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed L1-4 of review lap 1 (`supporting/reviews/phase-2/briefs/lap-1.md`, triage in `triage.md` beside it) and proved the new `test` shape with stand-ins for each step. The checker finds it resolved and raises no new note: the gate passes. Review coverage: not re-reviewed until lap 2. No known-issues line is written.

The diff settles L1-4: the `test` command now fails when either suite fails or when the leftover search finds anything.

- `rc=$?` still captures the status of the `mkdir && common suite && claude suite` chain, and `rm -rf` runs before the search, so cleanup does not change it.
- `git grep` exits 0 only when it finds a match, so the new `if git grep ...; then rc=1; fi` forces failure on any leftover citation-test name. No match leaves `rc` as the suites' result.
- `exit $rc` returns that combined result. Matches are still printed, which helps diagnosis.

No new note on the changed line.

L1-4 [blocking] resolved

pass
