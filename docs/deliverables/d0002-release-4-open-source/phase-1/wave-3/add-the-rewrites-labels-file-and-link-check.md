---
type: brief
summary: Make tools/leak_check.py --rewrite write the labels file itself (project-a, project-b, ... under a lock) and refuse a rewrite that breaks a relative markdown link, with the tests that replace brief 2's no-label case.
phase: 1
wave: 3
model: opus
effort: high
depends_on: [wave-1/build-the-leak-check, wave-2/add-the-leak-checks-rewrite-mode]
files: [tools/leak_check.py, tools/test_leak_check.py, tools/test_leak_rewrite.py]
test: "R=$PWD; mkdir -p ~/Projects/amc-probes; P=$(mktemp -d ~/Projects/amc-probes/leak-3-XXXXXX); A=\"--private-list $P/priv.txt --projects $P/proj --labels $P/labels.txt\"; mkdir -p $P/proj/Zeta $P/r; printf 'never Lantern\\n' > $P/priv.txt; TMPDIR=$P python3 -m unittest discover -s tools -p 'test_leak_*.py' -v; rc=$?; python3 tools/leak_check.py tools > $P/out.txt; rc2=$?; tail -n 1 $P/out.txt | grep -qF 'run-time names: read'; rc3=$?; (cd $P/r && git init -q && printf 'z\\n' > Zeta.md && printf 'see [z](Zeta.md)\\n' > index.md && git add . && python3 $R/tools/leak_check.py --rewrite Zeta.md index.md $A > $P/o1.txt && grep -qxF 'labels: 2 names, 2 added' $P/o1.txt && grep -qxF 'links: 1 resolved before, 1 after, 0 broken' $P/o1.txt && printf 'Lantern project-a\\nZeta project-b\\n' | cmp -s - $P/labels.txt && git ls-files | grep -qx project-b.md && grep -qF '](project-b.md)' index.md && python3 $R/tools/leak_check.py --rewrite project-b.md index.md $A | grep -qxF 'labels: 2 names, 0 added' && mkdir $P/proj/Yak && python3 $R/tools/leak_check.py --rewrite project-b.md index.md $A | grep -qxF 'labels: 3 names, 1 added' && tail -n 1 $P/labels.txt | grep -qxF 'Yak project-c'); rc4=$?; test $rc -eq 0 && test $rc2 -eq 0 && test $rc3 -eq 0 && test $rc4 -eq 0"
status: merged
---

# Add the rewrite's labels file and link check

## Task

Extend `tools/leak_check.py --rewrite` (brief 2) with the plan's two brief-3 parts: the rewrite writes the labels file itself, and it computes every new text and rename first and refuses a rewrite that breaks a relative markdown link. Replace brief 2's no-label case in `tools/test_leak_rewrite.py`. Every option, summary line and exit code below is the plan's; invent none. Five wave-4 briefs and brief 9 run the CLI in parallel and read its `links: N resolved before, N after, 0 broken` line, the scan's `run-time names: read` summary and the labels file. `tools/test_leak_check.py` must pass unedited.

## Context

