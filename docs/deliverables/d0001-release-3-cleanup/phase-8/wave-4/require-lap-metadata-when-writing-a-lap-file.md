---
type: brief
summary: Make render_lap's meta a required argument and drop its no-metadata path, now that Codex's tests pass metadata (C37).
phase: 8
wave: 4
model: sonnet
effort: medium
depends_on: [wave-3/write-codex-handoff-1]
files: [common/scripts/amc_check.py, common/tests/test_amc_check.py]
test: "P=$HOME/Projects/amc-probes/require-lap-metadata-when-writing-a-lap-file && mkdir -p $P && export TMPDIR=$P && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s common/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s claude/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools && claude plugin validate claude && PYTHONDONTWRITEBYTECODE=1 python3 tools/backlog.py check && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests && PYTHONDONTWRITEBYTECODE=1 python3 -c 'import sys,inspect;sys.path.insert(0,\"common/scripts\");import amc_check as a;assert inspect.signature(a.render_lap).parameters[\"meta\"].default is inspect.Parameter.empty' && PYTHONDONTWRITEBYTECODE=1 python3 -c 'import ast,glob,sys;bad=[(f,n.lineno) for f in glob.glob(\"common/tests/**/*.py\",recursive=True)+glob.glob(\"codex/tests/**/*.py\",recursive=True) for n in ast.walk(ast.parse(open(f).read())) if isinstance(n,ast.Call) and getattr(n.func,\"attr\",getattr(n.func,\"id\",None))==\"render_lap\" and len(n.args)<7 and not any(k.arg==\"meta\" for k in n.keywords)];print(bad);sys.exit(1 if bad else 0)' && ! grep -rIE 'meta=None, reviewed|before lap metadata existed' common claude tools codex AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md"
status: merged
---

# Require lap metadata when writing a lap file

## Task

In `common/scripts/amc_check.py`, make `render_lap`'s `meta` required and remove the path for a lap written with no metadata (candidate C37; spec → `## Decisions` "No compatibility with earlier releases"). In `common/tests/test_amc_check.py`, make the one call without metadata pass `ReviewCommand.META`. No guard, recovery path or fallback is added.

## Context

- Today's `render_lap` (`common/scripts/amc_check.py:662-688`, rechecked at HEAD `324b3b4a`):
  - `:662` `def render_lap(reply, prompt, summary, lap, phase, open_findings, meta=None, reviewed=None):`
  - `:663` docstring `"""The lap file. `meta` is None only for a lap file written before lap metadata existed."""`
  - `:664` `reviewer = meta["provider"] if meta else "codex"`
  - `:668-670` `if meta:` guards the four reviewer lines (`reviewer:`, `<reviewer>_session:`, `reviewer_model:`, `reviewer_effort:`).
- Write exactly:
  - signature `def render_lap(reply, prompt, summary, lap, phase, open_findings, meta, reviewed=None):`
  - docstring `"""The lap file, with the reviewer's provider, session, model and effort from `meta`."""`
  - `reviewer = meta["provider"]`
  - the `head += [f"reviewer: ...` lines unconditional (no `if meta:`), same text and order as `:669-670`.
- The one non-test caller, `cmd_review` (`:723-724`), already passes `meta` (validated at `:719`); it does not change.
- Test call to fix: `common/tests/test_amc_check.py:815-816` (class `LapPastTheLimit`, method `laps`) passes six positional arguments, ending `'fixture', n, None, carried`. Add `ReviewCommand.META` as the seventh positional argument (`carried` is `open_findings`, so `meta` follows it). `ReviewCommand.META` is at `:345`, and the class's `:826` already uses it; the class docstring (`:798-800`) asks for "plain metadata", so it does not change.
- Codex's calls (not yours to edit; you never write under `codex/`): the plan leaves the three no-metadata calls (the plan's four tests) `codex/tests/test_review_sessions.py:491, 513, 570` (and `:472` already passes seven arguments) to Codex's commit, made before this wave. At drafting, `git grep -n 'render_lap(' -- codex/tests` shows `:472` (7 positional), `:491`, `:513`, `:570` (6 positional) and `test_runtime.py:115` (`meta=`). Recheck it at your base. A Codex call still without metadata is not yours to fix: report it in `unsettled:`, a blocker for the owner.
- Base for any diff: `git merge-base amc/d0001/phase-8 HEAD` (this brief's own base on the phase branch).
- Leftover check S4 (plan → "Leftover check"): `meta=None, reviewed|before lap metadata existed` over `common claude tools codex AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md` gives 2 hits today, both in `amc_check.py` (`:662`, `:663`); after, none. TA's `review` helper (`ReviewCommand`) stays. A hit outside your files goes in your `unsettled:` line.
- `test` (bash joined with `&&`, run from the project root): sets `TMPDIR` to `$HOME/Projects/amc-probes/require-lap-metadata-when-writing-a-lap-file/` (outside the worktree and `/tmp`; it does not remove it), runs the spec's five `checks`, then the Codex suite (`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests`), then the signature check, the `ast` walk and S4 last.
  - Measured in phase 7: the Codex suite ran 307 tests in about 150 seconds. A passing run prints "FAIL synthetic failure" in its output (the plan's risk report): rely on the command's exit status through the `&&` chain; never search the suite's output.
  - If your permissions refuse a command the `test` gives, try no other form: report the refusal in `unsettled:`, a blocker for the owner.
- The `ast` walk finds every `render_lap(` call in `common/tests` and `codex/tests` and requires seven positional arguments or a `meta=` keyword.

## Tests that pin this behaviour

- `common/tests/test_amc_check.py`: `LapPastTheLimit.laps` (`:815`) calls `render_lap` with no metadata; `ReviewCommand` (`:345`) checks the lap file `cmd_review` writes, metadata included.
- `codex/tests/test_review_sessions.py` (`:472, 491, 513, 570`) and `codex/tests/test_runtime.py:115`: Codex's calls, Codex's part (plan → "Codex in step").
- `claude/tests`, `tools`: none call `render_lap`.

## New names

none
