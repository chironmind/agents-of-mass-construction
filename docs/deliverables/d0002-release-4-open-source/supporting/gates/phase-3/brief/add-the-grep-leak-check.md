---
type: log
summary: Pre-review gate of phase-3/brief/add-the-grep-leak-check: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the staged draft found 0 hits

read: ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md, ./docs/deliverables/d0002-release-4-open-source/spec.md, ./docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ./tools/leak_check.py, ./tools/test_leak_check.py, ./docs/BACKLOG.md, ./claude/tests/test_usage.py, ./docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-four-claude-edition-lines.md

Checks that pass:
- The brief's `wave`, title and `files` match its plan row, and its new names clash with no later row.
- Extra check 10 holds. Context line 35 tells the builder to keep the four removed names out of both new files. `test` greps `$F tools/test_leak_grep.py` for them.
- Run against today's tree, the decoded `test` fails at its first check ("FAIL: the test file", "NO TESTS RAN").
- I hand-worked the expected lines of every `ck` case against the plan's rules, and they agree. The cases are 1 to 6, the argument cases and the clean-PATH case. The line-66 replacement text and the `test_usage.py:456` citation also check out.
- Sections 6 to 8 and 9 raise nothing.

The decoded `test` left a scratch folder under `~/Projects/amc-probes/` (`lgb.*`) and `~/Projects/amc-probes/gate-g1-test.sh`. I removed nothing, as instructed.

notes:
G1-1 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:10 — The "whole repo passes" step (`die whole repo`) expects 0 hits. That value rests on the spec (3402 files, 0 hits) and plan F3 (1 joined line, which the brief rewrites; 0 two-word lines; 0 paths), measured at the plan base. The brief gives the builder nothing for two outcomes. (a) A slow run. Plan F4 measures 0.07 s for one `git grep -P` plus 1.9 s for the awk pass, but the writer's reference script took about 4 minutes. A gate or builder shell has a 600 s cap. (b) Hits. The reference script gave 22 hits there, cause unconfirmed. Any hit would sit in a file the brief does not list, and the builder may not read real names. Evidence: unverified. The reference run is the writer's report, and I did not run it. Origin: new in this work. Tag: minor because the cause is unknown; it would become blocking if the hits turn out to be real tracked-file content. Change: add a sentence to Context. It should say a whole-repo run takes seconds (F4); minutes means the design differs from the plan's single `git grep -P` plus one awk pass. It should also say that, on a hit or on a missing private list or `~/Projects` in the builder's sandbox (summary reads `skipped`), the builder stops and reports the hit's `path:line` instead of editing other files.

G1-2 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:10 — The shell `ck` cases prove the script. The test file is held only by `grep -Eq '^Ran ([9]|[1-9][0-9]+) tests'`. Nine `def test_x(self): pass` methods satisfy that, so the plan's nine cases of `tools/test_leak_grep.py` are unproven (also the file's `grep` for removed names). Evidence: code path, the unittest step and the count line. Origin: new in this work. Change: run the test file against stub scripts. Copy `tools/` to a folder under `$S` with `leak-check.sh` replaced by `exit 0` (and again by an `echo` of the 0-hit summary). Require `python3 -m unittest discover` there to fail.

