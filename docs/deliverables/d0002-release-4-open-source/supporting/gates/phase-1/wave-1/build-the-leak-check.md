---
type: log
summary: Pre-review gate of phase-1/wave-1/build-the-leak-check: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: db7b894a
- Send-backs: 0 of 2, revision: draft
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's five `checks` and `amc_check.py diff` against `amc/d0002/phase-1`, all ok; suites ran with `TMPDIR=~/Projects/amc-probes/gate-leak-1` and `PYTHONDONTWRITEBYTECODE=1`.

read: docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md, docs/deliverables/d0002-release-4-open-source/phase-1/plan.md (lines 17-130), docs/deliverables/d0002-release-4-open-source/spec.md (lines 41-114), tools/backlog.py (head only), tools/test_backlog.py (head only), AGENTS.md (`## Commands`), docs/GLOSSARY.md, diff (stat only; full text read through the two touched files), tools/leak_check.py, tools/test_leak_check.py

I raise no new notes. The code and tests match the brief and plan, and I found no contradiction, gap or term misuse. Your three questions:

1. **Speed (7.0 s against 2.1 s).** This breaks nothing. The plan and spec set no time limit. The plan's 2.1 s is a measurement, and the brief's requirement is "keep to one pass per file", which the single `finditer` per text and per path meets. The 7.0 s is the builder's own measurement, which I did not rerun. The plan's 2.1 s was an alternation of names alone, and the code compiles three committed patterns and the segment pattern into the same alternation.

2. **C10 (a missing explicit `--private-list` path).** The plan fixes it. It says "Absent private list (a hidden `~/.config` included): committed patterns only, and the summary says so". It draws no line between the default path and an explicit one. The code follows the plan, and `test_absent_private_list_checks_committed_patterns_only` pins the explicit case. Making a missing explicit path an error would need a new rule, and the plan gives none for it: a message, probably exit 2, and a split between default and explicit paths. That is a plan decision, so it goes to the owner as a backlog entry or plan amendment, not into this brief. It is not a note against this change.

3. **The two unworded messages.** The plan words neither "cannot read the private list" nor "cannot list the tracked files". Both are needed and in scope.
   - The plan gives only the format of a malformed line and the projects-folder message.
   - Its "Exit 2 on a setup error" implies an exit 2 for an unreadable list or a failed `git ls-files`, and the code must say something there.
   - Both messages print the private list's `~/…` form or nothing personal, so they leak nothing.
   - The code also has a third unworded message, `<path>: cannot read`, for a tracked file that cannot be read. It prints the path withheld, and the same reasoning covers it.

pass

## Round 2 (recheck)

- Checked: 50c99d9c
- Send-backs: 0 of 2, revision: fix of lap 1
- Commands before the checker, in the worktree: the brief's `test` (19 tests), the spec's five `checks` and `amc_check.py diff`, all ok. Open items given: L1-1, L1-2 and C10 (the owner's decision `supporting/decisions/20261202T113423Z-build-phase-1-c10-explicit-private-list-must-exist.md`), with the builder's `unsettled:` line.

L1-1: resolved. read_private_list now shows the default list as the fixed string `~/.config/amc/leak-check-private.txt` (DEFAULT_SHOWN) and an explicit list only as the label `private list` (EXPLICIT_SHOWN). No caller-supplied path reaches any message, and `tilde()` is gone. Three new CLI tests cover it: a missing explicit path under Projects/example-forge, an unreadable explicit path outside the home (a folder and a mode-0 file), and a malformed explicit list inside a project folder. Each runs assert_names_no_path, which checks the output for `~`, `/`, `example-forge`, `lantern`, the user name, the homes and the paths themselves. Evidence: code path and diff read; I did not rerun anything.

L1-2: resolved. The test file now defines its own six-domain EMAIL_DOMAINS and uses it for both the exception test and the containment test. Dropping example.net from the implementation would now fail the exception test, because that domain would produce an email hit.

C10: resolved. `run` passes default=False for an explicit --private-list, so a missing or unreadable file (a directory included) raises SetupError('cannot read the private list'): exit 2, no path, raised before any file is scanned. The new tests assert the exact output `cannot read the private list\n` and that notes.md does not appear. The default list absent still returns None and gives the committed-patterns-only summary. The renamed test covers both the absent file and the absent `.config` folder.

Builder's `unsettled:` line: neither the brief nor the plan words the malformed-line message. Both say only "exit 2 naming its line number". The label `private list:<n>:` therefore departs from nothing, and it fits C10's "naming no path" for an explicit list. The plan's "private list's path printed in ~/… form" still holds for the default list. Nothing to confirm.

Callers: a grep of tools, claude and common finds read_private_list only in `run` and in two calls in tools/test_leak_check.py, all using the new signature. Nothing else refers to `tilde`. I did not search the rest of the repo.

No new problems found in the diff.

read: diff, tools/leak_check.py, docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md, docs/deliverables/d0002-release-4-open-source/phase-1/plan.md

pass
