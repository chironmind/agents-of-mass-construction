---
type: log
summary: Pre-review gate of phase-3/wave-1/remove-deferral-from-the-glossary-and-the-claude-guide: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-3/wave-1/remove-deferral-from-the-glossary-and-the-claude-guide

## Round 1 (full, incomplete)

- Checked: `b73b3865`
- Send-backs: 0 of 2, revision: draft
- Missing: the plan and the spec in full. The checker's own reply says it read the plan's relevant lines for this brief and grepped the spec: ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-glossary-and-the-claude-guide/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-glossary-and-the-claude-guide/docs/deliverables/d0001-release-3-cleanup/spec.md
- Commands (orchestrator, in the worktree at `b73b3865`, all pass): the brief's `test`, as written with `$D` written out as its value, `~/Projects/amc-probes/remove-deferral-from-the-glossary-and-the-claude-guide` (156, 64 and 32 tests, OK; plugin validation and the backlog check pass; the leftover grep finds only the two kept lines; the wording assertions pass); `python3 -m unittest discover -s common/tests` (156 tests, OK); `python3 -m unittest discover -s claude/tests` (64 tests, OK); `python3 -m unittest discover -s tools` (32 tests, OK); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-3` (ok). The spec's checks ran with `TMPDIR` under `~/Projects/amc-probes/`.
- Disposition (orchestrator, 2026-11-24): incomplete; it raises no note. Round 2 runs as `full` with a fresh checker.

I found no notes. The diff matches the brief.

- **`common/GLOSSARY.md`:** the `readiness policy` and `triage` rows are gone, and no other row cites either term. The `outcome` and `candidate issue` rows read exactly as the brief specifies.
- **`claude/AGENTS.md`:** the review-feedback bullet is replaced with the brief's wording. It cites `common/CHARTER.md` → `## Review` by section heading and names no policy, triage or deferral. The lines for `claude-review-readiness/` (78) and `deferred_tools_record` (178) are unchanged. The brief calls the second one `:180`, but at this commit it is at line 178. The brief tells the builder to recheck line numbers, so I did not note it.
- **Charter:** the new wording follows `common/CHARTER.md` `## Review` (every finding fixed; only the user's recorded decision leaves one open and adds a known-issues line).
- **Leftover grep:** it finds only the two kept lines in `common/GLOSSARY.md` and `claude/AGENTS.md`.
- **Out of scope, not noted:** `docs/GLOSSARY.md` keeps its own "Codex-only review code" and "deferral machinery" rows, as the brief says.

I did not read the whole of the plan and spec. I read the plan's relevant lines for this brief and grepped the spec for glossary and triage references. The `read:` line below lists every path I opened or searched.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-glossary-and-the-claude-guide/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-glossary-and-the-claude-guide.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-glossary-and-the-claude-guide/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-glossary-and-the-claude-guide/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-glossary-and-the-claude-guide/common/CHARTER.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-glossary-and-the-claude-guide/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-glossary-and-the-claude-guide/claude/AGENTS.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-glossary-and-the-claude-guide/common/GLOSSARY.md

pass

## Round 2 (full)

- Checked: `b73b3865`
- Send-backs: 0 of 2, revision: draft
- Commands: as round 1, unchanged at `b73b3865`.
- The paths in the reply below are absolute paths in the change's worktree. Its `read:` line holds every path of the task's `Must read:`, each read whole, as the task required.
- Disposition (orchestrator, 2026-11-24): pass, no note. The gate passes.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-glossary-and-the-claude-guide/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-glossary-and-the-claude-guide.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-glossary-and-the-claude-guide/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-glossary-and-the-claude-guide/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-glossary-and-the-claude-guide/common/CHARTER.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-glossary-and-the-claude-guide/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-glossary-and-the-claude-guide/claude/AGENTS.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-remove-deferral-from-the-glossary-and-the-claude-guide/common/GLOSSARY.md

I raised no new note. The diff matches the brief, and I found nothing in it that contradicts the charter's `## Review` section or leaves a gap.

- **Glossary rows removed:** `readiness policy` and `triage` are gone. No remaining row cites either term.
- **`outcome` row:** it uses the brief's exact wording, with no "triage" and no "effective readiness".
- **`candidate issue` row:** "awaiting orchestrator triage" is deleted and the rest of the row is unchanged.
- **`claude/AGENTS.md` bullet:** it is replaced by the brief's wording. It cites the charter by its heading (`## Review`), not by line numbers, and it names no review-policy file, `readiness.md`, triage or deferral.
- **Lines kept:** `claude/AGENTS.md:78` (`claude-review-readiness/`) and `:180` (`deferred_tools_record`) are unchanged.
- **Untouched rows:** `finding`, `checker note`, `follow-up lap`, `lap`, `known issue`, `known issues list` and `closeout` are not in the diff.
- **Scope:** the diff touches only the two files the brief lists.

pass
