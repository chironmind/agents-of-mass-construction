---
type: log
summary: Pre-review gate of phase-1/wave-3/add-the-rewrites-labels-file-and-link-check: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: ae66217b
- Send-backs: 0 of 2, revision: draft
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's five `checks` and `amc_check.py diff` against `amc/d0002/phase-1`, all ok. Questions given: the builder's `unsettled:` line (sort order of the labels), and candidate C14.

Both builder items settle without a note.

1. `unsettled:` line (sort order): it follows the plan and brief, so it is not a note.
   - The plan says "`sorted()` order of the run-time names". `run_time_names` keeps those names in lower case, and `missing_labels` sorts the lower-case keys.
   - Brief 2's hand-written `LABELS` (`example-forge`, `exf`, `lantern`) uses the same order.
   - Brief 3's own smoke test (`Lantern`, `Zeta`, `Yak`) gives the same result either way.
   - The new labels-file test pins the lower-case order, with a comment saying so.

2. Candidate C14 (percent-encoded or titled link targets): outside this brief's scope, so put it to the owner. It is not a note.
   - The brief defines a target only as `](t)`, with `t` read up to the closing `)` and its listed exclusions. `LINK` in `tools/leak_check.py` matches that.
   - A titled link such as `](a.md "t")` is cut at the space to `a.md` and still resolves. Only `](a%20b.md)` would be miscounted.
   - The brief names no handling for either form, so adding one here would invent behaviour.
   - The session's reach check found no such link in the tracked `.md` files.

My own checks found nothing else:
- The labels step, the lock, the `os.link` / `os.replace` split, the label form and the `always <name> <folder>` sharing follow the brief.
- The `labels:` and `links:` line formats follow the brief.
- The `<path>:<line>: broken link` lines name no target.
- A refused rewrite writes nothing to tracked files.
- The three required tests are present. The old no-label test and its exit-2 code are removed.
- `read_labels`'s new return shape has no other caller, and `tools/test_leak_check.py` is untouched.

read: ~/Projects/amc/.git/amc-worktrees/d0002/phase-1-add-the-rewrites-labels-file-and-link-check/docs/deliverables/d0002-release-4-open-source/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md, ~/Projects/amc/.git/amc-worktrees/d0002/phase-1-add-the-rewrites-labels-file-and-link-check/docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, ~/Projects/amc/.git/amc-worktrees/d0002/phase-1-add-the-rewrites-labels-file-and-link-check/docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md, ~/Projects/amc/.git/amc-worktrees/d0002/phase-1-add-the-rewrites-labels-file-and-link-check/docs/deliverables/d0002-release-4-open-source/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md, ~/Projects/amc/.git/amc-worktrees/d0002/phase-1-add-the-rewrites-labels-file-and-link-check/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0002/phase-1-add-the-rewrites-labels-file-and-link-check/tools/leak_check.py, ~/Projects/amc/.git/amc-worktrees/d0002/phase-1-add-the-rewrites-labels-file-and-link-check/tools/test_leak_rewrite.py

pass

## Round 2 (recheck)

- Checked: c56dfc8f
- Send-backs: 0 of 2, revision: fix of lap 1
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's five `checks` and `amc_check.py diff` against `amc/d0002/phase-1`, all ok. Notes given: review lap 1's L1-1 and L1-2, word for word; diff `git diff ae66217b..HEAD -- tools/leak_check.py tools/test_leak_check.py tools/test_leak_rewrite.py`.

L1-1 [blocking] resolved. In check_links, after.gone now drops only former folders for which Tree.holds_untracked is true (a disk entry that is neither a tracked file nor a folder over one). A folder held only by tracked files has no such entry, so it still counts as gone after its renames. A folder absent from disk walks nothing and stays gone. The new test Runs.test_a_link_to_a_folder_an_untracked_file_keeps_still_resolves pins the Lantern case: exit 0, links(1, 1), cache.bin still on disk. The diff did not touch the check that refuses a link to an untracked file whose link text is rewritten, so that case still exits 1. The brief's three required tests are not in the diff and are unchanged.

L1-2 [minor] resolved. missing_labels now allocates with sorted(missing, key=missing.get), which is sorted() order of the original names, and keeps lowercase keys for lookup. The new expectation (EXF project-a, Lantern project-b, example-forge project-c) matches that order. The 'always <name> <folder>' sharing is unchanged: a shared name still takes its folder's label through given[folder.lower()]. Labels already in the file are untouched and new ones start from next_label(labels), so a label never changes and a gap is not filled. The returned lines are now sorted(added.values()), which orders them by name.

No new notes. This was a code-path check of the diff only; I did not rerun anything.

pass

## Round 3 (recheck)

- Checked: dcc467a9
- Send-backs: 0 of 2, revision: minor fix of lap 2
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's five `checks` and `amc_check.py diff` against `amc/d0002/phase-1`, all ok. Notes given: review lap 2's L2-1, word for word; diff `git diff c56dfc8f..HEAD -- tools/leak_check.py tools/test_leak_check.py tools/test_leak_rewrite.py`.

L2-1 [minor] resolved. tools/leak_check.py missing_labels (lines ~293-312) now processes own names and shared aliases together in sorted original-name order, labelling an alias's folder on demand. Traced the note's case: EXF first, folder example-forge gets project-a, EXF project-a; Lantern project-b; example-forge skipped as already given. Result matches the changed test: EXF project-a, Lantern project-b, example-forge project-a.

Boundary evidence checked, all holds:
- Lap 1 L1-2 order is kept: lower-case keys, sorted by original name, output sorted(added.values()).
- given starts as a copy of labels and only absent names are processed, with number starting at next_label(labels) and bumped only on allocation. So existing labels are never changed or reused, and gaps are not filled.
- Counts stay right: an on-demand folder is added once under its lower-case key, and is skipped later if it is also an own name. The test's 'labels: 3 names, 3 added' is correct.
- The changed test keeps every line-43 check: exact written content in sorted order, second run byte-identical with k 0, Quarry appended with the next label (now project-c), and 'always QF Quarry' given Quarry's label. Only the shared-folder case was added, and no assertion was dropped or weakened.

No new notes. I did not rerun tests.

read: diff

pass
