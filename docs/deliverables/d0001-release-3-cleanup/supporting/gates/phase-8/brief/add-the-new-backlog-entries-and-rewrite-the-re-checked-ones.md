---
type: log
summary: Pre-review gate of phase-8/brief/add-the-new-backlog-entries-and-rewrite-the-re-checked-ones: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-30): no blocking note. G1-1 is minor, as the checker tagged it (the reply's point 2 calls it "G8-1"; its note line is G1-1), and is fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. Orchestrator evidence at HEAD: `common/templates/known-issues.md` holds no "names" (it gives the line's shape and says only the user's decision enters the list); `common/reference/stage-common.md:404` holds "that names its issue and where it is". The approved plan's "B44, B48, B53" point makes the same claim about the template, so the plan gets a RULE-16 small correction of that one phrase (a fresh writer, then the plan's own gate recheck), and the brief's line goes to a fresh writer as send-back 1. The owner is told in chat. The `read:` line holds every Must-read path. Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c` (both ok).

I found one minor note and no blocking ones.

I did not run the `test`, per the instructions. I read the draft's `test` string and judged each assertion against today's files.

Your three points:
1. **New entries.**
   - Ids, status `open`, priority `Later`, plan `none`, dates and areas match the plan's "New entries" point.
   - Every quote is in its cited file, whitespace collapsed. B65 to B68 are in intake `## Q22`'s Answer line, B69 is in Q20, and B70 is in the station-name decision record's Options and Answer.
   - The B68 label `typed answer` is consistent between the brief's text and its `test`. Existing entries use that label.
   - The `(Q20, gap G7)` Source is right. The tool splits Source at `; `, and B63 already uses the same form.
   - The `\\x27` escapes in the `test` decode correctly.
2. **Three rewritten "Now:" lines.** B48 and B53 match the plan's facts and what stage-common, the checker and the builder text say at HEAD. B44 has one wrong claim, in G8-1 below. Dropping the old `merge.md:58-60` sentence from B53 is a reading the plan leaves open, so I did not note it.
3. **Base.** The brief compares against `git merge-base amc/d0001/phase-8 HEAD`, which is its own base on the phase branch after wave 2. It does not use `git diff HEAD` or `git status`. Row 4's other edits, such as the dropped Touches sections, are in the base, so the `rest` comparison holds.

Other checks:
- **Extra checks 1 and 2.** The wave, title and `files` match the plan's row. Nothing is created by both wave-3 briefs: this brief makes `B65` to `B70`, and the other makes the handoff file.
- **Counts and context.** `docs/BACKLOG.md:2019` is B64's heading, 64 entries today, and 38 less 26 plus 6 gives 44. The `test` ends with the leftover count and does not remove the probe folder.
- **Section headings and paths.** Every section heading and path the new text cites exists at HEAD. Examples are stage-common's "Asking the user", "Known issues" and "Pre-review gate", session.md's "Asking the user", merge.md's "Approval", `closeout.md` and `_owner_answer`. The brief's `.st` at `progress.html:96` and the `test_host_layer.py` reads at 128, 142 and 258 are also right.
- **Later rows.** No later row of the plan makes any text this brief writes false.

notes:
G1-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-8/wave-3/add-the-new-backlog-entries-and-rewrite-the-re-checked-ones.md:64 — The B44 "Now:" text says `common/templates/known-issues.md` says a record "names" its issue and place. At HEAD that template does not say it. It gives only the line shape (`decision: <the decision record's path>`) and the rule that only the user's decision enters the list, and `grep -n 'names' common/templates/known-issues.md` finds nothing. Only `common/reference/stage-common.md` → "Known issues" says the record "names its issue and where it is". The builder would write a wrong fact into `docs/BACKLOG.md`. Evidence: `code path`, a grep of the template. Origin: new in this work; the plan's "B44" fact has the same error and the writer repeated it. Change the line so only `stage-common.md` → "Known issues" is said to ask that a record name its issue and place. It should add that `common/templates/known-issues.md` gives the line's shape and says nothing about the record. `amc_check.py` `issue_provenance` (`mentions`) still wants each part word for word, and the `test`'s B44 substrings still hold.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-3/add-the-new-backlog-entries-and-rewrite-the-re-checked-ones.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-3/write-codex-handoff-1.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/docs/supporting/temp/briefs-task-20261130T105939Z-1/checker-common.md, ~/Projects/amc/docs/BACKLOG.md (parts), ~/Projects/amc/docs/templates/backlog-entry.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (parts), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261130T103705Z-plan-phase-8-station-name-later-backlog-entry.md

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-30): pass; G1-1 is resolved and no new note is raised (the reply lists the resolved note under `notes:` and ends there). Commands before the checker: `frontmatter` ok, `caps` ok; the `test` value, unchanged by the fix, decodes with `json.loads` and parses with `bash -n -c`. Diff: `git diff 6541982a -- <the brief>`, one line. The plan's own B44 fact got the same correction (its gate round 10).

I read the diff, the template, the `stage-common.md` grep and plan lines 60-64. G1-1 is settled. The B44 "Now:" line now credits "names its issue and place" only to `stage-common.md` → "Known issues". It says the template "gives the line's shape and says nothing about the record". Both statements match the template and `stage-common.md` line 404. The plan's B44 bullet carries the same wording. The `test`'s B44 substrings (`issue_provenance`, `mentions`, `word for word`, `unprompted`) are all still in the line. The diff changed only that line, so I raise no new note.

notes:
G1-1 [minor] resolved
