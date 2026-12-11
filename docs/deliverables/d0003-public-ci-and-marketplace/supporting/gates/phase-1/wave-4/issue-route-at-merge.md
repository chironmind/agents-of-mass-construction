---
type: log
summary: "Pre-review gate of phase-1/wave-4/issue-route-at-merge: each round's checker notes, word for word."
---

## Round 1 (full)

- Checked: 3fe18a3
- Send-backs: 0 of 2, revision: draft
- Commands before the checker, in the worktree: the brief's `test`, the spec's six `checks` and `amc_check.py diff` against `amc/d0003/phase-1`, all ok; suites ran with `TMPDIR` set to a `temp` folder inside the worktree (git-ignored). The brief's leftover check has no name to search for: the brief removes and renames none (its `## New names` lists only added ones).

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/issue-route-at-merge.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, .git/amc-worktrees/d0003/phase-1-issue-route-at-merge/common/reference/stage-common.md, .git/amc-worktrees/d0003/phase-1-issue-route-at-merge/AGENTS.md, docs/GLOSSARY.md, diff, .git/amc-worktrees/d0003/phase-1-issue-route-at-merge/common/reference/stages/merge.md, .git/amc-worktrees/d0003/phase-1-issue-route-at-merge/common/tests/test_common_layer.py

notes:
G1-1 [minor] common/reference/stages/merge.md:114 — The "Merge" section never points back to the issue route's "After "Merge"" filing steps, which sit only in "## Issue route". The merge can be acted on in a fresh context (`<host>` → "Approval"). That agent follows "Merge" and then "Finishing", which says "The phase is complete once its closeout is on main". It can finish without filing the drafts, recording URLs, making the commit on main or rerunning `checks`. Evidence: code path, the "Merge" text as read. Origin: new in this work; the brief names "Approval" as the only other place to edit. — Add one sentence to "Merge", or a pointer after "The phase is complete…", saying that for a project with drafted issues the "Issue route" steps after "Merge" run before "Finishing". Keep the strings the brief's test requires, and keep any new reference to a heading that exists.

## Round 2 (recheck)

- Checked: 98263d2
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker, in the worktree: the brief's `test`, the spec's six `checks` and `amc_check.py diff` against `amc/d0003/phase-1`, all ok. Diff: `git -C .git/amc-worktrees/d0003/phase-1-issue-route-at-merge diff 3fe18a3..HEAD -- common/reference/stages/merge.md common/tests/test_common_layer.py`.

G1-1 [minor] resolved. The diff adds a sentence to "Merge" saying that, for a project with drafted issues, the "Issue route" steps after "Merge" run before "Finishing". It places the sentence before "Go to "Finishing"". The headings "Issue route", "Merge" and "Finishing" were checked and all three exist in the section list. The new test test_merge_section_points_to_the_route_steps_after_merge checks the sentence's wording and that it comes before "Go to "Finishing"". I found no new notes.

pass
