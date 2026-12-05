---
type: brief
summary: Remove the index guards from common (history check, current-context guard, inactive-review guard, symlink check, states refusal, parse_index checks) and the tests that exist only for them.
phase: 5
wave: 4
model: sonnet
effort: medium
depends_on: [wave-1/make-the-deliverable-start-one-commit, wave-3/remove-the-host-takeover-and-the-lifecycle-class, wave-3/remove-the-removed-deliverables-code-from-the-common-texts-and-guides]
files: [common/scripts/amc_context.py, common/scripts/amc_check.py, common/tests/test_deliverables.py]
test: "mkdir -p ~/Projects/amc-probes/remove-the-index-guards && export TMPDIR=~/Projects/amc-probes/remove-the-index-guards && export PYTHONDONTWRITEBYTECODE=1 && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && python3 -m unittest discover -s codex/tests; rc=$?; rm -rf ~/Projects/amc-probes/remove-the-index-guards; exit $rc"
status: merged
---

# Remove the index guards

## Task

Delete the index guards from `common/scripts/amc_context.py` and `common/scripts/amc_check.py`, and the tests that exist only for them. No guard, recovery path or fallback replaces any of them.

## Context

- Spec → `## Decisions`, "Deliverables code"; glossary `docs/GLOSSARY.md` → "index guards". Phase plan: `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md` → `## Approach` ("What goes", "What stays", "Leftover check") and `## Waves` → Wave 4, row 6.
- This brief runs after waves 1 and 3, which changed these files. Find code by name (`git grep -n`), not by line number. Check the base first: no `Lifecycle` class, `_Core()` only in `set_host`, `start_deliverable(root, title, slug, idea)` in CHK, `cmd_context` printing `deliverable_context(root).as_dict()`.
- In `common/scripts/amc_context.py`:
  - `_unique` (the `object_pairs_hook` rejecting duplicate keys) goes; `parse_index` calls `json.loads(blocks[0])` plain.
  - `parse_index` keeps: the header and the one `amc-deliverables` block are found, and the block's JSON loads; each failure raises `ContextError` (the existing messages may stay). Every other check goes: header `type`/`summary` check, block count, version/keys/entries shape, entry id/title/layout/slug checks, id order, and the active-is-last check. It returns the loaded value.
  - `render_index(value)` only renders: its `parse_index(text)` re-parse goes.
  - `contexts`' loop raising "Indexed intake is missing: ..." goes. `contexts` otherwise stays as it is (row 7 changes it).
  - `ID`, `SLUG`, `INDEX`, `safe_path` stay (`safe_path` guards the path of every read; `SLUG` is used by `start_deliverable`'s slug check). Remove only an import or name left unused.
- In `common/scripts/amc_check.py`:
  - `validate_deliverable_history` and `require_current_context` go. Their callers (four after wave 3's edits; find with `git grep -n require_current_context`: `approve`, `mark`, `review_admission` and the one the grep shows besides) read `deliverable_context(root)` instead. Where a caller passed `pin=`, drop it.
  - `cmd_review`: the `if context.index_hash and require_current_context(root).id != context.id` guard ("Cannot append a review to an inactive deliverable") goes.
  - `Source._path`: the `ls-tree` symlink check ("Committed deliverable path is a symlink") goes; the `safe_path` call and its `CheckError` stay.
  - `deliverable_states`: the refusal "A historical deliverable is not complete on main" goes; the function still returns the rows (status's `deliverables`).
  - `start_deliverable`: its `validate_deliverable_history` and `deliverable_states` calls go. It keeps the run lock, the checks of idea, one-line title, slug (`SLUG`, at most 64), clean `main`, and, with an index, that the current deliverable is complete (`deliverable_complete`).
- Stays: `deliverable_context`, `deliverable_complete`, `Source`, `contexts`, `resolve`, `context_for_path`, the `index_hash`, `pin` and `layout` code (row 7 removes them).
- Codex calls `require_current_context` only through lines handoff 1 removed (plan → "Codex in step", table row 4); the Codex suite must pass.
- Test file `common/tests/test_deliverables.py`, by test name:
  - `test_committed_slug_rename_cannot_retarget_mutations` (pins "immutable"), `test_stale_branch_cannot_mutate_new_deliverable` (pins "context changed") and `test_invalid_index_entries_are_not_treated_as_empty` go. The slug cases of the last live on in row 1's test (f).
  - Keep `test_symlink_escape_and_malformed_index_refuse` as it is: it pins `safe_path`'s "escapes" and a broken index raising `CheckError`, which `parse_index` still does. If it fails after your change, report why and do not weaken it.
  - Add the two tests below. Remove helpers or imports left unused (`copy`, `render_index`, `parse_index`: check each).
- Do not change another test. If another test fails because it relied on a guard, stop and say so in `unsettled:`.
- Leftover step, last, after the suites: `git grep -n -i -E 'validate_deliverable_history|require_current_context|_unique|Committed deliverable path is a symlink|Indexed intake is missing|Deliverable context changed|historical deliverable is not complete|inactive deliverable|IDs, layouts and slugs are immutable' -- common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md` returns only the new test's `hasattr` lines; `git grep -n require_current_context -- codex` returns nothing. A hit outside the three files goes in `unsettled:`.

## Tests that pin this behaviour

- `common/tests/test_deliverables.py`: the "immutable" history check, the "context changed" guard and the invalid-index-entries cases (all removed here); the symlink and malformed-index test (stays).
- `common/tests/test_amc_check.py`, `claude/tests/test_usage.py`: `git grep` for each message in the Leftover step finds no pin in them (checked at HEAD).
- `codex/tests/test_deliverables.py:165-174` pinned "Deliverable context changed"; handoff 1 removes it. Read-only.

## New names

- None. New tests in `common/tests/test_deliverables.py`:
  - `hasattr(amc, 'validate_deliverable_history')`, `hasattr(amc, 'require_current_context')` and `hasattr(amc_context, '_unique')` are all false.
  - `v = {'version': 1, 'active': 'd0001', 'entries': [{'id': 'd0001', 'title': 'First', 'layout': 'nested', 'slug': 'first', 'extra': True}]}`: `parse_index(render_index(v)) == v`.
