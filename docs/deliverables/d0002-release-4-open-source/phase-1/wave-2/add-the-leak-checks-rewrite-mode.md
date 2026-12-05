---
type: brief
summary: Add --rewrite and --labels to tools/leak_check.py (text rules 1-5, rename by git mv, a labels file it only reads, rescan), with tools/test_leak_rewrite.py on a synthetic temp git repo.
phase: 1
wave: 2
model: opus
effort: high
depends_on: [wave-1/build-the-leak-check]
files: [tools/leak_check.py, tools/test_leak_check.py, tools/test_leak_rewrite.py]
test: "P=~/Projects/amc-probes/leak-2; mkdir -p $P && TMPDIR=$P python3 -m unittest discover -s tools -p 'test_leak_rewrite.py' -v; rc=$?; TMPDIR=$P python3 -m unittest discover -s tools -p 'test_leak_check.py' -v; rc1=$?; python3 tools/leak_check.py tools > $P/out.txt; rc2=$?; tail -n 1 $P/out.txt | grep -qF 'run-time names: read'; rc3=$?; test $rc -eq 0 && test $rc1 -eq 0 && test $rc2 -eq 0 && test $rc3 -eq 0"
status: merged
---

# Add the leak check's rewrite mode

## Task

Extend `tools/leak_check.py` (brief 1's scan) with `--rewrite` and `--labels`, as the plan's `### Rewrite mode (briefs 2 and 3)` fixes for brief 2, and create `tools/test_leak_rewrite.py`. Every option, summary line and exit code below is the plan's; invent none. Brief 3 extends this (labels-file writes, link check); five wave-4 briefs and brief 9 run the CLI. `tools/test_leak_check.py` must pass unedited: the scan's options, output and exit codes do not change.

## Context

Design: `docs/deliverables/d0002-release-4-open-source/phase-1/plan.md` → `### Rewrite mode (briefs 2 and 3)`, `### Placeholders and labels: the user's decision at the plan stop`, `### Facts checked for this plan`, `### The leak check, tools/leak_check.py (brief 1)`. Reuse brief 1's private-list parser, run-time-name listing, pattern and scan; add no second copy. Python 3.12, standard library only.

CLI: `python3 tools/leak_check.py --rewrite PATH ... [--private-list FILE] [--projects DIR] [--labels FILE]`, from the repo root.
- PATH required. The private list is required: absent is exit 2. It rewrites, in place, each tracked file the scan of those PATHs flags.
- Labels file: `~/.config/amc/leak-check-labels.txt`, or `--labels FILE`; one `<name> <label>` per line, `<label>` of `[A-Za-z0-9][A-Za-z0-9._-]*`; blank and `#` lines ignored; never written by hand. This brief only reads it, as a name to label map; a line of any other shape is exit 2 naming its line number (as the private list does).
- Names needing a label: each run-time name except the user name: every project folder, every never-flag word, every always-flag name (own line; the folder of an `always <name> <folder>` line is brief 3's). Any with no label (an absent labels file included) is exit 2 before anything is written: message gives the count and the file's `~/…` path, never a name.
- Per file, in this order:
  1. a markdown link target `](<home>/Projects/amc/<path>…)` becomes the relative path from the file's folder to `<path>`, suffix (`:<line>`, `#…`) kept, so the working links keep working;
  2. `<home>` (`Path.home()`) becomes `~`;
  3. `-home-<user name>-` (the home path with `/` as `-`) becomes `-home-user-`;
  4. the user name, as a whole word, becomes `user`;
  5. each project name and always-flag name becomes its label; a never-flag word in path form (directly after or before a `/`) becomes its label; the word in prose stays;
  6. a tracked file whose name holds a name is renamed by the same rules, with `git mv`.
- Keep the new text and new path a pure function of (old text, old path, names, labels, home, user name): brief 3 computes every new text and rename before writing anything. This brief may write per file.
- It then rescans the same PATHs (a PATH renamed by rule 6 is replaced by its new path) and prints the scan's own summary line. Exit 0 only with no hit left. A hit it does not rewrite (another user's home path, an email) stays, reported as the scan reports it: exit 1. Output never holds a name, the user name or the home path.
- Gaps the plan leaves open, read simply: a rename onto an existing tracked path is exit 2 before any write; a name found only by the user-name or committed classes with no rule (an email) is left as is.
- Functions take the home, the user name, the projects folder, the private list and the labels as arguments, defaulting to this machine's.

Tests (`tools/test_leak_rewrite.py`): a temp git repo (`git init`, files added) with synthetic folders, private list, labels file, home and user name, as `tools/test_leak_check.py` builds them; expected values come from the plan's rules, written out by hand. Built at run time, so the file holds no hit. Run the CLI by subprocess with `HOME` and `LOGNAME`/`USER` set, or call the functions with arguments.
- Each rule 1-6: rule 1 on a link to an existing file and one with a `:<line>` suffix, from a file in a deeper folder; rules 2-4; rule 5 for a folder name, an always-flag name, a never-flag word in path form (rewritten) and in prose (kept); rule 6 renames a file and `git ls-files` shows the new path.
- A name with no label (absent labels file too): exit 2, count and `~/…` path in the message, the files unchanged.
- Idempotent: a second run changes no file and exits 0.
- No synthetic name, user name or home path on stdout.

The `test` field makes `~/Projects/amc-probes/leak-2` and sets `TMPDIR` to it; it holds no removal: after your last run remove that folder by hand. Its steps, each with its own exit code in the final `&&` chain: (a) `unittest discover -s tools -p 'test_leak_rewrite.py'`, which fails before the build (no such file: no tests ran, exit 5) and after it if the file is empty or holds no test; (b) `-p 'test_leak_check.py'`, the plan's unedited-pin check: it passes before the build too, so it is not a before-fail step, the plan requires it and the chain fails on step (a); (c) `python3 tools/leak_check.py tools` with `run-time names: read` on its last line, so the owner's private list exists and parses before wave 4: also plan-required, it fails before the build only without that list. Without `~/.config/amc/leak-check-private.txt` step (c) fails: report a blocker only the owner can clear; do not write the file.

## Tests that pin this behaviour

`tools/test_leak_check.py` (created by `wave-1/build-the-leak-check`): pins the scan's options, output lines and exit codes, which this brief leaves as they are. Already in `files`. No other test: `git grep -il leak_check -- common claude tools` finds only the two files.

## New names

- `--rewrite`: the CLI flag (PATH required) that rewrites each flagged tracked file under the PATHs, then rescans.
- `--labels FILE`: the CLI option naming the labels file; default `~/.config/amc/leak-check-labels.txt`.
- `tools/test_leak_rewrite.py`: the rewrite's tests on a synthetic temp git repo.
- Functions (names the builder picks) for: reading the labels file, the text rules 1-5 as a pure function, the rename of rule 6, and the rewrite run with its rescan.
