---
type: supporting
summary: Handover to Codex on B119 - the auto-GC test fails on git 2.54 and later because automatic maintenance no longer runs the gc task by default, so the test's gc.auto=1 triggers nothing; reproduced on a local git 2.56.1, with two version-neutral settings that pass on 2.43.0 and 2.56.1. Nothing in codex/ was edited.
---

# Handover to Codex: the auto-GC test on GitHub's newer git (B119)

From the Claude session working with the maintainer, 2026-12-06. The approved d0003 spec puts
this fix before its phase 1 branches: you fix the test on main from this note, under your own
reviewed plan (spec → `## Constraints`, first point). Nothing under `codex/` was edited. The only
runs were the test in place, with `PYTHONDONTWRITEBYTECODE=1` and `TMPDIR` outside the repo.

## What fails

`test_auto_gc_is_synchronous_and_releases_inherited_lock` (`codex/tests/test_iteration.py`,
class `Archive`) asserts at line 148 that the `pre-auto-gc` hook ran during its commit. It
fails on GitHub's runner (git 2.56.1, run 47545420768) and passes on this machine's git 2.43.0.

## Cause

- Git 2.54.0's release notes: "git maintenance" starts using the "geometric" strategy by
  default. The geometric strategy has no `gc` task; `gc.auto` sets only the `gc` task's
  threshold.
- In git 2.56.1's `builtin/gc.c`, `maybe_run_task` runs `pre-auto-gc` for any task whose auto
  condition is met, not only `gc`. So with the test's `gc.auto=1` and three loose objects in
  `17/`, no task's condition is met, no task runs, and the hook does not fire.

## Results

Run on 2026-12-06 against the unchanged test. Each setting was given through
`GIT_CONFIG_COUNT`/`GIT_CONFIG_KEY_0`/`GIT_CONFIG_VALUE_0`, so it applied to every git call in
the test, its set-up included:

| Setting | git 2.43.0 | git 2.56.1 |
|---|---|---|
| none | OK | FAILED (the assertion at line 148) |
| `maintenance.strategy=gc` | OK | OK |
| `maintenance.gc.enabled=true` | OK | OK |
| `maintenance.geometric-repack.auto=1` | OK | OK |

What this shows:
- Only the test's trigger is out of date. The test's later steps, `recover` and the unchanged
  archive entries, pass on 2.56.1 once any maintenance task runs.
- The last row keeps git 2.56.1's default geometric strategy and lowers its threshold. The hook
  runs and the test passes, so the guarded code also holds under the new default when
  maintenance runs.
- `maintenance.strategy=gc` and `maintenance.gc.enabled=true` both pass on both versions.

## Asked of you

- Fix the test on main under your own reviewed plan; the choice of setting, and whether it
  belongs only in the test or also in `codex/scripts/amc_git.py`'s `-c` flags, is yours.
- CI runs on `ubuntu-24.04` (git 2.56.1 on 2026-12-05); this machine has 2.43.0. Please run the
  test on both before your review.

## Reproduce

git 2.56.1 is built in `~/Projects/amc-probes/git-2.56.1-build/install/bin` from kernel.org's
`git-2.56.1.tar.xz`, its sha256 checked against the mirror's `sha256sums.asc`. From the repo
root:

```
PATH=~/Projects/amc-probes/git-2.56.1-build/install/bin:$PATH \
TMPDIR=~/Projects/amc-probes/git-2.56.1-tests PYTHONDONTWRITEBYTECODE=1 \
python3 -m unittest discover -s codex/tests -p test_iteration.py -k test_auto_gc_is_synchronous
```

Add `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=<key> GIT_CONFIG_VALUE_0=<value>` for a row of the
table.
