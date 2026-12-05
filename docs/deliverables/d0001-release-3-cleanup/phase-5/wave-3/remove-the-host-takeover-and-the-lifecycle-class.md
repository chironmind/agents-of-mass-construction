---
type: brief
summary: Remove the host takeover (boundary hooks, context --boundary, deliverable-resolve) and class Lifecycle; start_deliverable takes the run lock itself and calls no hook.
phase: 5
wave: 3
model: sonnet
effort: high
depends_on: [wave-1/make-the-deliverable-start-one-commit, wave-1/move-the-test-fixtures-to-the-folder-per-deliverable-layout, wave-2/write-codex-handoff-1]
files: [common/scripts/amc_context.py, common/scripts/amc_check.py, claude/scripts/amc_host.py, common/tests/fixture_host/scripts/amc_host.py, common/tests/test_deliverables.py, claude/tests/test_usage.py, claude/tests/test_host_layer.py]
test: "set -e; T=$HOME/Projects/amc-probes/remove-the-host-takeover-and-the-lifecycle-class; rm -rf \"$T\"; mkdir -p \"$T\"; export TMPDIR=\"$T\" PYTHONDONTWRITEBYTECODE=1; rc=0; { python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && python3 -m unittest discover -s codex/tests; } || rc=$?; rm -rf \"$T\"; exit $rc"
status: merged
---

# Remove the host takeover and the Lifecycle class

## Task

Delete the host takeover and `class Lifecycle`. `start_deliverable` takes the run lock itself and calls no host hook. `context` prints the context only. `deliverable-resolve` and `context --boundary` are gone. Nothing else changes; add no guard, recovery path or fallback.

## Context

- Spec → `## Decisions` ("Deliverables code", "Host takeover" in `docs/GLOSSARY.md`); plan → `## Approach` ("What goes", "What stays", "Codex in step"), `### Wave 3`, row 4. Line numbers below are at `2d72a935`, before waves 1 and 2: find each name with `git grep -n` and read the code as it is.
- Start only if the wave-3 condition holds, else edit nothing and say so in `unsettled:`. Its base holds a commit after wave 2's merge that changes `codex/` (`git log --oneline <wave 2's merge>.. -- codex`); `git grep -nE "Lifecycle|_Core\(\)|require_current_context|'--boundary'|\.index_hash\b|\.pin\b|\.layout\b" -- codex` prints nothing; `git worktree list` shows the main checkout and no worktree but this brief's and the one for "Remove the removed deliverables code from the common texts and guides"; `git -C <main checkout> status --porcelain` is empty.
- After wave 1, `start_deliverable(root, title, slug, idea)` in `common/scripts/amc_check.py` holds `amc_context.Lifecycle(_Core(), root).locked()` and, when `_hook('deliverable_boundary')` is set, refuses on `.boundary(current)`'s pending items. `Lifecycle` keeps `__init__`, `locked`, `boundary`, `decision`, `resolve_boundary` and a `start` that calls `start_deliverable` (plan → "Wave 1", row 1).
- `common/scripts/amc_context.py`: `class Lifecycle` (`:167` to its end) goes whole, with imports it leaves unused (`hashlib`, `dataclass`, `re`, `json` stay only where something else uses them; check each). `Context`, `contexts`, `resolve`, `safe_path`, `parse_index`, `render_index` stay.
- `common/scripts/amc_check.py`:
  - `locked` (`amc_context.py:223-238`) is the run lock: `os.open(<common dir>/'amc-run.lock', O_WRONLY|O_CREAT|O_EXCL, 0o600)`, on `FileExistsError` raise `ContextError('Project run lock is held; resume or recover its owner first')` (same text; phase 4's `test_deliverables.py` pins it), write `{'what': 'deliverable boundary', 'pid': os.getpid()}`, unlink in `finally`. Put it in `start_deliverable` (a small contextmanager or inline `try/finally`), the common dir from `_require_common(root)` (`:1285`, stays: `amc_host.py:554` and two commands use it). Drop the `'what'` text's word "boundary": write `'deliverable start'`.
  - `start_deliverable` drops the `_hook('deliverable_boundary')` check and its `.boundary` call.
  - `cmd_context` (`:808-815`) prints `json.dumps(deliverable_context(args.root).as_dict(), indent=2)`; the `--boundary` argument (`:1371`) goes.
  - `cmd_deliverable_resolve` (`:838-844`), its parser (`:1382-1384`) and its table entry (`:1472`) go.
  - `_Core` stays (`set_host`: `module.core = _Core()`, `:124`); every other `_Core()` call goes with `Lifecycle`.
  - Docstring `:40-42` lists hooks; it names no boundary hook, leave it.
- `claude/scripts/amc_host.py`: the module docstring lines `:19-20` (`deliverable_boundary(root, context) ...` two lines) go; the section `:637-679` (`# ---- the deliverable boundary` comment, `_boundary`, `deliverable_boundary`) goes. `_require_common` (`:36`) stays: `:554` uses it. Drop imports left unused (`re`, `subprocess` only if nothing else uses them).
- `common/tests/fixture_host/scripts/amc_host.py` holds only the two hooks: `git rm` it. Leave `defaults.json` (`test_amc_check.py:2-3` says the fixture host has no `amc_host.py`; `set_host` runs with `HOST_MODULE` `None`).
- Codex's own suite stays green: it has its own host hooks (`codex/tests/test_runtime.py:148, 156`) and by this wave calls none of the removed names.

