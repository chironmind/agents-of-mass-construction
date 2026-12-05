---
type: log
summary: "Pre-review gate of phase-5/wave-4/remove-the-index-guards: each round's checker notes, word for word (RULE-11)."
---

# Gate: phase-5/wave-4/remove-the-index-guards

## Round 1 (full)

- Checked: `20c99481`
- Send-backs: 0 of 2, revision: draft
- Commands: at `20c99481` in the worktree, the brief's `test` (with the Codex suite), the spec's five checks and `diff` pass.
- Disposition (orchestrator, 2026-11-28): complete. Every `Must read:` path is on the `read:` line, the spec and the plan with the ranges the task named. No note is open; the gate passes. Review lap 1 follows.

read: docs/deliverables/d0001-release-3-cleanup/phase-5/wave-4/remove-the-index-guards.md, docs/deliverables/d0001-release-3-cleanup/spec.md (lines 248-251), docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md (lines 11-124, 235-245), docs/GLOSSARY.md, diff, common/scripts/amc_check.py, common/scripts/amc_context.py, common/tests/test_deliverables.py

I found no notes. Everything below is from reading the diff and the three files; I did not rerun any tests.

- `amc_context.py`: `_unique` is gone. `parse_index` now only finds the header and the single `amc-deliverables` block and returns `json.loads(blocks[0])`. It still raises `ContextError` when the header, the block or the JSON is missing or bad. `render_index` no longer re-parses. `contexts` no longer has the "Indexed intake is missing" loop. `ID`, `SLUG`, `INDEX` and `safe_path` are still there.
- `amc_check.py`: `validate_deliverable_history` and `require_current_context` are gone. The four callers (`cmd_decision`, `cmd_approve`, `cmd_mark`, `cmd_lock`) now call `deliverable_context`, and none passed `pin=`. `cmd_review` no longer has the inactive-deliverable guard. `Source._path` keeps the `safe_path` call and its `CheckError` but no longer has the symlink check. `deliverable_states` no longer refuses and still returns the rows. `start_deliverable` no longer calls the history check or `deliverable_states`, and it still has the run lock, the idea, title, slug and clean-`main` checks, and the `deliverable_complete` check.
- `test_deliverables.py`: the three guard-only tests are removed and the symlink and malformed-index test is untouched. The two new tests match the brief. The unused `copy` import is removed, and `ContextError`, `parse_index` and `render_index` are all still used.
- Leftover check: the grep over `common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md` returns only the three `hasattr` lines in the new test. `git grep -n require_current_context -- codex` returns nothing.

pass

## Round 2 (recheck)

- Checked: `cda6137a`
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Commands (orchestrator, in the worktree at `cda6137a`, all pass): the brief's `test`, exactly as written; the spec's five checks; `amc_check.py diff <brief> --base amc/d0001/phase-5 --repo <worktree>` (ok). Diff checked: `git -C <worktree> diff 20c99481..HEAD -- common/scripts/amc_context.py common/scripts/amc_check.py common/tests/test_deliverables.py`.
- Note: the revision is the fix of review finding L1-1 (BLOCKING; triage `triage.md` beside lap 1).
- Disposition (orchestrator, 2026-11-28): L1-1 settled, no new note; the gate passes. Review lap 2 follows.

read: diff, common/scripts/amc_check.py, common/tests/test_deliverables.py (via diff only), git grep output for review_admission

Evidence:
- The only callers of review_admission are cmd_review (amc_check.py:659) and cmd_review_admit (amc_check.py:968).
  - cmd_review now passes context.id, the deliverable that review_location resolves from --out. review_admission builds Source(root, None, deliverable), so the working-tree ledger is checked for that deliverable. The committed side already used src.context.id.
  - cmd_review_admit still passes no deliverable, so it still checks the active one.
- The string "inactive deliverable" no longer appears anywhere in common, so that guard is still gone.
- The new test makes d0001 finish with a committed spec/lap-1.md, starts d0002, and records lap 1 into d0001 via --out. It expects exit code 1, the message "Lap 1 is not the next lap of spec", and the file bytes unchanged. Without the fix, review_admission would resolve to d0002, which has no laps. Admission would pass and the file would be overwritten, so the test would fail. It reproduces the L1-1 scenario.
- I did not read the Source/context resolution beyond amc_context.resolve(self, self.deliverable), which takes the deliverable argument.

pass

notes:
L1-1 [blocking] resolved
