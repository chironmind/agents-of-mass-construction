---
type: log
summary: Pre-review gate of phase-7/wave-1/split-the-shared-stage-procedures-by-when-they-are-read: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: ad70c110
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `ad70c110`, all pass): the brief's `test`, run without its last step (`rm -rf $P`, which removes the test's own probe folder `~/Projects/amc-probes/split-the-shared-stage-procedures-by-when-they-are-read`); the spec's five checks; `amc_check.py diff <brief> --base amc/d0001/phase-7 --repo <worktree>` (ok). Why the last step was left out: Claude Code's built-in removal check refuses a session command that passes on a script holding an `rm` it cannot inspect. Every check in the `test` ran and its exit status was kept; the probe folder is left for the owner to remove. The builder ran the `test` whole, removal included, and reported pass.
- The checker's task also gave it two extra checks (the moved text is word for word the phase branch's, apart from what the brief allows; every reference to a moved heading names the file that now holds it) and the builder's `unsettled:` points, word for word, to settle against the brief and the plan: Codex's four lines that name `stage-common` (`codex/reference/host-codex.md:37`, `:93`, `:301`, `codex/reference/visuals.md:28`), of which `:37` cites the moved "Approval" heading and is the one expected Codex suite failure; and `claude/AGENTS.md:29`, outside this brief's files.
- The builder's `candidate issue:` line (the stale `claude/AGENTS.md` file map) is C39 in `supporting/issue-candidates.md`: confirmed, and already planned in this phase, in the wave 3 brief that cuts the guides to instruction.
- Disposition (orchestrator, 2026-11-29): complete, pass. The reply's `read:` line holds every path of the task's `Must read:`. No note, so nothing is fixed, deferred or accepted. Lap 1 is next.

I found no notes. Extra checks 1 and 2 both passed, and both unsettled points belong to someone else.

- **Check 1:** I compared the moved text against `git show amc/d0001/phase-7:common/reference/stage-common.md` (old lines 208-242, 340-392, 465-487). Once whitespace is collapsed and the `stage-common.md →` and `stage-documents.md →` prefixes are stripped, only the three changes the brief allows differ.
  - The lead "**Spec-change proposal** (a plan)." became the `## Spec-change proposal` heading.
  - "the point above" became `"Changes to approved documents"`.
  - The `stage-common.md →` prefixes were added to quotes of sections that stayed.
  - No sentence was added, dropped or altered beyond those.
- **Check 2:** Every moved-heading reference in the nine files now names `stage-documents.md`.
  - That covers `session.md`, the spec, plan, briefs and merge stages, `host-claude.md`, and `stage-common.md` lines 179, 323-324 and 377.
  - The stay-behind headings I grepped still exist in `stage-common.md`.
  - `stages/briefs.md:43` still cites "Changes to approved documents", as the brief says.
  - `stages/build.md` still follows `stage-common.md` alone, as the brief says.
  - `git grep` finds no leftover pointer into `stage-common.md` for "Approval" or "Risk check" in `common/` or `claude/`.

**Unsettled points**
- **Codex hits:** `codex/reference/host-codex.md:37` cites the moved "Approval" heading and causes the one expected Codex suite failure. `host-codex.md:93`, `host-codex.md:301` and `codex/reference/visuals.md:28` still resolve. The brief names all of these and bars writing under `codex/`, and the plan's wave 4 writes the Codex handoff, so this is left to Codex and is not a defect of this change.
- **`claude/AGENTS.md:29`:** it still describes `stage-common.md` as holding "approval", and the file map has no row for `stage-documents.md`. That file is not in this brief's `files`. The wave 3 brief, which depends on this one, owns that fix, so this is left to wave 3 and is not a defect of this change.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-split-the-shared-stage-procedures-by-when-they-are-read/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-1/split-the-shared-stage-procedures-by-when-they-are-read.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-split-the-shared-stage-procedures-by-when-they-are-read/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-split-the-shared-stage-procedures-by-when-they-are-read/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-split-the-shared-stage-procedures-by-when-they-are-read/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-split-the-shared-stage-procedures-by-when-they-are-read/claude/reference/host-claude.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-split-the-shared-stage-procedures-by-when-they-are-read/common/reference/session.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-split-the-shared-stage-procedures-by-when-they-are-read/common/reference/stage-common.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-split-the-shared-stage-procedures-by-when-they-are-read/common/reference/stage-documents.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-split-the-shared-stage-procedures-by-when-they-are-read/common/reference/stages/briefs.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-split-the-shared-stage-procedures-by-when-they-are-read/common/reference/stages/merge.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-split-the-shared-stage-procedures-by-when-they-are-read/common/reference/stages/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-split-the-shared-stage-procedures-by-when-they-are-read/common/reference/stages/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-split-the-shared-stage-procedures-by-when-they-are-read/common/tests/test_deliverables.py

pass