G1-3 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:10 — Behaviours the Context or plan fix that a counterexample script passes.
- A script using `git grep -I` (skips binary files, against plan F8 and the Context's `--text`) passes every case, since no case holds a binary file.
- A script that skips `--literal-pathspecs` passes, since no PATH holds a glob character.
- The private-list format is never exercised beyond `never <word>` and `always <name>`. `#` lines, blank lines and `always <name> <folder>` are untested, so a script that treats them as names passes.

Evidence: code path, the case list in `test`. Origin: new in this work. Change: add shell cases. One has a file with a NUL byte and `the EXF report`, flagged. One has a PATH such as `*.md`, flagged as not tracked (exit 2). One has a private list with a `#` line, a blank line and `always EXF somefolder`.

G1-4 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:10 — Two weak items. (a) "No file written" is checked only by an empty `TMPDIR` and an unchanged `git status`. A script with a hard-coded `/tmp/names` redirect, which the Task forbids ("no name list on disk"), passes. `grep -q mktemp` is the only static check. (b) The gate-record rewrite is checked by `grep -qF` of the new fragment and absence of the old name. A builder that rewrites more of line 66, or of the file, than "inside the quotes" passes. Evidence: code path in `test`. Origin: new in this work. Change: (a) also `die` if `$F` matches `>[ ]*/` or `/tmp`. (b) Require `git diff --numstat -- $G` to equal 1 added and 1 removed.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the brief found 0 hits

L1-1 [blocking] resolved. I tested it in memory on line 66 of ./docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-four-claude-edition-lines.md and printed no name.
- The brief's pattern `test_a_[A-Za-z0-9]+_writer_\.\.\.` in backticks matches exactly once on that line.
- After the in-memory edit, the line contains "the name is `test_a_writer_pair_of_four_points_no_longer_refuses_26` (then with an other project's short name after `test_a_`), so". That is the plan's text, and the test's `grep -qF` string matches it.
- Today's line fails the `grep -qF` check and matches the old-name `grep -Eq` check. The edited line passes the first and fails the second.
- `git diff --numstat` against `git merge-base main HEAD` is empty today, so the numstat check fails before the build. After the edit it would be `1 1`.
- The brief no longer prints that line anywhere.

L1-2 [minor] resolved. The `test` now has a binary case: `printf 'x\0\nthe EXF report\n'` in `b.bin`, expecting `b.bin:2`, 1 hit, exit 1. This matches plan F8 and the `--text` rule. A script using `-I` would fail it.

G1-1 [minor] resolved. Context now says a whole-repo run takes seconds and that minutes mean another design. It also tells the builder to stop on a hit or a `skipped` summary and report the `path:line`. The whole-repo step now runs under `timeout 120`, which fits F4's 0.07 s plus 1.9 s.

G1-2 [minor] resolved. The `test` copies `tools/` twice, replaces `leak-check.sh` with `exit 0` and then with an `echo` of the 0-hit summary, and requires the test file to fail against each. The Context says the test file uses `Path(__file__)`.

G1-3 [minor] resolved. The `test` adds the binary case, the `*.md` case (exit 2, argument 1, `--literal-pathspecs`) and a private-list case. The private-list case has a `#` line, a blank line and `always EXF somefolder`.

G1-4 [minor] resolved. Part (a) is covered by a new static check, `sed 's,/dev/null,,g' $F | grep -Eq '/tmp|>>?[ ]*/'`. Part (b) is covered by the `--numstat` check against the merge-base, which requires `1 1` for the gate record.

New note:
G2-1 [blocking] ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:10 (the private-list `ck`) and :35 — The expected output of the new private-list case is `a.md:2\na.md:5` with 2 hits. Line 5 of that file is `the Lantern`, and the list holds `never Lantern`. Under plan.md → `### The grep script (brief 1)`, rules 2 and 3, `Lantern` is excluded from the names. As a never-flag word it is flagged only as a path segment, which `the Lantern` is not. The brief's own plan case 1 agrees: `the Lantern section of the charter` is not flagged, and only `notes in Projects/Lantern` and `see Lantern/notes` are. A correct build therefore outputs `a.md:2` and `leak check: 1 hits`, and this case fails it. Evidence: code path, rules 2 and 3 plus the case-1 expectations; I did not run it. Origin: new in this fix, the new case. Change: expect `a.md:2\nleak check: 1 hits; run-time names: read`, and in line 35 say "hit 2 only". For the check to prove that `never Lantern` still works after the blank line, line 5 can stay as a clean line. The case could instead use `see Lantern/notes` as line 5, which is flagged under rule 3. Then the hits 2 and 5 would be right, so say which one is intended.

read: diff, ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md, ./docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-four-claude-edition-lines.md (line 66, in memory only)

notes:
L1-1 [blocking] resolved
L1-2 [minor] resolved
G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved
G2-1 [blocking] ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:10 — the private-list case expects `a.md:5` (`the Lantern`), which is not flagged under rules 2 and 3 and plan case 1, so a correct build fails the test — expect `a.md:2` only with `1 hits` and say "hit 2 only" in line 35, or make line 5 `see Lantern/notes` if the flagged path-segment form is intended

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: fix of lap 1
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the brief found 0 hits

G2-1 [blocking] resolved. By hand, with no probe run, a correct build prints `a.md:2`, `a.md:5` and `leak check: 2 hits; run-time names: read`, exit 1, so the new expected output is right.
- **Why line 5 is a hit:** `Lantern` is excluded from the names (plan rule 2), and `see Lantern/notes` has it directly before `/` and not after an alphanumeric character, so rule 3 flags it.
- **Why line 2 is a hit:** `the EXF report` is flagged by the always-flag name `EXF`.
- **Lines 1, 3 and 4:** `Cmtword here`, `somefolder` and `clean` are clean.

Mutants against the case:
- **(a) Stops reading at the blank line:** neither `never Lantern` nor `always EXF` is read, so lines 2 and 5 are both missed and the case fails it.
- **(b) Reads `#` lines as entries:** only partly caught, see G3-1.
- **(c) Takes `always EXF somefolder` as two names:** `somefolder` on line 3 is flagged, giving hits 2, 3 and 5, so the case fails it.

Line 35's claim is accurate. It says line 5 is flagged as a path segment under rule 3, that this proves `never Lantern` is still read after the comment and the blank line, and that plain `the Lantern` would not be a hit. A script that flags never-flag words in prose still passes this case. Plan case 1's `the Lantern section of the charter` catches that script, so it is not this case's job.

G3-1 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:10 (the private-list `ck`) and :35 — Mutant (b) passes the case in one form.
- **Trigger:** a script that reads the `# never Cmtword` comment as a `never Cmtword` entry.
- **Consequence:** `Cmtword` becomes a never-flag word, which is flagged only as a path segment. Line 1, `Cmtword here`, is prose, so it is not flagged and the output is still `a.md:2`, `a.md:5`. Only a script that reads the comment as an always-flag name is caught.
- **Evidence:** code path (plan rules 2 and 3).
- **Origin:** new in this fix. Line 1 was already `Cmtword here` before it; the fix did not change that line.
- **Change:** make line 1 `see Cmtword/x`, with the expected hits becoming 1, 2 and 5 and the count 3, in both the `ck` and line 35. Alternatively, say in line 35 that this case catches only a comment read as an always-flag name.

read: ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md (diff), ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md, diff

notes:
G2-1 [blocking] resolved
G3-1 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:10 — a script that reads the `# never Cmtword` comment as a `never Cmtword` entry still passes the private-list case, because line 1 `Cmtword here` is prose and never-flag words are flagged only as path segments — make line 1 `see Cmtword/x` with expected hits 1, 2 and 5 (3 hits), or say in line 35 that the case catches only a comment read as an always-flag name

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 2
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the brief found 0 hits

G3-1 [minor] resolved. By hand from the plan's rules and the case's setup (private list `# never Cmtword`, blank, `never Lantern`, `always EXF somefolder`):
- Correct script: line 1 `see Cmtword/x` is no hit, because `Cmtword` is not a name. Line 2 `the EXF report` is hit by the always-flag rule. Line 3 `somefolder` is no hit, since the folder field is unused. Line 4 `clean` is no hit. Line 5 `see Lantern/notes` is hit by the never-flag path-segment rule. It prints `a.md:2`, `a.md:5` and `leak check: 2 hits; run-time names: read`, which matches the expected output at line 10 (exit 1).
- Script reading the comment as a `never Cmtword` entry: `Cmtword` is directly before `/` and follows a space, so it is a path segment. That adds line 1, giving hits 1, 2 and 5 and `3 hits`. This differs from the expected output, so the case fails it.
- Script reading the comment as an `always Cmtword` entry: `Cmtword` is whole-word matched, with a space before it and `/` after it. That adds line 1 as well and prints the same 3 hits, so the case fails it too.
- The fix writer was right that the note's "1, 2 and 5" does not fit a correct script. The expected hits stay at 2 and 5.
- Line 35 now says what the case proves. Line 1 holds `Cmtword` as a path segment, so a script reading the comment as a `never` or an `always` entry flags it and prints 1, 2, 5 and 3 hits. The line 5 and `never Lantern` sentence is kept.
- The diff changes only the `test` value at line 10 and the line-35 bullet. In the `test` value, `Cmtword here` became `see Cmtword/x` and nothing else differs. I found no new note.

read: diff, ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md

pass
