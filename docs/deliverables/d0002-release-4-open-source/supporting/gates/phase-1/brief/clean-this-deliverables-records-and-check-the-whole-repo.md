---
type: log
summary: Pre-review gate of phase-1/brief/clean-this-deliverables-records-and-check-the-whole-repo: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c` (both ok).
- Disposition (orchestrator, 2026-12-02): one note of the orchestrator's own, from the checker's reply ("The scans in `test` follow a rewrite that `test` runs itself, so they would pass at the base"): O1-1 [minor] `test` — the rewrite runs before the scans of the brief's paths and the whole repo, so those scans pass on the unbuilt tree; only the never-flag count fails before the build. Same defect as G1-1 of `phase-1/brief/clean-the-d0001-records` and `phase-1/brief/clean-the-codex-review-and-feedback-records`. Change: run the read-only scans first and the rewrite after them as the idempotent `0 broken` check, as the other cleanup briefs do. Minor, since one check does fail before the build: it waits for the next writer that revises this brief.

I found no notes on the brief.

- **Readings 1 to 6:** I accept all six against the plan.
- **Check 3:** the `test` fails at the base, because the never-flag count over the deliverable's folder is not 0. The scans in `test` follow a rewrite that `test` runs itself, so they would pass at the base. The plan fixes that shape in its `### Cleanup briefs (waves 4 and 5)` section.
- **Check 9:** the commands, options, summary lines, exit codes and paths match the plan and the three tool briefs. The `depends_on` names match the files in `wave-1` to `wave-4`.
- **Check 8:** a grep of the brief for `/home/` and `@` finds nothing. It names only `amc` and `amc-probes` under `~/Projects`, and not the never-flag word.

read: ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-5/clean-this-deliverables-records-and-check-the-whole-repo.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc/AGENTS.md (lines 125-143)

pass

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator decoded the `test` value with `json.loads`, parsed it with `bash -n -c`, found no `rm`, parsed its inline Python, and ran its link comparison on throwaway git repos (results given to the checker in the task).
- Candidate C9 given to this checker; its answer is in the reply (fixed within scope already).

C8 is settled in this brief. The link comparison now looks only at `.md` files present at the base. It allows the one rule-6 rename under `docs/supporting/v1.2-build/`, paired by path-set difference. It requires `now >= base` per file, with no total equality.

C9 is fixed within scope already. The comparison counts `](t)` targets with the same exclusions as brief 3's link rule. The plan's link definition is the same `](t)` form, so nothing is missing within the plan.

L1-1 and O1-1 are both resolved. The comparison now checks link resolution against the base tree, and an absolute home-path link changed to `~/…` fails. The read-only scans now run before the rewrite, so the rewrite is the idempotent `0 broken` check.

read: diff, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/plan.md

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator decoded the `test` value with `json.loads`, parsed it with `bash -n -c`, found no `rm`, no home path and no user name, and compiled its three inline Python bodies. Change: `supporting/decisions/20261202T183405Z-build-phase-1-wave-5-brief-name-leftover-step.md`; diff `git diff 08a06440..5715bd44 -- <the brief>`.

Round 3 passes: no new notes, and the change does what the owner approved and nothing else.

I extracted the new check from the `test` value and ran it read-only on the main checkout over the brief's five paths. It exited 1 after about 81 s and printed `a: 9, b: 25, c: 10, cut: 4`. That matches the writer's counts and the brief's "9 + 25 + 10 leftovers, 4 cut-off pieces". Every flagged location is under this deliverable's `supporting/` folder: the wave-4 gate records, the decision records, the intake record and the wave-4 review lap files.

- Scope: The diff changes the `summary:` line, the `test` value, `status: approved`, the Task paragraph, one new "Leftover step" bullet, the stop-and-report line, the Tests paragraph, and the `## Tests that pin this behaviour` section. That is what the decision record approves: a script over the brief's own files, names and labels read from the labels file at run time, line prefixes allowed, and a test check that finds 0 of each class.
- Existing test parts kept: The paths scan, the whole-repo scan, the rewrite with its links line, the never-flag count, the link comparison, the suites in the probes folder, `backlog.py check` and `claude plugin validate` are all unchanged. The new `python3 -c` sits between the never-flag count and the link comparison, which is the order the Tests paragraph states.
- Run-time reads, no project named: The check reads the labels file, the private file's `never` words, the `~/Projects` folder names and the current user name at run time. The `test` hardcodes no project, user name or home path. Pieces that are themselves whole project names, never-flag words or labels are excluded.
- Would exit non-zero: `sys.exit(1)` fires on any hit in classes a, b, c or cut. All four classes were non-zero in my run.
- Passes after the step: The step's classes map one to one onto the check's. A label followed by the tail word becomes the label alone. A whole two-word name becomes the label. A label joined to a compound tail becomes the owner's label or the label alone, and `label(-x)` becomes both labels. A cut-off piece becomes the placeholder `user` or the label. The step's 5-characters-or-more, 1-to-3-short rule is the same as the check's. A whole-name piece is skipped, and the check's matches for never-flag words are skipped. The placeholder is under 5 characters and the labels are excluded, so neither is flagged. I found no class the check flags that the step cannot fix. That the step leaves none behind is unverified, since I did not run the step.
- Sections agree: Task, Context and `## Tests that pin this behaviour` give the same classes and counts. I saw no contradiction with the plan's cleanup rules. The brief still hand-edits nothing beyond the steps and keeps the never-print rule.

read: docs/deliverables/d0002-release-4-open-source/phase-1/wave-5/clean-this-deliverables-records-and-check-the-whole-repo.md (via the diff and the `test` extraction), docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T183405Z-build-phase-1-wave-5-brief-name-leftover-step.md, diff

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`. Change: `supporting/decisions/20261202T200815Z-build-phase-1-four-example-path-hand-edits.md`; diff `git diff 9654cc5e -- <the brief>` (commit `d6c66576`). Open notes given: none.

G4: no notes. The change matches the decision and breaks nothing else in the brief.

- Scope of the exception: the new step allows exactly the 4 lines the decision names. They are wave 2's gate record of the rewrite-mode brief at line 28, review lap 1 at lines 52 and 60, and lap 2 at line 47.
- Replacements: worded as the decision words them. Line 28 gets `/home/user` followed by the words "a full stop". The other three get `/home/<name>.`.
- Other hits still stop the builder: the old stop rule is kept and extended. Any other hit, a hit the rewrite leaves, or any of the 4 hits not on those lines still means stop and report the path and line. A builder can act without guessing, because it checks the 4 hits by `file:line` before editing and prints no matched text.
- Fit with the record lines: I read the 4 lines with their paths masked. Each is a reviewer's quoted example of a home path followed directly by a full stop. They match the step's description, so the edits keep each sentence's meaning.
- Unchanged parts: the diff touches only the Task paragraph's commit sentence and the old stop bullet. The `test` value, `status` and all other steps are untouched.
- No contradictions: the Task sentence "Commit only the rewritten files and the 4 hand-edited lines" agrees with the Context step. The `## Tests that pin this behaviour` section is untouched and still holds, since the test's scans cover these lines after the edit.
- Privacy: the brief names no real person, user name, home path or project. The synthetic user's name appears only as `<name>`, and the other path uses the placeholder `user`.

read: docs/deliverables/d0002-release-4-open-source/phase-1/wave-5/clean-this-deliverables-records-and-check-the-whole-repo.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T200815Z-build-phase-1-four-example-path-hand-edits.md, diff, and 4 lines (28; 52 and 60; 47) of the three record files, read only with `sed -n`

pass
