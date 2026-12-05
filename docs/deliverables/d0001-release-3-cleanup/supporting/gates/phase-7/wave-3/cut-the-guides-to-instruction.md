---
type: log
summary: Pre-review gate of phase-7/wave-3/cut-the-guides-to-instruction: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: 4637a3f5
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `4637a3f5`, all pass): the brief's `test`, run without its last step (the removal of the test's own probe folder, `~/Projects/amc-probes/cut-the-guides-to-instruction`); the spec's five checks; `amc_check.py diff <brief> --base amc/d0001/phase-7 --repo <worktree>` (ok). Why the last step was left out: Claude Code's built-in removal check refuses a session command that passes on a script holding a removal (wave 1's gate records say how it was found). Every check in the `test` ran and its exit status was kept; this `test` ends `[ $s -eq 0 ]; }`, which was kept as its ending. The probe folder is left for the owner to remove. The builder reported running the `test` whole, removal included, with pass.
- The builder's report: its first report's `commits:` line gave no short hash and said the commit "is on the phase branch". The session checked before the continue: the one commit, `4637a3f5`, is on the brief's branch in the worktree; the phase branch and the main checkout were untouched at `e9c65870`, with nothing uncommitted in either. Continued once, as `stages/build.md` → "Waves" step 3 says, the builder gave the report in shape: one commit, `4637a3f5`, `unsettled: none`, no candidate issue. Its one remark, the wording of the pointer that replaces the first lines of `claude/AGENTS.md` → "How changes are made" ("- How a change is made: `AGENTS.md` → "How changes are made"."), was not put to the checker as a question of its own; the brief asks there for "one pointer to `AGENTS.md` → "How changes are made"", and the session read that one line in the worktree (`claude/AGENTS.md:58`).
- Read check (orchestrator, 2026-11-29): after another checker of this wave overstated its `read:` line (`write-the-barrier-sentences-into-the-builder-and-checker-and-the-writers-glossary-rule.md` → `## Round 1 (full, incomplete)`), the session continued this checker once and asked how each `Must read:` item was opened. Its answer: all nine whole, the brief and the plan by `cat` (the plan's output was saved to a file, which it then opened whole), the diff by its command, `claude/AGENTS.md` in two reads that together cover it, the rest with the Read tool and no limit; verdict unchanged. That is the checker's own statement; the run's figures fit it (11 tool calls for 9 items).
- Disposition (orchestrator, 2026-11-29): complete, pass. The reply's `read:` line names every path of the task's `Must read:`. No note, so nothing is fixed, deferred or accepted. Lap 1 is next.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-cut-the-guides-to-instruction/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-3/cut-the-guides-to-instruction.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-cut-the-guides-to-instruction/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-cut-the-guides-to-instruction/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-cut-the-guides-to-instruction/AGENTS.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-cut-the-guides-to-instruction/CLAUDE.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-cut-the-guides-to-instruction/claude/AGENTS.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-cut-the-guides-to-instruction/claude/PROPOSALS.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-cut-the-guides-to-instruction/common/PROPOSALS.md

pass

## Round 2 (recheck)

- Checked: e953f78d
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- The fix: Codex's lap 1 found the change ready with one MINOR finding, L1-1. It is fixed now, not deferred, by the owner's standing answer at intake (`supporting/reviews/phase-7/wave-3/cut-the-guides-to-instruction/triage.md`). The phase branch was merged into the worktree first (`a36e9b7d`), as `stages/build.md` → "Phase branch first" says; it brings in the wave's two other changes, merged meanwhile. A fresh builder then changed the one row, `claude/AGENTS.md:36`, in `e953f78d`. Its first final message was the single word "pending"; continued once, it gave the report in shape: one commit, `unsettled: none`, and "fix evidence: L1-1 — before a36e9b7d — `grep -c 'read it to say what it does' claude/AGENTS.md` — before the edit it printed 1; after the edit it printed 0."
- Commands (orchestrator, in the worktree at `e953f78d`, all pass): the brief's `test`, run without its last step (the removal of the test's own probe folder); the spec's five checks; `amc_check.py diff <brief> --base amc/d0001/phase-7 --repo <worktree>` (ok). The builder reported running the `test` whole with pass, and said it did not run the five checks on their own: they ran inside the `test`.
- The task: the finding, word for word, as the open note; the diff command `git -C <worktree> diff 4637a3f5..HEAD -- AGENTS.md claude/AGENTS.md CLAUDE.md common/PROPOSALS.md claude/PROPOSALS.md` (one changed line); and, as affected-boundary evidence, `claude/scripts/amc_statusline.py` in the worktree, to be read whole, because the row is right only if it is true of the script.
- Disposition (orchestrator, 2026-11-29): pass. L1-1 is settled, by the checker's reading of the diff and of the script, which its reply says it read whole. Its remark that the row leaves out the `updated` case of `--install` and the `context_window` field is not a note: the checker raised none. Lap 2 is next, on the fixed revision.

I read W/claude/scripts/amc_statusline.py whole, lines 1 to 136 (the Read output showed 137 lines).

The new row at `claude/AGENTS.md:36` is true of the script:
- `main` prints one line of `5h`, `week` and `ctx` percentages.
- `save` writes the rate limits to `~/.claude/amc-usage.json`, and the script's docstring says the usage gate reads that file. I did not read the gate itself, as instructed.
- `--install` adds `statusLine` to `~/.claude/settings.json` only when none is set (`current is None`).
- The row leaves out the `updated` repoint case and the `context_window` field. That is an omission, not a falsehood.

The copied authoring instruction is gone, so L1-1 is settled. I raised no new note on the changed line.

L1-1 [minor] resolved

pass
