---
type: log
summary: Pre-review gate of phase-8/brief/remove-finished-entries-and-the-tracking-fields-from-the-backlog: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-30): no blocking note. G1-1 is minor, as the checker tagged it, and is fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. It goes to a fresh writer as send-back 1, the first way the checker gives: the full S1 and S2 searches become the `test`'s last steps, as the plan's "Checks" point words it; this brief is the last row S1 and S2 name, so at its end both return only the lines the plan keeps. No severity is changed. The `read:` line holds every Must-read path. Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c` (both ok).

read: ~/Projects/amc/docs/supporting/temp/briefs-task-20261130T105939Z-1/checker-common.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-2/remove-finished-entries-and-the-tracking-fields-from-the-backlog.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

Checks that came out clean:
- Frontmatter: `wave`, title and `files` match the plan's row. The brief is alone in wave 2, and its one new name is a script outside the repo.
- The 26 entries to remove match the plan's "Finished entries" id by id: B1-B10, B17, B18, B20-B29, B32, B34, B37 and B38, with B28 included by O1. The 38 kept ids are the 64 at HEAD less those 26. The `test` asserts `64`, `26`, `38` and the exact kept list.
- Counts and lines at HEAD match: 2043 lines, 64 `## B` headings and 192 tracking matches. B58's old sentence is on `:1836` and B60's line on `:1911`. B11's "Shared with" line is on `:473`. The old text sits on `:3`, `:13` and `:16`. The base-to-HEAD diff of the four files is empty.
- In every kept entry `### Touches` is the last subsection and appears once. Outside the tracking fields, S1 hits only in B11 (removed by the brief), B58, B60 and B61, so the `test`'s S1 assertion holds.
- The template and `docs/PROPOSALS.md` line numbers match. `backlog-entry.md` has the Touches rules on `:11-16`, Approved at and Commits on `:29-30`, "Shared with" on `:39` and `### Touches` on `:44-50`. `plan-summary.md` has "touches" on `:24` and "Shared with" on `:31-32`. `docs/PROPOSALS.md` has `B10` only on `:10`.
- The reworded sentences name no entry count, no new id, and no B44, B48 or B53, so they stay true after wave 3's row.
- S2 hits outside the brief's files are only `CLAUDE.md` and `docs/GLOSSARY.md` (wave 1 fixes both) and KI's B37 and B38 lines (the plan keeps them).
- The `test` cannot pass on the base tree, because its id, text and tracking assertions all fail there.
- Readings 1-6 are consistent with the plan, or the plan is silent and the builder can act on them.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-2/remove-finished-entries-and-the-tracking-fields-from-the-backlog.md:10 — The plan's "Checks" point says the `test` ends with the brief's leftover check. The `test` ends only with S1 and S2 over `docs/templates` and `docs/PROPOSALS.md`. The full S1 and S2 over `common claude tools codex AGENTS.md CLAUDE.md docs/GLOSSARY.md docs/BACKLOG.md` and `docs/KNOWN-ISSUES.md` are in "Last step" (`:47-50`), run "after the test passes", and are not part of the `test`. Consequence: the gate does not run the wider leftover search. The builder can still act, because that section names what to run and sends hits outside the files to `unsettled:`. Evidence: code path, the `test` string against "Last step". Origin: new in this work. — Either move the full S1 and S2 searches into the `test`'s final `&&` steps, or keep the split and state it as a reading in the brief.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-30): pass; G1-1 is resolved and no new note is raised. Commands before the checker: `frontmatter` ok, `caps` ok; the `test` value decodes with `json.loads` and parses with `bash -n -c`, and its last two steps are the full S1 and S2 searches. Diff: `git diff 0c16450b -- <the brief>`. The fix writer's own report, kept here: it ran each new step on today's tree (S1 leaves 68 hits after the filter, S2 leaves 3, so both fail before the build) and did not run them against a finished tree; the checker ran both searches too and found the kept lines filtered.

