---
type: brief
summary: Adds stage-common.md "Run boundary" (writes stay in the project, no /tmp, TMPDIR = test temp folder, reads list), points Hand-in, Pre-review gate, build.md "Waves" and merge.md "Checks on the phase branch" at it, and tests it in test_common_layer.py.
phase: 1
wave: 2
model: sonnet
effort: medium
depends_on: [wave-1/test-temp-folder-in-project]
files: [common/reference/stage-common.md, common/reference/stages/build.md, common/reference/stages/merge.md, common/tests/test_common_layer.py]
test: "T=\"$(python3 common/scripts/amc_check.py temp --label brief-test)\" && TMPDIR=\"$T\" python3 -m unittest discover -v -s common/tests -p test_common_layer.py -k RunBoundary 2>\"$T/rb.txt\" && test \"$(grep -c 'RunBoundary.* ok$' \"$T/rb.txt\")\" -ge 5"
status: approved
---

# run-boundary-procedures

## Task

Write the run boundary into the shared procedures, test-first: add `RunBoundary` to
`common/tests/test_common_layer.py` and see it fail, then make it pass. Text only, no code change.
Do not edit the charters or any file outside `files`.

## Context

Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `## Constraints` (run boundary,
`TMPDIR`), `## Decisions` → `### Run boundaries`, `### No carry-over`. Plan: `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md`
→ `### Rows` 3, `### Decisions the spec left to this plan`, `### Lookups`.

1. `common/reference/stage-common.md`: new `## Run boundary` between `## Hand-in` (ends :97) and
   `## Usage gate` (:99). Content, terse, for agents:
   - What AMC's agents, scripts and tests write stays in the project, setup included. Nothing under
     `/tmp`, the host's scratch folder included. Claude Code's and Codex's own files are outside the
     boundary (spec `### Run boundaries`).
   - Every test run and check, at the gate and the merge included, sets `TMPDIR` to the test temp
     folder: `T="$(<check> temp --label <x>)"`, then `TMPDIR="$T" <command>`. In a brief's worktree:
     `<check> temp --root <worktree> --label <x>`. (`<check> temp` is already used in this file: :55, :239, :347, :438.)
   - Reads outside the project, besides the plugin's own files. This list is the authoritative one (the
     glossary defers to it): the user's own instruction files; a repo to resemble, being the one on the
     spec's `Resembles:` line; the reviewer's session files for the usage gate and a lap's metadata; this
     project's own session transcripts only for a token report the user asks for; the leak check's run-time
     inputs (the private list and the project folder names), read only by it; the host's user settings
     file, one key only, only where the host file's "Usage" names it (host-neutral: no `.claude/`, no
     file name). Runs: installed tools as usual; "a tool build the plan names for a proving test", only
     by that test's brief, from the path it gives, writing only in the test temp folder. No machine path
     in the text.
   - A project's test failing for want of a folder outside any repository: a maintainer note naming the test
     (`docs/supporting/amc-notes.md`'s usual line), then the usual failure path
     ("Send-back").
   - Heading text must be exactly `## Run boundary`.
2. `stage-common.md` → "Hand-in" (:82-97): add one sentence: outside the project a subagent reads or runs only
   installed tools and what `stage-common.md` → "Run boundary" allows. "Pre-review gate" step 1 "Change" bullet
   (:122-124): the brief's `test` and the `checks` run with `TMPDIR` set to the test temp folder as "Run boundary" says.
3. `common/reference/stages/build.md` → "Waves" step 2 (**Build.**, :51-54): also give the builder its test temp
   folder, made with `<check> temp --root <worktree-root>/phase-<N>-<S> --label brief-test`, and say it sets `TMPDIR`
   to it for every test run, with a `stage-common.md` → "Run boundary" reference.
4. `common/reference/stages/merge.md` → "Checks on the phase branch" (:51-53): every `checks` command runs with
   `TMPDIR` set to `T="$(<check> temp --label merge-checks)"`, with a `stage-common.md` → "Run boundary" reference.
   Wave 4's issue-route brief edits this file later: touch only that one place.
5. `common/tests/test_common_layer.py`: add class `RunBoundary(unittest.TestCase)`, using `COMMON`,
   whitespace collapsed as :74 does, with exactly these five test methods (the `test` counts five `ok`
   lines for the class). Section text = from its `## ` heading to the next `## `; "Change bullet" = the
   `**Change**` bullet of "Pre-review gate" step 1, up to the next bullet. Each assert fails before:
   - `test_section_and_order`: `## Run boundary` is a heading of `reference/stage-common.md`, and the
     headings run `## Hand-in`, `## Run boundary`, `## Usage gate` in that order.
   - `test_section_text`: the section contains `/tmp`, `TMPDIR`, `<check> temp`, `--root <worktree>`,
     `Resembles:`, `a tool build the plan names for a proving test`, `maintainer note` and `"Send-back"`.
   - `test_reads_list`: the section contains `user's own instruction files`, `reviewer's session files`,
     `session transcripts`, `leak check`, `private list`, `host's user settings` and `"Usage"`.
   - `test_build_and_merge`: `reference/stages/build.md` contains `` `stage-common.md` → "Run boundary" ``
     and `temp --root <worktree-root>/phase-<N>-<S> --label brief-test`; `reference/stages/merge.md`
     contains `` `stage-common.md` → "Run boundary" `` and `T="$(<check> temp --label merge-checks)"`;
     both contain `TMPDIR`.
   - `test_hand_in_and_gate`: the "Hand-in" section contains `"Run boundary"`; the Change bullet contains
     `TMPDIR` and `"Run boundary"`.
   Expected strings come from this brief and the spec, not from the new text. The existing
   `SharedFiles.test_no_host_only_step` (:17-23, :48-57) keeps the new text host-neutral: no `.claude/`, `CLAUDE.md`,
   `claude.ai`, `/amc:`, no model alias. `References` (:74-90) must still resolve the new references.

Leftover check (every brief): after the suites, `git grep` every name this brief removes or renames over
`common claude codex tools docs AGENTS.md CLAUDE.md`; it removes none, so it returns nothing new. `### Lines that stay`
(plan) concerns rows 1 and 9, not this one.

Checks to run after the test (spec `## Checks`): `python3 -m unittest discover -s common/tests`,
`python3 -m unittest discover -s claude/tests`, `python3 -m unittest discover -s tools`,
`python3 tools/backlog.py check`, `claude plugin validate claude`, `bash tools/leak-check.sh`; each with
`TMPDIR` set to the test temp folder. Write nothing under `/tmp`. Never name denied paths in a command.

## Tests that pin this behaviour

none (`git grep` of `stage-common`, `stages/build`, `stages/merge`, "Pre-review gate", "Run boundary" over
`claude/tests common/tests tools codex/tests` finds no test pinning these sections; `common/tests/test_amc_check.py:299` only names a section in a docstring).

## New names

- `RunBoundary` (class, `common/tests/test_common_layer.py`): asserts the run-boundary text and its references.
- `## Run boundary` (section, `common/reference/stage-common.md`): the run boundary procedure.
