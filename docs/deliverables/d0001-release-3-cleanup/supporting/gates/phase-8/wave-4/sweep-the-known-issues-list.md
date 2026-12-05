---
type: log
summary: Pre-review gate of phase-8/wave-4/sweep-the-known-issues-list: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: b5211ed8
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `b5211ed8`, all pass): the `test` of the brief, whole; the five checks of the spec (137, 57 and 11 tests; plugin validation, with warnings; `44 entries, 0 errors`); `amc_check.py diff <brief> --base amc/d0001/phase-8 --repo <worktree>` (ok).
- The report of the builder: one commit, `b5211ed8`. Its first final message was the single word "pending", without the report lines; continued once, as the build stage says, it gave them: `test` pass, the five checks pass, `unsettled: none`, no candidate issue. It said the handback held the 20 lines in the form of the brief (19 `fixed`, KI 94 `gone`), so all 20 went with the 40, and four entries remain (KI 26, 110, 114, 116).
- Disposition (orchestrator, 2026-11-30): complete. The `read:` line of the reply holds every path of the `Must read:` of the task. No note: the gate passes. The orchestrator also read the swept file: four entries, the summary of the brief on line 3, no run of blank lines.

I found no defects in the change at `b5211ed8`. Everything below was checked by reading and read-only commands, not taken from the `test`.

- **Handback:** it holds exactly 20 `- KI` lines in the brief's form. Nineteen say `fixed` and KI 94 says `gone`, so none is `unfixed`. Each of the six pairs has the same word on both lines (42/54, 44/56, 46/58, 48/66, 50/68, 86/88).
- **Removed lines:** all 60 go. That is the 40 the brief names (28 stale, KI 25, O5's ten, KI 112) and Codex's 20. The diff shows each of them deleted.
- **Kept lines:** exactly four `- ` lines remain, in `main`'s order and byte for byte `main`'s. They are KI 26 (phone), 110 (progress-page prompt), 114 (B37) and 116 (B38). A `grep -x -F` against `main`'s lines finds each in the file once.
- **No rewording or additions:** the diff shows only deletions plus the summary change.
- **Blank lines:** each run is collapsed to one. The file ends with a single newline.
- **Line 3:** it is the brief's summary word for word.
- **Scope:** `git diff --name-status` lists only `docs/KNOWN-ISSUES.md`.
- **Leftover check:** the file's only `B<n>` hits are the B37 and B38 lines, which matches the plan's S2 expectation of two.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-sweep-the-known-issues-list/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-4/sweep-the-known-issues-list.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-sweep-the-known-issues-list/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-sweep-the-known-issues-list/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-sweep-the-known-issues-list/docs/GLOSSARY.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-sweep-the-known-issues-list/docs/supporting/codex-d0001-phase-8/handback.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-sweep-the-known-issues-list/docs/KNOWN-ISSUES.md

pass
