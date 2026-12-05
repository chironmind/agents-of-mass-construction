---
type: brief
summary: Make deliverable-start one commit as check.start_deliverable; delete the start journal, recover, abandon, legacy hand-over, AGENTS.md block, pending_starts/start_blockers and test_takeover.py.
phase: 5
wave: 1
model: sonnet
effort: high
depends_on: []
files: [common/scripts/amc_context.py, common/scripts/amc_check.py, common/tests/test_deliverables.py, claude/tests/test_takeover.py]
test: "D=$HOME/Projects/amc-probes/make-the-deliverable-start-one-commit && mkdir -p \"$D\" && ( export TMPDIR=\"$D\" PYTHONDONTWRITEBYTECODE=1 && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && python3 -m unittest discover -s codex/tests ); s=$?; rm -rf \"$D\"; exit $s"
status: merged
---

# Make the deliverable start one commit

## Task

A deliverable start is one `git commit --only`, with no journal, recover, abandon, legacy hand-over or AGENTS.md
block. `deliverable-start` runs it as `start_deliverable(root, title, slug, idea)` in `common/scripts/amc_check.py`.
Delete what the start no longer needs. Prefer deleting to adapting; leave no unused import or caller.

## Context

Line numbers are at `2d72a935` (the branch base); recheck them with `git grep -n`. CTX = `common/scripts/amc_context.py`,
CHK = `common/scripts/amc_check.py`, TD = `common/tests/test_deliverables.py`. Plan:
`docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md` → `## Approach`, `### Wave 1`. Codex still calls
`Lifecycle(check._Core(), root).start(...)` and the host `deliverable_boundary` hook until Codex's handoff 1 and row 4,
so those calls must keep working (the Codex suite is in `test`). No guard, recovery path or fallback is added.

**CHK `start_deliverable`**, near `cmd_deliverable_start` (`:819-826`), which calls it and prints `as_dict()`. It raises
`amc_context.ContextError`, as `Lifecycle.start` did. In order:
1. Idea nonempty and title nonempty one line (CTX `:283-286`, same messages); slug a `amc_context.SLUG` full match, at
   most 64 characters, else `ContextError`.
