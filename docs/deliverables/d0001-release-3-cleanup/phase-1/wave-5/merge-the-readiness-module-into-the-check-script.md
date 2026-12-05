---
type: brief
summary: Move `common/scripts/amc_readiness.py` into `common/scripts/amc_check.py` with no behaviour change, rename its functions, delete the module and re-point the backlog's Touches lines (S35).
phase: 1
wave: 5
model: opus
effort: high
depends_on: [wave-1/remove-the-demo-tools, wave-1/write-codex-handoff-1-and-add-the-readiness-names-it-gives-codex, wave-2/remove-unused-host-code, wave-4/merge-the-committed-checks-into-one]
files: [common/scripts/amc_check.py, common/scripts/amc_readiness.py, common/tests/test_readiness.py, common/tests/test_amc_check.py, common/tests/test_deliverables.py, claude/tests/test_host_layer.py, docs/BACKLOG.md]
test: "mkdir -p $HOME/Projects/amc-probes/d0001-p1-b7 && export TMPDIR=$HOME/Projects/amc-probes/d0001-p1-b7 && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests -p test_host_layer.py && python3 tools/backlog.py check"
status: merged
---

# Merge the readiness module into the check script

## Task

S35, with no behaviour change: move every function and constant of `common/scripts/amc_readiness.py`
into `common/scripts/amc_check.py`, rename as `## Context` gives, delete `amc_readiness.py`, and
re-point the `docs/BACKLOG.md` Touches lines that name it. Run the Codex search first, then the
leftover check last.

## Context

Plan: `docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md` → `### S22 and S35`, "Brief 7";
`### Leftover checks`, row 7; `### Codex handoff 1`. Line numbers below are the plan's, at 33a2c68c,
before briefs 3 to 6 changed these files: find each name with `grep -n`, not by line. Briefs 1 to 6
are merged: the module is already shorter (S6, S7, S10, S12 removed) and holds brief 6's `committed`
calls. Merge what is there; do not restore or change any of that.

First step, before any change, read-only on `codex/` (change nothing under it, Bash included):
`git grep -nw readiness_policy -- codex`. Handoff 1 allows no hit after Codex's change. A hit means
build nothing and report a blocker naming S35 in the final message. Also run
`git grep -n amc_readiness -- codex`: it must find nothing.

