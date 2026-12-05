---
type: brief
summary: Brief 5 of d0002 phase 3 - the Claude intake host file gives the designer's create and save tasks repo-relative paths (the intake record's path, the output folder under the deliverable root), with a pinning test.
phase: 3
wave: 3
model: sonnet
effort: medium
depends_on: [wave-2/give-repo-relative-paths-in-the-agent-files]
files: [claude/reference/host-claude-intake.md, claude/tests/test_host_layer.py]
test: "F=claude/reference/host-claude-intake.md && T=claude/tests/test_host_layer.py && B=$(git merge-base main HEAD) && ! grep -qi absolute $F && ! grep -qF '<project root>/<deliverable-root>' $F && grep -qF 'path from the project root, as its hand-in' $F && grep -qF 'the URL and the output folder `<deliverable-root>/design/`' $F && git diff --quiet $B -- claude/reference/host-claude.md claude/reference/host-claude-stops.md && git diff $B -- $T | grep -q '^+.*assertIn.*path from the project root, as its hand-in' && git diff $B -- $T | grep -q '^+.*assertIn.*the URL and the output folder' && git diff $B -- $T | grep -qE '^\\+.*assertNotIn\\(.absolute.,' && git diff $B -- $T | grep -q '^+.*assertNotIn.*<project root>/<deliverable-root>' && mkdir -p \"$HOME/Projects/amc-probes/d0002-p3-b5-suite\" && TMPDIR=\"$HOME/Projects/amc-probes/d0002-p3-b5-suite\" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s claude/tests && bash tools/leak-check.sh $F $T | tail -1 | grep -qx 'leak check: 0 hits; run-time names: read'"
status: merged
---

# give-repo-relative-paths-in-the-intake-host-file

## Task

In `claude/reference/host-claude-intake.md`, remove both "absolute" paths the designer's tasks
are handed, and add a test in `claude/tests/test_host_layer.py` that pins the new wording.

## Context

Plan: `docs/deliverables/d0002-release-4-open-source/phase-3/plan.md` → `### C18: the hand-in's path form (briefs 3, 4, 5)`
(the form; the Brief 5 paragraph) and `### Each brief's test`. Requirement: the spec's C18
(`docs/deliverables/d0002-release-4-open-source/spec.md` → `## Constraints`). A subagent starts at
the project root, so a path from the project root works as it stands in Bash.

Edits, in `claude/reference/host-claude-intake.md` (today's line numbers; each new string below on
one line, exactly as quoted, so the test matches it):
- Step 2 (line 25): "the intake record's absolute path, as its hand-in" becomes "the intake
  record's path from the project root, as its hand-in". Keep the rest of the step.
- Step 6 (lines 36-37): "the URL and the absolute output folder `<project root>/<deliverable-root>/design/`"
  becomes "the URL and the output folder `<deliverable-root>/design/`". `<deliverable-root>` is a
  path from the project root (`common/reference/session.md` → `## Setup`). Keep the stray check,
  the commit and the rest of step 6 unchanged.
- No other "absolute" is in this file: after the edit `grep -i absolute` on it finds nothing.

Agreement with brief 4 (merged first): `claude/agents/amc-designer.md` then says the `create` task
gives the intake record's path and `save` gives the output folder, with no "absolute" word and the
form of the plan's C18 section. This file's two tasks must hand the designer exactly that. Read
`claude/agents/amc-designer.md` as it stands after the merge and match it; if it says something this
file's wording contradicts, stop and say so.

Must stay unchanged (spec → `## Constraints`): the plan-mode lines of
`claude/reference/host-claude.md` (e.g. "Plan mode's approval", "Plan mode declined or not loaded")
and `claude/reference/host-claude-stops.md` (`No, keep planning`). Do not edit either file; their
"<absolute plugin root>" lines are the entry points' own, not a hand-in.

Test file: brief 4 has already edited `claude/tests/test_host_layer.py`. Read it as it stands after
brief 4 merges and put yours on top of its edits, changing nothing of theirs. The file has
`HOST_INTAKE` (line 19). Add one test, in a class of its own or beside
`test_record_paths_come_from_the_shared_context` (lines 112-123), that reads `HOST_INTAKE` with
whitespace collapsed (as `AgentReplies.agent` does, lines 156-157) and asserts: no "absolute"; the
two exact strings above present: "path from the project root, as its hand-in" and
"the URL and the output folder `<deliverable-root>/design/`"; "<project root>/<deliverable-root>" absent.
Write each assertion on one line with its string (`assertIn`/`assertNotIn`), as the test checks the added lines.
Write the "absolute" one with the bare word as the first argument, as `self.assertNotIn("absolute", text)`
(either quote): the test greps `assertNotIn(.absolute.,` in the added lines, so brief 4's phrase assertions
("gives absolute paths" and the like) cannot satisfy it.
Keep the existing phrases and tests of brief 4 and of the file.

Run the suite with `TMPDIR` outside `/tmp` and outside the repo, and `PYTHONDONTWRITEBYTECODE=1`
(`AGENTS.md` → `## Commands`); the test makes `~/Projects/amc-probes/d0002-p3-b5-suite`: remove
that folder by hand when done. A pattern you try by hand runs under `bash -c` or `/usr/bin/grep`.
The test's last check, `bash tools/leak-check.sh`, exists once brief 1 (wave 1) has merged.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py` line 113 (`test_record_paths_come_from_the_shared_context`): bans fixed record paths such as `docs/design/` in `host-claude-intake.md`; the new text keeps `<deliverable-root>/design/`, so it still passes.
- Nothing else pins "absolute" or `<project root>/…` in the intake host file: `git grep -n` over `common/tests`, `claude/tests`, `tools` for "absolute", `project root`, `HOST_INTAKE` and `hand-in` (plan F7). `common/tests/test_common_layer.py` keeps `common/` host-neutral and is not touched.

## New names

- A test in `claude/tests/test_host_layer.py` pinning the intake host file's hand-in wording (name chosen by the builder; no new function, class or file elsewhere).
