---
type: log
summary: Pre-review gate of phase-8/wave-2/remove-finished-entries-and-the-tracking-fields-from-the-backlog: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: 4a21fa48
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `4a21fa48`, all pass): the `test` of the brief, whole; the five checks of the spec; `amc_check.py diff <brief> --base amc/d0001/phase-8 --repo <worktree>` (ok).
- The report of the builder: one commit, `4a21fa48`, `unsettled: none`, no candidate issue. It said it ran `remove.py` from the probe folder (outside the repository, not committed) for the removals and field edits, that `claude plugin validate claude` passed with warnings (no README, LICENSE or icon), and that it left the probe folder as it is, with its own `t.txt` and `test.sh` in it.
- Disposition (orchestrator, 2026-11-30): complete. The `read:` line of the reply holds every path of the `Must read:` of the task. One note, G1-1 [minor], open. Checked by the orchestrator in the worktree: `git grep` of the 26 removed ids over `docs/BACKLOG.md` finds 30 lines in the kept entries (20 are source lines ending "read for B18"; the other 10 name B8, B9, B17 and B29). The `test` of the brief pins every other line of a kept entry byte for byte, and the opening lines word for word, so any fix changes approved documents (row 4 of the plan, and the brief): the owner is asked.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-remove-finished-entries-and-the-tracking-fields-from-the-backlog/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-2/remove-finished-entries-and-the-tracking-fields-from-the-backlog.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-remove-finished-entries-and-the-tracking-fields-from-the-backlog/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-remove-finished-entries-and-the-tracking-fields-from-the-backlog/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-remove-finished-entries-and-the-tracking-fields-from-the-backlog/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-remove-finished-entries-and-the-tracking-fields-from-the-backlog/docs/BACKLOG.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-remove-finished-entries-and-the-tracking-fields-from-the-backlog/docs/PROPOSALS.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-remove-finished-entries-and-the-tracking-fields-from-the-backlog/docs/templates/backlog-entry.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-remove-finished-entries-and-the-tracking-fields-from-the-backlog/docs/templates/plan-summary.md

The change matches the brief. The kept entries, B11's "Shared with" removal, the B58 and B60 rewrites, the opening lines, both templates and `docs/PROPOSALS.md` are as the brief says. I found one defect, and it is minor.

I judged this from the diff and the files. I did not rerun the gate.

notes:
G1-1 [minor] ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-remove-finished-entries-and-the-tracking-fields-from-the-backlog/docs/BACKLOG.md:116 — Trigger: the brief keeps every other line of the kept entries byte for byte, so some kept lines still cite entries this change removes. Examples are B14 ("easier after B9's consolidation", line 116), B15 ("shared with B9", line 138), B58 ("shared with B17", line 724) and B59 ("B8", lines 740 and 744). Consequence: a reader of the backlog cannot find B8, B9 or B17, and reaches git history only if they know to look. Nothing fails. `check` passes and the brief's S2 search does not cover `docs/BACKLOG.md`. Evidence: code path, read in the file at the lines above. Origin: new in this work. It follows from the brief's removal list and its no-other-change rule. The brief and plan do not discuss it. — Reword each such reference to say the entry was removed (git history keeps it), or accept the references as they stand. This is outside the brief's text, so it is a call for the orchestrator.

## User decision

On note G1-1 of round 1, 2026-11-30. The file is `docs/BACKLOG.md`. Decision record: `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261130T141342Z-build-phase-8-one-sentence-for-removed-entry-numbers.md`.

Question: Now: wave 2's backlog clean-up removes the 26 finished entries, and 30 lines in the entries that stay still name five of them by number: 20 are source lines ending "read for B18", the other 10 name B8, B9, B17 and B29 (such as "Split from B8 on 2026-11-21" and "It is easier after B9's consolidation"). Nothing fails, and the file's new opening line already says "A done or closed entry is removed; git history keeps it." Suggested by the checker (a minor note): reword each such line to say the entry was removed, or leave them. Why I ask: the approved brief keeps every other line of a kept entry word for word and its test pins that, and the opening lines too, so any fix changes the plan's row and the brief. I recommend one sentence in the opening lines instead (my own suggestion, not the checker's): "A number with no entry in this file names a removed one." What should happen to these 30 lines?
Options: One sentence up top (Recommended) — The backlog's opening line gains "A number with no entry in this file names a removed one." The 30 lines stay word for word. The plan's row and the brief's test change by that sentence; a fresh builder adds it, then the gate and Codex's review as usual. About six subagent runs (wave 1's same path took seven). No known-issues line. | Reword all 30 lines — The checker's first suggestion: each line says the entry it names was removed. The plan's row and the brief's test change for all 30 lines, by the same path. Each later removal of a finished entry would need the same sweep of the entries that name it. | Leave them — The lines and the opening stay as built. Your answer closes the note, and it is listed as a known issue you accepted. That new line is not on main, so wave 4's known-issues sweep, whose test compares every kept line with main, needs its brief corrected (a writer and a recheck).
Answer: One sentence up top (Recommended)

Acted on as a change to approved documents: row 4 of the plan and the brief gain the sentence "A number with no entry in this file names a removed one." in the opening lines of the backlog, pinned by the `test` of the brief; the 30 lines stay word for word. Then send-back 1 of the change, to a fresh builder with G1-1 and the answer of the owner, and round 2.

## Round 2 (recheck)

- Checked: 30980916
- Send-backs: 1 of 2, revision: draft
- The fix: send-back 1, to a fresh builder with G1-1 and the answer of the owner (`## User decision` above), after the plan's row and the brief were changed (`f8cda998`; their rechecks: gate 12 on `phase-8/plan` and gate 3 on `phase-8/brief/remove-finished-entries-and-the-tracking-fields-from-the-backlog`, both pass) and the phase branch was merged into the worktree (`588fcb34`). One commit, `30980916`: the opening line of `docs/BACKLOG.md` gains "A number with no entry in this file names a removed one."
- Commands (orchestrator, in the worktree at `30980916`, all pass): the `test` of the brief as it now stands, whole; the five checks of the spec; `amc_check.py diff <brief> --base amc/d0001/phase-8 --repo <worktree>` (ok).
- The report of the builder: one commit, `30980916`, `unsettled: none`, no candidate issue. Fix evidence: G1-1, before `588fcb34`, the `test` of the brief run whole; before, exit 1 with `AssertionError: opening lines` (measured by the orchestrator at `4a21fa48`, the same files); after, exit 0. It said it decoded the `test` into a file `t.sh` in `~/Projects/amc-probes/` and removed that file afterwards.
- The recheck was given G1-1 word for word, the answer of the owner and the diff `git -C <worktree> diff 4a21fa48..HEAD -- <the four files of the brief>`, with the brief's bullet on the opening lines and the decision record as evidence.
- Disposition (orchestrator, 2026-11-30): pass. G1-1 is resolved by the fix the owner chose; the orchestrator read the diff too: one line of `docs/BACKLOG.md`, nothing else. Nothing is deferred or accepted. Lap 1 is next.

G1-1 [minor] resolved

The diff changes one line of `docs/BACKLOG.md` and nothing else. It appends " A number with no entry in this file names a removed one." after "A done or closed entry is removed; git history keeps it.", word for word as the owner decided. No kept entry's line is reworded. The diff on the two templates and `docs/PROPOSALS.md` is empty. The brief's `## Context` bullet and the decision record match the diff. I raise no new note.

pass
