---
type: brief
summary: Deletes tools/leak_check.py and its two test files, points the CI step "Leak check" at bash tools/leak-check.sh, and removes the four rewrite-mode lines (C11 to C14) from docs/KNOWN-ISSUES.md.
phase: 3
wave: 2
model: sonnet
effort: medium
depends_on: [wave-1/add-the-grep-leak-check]
files: [tools/leak_check.py, tools/test_leak_check.py, tools/test_leak_rewrite.py, .github/workflows/ci.yml, docs/KNOWN-ISSUES.md]
test: "for f in tools/leak_check.py tools/test_leak_check.py tools/test_leak_rewrite.py; do test ! -e \"$f\" || { echo \"still there: $f\"; exit 1; }; done ; ci=.github/workflows/ci.yml ; test \"$(grep -c 'leak_check' $ci)\" = 0 || { echo \"ci.yml still names leak_check\"; exit 1; } ; test \"$(grep -c '^        run: bash tools/leak-check.sh$' $ci)\" = 1 || { echo \"ci.yml lacks the new run line\"; exit 1; } ; grep -A2 '^      - name: Leak check$' $ci | grep -qx '        run: bash tools/leak-check.sh' || { echo \"Leak check step not its own\"; exit 1; } ; grep -A1 '^      - name: Leak check$' $ci | tail -n 1 | grep -qxF '        if: ${{ !cancelled() }}' || { echo \"Leak check step lost its if line\"; exit 1; } ; test \"$(wc -l < $ci)\" = 46 || { echo \"ci.yml line count changed\"; exit 1; } ; grep -qx '        run: python3 -m unittest discover -s tools' $ci || { echo \"Tools tests step lost\"; exit 1; } ; ki=docs/KNOWN-ISSUES.md ; for s in 'rewrite mode: a file git tracks may be missing from disk' 'An absolute PATH that reaches the repo through a symlinked folder' 'A second run on the same file would relabel the link' \"The rewrite's new link check reads a link target\"; do ! grep -qF -- \"$s\" $ki || { echo \"known issue still there: $s\"; exit 1; }; done ; ! grep -q 'leak_check' $ki || { echo \"KNOWN-ISSUES still names leak_check\"; exit 1; } ; for s in 'Phone (Remote Control), Claude edition' 'Progress page, Claude edition' 'B37: RC3 settlement deferred' 'B38: The user status line' 'a new record that names your ordinary-word project folder' 'SECURITY.md and the code of conduct tell people' 'a tracked file whose path holds a newline'; do grep -qF -- \"$s\" $ki || { echo \"known issue lost: $s\"; exit 1; }; done ; test \"$(grep -c '^- ' $ki)\" = 7 || { echo \"KNOWN-ISSUES entry count is not 7\"; exit 1; } ; test \"$(wc -l < $ki)\" = 20 || { echo \"KNOWN-ISSUES line count is not 20\"; exit 1; } ; n=$(git grep -n -e leak_check.py -e test_leak_check -e test_leak_rewrite -e leak-check-labels | cut -d: -f1 | sort -u | grep -v -E '^docs/(GLOSSARY\\.md$|deliverables/)' | wc -l); test \"$n\" = 0 || { echo \"leftover files name a removed thing: $n\"; exit 1; } ; tmp=\"$HOME/Projects/amc-probes/d0002-p3-brief-2-test\"; mkdir -p \"$tmp\" ; TMPDIR=\"$tmp\" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools || exit 1 ; python3 tools/backlog.py check || exit 1 ; out=$(bash tools/leak-check.sh .github/workflows/ci.yml docs/KNOWN-ISSUES.md) || { echo \"$out\"; exit 1; } ; test \"$(printf '%s\\n' \"$out\" | tail -n 1)\" = 'leak check: 0 hits; run-time names: read' || { echo \"$out\"; exit 1; }"
status: merged
---

# remove-the-python-leak-check

## Task

Remove the Python leak check: delete the three files, make the CI step run the grep script, and
delete the four known-issues lines that name rewrite mode. Edit nothing else.

## Context

Plan: `docs/deliverables/d0002-release-4-open-source/phase-3/plan.md` → `### Removing the Python
check (brief 2)`. Brief 1 (wave 1) has merged: `tools/leak-check.sh` and `tools/test_leak_grep.py`
exist, and the tools suite finds the new test file.

- Delete with `git rm`: `tools/leak_check.py`, `tools/test_leak_check.py`,
  `tools/test_leak_rewrite.py`. `tools/backlog.py` and `tools/test_backlog.py` stay.
- `.github/workflows/ci.yml:44-46`: the step `- name: Leak check` (with `if: ${{ !cancelled() }}`)
  ends `run: python3 tools/leak_check.py`. Change only that command to
  `run: bash tools/leak-check.sh`, indented as it is. No other line of the file changes (it stays 46 lines).
- `docs/KNOWN-ISSUES.md`: 11 entries today (one per `- ` line, blank line between); delete these
  four whole lines (each begins `- 2026-12-02 — `), with the blank line after each, so 7 entries
  stay. Each is found by its text:
  - `rewrite mode: a file git tracks may be missing from disk` (C11)
  - `An absolute PATH that reaches the repo through a symlinked folder` (C12)
  - `A second run on the same file would relabel the link and break it` (C13)
  - `The rewrite's new link check reads a link target` (C14)
- Leave the C6 line (`a new record that names your ordinary-word project folder`): brief 6
  (wave 3) removes it. Leave the other six.
- Leave `docs/GLOSSARY.md` (its `labels file`, `leak check`, `rewrite mode` entries) and every
  record under `docs/deliverables/`: after this brief `git grep -n -e leak_check.py -e
  test_leak_check -e test_leak_rewrite -e leak-check-labels` lists files only there (plan →
  `### Leftovers and Codex files that stay`). `docs/BACKLOG.md` also names `tools/leak_check.py`
  in B117; brief 1 removed that entry, so it is gone from the merged base.
- Records written in this phase: leak-check each with `bash tools/leak-check.sh <file>` (plan →
  `### Records written during the phase`). This brief changes only the files above.
- Run suites with `TMPDIR` outside `/tmp` and outside the repo, e.g.
  `~/Projects/amc-probes/d0002-p3-brief-2-test`, and `PYTHONDONTWRITEBYTECODE=1`
  (`AGENTS.md` → `## Commands`). The test makes that folder; remove it by hand after.
- The test's leak run takes only the two kept files that still exist (`.github/workflows/ci.yml`,
  `docs/KNOWN-ISSUES.md`) and expects exit 0 and last line
  `leak check: 0 hits; run-time names: read`. The test's `7` is this brief's count: brief 6 later
  takes it to 6. The test's `20` is
  the file's line count (28 less 4 lines and 4 blank lines): it catches a doubled or missing blank
  line; brief 6 later takes it to 18. The test also pins `ci.yml` at 46 lines, with the step's
  `if: ${{ !cancelled() }}` line directly after `- name: Leak check`.
- To try a pattern by hand, use `bash -c` or `/usr/bin/grep`: the session's Bash tool has
  different `grep` and `find` (plan, C22).

## Tests that pin this behaviour

none. `git grep -n` over `common/tests`, `claude/tests` and `tools` finds no test that reads
`ci.yml`, quotes a removed entry of `docs/KNOWN-ISSUES.md`, or imports `leak_check` outside the two
files this brief deletes. The `KNOWN-ISSUES.md` tests in `common/tests/test_amc_check.py` and
`tools/test_backlog.py` use fixtures.

## New names

none
