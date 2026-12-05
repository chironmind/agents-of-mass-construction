---
type: log
summary: Pre-review gate of phase-2/wave-3/remove-rule-ids-from-the-backlog: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-2/wave-3/remove-rule-ids-from-the-backlog

## Round 1 (full)

- Checked: `4151b511`
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `4151b511`, all pass): the brief's `test`, exactly as written (61 entries, 0 errors; 32 tests, OK; the awk and grep find nothing); `python3 -m unittest discover -s common/tests` (156 tests, OK); `python3 -m unittest discover -s claude/tests` (64 tests, OK); `python3 -m unittest discover -s tools` (32 tests, OK); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-2` (ok).
- The paths in the reply below are absolute paths in the change's worktree. Its `read:` line holds every path of the task's `Must read:`.
- Disposition (orchestrator, 2026-11-24): pass, no note. The builder's `unsettled:` line ("B58's line 1846 now begins "- the charter's new sentence…" in lower case, because the brief's wording was applied as given. Capitalise it if you want.") is the brief's own wording in a list item, not a defect; the checker raised no note on it. The gate passes.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-remove-rule-ids-from-the-backlog/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-remove-rule-ids-from-the-backlog/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-remove-rule-ids-from-the-backlog/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-remove-rule-ids-from-the-backlog/common/CHARTER.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-remove-rule-ids-from-the-backlog/claude/CHARTER.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-remove-rule-ids-from-the-backlog/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-remove-rule-ids-from-the-backlog/docs/BACKLOG.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-remove-rule-ids-from-the-backlog/docs/PROPOSALS.md

The diff matches the brief, and I found nothing to note.

- Prose edits: all 12 open-entry prose ids the brief names are replaced with the wordings it gives. These are B9, B15, B24, B41, B43 (two), B48, B49, B58 (two) and B59 (two).
- Titles and summaries: B30's title now ends `(T14)`. The `docs/GLOSSARY.md` summary and its "Codex handoff" row, and the `docs/PROPOSALS.md` summary, no longer carry ids.
- Ids that stay: a grep of `docs/BACKLOG.md` for ids outside `### Touches` lines finds hits only in B7, B8, B17 and B18, as the brief allows. The only `RULE-` text left in `docs/GLOSSARY.md` is the placeholder `RULE-<n>` in the "rule citation" row. `docs/PROPOSALS.md` has none.
- Untouched: no Touches line, quoted owner word or done or closed entry changed. B17's prose is unchanged. The changed lines keep their line positions.
- Not checked: I could not read release 2's charter, which is outside my inputs. So whether each wording matches the old rule's meaning rests on the brief's own mapping.

pass
