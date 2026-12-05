---
type: log
summary: Pre-review gate of phase-8/wave-1/delete-the-record-code-outside-codexs-folders: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: d7979238
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `d7979238`, all pass): the `test` of the brief, whole; the five checks of the spec; `amc_check.py diff <brief> --base amc/d0001/phase-8 --repo <worktree>` (ok).
- The report of the builder: one commit, `d7979238`, `unsettled: none`, no candidate issue.
- Disposition (orchestrator, 2026-11-30): complete; one minor note, G1-1, is open. The session read the lines it names: `docs/supporting/v1.2-build/run1-usage/README.md:14-18` lists the three deleted scripts with how each is run, and line 8 says they are "Kept so step 7's `usage` subcommand can be checked against the same figures". By the standing answer of the owner at intake a minor note is fixed, not deferred. Here the fix is outside what the approved documents allow this change: the `files` of the brief are the three scripts only, row 2 of the plan tests "3 paths deleted and none added or changed", and the spec (Decisions, "Records") builds the deletion as a single scripted `git rm` and says the written records stay. So a line in the README is a change to the approved plan and brief, and leaving the README as it is needs the word of the owner on this note. It is put to the owner as one question; no lap runs on this change until it is answered.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-delete-the-record-code-outside-codexs-folders/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-1/delete-the-record-code-outside-codexs-folders.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-delete-the-record-code-outside-codexs-folders/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-delete-the-record-code-outside-codexs-folders/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-delete-the-record-code-outside-codexs-folders/docs/GLOSSARY.md, diff

The diff deletes exactly the three `.py` files under `docs/supporting/v1.2-build/run1-usage/` and nothing else. It matches the brief. No live file runs, imports or names the deleted files. The `claude_usage` hits in `claude/scripts/amc_host.py` and `claude/tests/test_usage.py` are a settings key, not the script. One record still points a reader to run the deleted files.

notes:
G1-1 [minor] docs/supporting/v1.2-build/run1-usage/README.md:14 — Lines 14, 16 and 18 still describe how to run `claude_usage.py <transcript dir> <rows.json>`, `orch_tools.py <transcript dir>` and `codex_usage.py`, which this change deletes. A reader of the README is told to run files that no longer exist. Evidence: `grep -nE 'claude_usage|codex_usage|orch_tools'` on the README (code path, new in this work). `docs/supporting/v1.2-build/plan.md:471` also names the folder as "the scripts this review used"; that is a historical record, not a run instruction. — Either add one line to the README saying the three scripts were removed in release 3 and git history holds them, with the brief's `files` widened to the README, or accept the README as an unchanged written record. If you accept it, say so in the brief. Spec → "Records" says written records stay and only record code goes, so the second option is consistent with the spec.

## User decision

On note G1-1 of round 1, 2026-11-30. The README is `docs/supporting/v1.2-build/run1-usage/README.md`. Decision record: `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261130T124126Z-build-phase-8-readme-line-for-the-deleted-scripts.md`.

Question: Now: the change that deletes the three old usage-measuring scripts (v1.2 build records) leaves their README untouched. That README still lists the three scripts with how to run each, and says they are "Kept so step 7's usage subcommand can be checked against the same figures". Suggested by the checker (a minor note): add one line saying the scripts were removed in release 3 and git history holds them, or leave the README as a record of its day. Why I ask: the approved plan says this change deletes 3 files "and none added or changed", and the spec says the written records stay, so the fix changes the plan's row and the brief. I recommend adding the line. Add it?
Options: Add the line (Recommended) — The plan's row and the brief gain the README as a fourth file, with a test that the line is there. A fresh builder adds the one sentence, then the gate and Codex's review as usual. | Leave the README — It stays word for word as a record of 2026-11-02. Your answer closes the note, and it is listed as a known issue you accepted.
Answer: Add the line (Recommended)

Acted on as a change to approved documents: row 2 of the plan and the brief gain the README as a fourth file with a test for the line; then send-back 1 of the change, to a fresh builder with G1-1, and round 2.

## Round 2 (recheck)

- Checked: 90ae9aca
- Send-backs: 1 of 2, revision: draft
- Send-back 1, after the answer of the owner above. Row 2 of the plan and the brief were changed first (`cb8804d8`; the plan gate round 11 and the brief gate rounds 2 and 3 passed, the brief after one send-back of its own). Then the phase branch was merged over the change (`efafd22d`, "merge phase 8 before fix") and a fresh builder, given G1-1 word for word, did step 2 of the brief in one commit, `90ae9aca`: the README gains a blank line and `The three scripts were removed in release 3; git history holds them.` as its last line. Its fix evidence: before, at `efafd22d`, `grep -cxF` of the sentence printed 0 and the `test` failed at that step; after, the `test` passes. `unsettled: none`, no candidate issue.
- Commands (orchestrator, in the worktree at `90ae9aca`, all pass): the `test` of the brief as it now stands, whole; the five checks of the spec; `amc_check.py diff <brief> --base amc/d0001/phase-8 --repo <worktree>` (ok).
- The recheck was given G1-1 word for word and the diff `git diff d7979238..HEAD -- <the two entries of the files of the brief>`.
- Disposition (orchestrator, 2026-11-30): pass. G1-1 is settled by the checker, which read the end of the README and the own paths of the change (three deletions, the README). Nothing is deferred or accepted. Lap 1 is next.

G1-1 is settled. The fix's diff for the README adds one blank line and the sentence `The three scripts were removed in release 3; git history holds them.` as the file's last line. I confirmed that with `cat -A` on the end of the README. Nothing else in the README changed. The change's own paths are three deletions (`claude_usage.py`, `codex_usage.py`, `orch_tools.py`) and the README modification. Both match the brief's `files`. The diff adds no other line, so I raise no new note.

pass
