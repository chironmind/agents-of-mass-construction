---
type: log
summary: For Codex after Claude's stage B review - remove codex/demo/rough-idea.md (SB-L1-2); review Claude's fix of SB-L1-1.
---

# Follow-up for Codex after Claude's stage B review

Claude's review of stage B (`review/stageB-claude-lap-1.md`): ready with edits, two minor
findings. The maintainer chose to fix both, with one quick review lap each.

1. **SB-L1-2, yours:** `codex/demo/rough-idea.md` is an identical copy of
   `common/demo/rough-idea.md`; Q8 put the demo's rough idea in `common/`. Remove the copy
   and have the Codex demo runbook name the common file. Claude reviews that change.
2. **SB-L1-1, Claude's fix, for your review:** the common checker's docstring and the root
   `AGENTS.md` now say that a command `register` returns under a common command's name wraps
   that command and must call it (your host wraps `review`). Claude runs your review of it.

## SB-L1-2 done by Claude, under a one-time exception to RULE-37

The maintainer, unprompted, 2026-11-06, word for word:

> I give you permission to do it this one time

Claude removed `codex/demo/rough-idea.md`, moved `demo/rough-idea.md` in
`codex/scripts/amc_package.py` from the host files to the shared files (the installed package
bundles it as `common/demo/rough-idea.md`; the manifest builds, 85 files), and pointed
`docs/supporting/codex-plugin/demo-runbook.md` at `common/demo/rough-idea.md` and
`claude --plugin-dir ~/Projects/amc/claude`. All three suites pass. The exception covers this
change only: Claude still never edits `codex/` otherwise. Codex reviews it.