2. `with amc_context.Lifecycle(_Core(), root).locked():` (CTX `:223-238`, message "Project run lock is held; resume or
   recover its owner first", pinned by TD `:83-89`). Inside, until row 4:
3. Clean `main` as `_clean_main` (CTX `:257-265`: branch `main`, empty `git status --porcelain`, no `MERGE_HEAD`,
   `CHERRY_PICK_HEAD`, `REVERT_HEAD`, `rebase-merge`, `rebase-apply`, `sequencer`), through `_git`/`_git_run`, same messages.
4. `validate_deliverable_history(root)` and `deliverable_states(root)` stay until row 6 (as CTX `:291, 303`).
5. With an index (`amc_context.index(Source(root, 'HEAD'))` gives a value), the current deliverable must be complete:
   `deliverable_complete(root, current)` else "The current deliverable is unfinished; resume it or revise its scope"
   (TD `:215`). With no index, no check and no entries.
6. Only when `_hook('deliverable_boundary')` is not `None`: refuse as CTX `:304-306` does, through
   `amc_context.Lifecycle(_Core(), root).boundary(current)`. With no hook, go ahead (the old "lacks deliverable_boundary"
   refusal goes).
7. Next id = `d` + (highest entry id number + 1), 4 digits, `d0001` with no entries (no journal ids, no reserved-ID scan).
   Entry `{'id', 'title', 'layout': 'nested', 'slug'}`; index `{'version': 1, 'active': id, 'entries': entries + [entry]}`
   through `render_index`.
8. Write four files with `safe_path`, creating parents, no overwrite guard: `docs/deliverables.md`;
   `<base>/supporting/intake.md` as CTX `:312-314` (keep `rough_idea_hash`: `codex/scripts/amc_run.py:717` reads it);
   `docs/supporting/handoff.md` as CTX `:326` with `Active deliverable: \`<id>\`. Intake: \`<intake path>\`.\nCurrent
   handoff: \`<handoff path>\`. Spec: \`<spec path>\`.\n` (no legacy line); `<base>/supporting/handoff.md` as CTX `:327-329`.
9. `git add -- <the four>` then `git commit --only -m "intake: start deliverable <id>" -- <the four>`; no trailer. Return
   `context.as_dict()` for the new `Context` (build it from the entry and the index text as CTX `:311`).
A failed step before the commit leaves its writes in the tree for `git status` to show; no recovery code.

**CTX** keeps `__init__` (drop `journals`), `locked`, `boundary`, `decision`, `resolve_boundary`, and a `start(self, title,
slug, idea)` that returns `self.core.start_deliverable(self.root, title, slug, idea)`. Everything else in `Lifecycle` goes:
`git`, `_write`, `save`, `records`, `pending`, `_clean_main`, `_next_id`, `_committed`, `_resume`, `recover`, `_abandon`,
the journal, legacy checks, snapshot and link (`:295-301, 307, 316-325`) and the AGENTS.md block (`:330-349`). Remove
imports left unused.

**CHK** also: delete `cmd_deliverable_recover` (`:829-835`), its parser (`:1378-1381`) and map entry (`:1471`); delete
`pending_starts` and its use (`:1134-1140`), the `start_blockers` key (`:1163`) and its name in the compact tuple (`:1188`).

**Tests.** `git rm claude/tests/test_takeover.py` (it runs Codex's `transition`, a Claude-into-Codex call; plan → "For the
owner", choice 4). TD: delete `decision` (`:59-65`), `interrupt_start` (`:67-75`), the AGENTS.md tests (`:154-175`), legacy
(`:190-216`) except the "unfinished" refusal moved into new (e), and journal tests (`:239-278`); `self.life.start(...)`
becomes `amc.start_deliverable(self.root, ...)` (return value is the dict); remove `base64` and other unused imports; fix
the module docstring. `:228-237` becomes two tests: with `Lifecycle.boundary` patched on the class (`patch.object(Lifecycle,
'boundary', return_value={'host': 'fixture', 'pending': [{'id': 'q1', 'kind': 'question', 'record': 'saved', 'resume':
'resume q1'}]})`) a start raises `ContextError` matching "pending intent", `git status --porcelain` empty, HEAD unchanged;
with `patch.object(amc, '_hook', return_value=None)` the start gives `id == 'd0001'`.

New tests in TD, expected values written out (not read back from the code):
- (a) `start_deliverable(root, 'First', 'first', 'idea')` adds one commit (`git rev-list --count` rises by 1), subject
  `intake: start deliverable d0001`, files exactly `docs/deliverables.md`, `docs/supporting/handoff.md`,
  `docs/deliverables/d0001-first/supporting/intake.md`, `docs/deliverables/d0001-first/supporting/handoff.md`;
  `git status --porcelain` empty; `.git/amc-deliverable-starts` does not exist.
- (b) a committed `AGENTS.md` `Owner\n<!-- AMC:START -->\nx\n<!-- AMC:END -->\n` is byte-identical after a start and not in
  that commit.
- (c) no index; committed at those literal paths (as TD `:190-195` has them): `docs/supporting/intake.md` (`status: done`),
  approved `docs/spec.md`, `docs/phase-1/closeout.md`, `docs/phase-2/closeout.md`, `docs/supporting/handoff.md`: the start
  gives `d0001` and `docs/supporting/legacy-d0001-handoff.md` does not exist.
- (d) `run('deliverable-recover', '--root', root, '--transaction', 'a'*32)` raises `SystemExit` with code 2;
  `project_status(root)` has no `start_blockers` key.
- (e) `Second` after `First` (not finished) raises `ContextError` matching "unfinished"; HEAD unchanged.
- (f) slugs `'../escape'`, `'/absolute'`, `'x'*65` each raise `ContextError`; `git status --porcelain` empty.

**Last step (leftover check).** Over the four files `git grep -n -i -E 'amc-deliverable-starts|deliverable-recover|
AMC-Deliverable-Transaction|amc-deliverable-recovery|start-recovery|start_blockers|pending_starts|legacy-d0001-handoff|
AMC:DELIVERABLE|reserved_id|_abandon|interrupted start|start transaction|the transaction|start journal|\.recover\(|
\.pending\(\)'` returns only your new tests' lines naming a removed thing (a, c, d). Other hits (S5 paths, `Lifecycle`,
`legacy`, `index_hash`) belong to later rows; a hit outside these files goes in your report as `unsettled:`.

## Tests that pin this behaviour

- `common/tests/test_deliverables.py`: the start, run lock, journal, recovery, AGENTS.md block, legacy hand-over,
  pending-intent and hook behaviour (in `files`).
- `claude/tests/test_takeover.py`: runs Codex's `transition` and the legacy hand-over (`nest()`); deleted (in `files`).
- `codex/tests/test_deliverables.py:13, 137` and `codex/tests/test_iteration.py:552`: Codex's calls to `Lifecycle.start`
  and its pending-intent pin; read-only, keep passing through `Lifecycle.start` and the hook call.
- `claude/tests/test_host_layer.py:134` names `s.start_blockers` in the progress page; not changed here (row 8), the page is
  not touched.
- A search over `common/tests`, `claude/tests`, `tools` for `deliverable-recover`, `pending_starts`, `start_blockers`,
  `amc-deliverable-starts`, `Lifecycle` and `.recover(` found no other file; no test file was added to `files`.

## New names

- `start_deliverable(root, title, slug, idea)` in `common/scripts/amc_check.py`: checks, then writes and commits the new
  deliverable's four files as one commit; returns the new context's `as_dict()`.
- No other new function, class, file, key or flag.