I ran the diff command and the two new `git grep` steps. Both new steps filter the kept lines correctly, and both return nothing once the work is done.

- **S1 step:** the filter keeps `AGENTS.md:67` ("manages the drift between") and the `docs/GLOSSARY.md` rows "in step", "section tracking" and "Touches check". Today the unfiltered hits that remain are in `AGENTS.md` (21), `CLAUDE.md` (1), `docs/templates` (6) and `tools/` (40). The `AGENTS.md`, `CLAUDE.md` and `tools/` hits are wave 1's to clear, and the template hits are this brief's.
- **S2 step:** three hits remain today: `CLAUDE.md:24` (B38), `docs/GLOSSARY.md:16` and `docs/PROPOSALS.md:10`. The first two are wave 1's, and `PROPOSALS.md` is this brief's own edit. The KI lines 114 and 116 (B37 and B38) are filtered, as the plan says.
- **Files left out:** `docs/BACKLOG.md` is covered by the python S1 assertion. The plan's S1 set does not name `docs/KNOWN-ISSUES.md`, and the brief's S1 step also leaves it out. `tools/` is out of S2, as in the plan.

G1-1 is settled. The `test` now ends with the full S1 and S2 searches, and the "Last step" text matches it.

G1-1 [minor] resolved

pass

## Round 3 (recheck)

- Checked: this commit (the change itself is `f8cda998`)
- Send-backs: 0 of 2, revision: user's edits
- The revision: a change to the approved brief that the owner approved on 2026-11-30, made in the build stage by a fresh writer (`f8cda998`, 49 of 150 lines): the opening lines of the backlog gain a second sentence, "A number with no entry in this file names a removed one.", in `## Context` and in the expected opening lines of the `test`, on checker note G1-1 of the gate of the built change; the kept lines that name a removed entry stay byte for byte. Question and answer word for word: `supporting/decisions/20261130T141342Z-build-phase-8-one-sentence-for-removed-entry-numbers.md`.
- Commands (orchestrator, all pass): `frontmatter` on the brief, `caps` on the deliverable; the spec names no `doc_checks`. The writers stray check passed. Measured by the orchestrator: decoded with `json.loads`, the old `test` and the new one differ by one insertion, the sentence; the new `test`, run whole in the worktree on the change as built (`4a21fa48`), exits 1 with `AssertionError: opening lines`.
- The recheck was given G1-1 word for word, the answer of the owner and the diff `git diff a7feb633..HEAD -- <the brief>`, with the decision record, the plan's Wave 2 section and the backlog's opening lines as built as evidence.
- Disposition (orchestrator, 2026-11-30): pass, no note. The orchestrator read the diff too. Nothing is deferred or accepted. Next: the phase branch merged into the worktree, then send-back 1 of the change to a fresh builder.

I read the diff, the decision record, the plan's Wave 2 section and the backlog's opening lines. Findings:
- The diff changes only the opening-lines bullet in `## Context` and the `test`'s `eh=` replacement string. The `status: draft` to `approved` change is the briefs stage's, as you said.
- The sentence "A number with no entry in this file names a removed one." matches the decision record word for word. It sits after "A done or closed entry is removed; git history keeps it." in both the bullet and the `test`.
- The bullet says the kept lines naming removed entries stay byte for byte, and it cites the decision record. The 20 and 10 line counts match the record.
- The plan row (lines 236-239) gives the same two sentences in the same order and cites the same record.
- The backlog's line 15 as built ends at "git history keeps it.", so the `test` fails until the builder adds the sentence.
- I found nothing that goes wrong after the later rows merge. Wave 3 adds B65 to B70 and removes none, so a number with no entry in the file is always a removed one.

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261130T141342Z-build-phase-8-one-sentence-for-removed-entry-numbers.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md (### Wave 2 only), ~/Projects/amc/.git/amc-worktrees/d0001/phase-8-remove-finished-entries-and-the-tracking-fields-from-the-backlog/docs/BACKLOG.md (lines 1-16)

pass
