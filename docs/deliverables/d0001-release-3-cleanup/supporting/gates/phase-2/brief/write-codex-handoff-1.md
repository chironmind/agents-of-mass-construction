---
type: log
summary: Pre-review gate of phase-2/brief/write-codex-handoff-1: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): one minor note, G1-1. It goes to a fresh writer and is fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. Checked first: `git grep -l exclude_archives -- codex` lists 12 files, among them `codex/scripts/amc_questions.py`, `codex/scripts/amc_state.py` and three tests the draft does not name. No known-issues line is written.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-the-rule-citation-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/stop-the-backlog-check-reading-touches.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-rule-citations-from-the-guides.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

The brief is sound against HEAD ab81aad0, with one minor gap. Both extra checks pass.

- Extra check 1: `wave`, title and `files` match the plan's `## Briefs` row.
- Extra check 2: only this brief creates `codex-handoff-1.md`. The three sibling briefs create no file, and their `## New names` are `none` or a test name inside `tools/test_backlog.py`.
- Facts re-run at HEAD:
  - There are 296 ids in 51 files: 295 in 50 under `codex/`, plus line 1 of `.codex/config.toml`.
  - `git grep -n -i demo -- codex` returns 19 lines in 6 files.
  - The line numbers I spot-checked all hold: the `README.md` paragraphs, `host-codex.md` 546-551, `amc_package.py` 12 and 14, and the test loop at `codex/tests/test_host_layer.py` 54-58.
  - `codex/CHARTER.md` is 65 lines and `codex/GLOSSARY.md` is 20.
  - `git grep -n "codex-handoff" -- common claude codex tools` finds nothing, so the "no test reads it" claim holds.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md:32 — The brief lists where `exclude_archives` lives as `codex-defaults.json`, `amc_git.py`, `amc_host.py`, `amc_preflight.py`, `README.md` 215 and `host-codex.md` 585. At HEAD (code path: `git grep -n exclude_archives -- codex`) it also appears in `codex/scripts/amc_questions.py:92`, `codex/scripts/amc_state.py` (26, 29, 36, 117-118), `codex/tests/test_evidence.py:304`, `codex/tests/test_iteration.py:30` and `codex/tests/test_shared_runtime.py:54`. If Codex decides to remove the setting, the handoff's list understates the work, so Codex could miss those files and leave a failing or dangling reference. This is new in this work and is not a hit of the `demo` search. — Say the list is partial (e.g. "among others") or add those files. Better, name the search `git grep -n exclude_archives -- codex` as the full list.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed the open notes. The checker finds each resolved and raises no new note: the gate passes. Nothing is deferred and no known-issues line is written.

The fix settles G1-1. The brief now names `git grep -n exclude_archives -- codex` as the full list of places for `exclude_archives`. It also lists `amc_questions.py`, `amc_state.py` and the three test files, with "at least" marking the list as partial. I ran that search and its hits are all in files the brief names, so nothing is missed. The diff adds no new note.

G1-1 [minor] resolved

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed L1-2 and L1-3 of review lap 1 (`supporting/reviews/phase-2/briefs/lap-1.md`, triage in `triage.md` beside it) and proved the new `test` shape with stand-ins for each step. The checker finds it resolved and raises no new note: the gate passes. Review coverage: not re-reviewed until lap 2. No known-issues line is written.

L1-2 [blocking] resolved
L1-3 [blocking] resolved