The move (the audit's first option):
- Every function of `amc_readiness.py` drops its `core` parameter and calls the `amc_check.py` names
  directly (`core._review_bytes` becomes `_review_bytes`, `core.CheckError` becomes `CheckError`,
  `core.Source` becomes `Source`, `core._git`, `core._git_ok`, `core._git_run`,
  `core._open_findings_text`, `core._saved_review_text`, `core.parse_frontmatter_text`,
  `core.VERDICTS`, `core._review_hash`, and the `committed` brief 6 added, and so on). `core.amc_context`
  becomes `amc_context`, imported at `amc_check.py:67`.
- Public renames: `policy` becomes `readiness_adoption`, `triage` becomes `readiness_triage`,
  `effective` becomes `readiness_effective`, `known_issue` becomes `readiness_known_issue`.
  `amc_check.py` has a local `effective` in `_reviews` (about 1196): leave it alone.
- Private helpers take the prefix `_readiness_`: `_saved`, `_block`, `_review`, `_line_in`, `_listed`,
  `_in_history`, `_answered`, whichever of them brief 6 left.
- Constants keep their names: `POLICY_PATH`, `POLICY`, `ROW`, `NEEDS`, `ORIGINS`, `_UNBOUND` (brief 6
  added it, `_UNBOUND = object()`, as the default of `_review`'s `digest`: it moves with `_review`, which
  becomes `_readiness_review`, and that default stays this sentinel so a null `sha256` is still refused).
  `KNOWN_ISSUES` is
  already at `amc_check.py:413`: keep that one only, with the same value. Check that no moved name
  collides with an `amc_check.py` name (`ROW`, `NEEDS`, `POLICY` especially); on a collision, report a
  blocker, never rename the other one.
- Delete the import at `amc_check.py:66` (`import amc_readiness as readiness_policy`) and
  `common/scripts/amc_readiness.py`. Add the `hashlib` and `re` imports the moved code needs if
  `amc_check.py` lacks them.
- Brief 2's forwards `POLICY_PATH = readiness_policy.POLICY_PATH` and `readiness_adoption(src)` keep
  their names and get the moved code: delete the forward lines and leave one `POLICY_PATH` and one
  `readiness_adoption(src)` (the moved `policy`). Codex calls `check.readiness_adoption` and
  `check.POLICY_PATH` (`codex/scripts/amc_policy_adoption.py:15, 38, 136`;
  `codex/tests/test_review_sessions.py:174`) and `check._Core`, which stays.
- Every call of the module in `amc_check.py` (`readiness_policy.known_issue(_Core(), …)` in
  `issue_provenance`, `review_readiness`, `cmd_readiness`, `_reviews`, `compact_status`/status) calls
  the new name without `_Core()`. `readiness_policy.POLICY` becomes `POLICY`.
- `readiness_known_issue` keeps `issue_provenance`'s call and its three outcomes: `False` for a
  decision record with no triage block, `True` for a matching deferred or accepted row, a `CheckError`
  otherwise. No error text changes.
- `claude/tests/test_host_layer.py` (`test_candidate_issues_keep_their_four_parts…`, about 169-177):
  drop `sys.path.insert` and `import amc_readiness`, and remove `import sys` (line 12) if nothing else in
  the file uses it (line 168 is its only use today); read `ORIGINS` from `amc_check` instead. The file
  imports no `amc_check`, so use the `importlib.util` loader as `common/tests/test_amc_check.py:21` does
  (`spec_from_file_location` on `common/scripts/amc_check.py`); add no new path hack.
- `_Core()` stays in `set_host` and the five `Lifecycle(_Core(), …)` calls.

`docs/BACKLOG.md`: `python3 tools/backlog.py check` reads each entry's Touches and, for a done entry,
also at the parent of its first commit (`tools/backlog.py:338-380, 412-441`). The file's deletion makes
open B20 (`## B20`), B21 and B22 fail, and done B3's items `_answered`, `_in_history`, `_line_in`.
Change these `### Touches` lines only:
- B20: `common/scripts/amc_readiness.py → effective` becomes `common/scripts/amc_check.py → readiness_effective`
  (merge into B20's existing `amc_check.py` line; keep that line sorted as the file keeps it).
- B21: `→ effective; _saved; _block` becomes, in its `amc_check.py` line, `readiness_effective;
  _readiness_saved; _readiness_block`.
- B22: `→ _block; _line_in; policy; _answered` becomes `_readiness_block; _readiness_line_in;
  readiness_adoption; _readiness_answered`, in its `amc_check.py` line.
- B3: re-point only `_answered`, `_in_history`, `_line_in` to their new `_readiness_` names in an
  `amc_check.py` line; the rest of B3's `amc_readiness.py` line and B4's line stay as they are. Run
  `check`: if a stayed line still errors, report a blocker with the error text, never edit more.
- B44's `### What is known` "Now:" line cites `amc_readiness.py:172` in prose: not a Touches line, stays.
- The three `docs/KNOWN-ISSUES.md` lines whose location is `common/scripts/amc_readiness.py` (Implementation
  L1-4 and the two R3 L1-3 lines): do not change them
  (not in `files`; release 2's `issues` check reads only added lines; phase `backlog-and-records`
  handles them).
- `docs/GLOSSARY.md` → "deferral machinery" is not this brief's.

Tests: no test calls the module directly (`git grep -n "readiness_policy\|amc_readiness"` over
`common/tests`, `claude/tests`, `tools` finds only `test_host_layer.py`). Edit the other test files
only where a name they use moved; weaken, skip or delete no test. `test_readiness.py`'s test of
brief 2's two names must pass unchanged against the moved code.

Run the suites with `TMPDIR=$HOME/Projects/amc-probes/d0001-p1-b7` (the `test` field creates it); remove
that folder after the last suite and the leftover check (`AGENTS.md` → `## Commands`). The Codex suite is
the session's, not yours. A Codex call of a name you removed is a blocker.

Leftover check, the last step after the suites: `git grep -n` of `amc_readiness` and `readiness_policy`
over `common`, `claude`, `codex`, `tools`, `AGENTS.md`, `CLAUDE.md` and `docs/` less the records
(`docs/supporting`, `docs/deliverables`, `docs/deliverables.md`) returns only: `docs/KNOWN-ISSUES.md`'s
three lines located at `common/scripts/amc_readiness.py`, B3's and B4's remaining Touches lines and B44's "Now:" line in `docs/BACKLOG.md`.
Over `common/scripts/amc_check.py`: `_Core()` only in `set_host` and the five `Lifecycle(_Core(), …)`
calls, and no `\bcore\.`. Duplicates: `grep -oE '^def [A-Za-z_]+' common/scripts/amc_check.py | sort | uniq -d`
and `grep -oE '^[A-Z_]+ =' common/scripts/amc_check.py | sort | uniq -d` print nothing. Another hit in
your files: remove it. Any other hit, `codex/` included: a blocker in your report, never edited.

## Tests that pin this behaviour

- `common/tests/test_readiness.py`: policy adoption, triage, `effective`, `known_issue` outcomes
  (`readiness`, `review_readiness`, `status`) through `amc_check`; `claude/tests/test_host_layer.py`
  reads `ORIGINS`.
- `common/tests/test_amc_check.py`: `issue_provenance` (about 1026-1060), review readiness and the
  "committed and unchanged" texts.
- `common/tests/test_deliverables.py:176-186`: `review_readiness` and `issue_provenance` through
  `Records`.
- `claude/tests/test_host_layer.py:169-177`: `ORIGINS` equals the origins the agent texts list.

## New names

- `readiness_adoption(src)`, `readiness_triage`, `readiness_effective`, `readiness_known_issue`:
  in `amc_check.py`, the moved `policy`, `triage`, `effective`, `known_issue` (the first exists from
  brief 2).
- `_readiness_saved`, `_readiness_block`, `_readiness_review`, `_readiness_line_in`,
  `_readiness_listed`, `_readiness_in_history`, `_readiness_answered`: the moved private helpers.
- Constants `POLICY`, `ROW`, `NEEDS`, `ORIGINS`, `_UNBOUND` moved with their names; `POLICY_PATH` exists from
  brief 2.
