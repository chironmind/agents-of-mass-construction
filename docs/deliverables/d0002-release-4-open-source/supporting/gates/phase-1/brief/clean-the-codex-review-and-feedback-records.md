---
type: log
summary: Pre-review gate of phase-1/brief/clean-the-codex-review-and-feedback-records: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c` (both ok).
- Disposition (orchestrator, 2026-12-02): G1-1 is changed from minor to blocking. It is the same defect as G1-1 of `phase-1/brief/clean-the-d0001-records` (a `test` that runs the rewrite before the scan passes on the unbuilt tree), which that brief's checker tagged blocking: a test that passes without the task leaves the build stage unable to prove the brief done. The note's text is unchanged. It goes to a fresh writer as send-back 1.

read: ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-review-and-feedback-records.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-plugin-records.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-d0001-records.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-four-claude-edition-lines.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc/AGENTS.md lines 125-143

Other checks: 1, 2, 4, 5, 6, 7, 8 and 9 hold. Check 1: wave, title and files match the row. Check 2: no name is shared with the other wave-4 briefs, and the temp folder is unique. Checks 4 and 5: the three-part test is the plan's own, and the labels-file sentence, the `| head` rule and the summary-lines rule are in the text. Check 6: `TMPDIR` is outside `/tmp` and the repo, and no removal is in `test`. Check 7: the builder writes nothing but the rewrite's output. The plan's facts say only one tracked path in the whole repo holds a project name, and that path lies in brief 7's folders, so no rename is expected here and no other brief's links break. Check 8: no personal data. Check 9: options, output lines and exit codes match the three tool briefs. `git grep` of the three folder names over `common/tests`, `claude/tests` and `tools` returns no line, so "Tests that pin this behaviour: none" is true.

On the writer's reading of the test order: no, a test that runs the rewrite first cannot fail before the build. See G1-1.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-review-and-feedback-records.md:10 — Trigger: `test` runs `leak_check.py --rewrite` first, then the scan. On the merged result of briefs 1 to 3, with no builder work done, that rewrite rewrites the tree in place and exits 0 with `0 broken`. The scan that follows then finds no hit and prints `run-time names: read`, so the check passes without the task. The brief says it "fails before the build through the scan step (hits exist at base)", and that is wrong. The test mutates the tracked files it checks, so its result does not show that the builder did the work. This fails extra check 3 (every check fails before the build). The sibling brief for `docs/supporting/codex-plugin/` has the same order problem in reverse, running the scan first. Evidence: code path of `test` (the rewrite precedes the scan) and the plan's `### Cleanup briefs` items 1 and 2, whose listed order is not mandatory. Origin: new in this work. — Change: put the read-only scan of the three folders first (exit 0 plus `run-time names: read` via `set -e`), then the rewrite as an idempotent check (`0 broken`), then the suites. The scan then fails at base on the hits, and passes only once the builder has run the rewrite. Update the "three parts" paragraph and the sentence on the test's order to match.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it (all ok).

The diff moves the read-only scan ahead of the rewrite in `test`, which settles G1-1. At base, the scan finds hits and exits nonzero. Under `set -e` the assignment `s=$(...)` then stops the test. The rewrite now runs second as an idempotent check, and the prose describes the new order. The changed lines raise no new note.

G1-1 [blocking] resolved

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator decoded the `test` value with `json.loads`, parsed it with `bash -n -c`, found no `rm`, parsed its inline Python, and ran its link comparison on throwaway git repos (results given to the checker in the task).

C8 is settled in this brief: the row's `.md` paths must equal those at the base, the check runs per file for every file, and this row expects no rename, so no `git diff -M` pairing is needed.

L1-1 is resolved. The new inline Python compares link resolution in the completed files against the base tree from `git merge-base main HEAD`. A base absolute home-path link counts only if its target is in the base tree. After the rewrite it counts only as a relative target that exists on disk. A link turned into `~/…`, or left as a home path, therefore fails. This matches the orchestrator's reproduced results. The link definition matches brief 3's rule (the scheme, `#`, `/`, `~` and `<` exclusions, `#…` dropped, and `:<line>` targets not counted). I raised no new note on the changed lines.

read: diff, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md

pass
