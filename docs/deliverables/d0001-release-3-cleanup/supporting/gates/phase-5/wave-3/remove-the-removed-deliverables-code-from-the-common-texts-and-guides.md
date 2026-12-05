---
type: log
summary: "Pre-review gate of phase-5/wave-3/remove-the-removed-deliverables-code-from-the-common-texts-and-guides: each round's checker notes, word for word (RULE-11)."
---

# Gate: phase-5/wave-3/remove-the-removed-deliverables-code-from-the-common-texts-and-guides

## Round 1 (full, incomplete)

- Checked: `348ce458`
- Send-backs: 0 of 2, revision: draft
- Missing: the plan's `## Briefs` section (`plan.md` line 290 to the end), named in the task's `Must read:`. The checker's own `read:` line says it read the plan "(lines 11-235 only)".
- Commands (orchestrator, in the worktree at `348ce458`, all pass): the brief's `test`, exactly as written (the five spec checks, the Codex suite and the brief's leftover greps); `python3 -m unittest discover -s common/tests`; `python3 -m unittest discover -s claude/tests`; `python3 -m unittest discover -s tools`; `claude plugin validate claude`; `python3 tools/backlog.py check`; `amc_check.py diff <brief> --base amc/d0001/phase-5 --repo <worktree>` (ok).
- Builder's `unsettled:` line (the brief's first start condition), settled by the orchestrator: the condition holds when `git log --oneline b629a8a1.. -- codex` is not empty, and it lists Codex's four commits after the wave-2 merge `b629a8a1` (`84a72f24`, `61af3bb5`, `16669026`, `69ff8b3e`), so the builder was right to go on.
- The reply's two observations outside the brief, checked by the orchestrator: `claude/AGENTS.md:35` is assigned to the wave 6 brief (plan `### Wave 6`, line 283, and `## Briefs` row 6's files); `docs/BACKLOG.md:1877` is a backlog entry outside the brief's `files`. Neither is this brief's work.
- Disposition (orchestrator, 2026-11-28): incomplete. No note was raised. Round 2 runs as `full` with a fresh checker.

I found no new notes. The diff matches the brief's five edits (rows 1 to 5), and no `##` heading changed.

- **session.md and settings.md:** "Setup" now gives the fixed roots and says `context` prints `null` before the first deliverable. The "Setup" and settings edits are as the brief words them.
- **intake.md:** step 4 matches the brief, and its `session.md` → "The loop" citation resolves to an existing heading.
- **AGENTS.md:** "Deliverable boundary hooks" and the `AMC:DELIVERABLE` block are gone, with `AMC:START`, `## Built with AMC` and `AMC:END` kept.
- **common/GLOSSARY.md:** "index hash" is gone.

One thing I saw, not a note: `claude/AGENTS.md:35` still points to "the deliverable boundary hook (root `AGENTS.md`)". That is outside this brief's files, and plan row 8 handles `claude/` texts. A grep also found `docs/BACKLOG.md:1877` citing "AGENTS.md → Deliverable boundary hooks", a backlog record outside this brief's five files; the brief names neither.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-3/remove-the-removed-deliverables-code-from-the-common-texts-and-guides.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md (lines 11-235 only), ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides/AGENTS.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides/common/GLOSSARY.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides/common/reference/session.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides/common/reference/settings.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides/common/reference/stages/intake.md

pass

## Round 2 (full)

- Checked: `348ce458`
- Send-backs: 0 of 2, revision: draft
- Commands: as round 1, unchanged at `348ce458`.
- Disposition (orchestrator, 2026-11-28): complete. Every `Must read:` path is on the `read:` line, the plan with the three ranges the task named. No note is open; the gate passes. Review lap 1 follows.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-3/remove-the-removed-deliverables-code-from-the-common-texts-and-guides.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md (partial: 11-124, 195-234, 290-300), ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides/AGENTS.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides/common/GLOSSARY.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides/common/reference/session.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides/common/reference/settings.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides/common/reference/stages/intake.md
pass
