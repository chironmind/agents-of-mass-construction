---
type: log
summary: Pre-review gate of phase-8/brief/delete-the-record-code-outside-codexs-folders: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-30): pass; no note, and the `read:` line holds every Must-read path. Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c` (both ok).

read: ~/Projects/amc/docs/supporting/temp/briefs-task-20261130T105939Z-1/checker-common.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-1/delete-the-record-code-outside-codexs-folders.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-1/cut-the-backlog-tool-to-check-and-list.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-1/point-the-guides-at-the-cut-backlog-tool.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-1/say-blocking-finding-where-a-review-laps-findings-are-meant.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

I found no defects in the draft, so there are no notes.

- **Plan match:** `wave`, title and `files` match the plan's row. The task is the plan's one `git rm` command, and the refusal is reported in `unsettled:` as the owner was told.
- **Counts at HEAD:** 225 files in total, 3 under `v1.2-build/run1-usage/` (`claude_usage.py`, `codex_usage.py`, `orch_tools.py`), and 222 in Codex's five folders (115, 24, 4, 77, 2).
- **Other `## Context` claims:**
  - The `git grep` for `v1.2-build` and for `supporting/...py` finds nothing in the live files, and no test reads record code.
  - The decision record `20261130T102616Z-plan-phase-8-record-code-split-by-who-wrote-it.md` exists.
- **`test` fails today, as it should:** the diff against the base is empty, not 3, and the `.py` count is 225, not 222. The first part runs the spec's five checks, which pass before and after by design.
- **`test` after the task:** the 3 deleted paths are compared with the base's `.py` files under `v1.2-build`. The remaining 222 must all sit under Codex's five folders.
  - It compares against `git merge-base amc/d0001/phase-8 HEAD`, not `git diff HEAD`.
  - It writes only under `$HOME/Projects/amc-probes/<slug>/` and does not remove it.
  - The leftover check S3 is last. The brief says a hit outside `files` goes in `unsettled:`.
- **Wave 1 overlap:** `## New names` is none, and the other three wave-1 briefs create nothing this brief creates.
- **Writer's readings:** both are supported by the plan.
  - Reading 1: the plan's `<base>` is the brief's own base on the phase branch, with the same phase-branch base the other briefs use.
  - Reading 2: the count plus `git ls-tree` form satisfies the plan's "3 paths deleted, none added or changed".
- **Plan terms:** the brief uses "record code" and "leftover check" as the glossary defines them, and cites other documents by section heading.

pass

## Round 2 (recheck)

- Checked: this commit (the change itself is `cb8804d8`)
- Send-backs: 0 of 2, revision: user's edits
- The revision: a change to the approved brief that the owner approved on 2026-11-30, made in the build stage by a fresh brief writer (`cb8804d8`, 59 of 150 lines): the README is a fourth file, with a step and a test for its one line. Question and answer word for word: `supporting/decisions/20261130T124126Z-build-phase-8-readme-line-for-the-deleted-scripts.md`.
- Commands (orchestrator, all pass): `frontmatter` on the brief, `caps` on the deliverable; the `test` decodes with `json.loads` and parses with `bash -n -c`. The writers stray check passed.
- The recheck was given G1-1 of the gate of the change word for word (it is "G1-1 [minor] resolved" in the reply), the answer of the owner and the diff `git diff 1fe59029..HEAD -- <the brief>`.
- Disposition (orchestrator, 2026-11-30): one minor note, G2-1, open; by the standing answer of the owner it is fixed, not deferred. It is right: the three scripts are already deleted in the worktree, so step 1 run as written there gives `git rm` no path. Send-back 1 of this revision goes to a fresh writer with G2-1 word for word; then round 3, a recheck.

notes:
G1-1 [minor] resolved
G2-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-8/wave-1/delete-the-record-code-outside-codexs-folders.md:19-23 — The brief does not cover the state your task says a fresh builder will start in. The three scripts are already deleted and committed in that worktree. Step 1 says to run `git ls-files -z -- 'docs/supporting/v1.2-build/*.py' | xargs -0 git rm -q --` as written, and to try no other form if it is refused. On that tree `ls-files` prints nothing, and GNU xargs still runs `git rm -q --` once with no paths. I read this from the code path; I did not run it. It would fail with "No pathspec was given", and the brief tells the builder to report that as an `unsettled:` blocker. Context line 37 ("At HEAD ... lists 225 files; ... lists 3") would also be false there. Evidence: code path; new in this revision, because the revision adds the README step to a brief written for a clean tree. — Add a clause to step 1: if `git ls-files 'docs/supporting/v1.2-build/*.py'` already prints nothing, the deletion is done, so skip the command and do step 2 only. Make line 37 say "at the base" or "before step 1".

Checks 1 to 3 and 5 found no note:
- Check 1: the brief matches plan Wave 1 item 2 and Briefs row 2 (wave 1, title, both `files`).
- Check 2: `test` decodes with `json.loads` and passes `bash -n`. The `'\\t'` becomes `'\t'` for `tr`, so `cut -f1,2 | tr` prints `2 0` for +2 -0. The `--diff-filter` clauses, `grep -qxF`, the 4-path count and the 222 check are right. The README ends with a newline, so a blank line plus the sentence is +2.
- Check 3: once the phase branch is merged into the worktree, the merge-base is the phase branch tip. `git diff $B..HEAD` then shows exactly the brief's 4 paths: 3 deletions and the README.
- Check 4, the rest: the README step says last line after one blank line and says nothing else changes. The reasons name the owner's answer and the decision record, which exists at the path given.
- Check 5: nothing else in the brief changed except the approval status, and the brief is 59 lines, under the 150-line cap. "Tests that pin" and "New names" are still true.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: user's edits
- Send-back 1: a fresh brief writer, given G2-1 word for word, changed two lines: step 1 first runs `git ls-files` over the three paths and skips the `git rm` when it prints nothing; the Context count reads "At the base (before step 1)". The frontmatter is unchanged (59 of 150 lines).
- Commands (orchestrator, all pass): `frontmatter` on the brief, `caps` on the deliverable. The writer stray check passed.
- The recheck was given G2-1 word for word and the diff `git diff 9d9cde07 -- <the brief>`.
- Disposition (orchestrator, 2026-11-30): pass. G2-1 is settled by the checker; the diff holds nothing beyond the note. Nothing is deferred or accepted. The change of the brief goes back to a fresh builder with G1-1 of its own gate.

G2-1 is settled, and the diff adds no new note.

- **Step 1 (line 19):** It now starts with `git ls-files 'docs/supporting/v1.2-build/*.py'`. If that prints nothing, the builder skips the `git rm` command and does step 2 only. The empty-`xargs` "No pathspec was given" failure can no longer be reached.
- **Context line 37:** It now says "At the base (before step 1)", so the 225 and 3 counts are true for a builder starting from nothing. In the already-deleted state they are no longer claimed as current.
- **Other counts:** The 222 in Codex's folders, the 79, and the `test` command's base-relative checks are all stated against the base or the merge-base. None of them is false in either state.

pass
