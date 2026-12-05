---
type: log
summary: Pre-review gate of phase-1/wave-5/clean-this-deliverables-records-and-check-the-whole-repo: each round's checker notes, word for word.
---

## Round 1 (full, incomplete)

- Checked: efb379d1
- Send-backs: 0 of 2, revision: draft
- Missing: docs/GLOSSARY.md, docs/deliverables/d0002-release-4-open-source/phase-1/plan.md (the parts the brief cites), tools/leak_check.py
- Commands before the checker, in the worktree: the brief's `test` (whole), the spec's five `checks` and `amc_check.py diff`, all exit 0. A send-back before this round (the `test` exited 1 at `06f977eb` on 4 example paths) went to a fresh builder after the owner's change to the brief (`supporting/decisions/20261202T200815Z-build-phase-1-four-example-path-hand-edits.md`).
- Recorded through the leak check's rewrite and the brief's leftover fix, run on this record alone: the reply quoted a project name inside a compound and part of another name; each is replaced as this phase replaces names in every record.

No notes. I checked the diff against the brief, including the second decision record, and found nothing that fails it.

I read the diff, the touched files' changed hunks, the brief and the hand-edit decision record in full. I did not read the plan sections, `tools/leak_check.py` or `docs/GLOSSARY.md` for this check, and I read the other touched files only through their diff hunks (see the `read:` line).

- **Scope:** Every changed path is under `docs/deliverables/d0002-release-4-open-source/supporting/` or is `docs/supporting/amc-notes.md`, all inside the brief's `files`. The diff names no other folder, and the brief's own text is unchanged in this change. The decision record and C17 entry also in `06f977eb..efb379d1` came from the phase-branch merge, not from this work.
- **Never-flag word:** It is replaced by its label in the decision records on the private list and the path form, in `gates/spec/risks.md`, and in the gate and review records that quote those. Each swap keeps its sentence readable, including inside code spans and quoted lists.
- **Name leftovers and cut-off pieces:**
  - **Two-word names:** left-over second words are gone. For example, a name that read "label + sky" is now the label alone.
  - **Compound tails:** `project-a` and `project-a` collapse to the label, and a label followed by a second project's `(-word)` becomes both labels.
  - **Cut-off pieces:** the four in the wave-4 d0001 gate record now read as the user placeholder or the project label.
  - **Side effects:** A few records that describe those swaps now read as "X became X". That follows from the brief's rules and does not break a link or code span, so I raised no note.
- **Hand edits:**
  - **Count:** exactly 4 lines, at the places the decision allows.
  - **Wave-2 gate record, line 28:** the placeholder path followed by a full stop is now the placeholder path followed by the words "a full stop", inside the existing code span.
  - **Review laps:** `lap-1.md` lines 52 and 60 and `lap-2.md` line 47 each now carry `/home/<name>.` in place of the synthetic user's home folder. Nothing else on those lines changed.
- **Personal data:** Changed lines show no email, no home path and no user name. Each home path became `~`, or `user` inside the `-home-user-` path form.

read: diff, docs/deliverables/d0002-release-4-open-source/phase-1/wave-5/clean-this-deliverables-records-and-check-the-whole-repo.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T200815Z-build-phase-1-four-example-path-hand-edits.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232058Z-spec-leak-check-private-list.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T233339Z-spec-candidate-c1-path-form.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T092856Z-briefs-phase-1-name-matching-ignores-case.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/add-the-leak-checks-rewrite-mode.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/add-the-rewrites-labels-file-and-link-check.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/build-the-leak-check.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-codex-plugin-records.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-codex-review-and-feedback-records.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-d0001-records.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-four-claude-edition-lines.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-other-supporting-records-and-the-backlog.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-this-deliverables-records-and-check-the-whole-repo.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/plan.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/wave-4/clean-the-d0001-records.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/spec.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/spec/risks.md, docs/deliverables/d0002-release-4-open-source/supporting/intake.md, docs/deliverables/d0002-release-4-open-source/supporting/reviews/phase-1/wave-2/add-the-leak-checks-rewrite-mode/lap-1.md, docs/deliverables/d0002-release-4-open-source/supporting/reviews/phase-1/wave-2/add-the-leak-checks-rewrite-mode/lap-2.md, docs/deliverables/d0002-release-4-open-source/supporting/reviews/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog/lap-1.md, docs/deliverables/d0002-release-4-open-source/supporting/reviews/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog/lap-2.md, docs/supporting/amc-notes.md, docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md

pass

## Round 2 (full)

- Checked: efb379d1
- Send-backs: 0 of 2, revision: draft
- Commands before the checker, in the worktree: as round 1, unchanged at `efb379d1`, all exit 0. Round 1's notes given to settle first: none.
- Recorded with one edit: the reply's quote of the placeholder home path followed directly by a full stop (line below, in the 4 hand edits' bullet) is written as the owner chose for the same text in `supporting/decisions/20261202T200815Z-build-phase-1-four-example-path-hand-edits.md`, so the leak check does not flag this record.

No notes. I checked every changed hunk, but I read the touched record files only through the diff (every changed hunk, word-level). I did not read each of them whole, and the gate's `read:` check may count that as incomplete.

