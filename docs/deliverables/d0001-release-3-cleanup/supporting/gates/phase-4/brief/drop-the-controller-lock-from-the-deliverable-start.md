---
type: log
summary: Pre-review gate of phase-4/brief/drop-the-controller-lock-from-the-deliverable-start: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): G1-1 is blocking, as the checker tagged it, and goes to a fresh writer as send-back 1. The minor note G1-2 goes with it and is fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. The `read:` line holds every path under the task's `Must read:`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/wave-1/drop-the-controller-lock-from-the-deliverable-start.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/wave-1/remove-continuation-and-fallback-from-the-review-texts.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md; also read, for claim checks: common/scripts/amc_context.py, common/tests/test_deliverables.py, claude/tests/test_takeover.py, codex/scripts/amc_manage.py and codex/scripts/amc_run.py (grep only)

notes:
G1-1 [blocking] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/wave-1/drop-the-controller-lock-from-the-deliverable-start.md:10 — The `test` value has the unquoted text `(outside the worktree, .git/amc-worktrees/)` after `mkdir -p $TMPDIR `. Run as a shell command, that is a bash syntax error at `(`, so nothing after it runs. Evidence: code path (bash parsing of the `test` string); not reproduced. Consequence: the brief's proving test cannot run, so the builder and the gate cannot show the task is done. Origin: new in this work. The sibling brief's `test` has no such text. — Remove the parenthetical from the command and keep the outside-the-worktree statement in the Context bullet at line 60, as the sibling brief does.
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/wave-1/drop-the-controller-lock-from-the-deliverable-start.md:10 — The command ends `...; rm -rf $TMPDIR`, so the exit status is `rm`'s. A failing suite or check is masked and the test passes whatever the task did (RULE-11). Evidence: code path (shell exit status of the last command). Origin: new in this work. The sibling brief keeps the status with `r=$?; ... exit $r`. — Capture `r=$?` before the `rm` and `exit $r`, as the sibling does.

Both notes are on the brief's `test` line. The other extra-check items hold:
- The row, wave, title and `files` match plan line 297.
- The brief creates only two test methods in `Deliverables`, and the sibling brief's `## New names` is `none`, so there is no shared name.
- The line numbers and claims I checked against the source hold: `amc_context.py:227-248, 299, 439, 515`, Codex's `amc_run.py:709`, `amc_manage.py:22-28`, and `test_takeover.py:123, 132`.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): pass. G1-1 and G1-2 are reported resolved and no new note is raised; no note of this subject is open. Orchestrator evidence: `bash -n -c` on the full `test` value at this commit exits 0.

Both notes are settled by the diff.

- G1-1: the parenthetical is gone from line 10. The remaining command is plain shell (`mkdir -p $TMPDIR;` then the suite). I ran `bash -n` on an equivalent of that structure (shortened suites) and it parsed. The outside-the-worktree statement is meant to live in the Context bullet at line 60; I did not read it, since the task limited me to the diff.
- G1-2: the command now ends `r=$?; rm -rf $TMPDIR; exit $r`, matching the sibling brief, so the suite's status is kept.

No new note comes from the changed line.

G1-1 [blocking] resolved
G1-2 [minor] resolved

pass
