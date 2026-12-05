---
type: log
summary: Pre-review gate of phase-2/brief/stop-the-backlog-check-reading-touches: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): two minor notes, G1-1 and G1-2. Both go to a fresh writer and are fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. Checked first: `git grep -l -E '_check_touches|sections_of'` lists ten record files under `docs/deliverables/` besides `tools/backlog.py`; the draft's `test` (line 10) ends `; rm -rf ~/Projects/amc-probes/p2b2`. No known-issues line is written.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/stop-the-backlog-check-reading-touches.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-the-rule-citation-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-rule-citations-from-the-guides.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md (also, to check the brief's facts: ~/Projects/amc/tools/backlog.py, ~/Projects/amc/tools/test_backlog.py, git grep over the project)

Extra checks:
1. The wave (1), title and `files` match the plan's row.
2. The brief creates nothing another wave-1 brief creates. Its only new name is one test in `tools/test_backlog.py`. The other three briefs touch other files and create only `codex-handoff-1.md`, so there is no overlap.

I checked the brief's line references against the project source. The ranges for `_check_touches` (412-441), `sections_of` (158-162), the call at 380, `revs` at 368-373, the empty-subsection loop and the test line numbers all hold. `sections_of` is called only by `_check_touches`. No other test calls it or expects `check` to fail on Touches.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/stop-the-backlog-check-reading-touches.md:32 — The leftover check, `git grep -nE '_check_touches|sections_of|"Touches" has no item|touch file' ` with no path, "must return no hit". The builder cannot make that true. Code path: the same names sit in tracked record files the builder must not edit, which I confirmed by `git grep`. They are in `phase-2/plan.md` lines 106, 114, 135, 172-178, `phase-1/plan.md`, `supporting/decisions/*`, `supporting/gates/*`, `supporting/reviews/*`, and `docs/supporting/backlog/*`. A builder following the brief literally reports a spurious blocker, or edits records. Origin: new in this work. Brief 1's equivalent check scopes its paths. — Scope the search to the live areas, for example `-- common claude codex tools AGENTS.md CLAUDE.md`. Say that the only hits allowed are in records. Keep the expected result at no hit.
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/stop-the-backlog-check-reading-touches.md:10 — The `test` command ends `... && python3 tools/backlog.py check; rm -rf ~/Projects/amc-probes/p2b2`, so its exit status is `rm`'s and is always 0. Code path: shell semantics. A failing suite or a failing `check` still exits 0, so a gate that reads the exit code would pass the brief without proving the task. Brief 1's test avoids this with `rc=$?; ...; exit $rc`. I could not tell whether the gate reads the exit code or the output (unverified). Origin: new in this work. — Capture the status, as brief 1 does: `...; rc=$?; rm -rf ~/Projects/amc-probes/p2b2; exit $rc`. Optionally add the scoped leftover `git grep` from G1-1 so the `test` command carries it.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed the open notes. The checker finds each resolved and raises no new note: the gate passes. Nothing is deferred and no known-issues line is written.

I read only the diff. Both notes are settled by it.

G1-1 is resolved. The leftover `git grep` is now scoped to `-- common claude codex tools AGENTS.md CLAUDE.md`. The brief says records under `docs/` are allowed hits and are never edited. The expected result stays at no hit.

G1-2 is resolved. The `test` command now runs `... && ! git grep ... -- <scoped paths>; rc=$?; rm -rf ~/Projects/amc-probes/p2b2; exit $rc`, so the exit status reflects the suite, `check` and the leftover search. A failure earlier in the `&&` chain also gives a non-zero `rc`. The scoped leftover search is carried in the `test` command, as G1-2 suggested.

I found no new notes on the changed lines.

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 3
- Disposition (orchestrator, 2026-11-23): the orchestrator found review finding L3-2's defect (an escaped quote in `test`, which AMC's parser does not unescape; `docs/BACKLOG.md` → B57) in this brief too (`supporting/reviews/phase-2/briefs/triage.md`, "Lap 3"). A fresh writer removed it and proved the command as `parse_frontmatter_text` returns it. The checker finds it settled and raises no new note: the gate passes. Review coverage: not re-reviewed until lap 4. No known-issues line is written.

The fix holds on all four points of your check.

- **No quote or backslash:** the parsed `test` contains no double quote and no backslash. The only quotes in it are the single quotes around the grep pattern.
- **Same line found:** the new alternative `.Touches. has no item` matches `tools/backlog.py:430`, `"Touches" has no item`, because `.` stands in for each double quote. It also matches `tools/test_backlog.py:180`, which is what the old pattern matched. It does not match the `"Your words" has no item` lines.
- **Exit status:** the exit status still requires all three conditions. The `&&` chain runs the suite, then `backlog.py check`, then `! git grep ...`. `rc=$?` captures the chain's status, and `exit $rc` returns it. A leftover hit makes `! git grep` fail, so the exit is non-zero.
- **Diff scope:** the diff changes only the `test` line, swapping `\"Touches\"` for `.Touches.`.

pass