Findings (no names quoted):
- The change touches 25 files, all under the brief's `files`: the deliverable's `supporting/` folder and `docs/supporting/amc-notes.md`. Nothing is under `phase-1/`, `docs/BACKLOG.md`, d0001, or the Codex folder.
- Commit `efb379d1` changes exactly the 4 allowed lines:
  - `gates/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md:28`: `/home/user` followed by a full stop became `/home/user` followed by the words "a full stop". The sentence still reads correctly.
  - `reviews/phase-1/wave-2/add-the-leak-checks-rewrite-mode/lap-1.md:52` and `:60`, and `lap-2.md:47`: the synthetic home folder followed by `.` became `/home/<name>.`.
- Rewrite swaps: the home path in `read:` lines became `~`, and the transcript-folder form in `docs/supporting/amc-notes.md:35` became its `-home-user-` form. Project names became their labels, and `(-<word>)` became both labels in the two review laps for the other supporting records (`lap-1.md:50` and `:56`, `lap-2.md:45`). Code spans and links are intact. I found no swap that hit a word that only looked like a name.
- The never-flag word is replaced by its label in `decisions/20261201T232058Z-spec-leak-check-private-list.md`, `decisions/20261201T233339Z-spec-candidate-c1-path-form.md`, `gates/spec/risks.md`, and also in `decisions/20261202T092856Z-briefs-phase-1-name-matching-ignores-case.md`. That fourth file is one more than the brief's "3 files at the plan's measure", but the whole-word, case-ignored rule covers it and the end count is 0.
- Leftovers and cut-off pieces:
  - `gates/phase-1/wave-4/clean-the-d0001-records.md:18`, `:23`, `:29`, `:47`, `:50`, `:58`: the two-word leftovers and the cut-off pieces (class d) are fixed.
  - `gates/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md:24` and `:29` (two-word leftovers): fixed.
  - `intake.md:40` and `:17` (a label joined to a compound name): fixed.
- Some quoted review text now reads as a no-op, for example "swap label to label", "Replace X with X" (the two review laps at the lines above) and the swap-list lines in the wave-4 gate records. This is a direct consequence of the brief's mandated swaps. The brief allows hand edits only on the 4 lines, so I raise no note.
- No home path, email, user name or other project name is left in the changed lines. The two synthetic example paths use the allowed placeholders.

read: docs/deliverables/d0002-release-4-open-source/phase-1/wave-5/clean-this-deliverables-records-and-check-the-whole-repo.md, docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, tools/leak_check.py, docs/GLOSSARY.md, diff, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232058Z-spec-leak-check-private-list.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T233339Z-spec-candidate-c1-path-form.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T092856Z-briefs-phase-1-name-matching-ignores-case.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/add-the-leak-checks-rewrite-mode.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/add-the-rewrites-labels-file-and-link-check.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/build-the-leak-check.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-codex-plugin-records.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-codex-review-and-feedback-records.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-d0001-records.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-four-claude-edition-lines.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-other-supporting-records-and-the-backlog.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-this-deliverables-records-and-check-the-whole-repo.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/plan.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/wave-4/clean-the-d0001-records.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/spec.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/spec/risks.md, docs/deliverables/d0002-release-4-open-source/supporting/intake.md, docs/deliverables/d0002-release-4-open-source/supporting/reviews/phase-1/wave-2/add-the-leak-checks-rewrite-mode/lap-1.md, docs/deliverables/d0002-release-4-open-source/supporting/reviews/phase-1/wave-2/add-the-leak-checks-rewrite-mode/lap-2.md, docs/deliverables/d0002-release-4-open-source/supporting/reviews/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog/lap-1.md, docs/deliverables/d0002-release-4-open-source/supporting/reviews/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog/lap-2.md, docs/supporting/amc-notes.md

pass

## Round 3 (recheck)

- Checked: 33b9fd0d
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker, in the worktree at `33b9fd0d`: the brief's `test` (whole), the spec's five `checks` and `amc_check.py diff`, all exit 0. Open items given: L1-1 (lap 1); no gate notes open. Diff `git diff efb379d1..HEAD -- <the brief's files>`; the fix is `33b9fd0d`.

L1-1: resolved. Line 8 of the name-matching decision record now reads `it becomes "<label>".` The name's tail word is gone, the sentence still reads, and commit 33b9fd0d changes only that one line in that one file.

No new notes. I searched the brief's `files` folders for `<label>` (case-ignored) and judged each hit by its context. None keeps a name's tail word after the placeholder:
- Every other hit is a template placeholder (`<name> <label>`, `<label>: <n>`, `<repo path> (<label>)`).
- The hit at gates/phase-1/wave-4/clean-the-codex-review-and-feedback-records.md:44 is `<label>` followed by `/project-t`. It quotes a joined line, and `project-t` is a plain word the decision deliberately leaves unreplaced, so it is not a name's tail.
- The hit at gates/phase-1/wave-4/clean-the-codex-plugin-records.md:19 is `-home-user-Projects-<label>-`, which is the transcript-folder form and not a name tail.

read: diff, decisions/20261202T092856Z-briefs-phase-1-name-matching-ignores-case.md (line 8, via diff)

pass
