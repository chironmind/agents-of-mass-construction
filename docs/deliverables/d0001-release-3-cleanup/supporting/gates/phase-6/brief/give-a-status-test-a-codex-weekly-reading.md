---
type: log
summary: Pre-review gate of phase-6/brief/give-a-status-test-a-codex-weekly-reading: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): pass; no note. The brief is the fix brief the owner approved in the merge stage (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261129T121550Z-merge-phase-6-add-fix-brief.md`), for candidate C32. The `read:` line holds every path under the task's `Must read:` (12). The gate's commands before the checker: `amc_check.py frontmatter` on the draft and `amc_check.py caps` on the deliverable's folder, both `ok` (44 of 150 lines); the spec's `doc_checks` is empty. The checker was told not to run the brief's `test`; the writer's report says its first command exits 5 on the branch as it is (no matching test, Python 3.12.3) and that a prototype of the test passes as written and fails when `latest_codex_weekly` is patched to return None. The session ran neither.

I found no notes. I checked all six extra checks against the code and none fails. Per your instruction I did not run the `test` or any suite.

- **Row match (check 1):** the draft's `wave: 4`, its title and `files: [claude/tests/test_usage.py]` match the plan's row. No file under `codex/` and no change to `claude/scripts/amc_host.py`.
- **Scope (check 2):** it asks for exactly what the decision record approves and C32 needs: one status test with a Codex session that carries a weekly limit. It adds nothing else.
- **Facts (check 3):** each one holds in the code.
  - **Fixture:** `UsageFixture.setUp` sets `AMC_CODEX_SESSIONS` to `self.codex` and `AMC_CLAUDE_USAGE` to `self.snap` at `test_usage.py:111-112`. `codex_session(tid, cwd, start, total, weekly=None, last_ts=None)` matches `:133-145`, including the secondary entry with `window_minutes` 10080 and the need for a truthy `total`.
  - **Why the test cannot sit in `StatusUsage`:** it extends `TempDir`, which points the Codex folder at an empty directory and has no `codex_session`.
  - **Future reset:** `read_windows` (`amc_host.py:429-435`) sets the reading to `None` when `resets_at` is not after now. The fixture's `1794000000` is 2026-11-06, already past on today's date (2026-11-29). `4102444800` converts to `2100-01-01T00:00:00+00:00`, which I checked.
  - **Expected value:** the chain gives `{"pct": 37, "resets_at": "2100-01-01T00:00:00+00:00"}` from the fixture's `weekly=(37, 4102444800)`.
    - `_weekly_limit` picks the secondary entry (`:217-224`).
    - `_read_codex` takes `limit_time` from the event timestamp, and `latest_codex_weekly` returns it.
    - `read_windows` passes it through because it is in the future, and `usage_status` formats it with `_iso`.
  - **Claude windows:** both are `None`, because the snapshot file is never written.
  - **Call path:** `project_status` (`amc_check.py:1218`) reaches the hook through `_hook("usage_status")` at `:1251-1255` (`_hook` is at `:133-134`). The cited line numbers are right, to within a line or two.
- **Test command (check 4):** with no new test, the `-k` discover finds nothing and exits 5 on Python 3.12, so the whole `test` fails now. With the test in place it runs that one test. If `usage_status` kept the key but lost or changed the reading, the `codex_weekly` assertion would fail. The described patch of `amc.latest_codex_weekly` takes effect because `read_windows` looks the name up in the host module's globals.
- **Existing tests (check 5):** the brief changes no existing test and says not to. The two `StatusUsage` tests keep proving what they prove.
- **`depends_on` (check 6):** both names exist in the plan's table and on disk. They are `wave-1/take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status` and `wave-2/trim-the-compact-status-and-the-stage-marker-and-share-the-lap-file-pattern`, the only earlier rows that name `claude/tests/test_usage.py`.
- **Other required parts:** `test` uses `TMPDIR` under `~/Projects/amc-probes` and removes the folder after, keeping the exit status. The brief covers the bite proof, pinning tests and new names, and says no rename is involved.

read: D/phase-6/wave-4/give-a-status-test-a-codex-weekly-reading.md, D/phase-6/plan.md, D/spec.md, R/docs/GLOSSARY.md, D/supporting/decisions/20261129T121550Z-merge-phase-6-add-fix-brief.md, D/phase-6/wave-1/take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status.md, R/claude/tests/test_usage.py, R/claude/scripts/amc_host.py, P/common/CHARTER.md, P/claude/CHARTER.md, P/common/GLOSSARY.md, P/claude/GLOSSARY.md, D/supporting/issue-candidates.md (`## C32` only), R/common/scripts/amc_check.py (`project_status` and the hook path, part only)

pass
