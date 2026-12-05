---
type: log
summary: Pre-review gate of phase-7/wave-1/add-the-barrier-backlog-entries: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: d7e8a1c5
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `d7e8a1c5`, all pass): the brief's `test`, run without its last step (`rm -rf $P`, which removes the test's own probe folder `~/Projects/amc-probes/add-the-barrier-backlog-entries`); the spec's five checks; `amc_check.py diff <brief> --base amc/d0001/phase-7 --repo <worktree>` (ok). Why the last step was left out: Claude Code's built-in removal check refused the session's command twice, because it cannot inspect an `rm` inside a script the command passes on. Every check in the `test` ran and its exit status was kept; the probe folder is left for the owner to remove. The builder ran the `test` whole, removal included, and reported pass, with `unsettled: none` and no candidate issue.
- Disposition (orchestrator, 2026-11-29): complete. The reply's `read:` line holds every path of the task's `Must read:`. G1-1 and G1-2 (both minor) are open, and the session checked both against the plan: row 6 adds to `stages/plan.md` → "Draft" the bullet "for each name, file or section a row deletes or renames, it searches the project (`git grep`) and puts every file that names it in that row's files" (`phase-7/plan.md` → `## Waves`, row 6), and row 7 adds to `amc-checker.md` → "full" a note on "a lint suppression" the diff adds (row 7), so each entry's "Today" bullet is false once wave 3 merges. The bullets' wording is the brief's own (`phase-7/wave-1/add-the-barrier-backlog-entries.md` → `## Context`, the B63 and B64 points), not the plan's: the plan's row 3 fixes "the gap's \"Proposed\" text and its sentence's row" and no "Today" text. By the owner's standing answer (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`) both are fixed now, not deferred: first a RULE-16 small correction to the brief's two "Today" bullets, by a fresh writer, rechecked in the brief's own gate; then send-back 1 of 2 to a fresh builder with G1-1 and G1-2 word for word, after the phase branch is merged into the brief's branch; round 2 rechecks the fix.

I found two minor notes, no blockers. The diff matches the brief: B63 and B64 are appended after B62 with the fields, titles, Your words quote, Touches and required Today/Proposed bullets the brief names, and no other line changes. I did not read the backlog-entry template or the plugin glossaries; the entries needed neither, since the gate's `check` passed.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-add-the-barrier-backlog-entries/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-1/add-the-barrier-backlog-entries.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-add-the-barrier-backlog-entries/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-add-the-barrier-backlog-entries/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-add-the-barrier-backlog-entries/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-add-the-barrier-backlog-entries/docs/BACKLOG.md

notes:
G1-1 [minor] docs/BACKLOG.md:2009 — Trigger: phase 7's row 6 merges. Consequence: B63's "Today `stages/plan.md` → "Draft" searches for tests ... not for files that name what a row deletes or renames" is then false. Row 6 adds exactly that search to "Draft" (plan.md Wave 3 row 6, "for each name, file or section a row deletes or renames, it searches the project"). A reader of the entry then sees a stale "Today" next to the later "Its sentence is built in phase `procedures`" line, so the entry contradicts the repo it describes. Evidence: code path, plan.md row 6 against this bullet. Origin: new in this work, and the brief's wording fixes the text. What to change: reword the bullet to say what stays true after row 6, for example "`common/scripts/amc_check.py` `cmd_diff` checks paths against `files` only; `stages/plan.md` → "Draft" asks (from phase `procedures`) for the files that name what a row deletes or renames, and nothing checks that it did". The brief's `test` still needs the bullet to start `- Today` and hold `cmd_diff`.
G1-2 [minor] docs/BACKLOG.md:2035 — Trigger: phase 7's row 7 merges. Consequence: B64's "Today the checker notes weakened or skipped tests, not lint suppressions" becomes false, because row 7 adds to `amc-checker.md` → "full" the note "a lint suppression the diff adds whose reason neither the brief nor the builder's `suppression:` lines ... give". The entry then misstates what the checker does. Evidence: code path, plan.md row 7 against this bullet. Origin: new in this work, and the brief's wording fixes the text. What to change: reword so "Today" holds after the phase, for example "the checker (from phase `procedures`) notes an added suppression it finds in the diff, but nothing lists them for it, and `cmd_diff` checks paths only". The `test` still needs the bullet to start `- Today` and hold `cmd_diff`.

## Round 2 (recheck)

- Checked: 719f8cbd
- Send-backs: 1 of 2, revision: draft
- Before the fix: the brief's two "Today" bullets were corrected (`1b7f37f1`, `build phase 7: RULE-16 correction: …`; the brief's own gate, `supporting/gates/phase-7/brief/add-the-barrier-backlog-entries.md` → `## Round 3 (recheck)`, both notes resolved there), and the phase branch was merged into the brief's branch (`5461c742`). A fresh builder then rewrote the two bullets of `docs/BACKLOG.md` to the corrected brief's wording (`719f8cbd`).
- Commands (orchestrator, in the worktree at `719f8cbd`, all pass): the brief's `test`, run without its last step (the removal of its own probe folder, as in round 1); the spec's five checks; `amc_check.py diff <brief> --base amc/d0001/phase-7 --repo <worktree>` (ok).
- The fix builder's report, kept here: it ran the three suites, the plugin validation, the backlog check and the per-entry "Today" greps as separate commands, not the brief's chained `test` whole, and ran no before-revision probe of the old text; `unsettled: none`, no candidate issue. The gate's own run of the `test` above covers the chain.
- Disposition (orchestrator, 2026-11-29): pass. G1-1 and G1-2 are resolved and no new note is raised. Lap 1 is next.

I checked both bullets against the corrected brief (the B63 and B64 "Today" lines) and against rows 6 and 7 of the plan (plan.md lines 222 and 245).

- Both bullets now match the brief word for word, and each still starts `- Today` and holds `cmd_diff`.
- B63's bullet says the plan asks for the files "from phase `procedures`, as a sentence". Row 6 adds that sentence, so it holds after wave 3.
- B64's bullet says the checker notes an added suppression whose reason neither the brief nor the `suppression:` lines give, "from phase `procedures`". Row 7 adds that wording, so it holds after wave 3.
- Both bullets also say nothing lists or checks these automatically, which stays true because only `cmd_diff` checks paths.
- The diff changed only those two lines, and I found no new note.

pass
