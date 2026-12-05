---
type: brief
summary: Build tools/leak_check.py, the scan that fails on personal data in tracked files (committed patterns plus run-time names from a private list), with tools/test_leak_check.py on synthetic folders.
phase: 1
wave: 1
model: opus
effort: high
depends_on: []
files: [tools/leak_check.py, tools/test_leak_check.py]
test: "mkdir -p ~/Projects/amc-probes/leak-1 && TMPDIR=~/Projects/amc-probes/leak-1 python3 -m unittest discover -s tools -p test_leak_check.py -v && test -f tools/leak_check.py"
status: merged
---

# Build the leak check

## Task

Create `tools/leak_check.py`, the scan the plan's `### The leak check, tools/leak_check.py (brief 1)` fixes, and `tools/test_leak_check.py`. Scan only: no `--rewrite` (brief 2 adds it). Every option, output line and exit code below is the plan's; invent none. Briefs 2 and 3 extend both files, six cleanup briefs run the CLI.

## Context

Design: `docs/deliverables/d0002-release-4-open-source/phase-1/plan.md` → `### Facts checked for this plan` and `### The leak check, tools/leak_check.py (brief 1)`. Acceptance examples: `docs/deliverables/d0002-release-4-open-source/spec.md` → `## Constraints`. Python 3.12, standard library only. Style as `tools/backlog.py`; tests as `tools/test_backlog.py` (unittest, `sys.path.insert` of the tools folder). Run suites with `TMPDIR` outside `/tmp` and outside the repo (`AGENTS.md` → `## Commands`).

CLI: `python3 tools/leak_check.py [PATH ...] [--private-list FILE] [--projects DIR]`, from the repo root.
- No PATH: every tracked file (`git ls-files`). With PATHs: the tracked files at or under each (file or folder). Scan each file's text and its path. Files are UTF-8.
- Committed patterns, always on:
  - `home-path`: `/home/<seg>` or `/Users/<seg>`, `<seg>` one or more of `[A-Za-z0-9._-]`, except `<seg>` `user` or `private`.
  - `transcript-folder`: `-home-` or `-Users-` not preceded by `[A-Za-z0-9_]` and followed by one of `[A-Za-z0-9_.]`, except when the text after it starts `user-` or `private-`.
  - `email`: `<local>@<domain>`, final label of 2 or more letters, except a domain exactly `users.noreply.github.com`, `example.com`, `example.net`, `example.org`, `example.invalid` or `example.inval`. A domain that merely holds one of these (`example.` before another domain, one more label) is flagged.
- Run-time names, read only when the private list exists:
  - `user-name`: `getpass.getuser()`.
  - `project-name`: each folder of the projects folder (`os.scandir`, `is_dir()`; files beside them are not read) whose name does not start with `.`, other than `amc`, `amc-release`, `amc-probes`, `ChironMind` and the never-flag words; plus each always-flag name, folder or not.
  - `path-segment`: a never-flag word directly after or directly before a `/`.
  - Each name matched ignoring case (for example `re.IGNORECASE` on the one alternation) as a whole word (not preceded or followed by `[A-Za-z0-9_]`), longest name first. `ChironMind` is never flagged in any case.
- Private list: `~/.config/amc/leak-check-private.txt`, or `--private-list FILE`; projects folder `~/Projects`, or `--projects DIR`. UTF-8, one entry per line: `never <word>`, `always <name>` or `always <name> <folder>` (parse and keep the folder; brief 3 uses it); blank lines and lines starting `#` ignored; any other line is exit 2 naming its line number.
- `--private-list FILE` given and FILE does not exist or cannot be read: a setup error, exit 2, printing `cannot read the private list` and naming no path; nothing is scanned.
- The default `~/.config/amc/leak-check-private.txt` absent (a hidden `~/.config` included): committed patterns only, and the summary says so, unchanged. This is CI's mode.
- Private list present, projects folder not listable: exit 2, message "cannot list the projects folder". Never "run-time names not checked" here.
- Output: one line per hit, `<path>:<line>: <class>`; a hit in a file's own path is `<path>:0: <class> (path)`, each flagged path segment shown as `<withheld>`. Never print the matched text, the home path, the user name or a project name; print the private list's path in `~/…` form. Last line: `leak check: <n> files, <m> hits; run-time names: read`, or `…; run-time names: not checked (no private list)`. Exit 0 no hit, 1 hits, 2 setup error.
- Functions take the home, the user name, the projects folder and the private list as arguments, defaulting to this machine's; tests pass synthetic ones. Later briefs reuse the scan and the list parser as functions.
- Speed: one compiled alternation over 3308 files took 2.1 s in the plan's measurement; keep to one pass per file.
- The source and tests hold no hit: build synthetic home paths and emails at run time (`"/" + "home/"`, `"@".join(…)`); write no real name. Brief 9's whole-repo run scans these files.

Tests (`tools/test_leak_check.py`), synthetic folders and private lists in a temp folder; the expected values come from the spec and plan, not from running the script:
- Every acceptance example of the spec → `## Constraints`, word for word, with synthetic folders `Lantern` and `example-forge`, `Lantern` never-flag, `EXF` always-flag with no folder. Not flagged: `Lantern notes go to the backlog.`, `the Lantern section of the charter`, `example-forged`, `EXFIL`. Flagged: `example-forge's tests`, `the EXF report`, `exf` (always-flag short name, case ignored), `notes in Projects/Lantern`, `see Lantern/notes`.
- Case ignored: the synthetic folder name `example-forge` written as `EXAMPLE-Forge` in a synthetic file is flagged `project-name`; `LANTERN notes go to the backlog.` (never-flag word in another case, in prose) is not flagged.
- Each committed class flagged; each exception not flagged (`user`, `private` paths and transcript folders; each listed email domain; `example.` before another domain and one more label flagged).
- A dot-folder, `amc`, `amc-release`, `amc-probes`, `ChironMind` never flagged; a file beside the folders not read.
- Absent default private list: committed patterns still flag, run-time names not, summary says `not checked (no private list)`.
- Explicit `--private-list FILE` that does not exist: exit 2, stdout or stderr holds `cannot read the private list`, no hit lines, no path named.
- Both `always` forms read; malformed private list: exit 2 naming the line; unlistable projects folder: exit 2.
- Output holds no synthetic name, user name or home path (assert on stdout).
- A hit in a file name reported `(path)` with `<withheld>`.

The `test` field runs this file only. Each case fails before the build, since neither file exists. `test` makes `~/Projects/amc-probes/leak-1` and sets `TMPDIR` to it; it holds no removal. After your last run, remove that folder by hand.

## Tests that pin this behaviour

none (`git grep -il leak_check -- common claude tools` finds nothing; no test reads a leak check).

## New names

- `tools/leak_check.py`: the scan and its CLI; exit codes 0, 1, 2.
- `tools/test_leak_check.py`: its tests on synthetic folders and lists.
- `--private-list FILE`, `--projects DIR`: the CLI options naming the private list and the projects folder.
- Functions (names the builder picks) for: reading the private list, listing run-time names, building the pattern, scanning text, scanning a path, running over files, and printing the summary line.
