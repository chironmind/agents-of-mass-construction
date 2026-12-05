---
type: log
summary: Pre-review gate of phase-1/brief/clean-the-d0001-records: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c` (both ok).

read: ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-d0001-records.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-plugin-records.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-review-and-feedback-records.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-four-claude-edition-lines.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc/AGENTS.md lines 125-143

Checks 1, 2, 5, 6 and 8 pass. Checks 3, 4, 7 and 9 each have a note below (check 7 only as a clarification).

Your readings, judged against the plan:
- `depends_on`: acceptable. Wave 3 carries waves 1 and 2 transitively.
- sonnet/medium: acceptable.
- No removal in `test`: correct.
- Stop rule for renames: acceptable as a guard. I ran `git grep` counts, and the backlog does cite d0001 files (for example the `supporting/intake.md` lines in `docs/BACKLOG.md`). By the plan's facts the only tracked path holding a name is under `v1.2-build`, so the rule should never fire.
- Exit 1 stop-and-report: acceptable.

Notes:
- G1-1 is the one blocker: the test passes without the builder's work (check 3).
- G1-2 to G1-4 are minor wording gaps in the stop paths.

notes:
G1-1 [blocking] test — The `test` runs the rewrite first, so it passes before the build, which fails check 3. On an unrewritten tree the rewrite fixes the folder, the rescan finds 0 hits and exits 0, and the rewrite prints `0 broken`. The test therefore needs no commit from the builder. Evidence: code path (the `test` runs `python3 tools/leak_check.py --rewrite $P` first; wave-3 brief: the rewrite writes, then rescans). The other cleanup briefs put a failing scan first (brief 7 puts a diff check first). Origin: new in this work. Change: run the scan (`python3 tools/leak_check.py $P > $T/scan.txt` and the `run-time names: read` grep) before the rewrite. It then fails before the build, since the folder has 491 hit lines. Run the rewrite as an idempotent second step with the `0 broken` grep. Reorder the Context's numbered checks and the "run the rewrite first" wording to match, and keep the plan's three checks.
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-d0001-records.md:18-19 — "until it exits 0" does not cover an exit 1 for a broken link or an exit 2 for a labels-file error — say that any exit other than 0 after one rerun means stop and report, giving a path or line only.
G1-3 [minor] ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-d0001-records.md:47-48 — "A hit outside this folder" cannot arise from this command, since the rescan covers only the given PATH — drop it, or limit it to a path the rewrite output names outside the folder.
G1-4 [minor] ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-d0001-records.md:44-46 — The rename and backlog stop rule guards a case the plan rules out and does not say what the stop leads to — state that the plan expects no rename here and what the builder reports and leaves uncommitted.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it (all ok).

pass

G1-1 [blocking] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved

Diff for ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-d0001-records.md settles all four notes. The test now scans first, so it fails before the build; the rewrite is the idempotent second step. The stop wording covers exits 1 and 2 and the rename case, and the outside-folder case is limited to a path the rewrite output names. No new notes on the changed lines.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator decoded the `test` value with `json.loads`, parsed it with `bash -n -c`, found no `rm`, parsed its inline Python, and ran its link comparison on throwaway git repos (results given to the checker in the task).

C8 is settled in this brief: the test requires set(x)==set(y), checks every file individually, and expects no rename.

L1-1 [minor] resolved. The test's inline Python reads the base tree with git ls-tree and git show and compares it with the completed files. It fails an unchanged home-path link, a link turned into ~/…, and a wrong relative target, as your reproduced runs showed. It follows brief 3's link rule, and I found no new note on the changed lines. Evidence is the diff, brief 3's link rule and your reproduced results.

pass
