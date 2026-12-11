---
type: plan
summary: Trigger automatic GC in the Codex archive test on both Git versions.
---

# B119 test repair on main

The maintainer asked Codex to “fix B119 on main as it asks, under your own reviewed
plan.” The [handover](../codex-handover.md) leaves the choice of Git setting to Codex.

At `4a20c3a`, the unchanged archive test passed on Git 2.43.0. On Git 2.56.1
the commit returned successfully, but the `pre-auto-gc` marker was missing at
`codex/tests/test_iteration.py:148`. The fixture supplies enough loose objects to
trigger the `gc` task. Git 2.56.1 defaults to a strategy that omits that task.
With `maintenance.strategy=gc` supplied through the environment, the unchanged
test passed on both versions.

1. In `Archive.test_auto_gc_is_synchronous_and_releases_inherited_lock`, set
   `maintenance.strategy=gc` in the disposable repository before the guarded commit.
   Explain why the fixture selects the task whose threshold it exercises. Keep the
   real commit, hook marker, immediate recovery and exact archive-entry comparison.
   The only code diff belongs in `codex/tests/test_iteration.py`. On Git 2.56.1
   the handover's `maintenance.geometric-repack.auto=1` run exercised the default
   geometric strategy and passed the same hook and recovery checks. The production
   wrapper already handles that strategy and should honor the repository's choice.
2. Run the focused test on Git 2.43.0 and 2.56.1 without injected Git configuration.
   Prepend the system utility path from `getconf PATH` for 2.43.0. For 2.56.1,
   prepend `~/Projects/amc-probes/git-2.56.1-build/install/bin` from the reproducing build.
   Leave `GIT_EXEC_PATH` unset. Record `git --version` and `git --exec-path`
   in each test environment and check that the exec path belongs to the selected
   installation. Run the full Codex suite on 2.56.1. Give each run a disposable
   `TMPDIR` under `~/Projects/amc-probes` and disable Python bytecode writes.
3. Have Claude review this plan before editing the fixture, then review the diff
   and test results. Record the verdicts and any corrections. Once the fix is ready,
   remove the completed B119 entry, validate the backlog and run the leak and
   whitespace checks. Commit the reviewed fix and its records on local `main`.