## Tests that pin this behaviour

- `claude/tests/test_usage.py` → class `Boundary` (`:506-552`): the Claude hook's pending items and `context --boundary`. Deleted. Its module docstring (`:3`, "boundary hooks") and the `DeliverableAttribution` fixtures stay; fix the docstring wording.
- `claude/tests/test_host_layer.py` → class `Deliverables`: `test_the_host_file_names_the_boundary_as_the_hook_reports_it` (`:98-106`) pins "Deliverable boundary" in the host file, `"brief-recovery"` in the hook and `deliverable-resolve`. Deleted; the class docstring (`:94-96`) loses "and the host file names the boundary's kinds as the hook reports them". `:243` (`"the deliverable boundary hook"` in "Host-specific files") stays only until the Claude texts brief (row 8), which must drop `"the deliverable boundary hook"` from that test's list when it edits `host-claude.md:374`.
- `common/tests/test_deliverables.py`: the hook test (`test_missing_hook_and_pending_intent_block_without_writes`, patched `boundary` after wave 1) and `Lifecycle` in the import line go; a leftover `self.life` goes with it. Phase 4's lock pin (`:83-89`) stays and must pass unchanged.
- `common/tests/test_amc_check.py` runs the fixture host with no hooks module: unchanged, must pass.
- `claude/tests/test_takeover.py` was deleted in wave 1; Codex's tests pin nothing removed here (checked: `git grep -nE "deliverable_boundary|--boundary|Lifecycle" -- codex/tests` after Codex's change shows only Codex's own hooks).

## New names

None, but the lock helper in `start_deliverable` (a local contextmanager or inline block holding `amc-run.lock`, as `Lifecycle.locked` did).

New tests, in `common/tests/test_deliverables.py`, values written out:
- `run('context', '--root', root, '--boundary')` and `run('deliverable-resolve', '--root', root, '--decision', 'x.md')` each raise `SystemExit` with code 2 (argparse usage error; use the file's `run` helper and `assertRaises(SystemExit)`).
- With `patch.object(amc, '_hook', side_effect=lambda name: (lambda *a, **k: (_ for _ in ()).throw(AssertionError(name))) if name == 'deliverable_boundary' else None)`, `amc.start_deliverable(root, 'First', 'first', 'idea')['id'] == 'd0001'`.
- `hasattr(amc_context, 'Lifecycle')` is false (import `amc_context` as the file's other tests do).
- `"def deliverable_boundary"` is not in the text of `claude/scripts/amc_host.py` (in `claude/tests/test_host_layer.py`'s `Deliverables` class, path built from its `CLAUDE` constant).
- The held-lock case: with `amc-run.lock` already present in the common dir, `start_deliverable` raises `ContextError` matching "Project run lock is held" (phase 4's test; keep it) and the lock file is still there afterwards; after a successful start the lock file is gone.

## Leftover check

Last step, after the test passes. Over this brief's seven files, `git grep -n -i -E 'deliverable_boundary|resolve_boundary|deliverable-resolve|--boundary|brief-recovery|pending intent|takeover|host transition|withdraw|Lifecycle|_Core\(\)'` returns only `common/scripts/amc_check.py`'s `module.core = _Core()` and `claude/tests/test_host_layer.py:243`, plus this brief's new test lines that name a removed thing to show it gone. Texts naming the takeover (`claude/reference/host-claude.md`, `AGENTS.md`, `claude/AGENTS.md`) are other briefs'; a hit outside the seven files goes in `unsettled:`.