Line 10 of the brief no longer has the fixed `cd ~/Projects/amc`, so the test runs in the current build worktree. Boundary 5 now names the one expected pre-adaptation failure (`References.test_shared_named_actions_and_host_rules_are_defined`, from brief 5's merge). It requires that failure to be recorded in the commit message and the full Codex suite to pass after the adaptation. That matches the plan's "Codex handoff 1" section: the plan lists that test as failing from brief 5's merge, and it says wave 3 starts once the suite passes after Codex's commit. No new note on the changed lines.

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 2
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed L2-1 of review lap 2 (`supporting/reviews/phase-2/briefs/lap-2.md`, triage in `triage.md` beside it) and proved the new `test` with a header-only stub (exit 1) and a full stub (exit 0). The checker finds it resolved and raises no new note: the gate passes. Review coverage: not re-reviewed until lap 3. No known-issues line is written.

Recheck of L2-1 on ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md: the diff settles it.

- Shell: the `test` is valid. `f=...;` is followed by `&&`-chained `grep -qF` checks, so a missing string stops the chain. The `-e` before the `-- codex/...` pattern stops grep reading it as an option. The two trailing `| wc -l` commands exit 0.
- Required strings: step 2 of the brief tells the builder to write each one verbatim in the handoff.
  - `amc/d0001/phase-2`, "Wave 3 starts only when" (item 1) and "Codex edits only" (item 5).
  - `References.test_shared_named_actions_and_host_rules_are_defined`.
  - `RULE-[0-9]+`, which is inside the required search `git grep -cE 'RULE-[0-9]+' -- codex .codex`.
  - `-- codex/CHARTER.md codex/GLOSSARY.md`, which is inside the required search `git grep -n "RULE-" -- codex/CHARTER.md codex/GLOSSARY.md`.
  - `git grep -n -i demo -- codex` and `git grep -n exclude_archives -- codex`.
- A header-only note now fails the test: it must carry the sequencing phrase, the boundary phrase, the named expected failure, the branch and the search strings.

read: diff

pass

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 3
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed L3-1 of review lap 3 (the incomplete fix of L2-1; `supporting/reviews/phase-2/briefs/lap-3.md`, triage in `triage.md` beside it): the brief gives the handoff's required lines word for word and the `test` checks each as a whole line and re-runs each search to check the stated count. The writer proved the command as `parse_frontmatter_text` returns it (header-only stub exit 1, phrases not as whole lines exit 1, complete stub exit 0, one wrong count exit 1). The checker finds L2-1 and L3-1 resolved, confirms the six counts, finds nothing the plan's Codex handoff section requires lost, and raises no new note: the gate passes. Review coverage: not re-reviewed until lap 4. No known-issues line is written.

Both findings, L2-1 and L3-1, are settled by the diff.

- The brief's `test` now requires, each as a whole line checked with `grep -qxF`, the approval and sequencing conditions, the validation commands, the edit boundaries, the named expected failure, and the removal list and allowed-demo-hits list.
- It also requires six `search: ... now: N; after: ...` lines. `N` is recomputed at test time, so a header-only note or a partial handoff cannot pass.
- I ran the six searches read-only and got 51, 296, 14, 19, 19 and 2, which are the brief's expected values in the same order. The "after: 9" for the `demo` search equals the 9 allowed hits in the plan (1 + 2 + 1 + 3 + 2).
- Nothing the plan's Codex handoff section requires was lost. The test name, the `.codex` scope, the re-key with the reviewer continuation and fallback, and the removals and allowed hits are all kept. Only the per-file line numbers and the list of `exclude_archives` places are dropped, and Codex gets those by re-running the searches.
- The `test` string, as the parser returns it, is well formed: each `n=$(...)` is spliced into its expected line correctly, and I judge its exit status to be 0 once the file holds the required lines.

read: diff, plan.md (Codex handoff 1 section)

pass

## Round 6 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 4's minor finding (owner's standing answer)
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed L4-1 of review lap 4 (`supporting/reviews/phase-2/briefs/lap-4.md`, triage in `triage.md` beside it), by the owner's standing answer that every finding is fixed now, and proved the command as `parse_frontmatter_text` returns it (new line exit 0, old line exit 1). The checker finds it settled and raises no new note: the gate passes. As a `fixed` row this correction takes no further lap; it is not re-reviewed. No known-issues line is written.

The fix settles L4-1, and I found no new note.

- **Wording match:** the brief's line 46 and the `test`'s whole-line check say the same, word for word: `after: 0 if removed, else 15, the hits outside the demo text removed above`.
- **Count check:** `git grep -n exclude_archives -- codex` returns 19 hits now. The four hits in the removed demo text are codex/README.md:35 and :39, codex/demo/permissions.toml:3 and codex/reference/host-codex.md:546. That leaves 15, so the stated number is right.
- **Other mentions:** the other `exclude_archives` lines in the brief (34 and 40) are consistent with the new line. No "unchanged hits" wording remains.

pass