Design: `docs/deliverables/d0002-release-4-open-source/phase-1/plan.md` → `### Rewrite mode (briefs 2 and 3)` (brief 3's part), `### Placeholders and labels: the user's decision at the plan stop`, `### Facts checked for this plan`. Briefs: `docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md` (the scan, the private-list parser that keeps an `always <name> <folder>` line's folder, the run-time names) and `docs/deliverables/d0002-release-4-open-source/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md` (`--rewrite`, `--labels FILE`, the labels-file reader, the pure text rules 1-5 and rename, rescan). Reuse those parts; add no second copy. Python 3.12, standard library only.

Labels file: `~/.config/amc/leak-check-labels.txt`, or `--labels FILE`; lines `<name> <label>`, `<label>` of `[A-Za-z0-9][A-Za-z0-9._-]*`; only these lines are written (no header), never by hand. Brief 2's reader and its exit 2 for a line of another shape stay.

Labels step, first, after the private list is read and before any tracked file is touched:
- Names needing a label: each project folder, each never-flag word, each always-flag name; the user name never.
- Under an `fcntl` lock (`flock`, exclusive, on a lock file beside the labels file), read the file, add each missing name, write when something was added. Write a temp file beside it, then `os.link` when the file is absent (a `FileExistsError` means another run won: read again and add what is still missing) or `os.replace` when present. Create the folder if missing. Wave-4 builders run in parallel: two runs must end with one file, every name once, no label changed or given to a different project (an `always <name> <folder>` name sharing its folder's label is the one allowed share).
- Label form: `project-a` ... `project-z`, `project-aa`, `project-ab`, ... (the letters count a, ..., z, aa, ...). Into an absent file, the missing names in `sorted()` order, the first `project-a`. Into an existing file: the next label after the highest `project-<letters>` label already there, appended in `sorted()` order; a label never changes, a gap is not filled.
- An `always <name> <folder>` name takes its folder's label (the folder's name labelled first when it has none), as its own line `<name> <label>`; `always <name>` takes its own.
- Prints `labels: <n> names, <k> added`: names in the file after the step, names added this run. Nothing to add: no write, `k` is 0. This replaces brief 2's exit 2 for a name with no label. A labels file that cannot be read, parsed or written is exit 2 naming its `~/…` path, never a name; so is a failure to create the labels folder, to open or lock the lock file, or to write the temp file (a read-only `~/.config`). No new unit case: the plan's test list is fixed, and this text covers these exit-2 cases.

Links, after the labels step: compute every new text and rename first, with brief 2's pure function, before writing a file.
- In each `.md` file the rewrite would change or rename, each relative link target `](t)`, `t` not starting with a scheme (`[A-Za-z][A-Za-z0-9+.-]*:`), `#`, `/`, `~` or `<`, with `#…` dropped and an empty rest skipped, is resolved against the file's folder before (old text, old tree) and after (new text, new tree: tracked paths with the renames applied, a folder existing when a tracked path is under it; a path outside the tracked set is as it exists on disk).
- One that resolved before and not after is exit 1, nothing written to any tracked file (the labels file, outside the repo, is already written: its labels never change). Each is reported `<new path>:<line>: broken link`: never the target, a name or the home path. A target with a `:<line>` suffix resolves neither before nor after and is not counted.
- Prints `links: <a> resolved before, <b> after, <c> broken` (before any broken-link line), then writes, then rescans and prints the scan's summary. Exit 0 only with no hit left and no link broken.
- Absolute `](<home>/Projects/amc/…)` links start with `/`, so they count in `b` only: `b` may exceed `a`. The plan's reading, not changed.
- Output never holds a name, the user name or the home path.

Tests (`tools/test_leak_rewrite.py`), temp git repo, synthetic names, labels file and home, as brief 2's tests build them; every expected value written out by hand from the plan, never taken from running the code. Remove brief 2's no-label test and the exit 2 code it pinned (no orphan). Add these, and no more:
- a link kept: a file renamed by rule 6 and a link to it from another file and from a deeper folder; exit 0, `links: … 0 broken`, the link text names the new path;
- a broken link refused: a link `](<name>.md)` to an untracked file that exists on disk (its link text is rewritten, the file is not renamed); exit 1, the `<path>:<line>: broken link` line, every tracked file unchanged;
- an absent labels file written in the form (content exact, `sorted()` order), a second run leaving it byte-identical with `k` 0, a new folder's name appended with the next label, an `always <name> <folder>` name given its folder's label.

The `test` field runs both leak test files, `python3 tools/leak_check.py tools` (exit 0, `run-time names: read`: the owner's private list must exist; without `~/.config/amc/leak-check-private.txt` report a blocker only the owner can clear and do not write it), and a CLI smoke in a synthetic temp repo that fails on brief 2's result: an absent labels file written `Lantern project-a`, `Zeta project-b`, a renamed file's link kept, a second run adding none, a new folder `Yak` appended as `project-c`. The `test` does not remove its folder: after it runs, remove the `~/Projects/amc-probes/leak-3-*` folder it made. Run suites with `TMPDIR` under `~/Projects/amc-probes/`, never `/tmp` or the repo (`AGENTS.md` → `## Commands`). The source and tests hold no hit: build synthetic home paths and emails at run time.

Gaps the plan leaves open, read simply: the lock file's name (the labels file's name plus `.lock`); the labels step runs before the link check, so a refused rewrite still leaves the labels file written. Candidate C7 (concurrent first writes, stale lock, read-only `~/.config`) is settled by the exit 2 above, the `flock` (released when its process ends, so no stale lock) and the `os.link` re-read.

## Tests that pin this behaviour

- `tools/test_leak_rewrite.py` (brief 2, `wave-2/add-the-leak-checks-rewrite-mode`): its no-label case (exit 2, count and `~/…` path, files unchanged) is what this brief replaces; already in `files`. Its other cases (rules 1-6, idempotent, no name on stdout) must still pass.
- `tools/test_leak_check.py` (brief 1): pins the scan's options, output and exit codes; must pass unedited; already in `files`.
- No other: `git grep -il leak_check -- common claude tools` finds only these files once briefs 1 and 2 merge.

## New names

- Functions (names the builder picks) for: the next label from the highest in the file, the locked add-and-write of the labels file, resolving a link target before and after, and the link check with its summary line.
- Output lines `labels: <n> names, <k> added`, `links: <a> resolved before, <b> after, <c> broken` and `<path>:<line>: broken link`.
- The labels file's lock file, `<labels file>.lock`, beside it on the owner's machine, never tracked.
