---
type: brief
summary: Remove the amc-controller.lock flock and the controller parameter of Lifecycle.locked in common/scripts/amc_context.py, keeping the run lock, with one test pinning both outcomes.
phase: 4
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [common/scripts/amc_context.py, common/tests/test_deliverables.py]
test: "export TMPDIR=~/Projects/amc-probes/drop-the-controller-lock-from-the-deliverable-start; mkdir -p $TMPDIR; python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests && claude plugin validate claude && python3 tools/backlog.py check; r=$?; rm -rf $TMPDIR; exit $r"
status: merged
---

# Drop the controller lock from the deliverable start

## Task

In `common/scripts/amc_context.py`, make `Lifecycle.locked` take no `controller` parameter and no
`.git/amc-controller.lock` flock; keep the run lock. Add one test for both outcomes.

## Context

Line numbers are at `861aafe4`; recheck with `git grep -n` before editing.

- Plan: `docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md` → `## Approach` ("The controller lock"),
  `## Waves` → `### Wave 1`, item 2. Spec: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions`.
- `locked(self, controller=False)` is `common/scripts/amc_context.py:227-248`. It opens `amc-controller.lock`
  (`:233`), takes `fcntl.flock(LOCK_EX | LOCK_NB)` unless `controller` (`:234-237`, refusal "A controller or host
  transition is running; resume it first"), then makes the run lock `amc-run.lock` with `O_CREAT | O_EXCL`
  (`:238-241`, refusal "Project run lock is held; resume or recover its owner first"), writes its JSON, yields
  and unlinks it (`:242-247`).
- Only Codex takes the controller flock (`codex/scripts/amc_manage.py:22-28`, around its controller at
  `codex/scripts/amc_run.py:890`). Codex starts a deliverable with `controller=True` inside it (`amc_run.py:709`).
  Codex's edit is not yours: `start` keeps accepting `controller`, so that call still works.
- Callers of `locked`: `start` (`:299`, `self.locked(controller)`), `recover` (`:439`) and `resolve_boundary`
  (`:515`), the last two with the default. After this change none of the three takes the flock; all keep the run lock.
- Change:
  - `locked(self)`: drop the `controller` parameter, the `with (self.common / 'amc-controller.lock').open('a')
    as mutex:` line with its flock, `try`/`except` and refusal (`:233-237`), and `import fcntl` (`:229`, the only
    use). Dedent the run-lock block one level; keep `contextlib` and `os`.
  - `start` (`:299`) calls `self.locked()`.
  - Leave `start`'s `controller` parameter (`:292`), `boundary`'s (`:250`), `controller_pid` (`:256`) and
    `self.boundary(current, controller)` (`:316`): row 5 removes them after Codex's change. `start` still passes
    `controller` to `boundary`.
- Do not change anything under `codex/` or any other file. `claude/tests/test_takeover.py:123` excludes
  `amc-controller.lock` from a listing; it passes unchanged.
- New test in `common/tests/test_deliverables.py`, in `Deliverables` (`setUp` gives `self.root`, `self.life`
  on a clean `main`; add `import fcntl` at the top). Expected values written out:
  - Hold `fcntl.flock(LOCK_EX)` on a second open of `self.root/'.git/amc-controller.lock'` (mode `'a'`), then
    `self.life.start('First', 'first', 'idea')` returns a journal whose `['id'] == 'd0001'`; release the hold
    afterwards (a `with` block).
  - In a second test method (`setUp` gives each a fresh project), create `self.root/'.git/amc-run.lock'`
    (`write_text('{}')`); `self.life.start('First', 'first', 'idea')` raises `ContextError` whose text holds
    "Project run lock is held", and the lock file is still there afterwards.
  - Name both tests so each names one outcome; do not read expected strings from the code.
- Last step, after the suites: `git grep -n -E "fcntl|amc-controller.lock" -- common/scripts` returns no line.
  `git grep -n controller -- common/scripts/amc_context.py` returns only `start`, `boundary` and `controller_pid`
  lines (`:250, 256, 292, 316`, shifted by the removed lines).
- `test` runs the Codex suite because Codex imports this script; it only runs it, never edits it or writes
  under `codex/` (`PYTHONDONTWRITEBYTECODE=1`). `TMPDIR` is in `~/Projects/amc-probes/<this brief's name>/`,
  removed after.

## Tests that pin this behaviour

- `claude/tests/test_takeover.py:123, 132` (read, not edited): the snapshot ignores `amc-controller.lock` and
  asserts `amc-run.lock` is gone after a refusal; both hold when the flock goes.
- No test in `common/tests`, `claude/tests`, `tools` or `codex/tests` pins the controller flock refusal
  (`grep -rn -E "transition is running|locked\(|controller=" common/tests claude/tests tools codex/tests`: none).
  Codex's `test_shared_runtime.py:40` holds Codex's own `controller_lock` around `grant-check`, which does not call
  `Lifecycle`.

## New names

- Two test methods in `Deliverables` (`common/tests/test_deliverables.py`): one for a start with another open file
  holding the `amc-controller.lock` flock succeeding, one for a start with `amc-run.lock` present raising
  `ContextError`.
