---
type: log
summary: Pre-review gate of phase-3/wave-1/add-the-grep-leak-check: each round's checker notes, word for word.
---

## Round 1 (full, incomplete)

- Checked: 55a7bd85
- Send-backs: 0 of 2, revision: draft (with the fix of candidate C26 the user decided before the gate)
- Missing: docs/GLOSSARY.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-four-claude-edition-lines.md (the reply names only "the phase 1 gate record's changed line", not the file)
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's six `checks` and `amc_check.py diff` against `amc/d0002/phase-3`, all ok (whole repo: `leak check: 0 hits; run-time names: read`); suites ran with `TMPDIR=~/Projects/amc-probes/d0002-p3-gate-w1-r1` and `PYTHONDONTWRITEBYTECODE=1`.

read: docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md, docs/deliverables/d0002-release-4-open-source/phase-3/plan.md (### The grep script (brief 1)), decision record for candidate C26 (supporting/decisions/20261203T143654Z-build-phase-3-candidate-c26-joined-name-case.md), diff (tools/leak-check.sh, tools/test_leak_grep.py, docs/BACKLOG.md, the phase 1 gate record's changed line)

Checked against the brief, the plan and the user's decision.
- Rule 5 now takes a join only where the text's own letter changes case, as the decision says. Before the name, a capital-first name needs the text's letter to be a capital after a lowercase letter or digit. After the name, a lowercase last letter needs a lowercase text letter followed by a capital, and an uppercase last letter needs a capital followed by a capital and a lowercase letter. `_` still joins on either side.
- Two new tests pin this: `test_a_join_before_the_name_needs_a_case_change_in_the_text` and `test_a_join_after_the_name_needs_a_case_change_in_the_text`. The old script would flag `footnotes`, so the before-the-name test would fail on it.
- The plan's examples (`EXFReport`, `report_EXF`, `EXFIL`, `example-forged`) are still pinned by `test_two_word_and_joined_forms`.
- `exfReport` is no longer flagged for a listed `EXF`, as the builder said. The decision's rule gives that result and the second new test pins it. The plan's rule 5 wording is looser there, but the decision governs.
- The script is 79 lines, with no `mktemp`, no hard-coded path and no removed names. The test file has 15 tests, against the brief's minimum of 9, and holds every case the plan lists.
- B117 is removed from the backlog. The gate record shows a one-line change, as the brief wants.
- I did not read the project glossary separately and ran no probes. The check is by reading the diff, the awk generator and the tests.

pass

## Round 2 (full)

- Checked: 55a7bd85
- Send-backs: 0 of 2, revision: draft (with the fix of candidate C26 the user decided before the gate)
- Commands: round 1's, at the same commit, all ok. Round 1's incomplete reply raised no notes. The task gave the orchestrator's point on the after side (`exfReport`), to check and not to take on trust.

read: docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md, docs/deliverables/d0002-release-4-open-source/phase-3/plan.md, docs/GLOSSARY.md, diff, tools/leak-check.sh, tools/test_leak_grep.py, docs/BACKLOG.md, docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-four-claude-edition-lines.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T143654Z-build-phase-3-candidate-c26-joined-name-case.md

notes:
G2-1 [blocking] tools/leak-check.sh:25 — Trigger: the `R` lookaround for a name whose last letter is uppercase as written (`EXF`) requires the text's own last matched letter to be uppercase (`(?<=[A-Z])(?=[A-Z][a-z])`). So `exfReport` (f lowercase, then R uppercase) is not flagged, although the text itself changes case at the join (f to R). This is the case the orchestrator asked about. Consequence: a real camel-case join of a listed name is missed, so a leak check that flagged it before (the fix builder confirms the old script did) now passes it. That is a false negative, and the check exists to catch leaks. Evidence: reproduced. With a made-up private list `always EXF` and a probe repo, `exfReport` gave no hit, while `EXFReport`, `fooEXF`, `footNotes` (folder `Notes`) and `notesReport` gave hits. The test `test_a_join_after_the_name_needs_a_case_change_in_the_text` (tools/test_leak_grep.py) pins `exfReport` as not flagged (line 4 absent from the expected hits). Origin: new in this work (the fix of C26); the decision does not ask for it. The decision's candidate and answer concern the before side only. Its words are "the text's own case must change" and "only a real case change like 'reportNotes' counts", and its stated false hit is `Foo` in `barfoo`, where the text has no case change. `exfReport` has a case change in the text at the join, so the decision's own rule keeps it flagged. The after-side condition is an extension in the orchestrator's task, not in the decision. It departs from the decision's intent, and from plan rule 5 and the glossary's "joined form" entry, which put no case condition on the text's last letter. The glossary entry's example `EXFReport` is unaffected. — Change the after-side `R` so the join is flagged wherever the text changes case at it. For a name whose last letter is uppercase, also accept a text last letter that is lowercase followed by an uppercase letter, then a lowercase one, with the name's other conditions kept. Then flip the `exfReport` expectation in tools/test_leak_grep.py to flagged, and keep `NOTESX` and `EXFIL` unflagged. If instead the owner wants the stricter after side, record that as a new decision and state the change in the glossary's "joined form" entry and in plan rule 5.

Other checks found no further notes. The before side follows the decision (`footnotes` and `barexf` are not flagged; `footNotes` and `barEXF` are). The gate record's one-line change is the brief's, and it holds no private name. The B117 entry is removed. The tests would fail on a stub script, which the orchestrator's run confirmed.

## Round 3 (recheck)

- Checked: b47317e0
- Send-backs: 1 of 2, revision: draft (with the fix of candidate C26 the user decided before the gate)
- Commands before the checker, in the worktree at b47317e0: the brief's `test` (whole), the spec's six `checks` and `amc_check.py diff` against `amc/d0002/phase-3`, all ok (whole repo: `leak check: 0 hits; run-time names: read`); suites ran with `TMPDIR=~/Projects/amc-probes/d0002-p3-gate-w1-r3` and `PYTHONDONTWRITEBYTECODE=1`. Diff: `git -C <worktree> diff 55a7bd85..HEAD -- <the brief's files>`.

G2-1 [blocking] resolved. I read the diff and hand-checked it. I ran no probes, and the commands the orchestrator already ran all passed.

Evidence for G2-1:
- The after-side `R` in `tools/leak-check.sh` now accepts `(?=[A-Z][a-z])` for any name ending in a letter, whatever the case of the text's last letter.
- For a name ending in a lowercase letter it also keeps `(?<=[a-z])(?=[A-Z])`.
- The `(?<=[A-Z])` condition that missed `exfReport` is gone.

Hand-worked cases against plan rule 5 and the decision:
- `EXF`:
  - `exfReport` is flagged (f, then `Re`).
  - `EXFReport` is flagged.
  - `EXFIL` is not flagged (`IL` has no lowercase letter after the capital).
  - `exfil` is not flagged.
  - `exfreport` is not flagged.
- `Notes`:
  - `notesX` is flagged (lowercase last letter, then an uppercase one).
  - `NotesReport` is flagged.
  - `NOTESReport` is flagged (`Re`).
  - `NOTESX` is not flagged.
- The before side `L` and the `_` joins are unchanged in the diff. Only the `R` line and its comment changed.
- This matches the decision's "the text's own case must change" rule and the glossary's "joined form" entry.
- `NOTESX`, the decision's `Foo` in `barfoo` false hit, and the other no-case-change texts stay unflagged.

Test: `test_a_join_after_the_name_needs_a_case_change_in_the_text` in `tools/test_leak_grep.py` now expects lines 2 to 6 flagged (`notesX`, `NotesReport`, `NOTESReport`, `exfReport`, `EXFReport`) with summary 5. Lines 1, 7, 8 and 9 (`NOTESX`, `EXFIL`, `exfil`, `exfreport`) are unflagged. This matches the cases above, and `exfReport` is flipped to flagged as G2-1 asked.

Regressions: none within the diff's reach. `docs/BACKLOG.md` and the phase-1 gate file show no change in the diff.

New notes: none.

read: diff

pass

## Round 4 (recheck)

- Checked: 46b91f8d
- Send-backs: 0 of 2, revision: fix of lap 2
- Commands before the checker, in the worktree at 46b91f8d: the brief's `test` (whole), the spec's six `checks` (`tools`: 64 tests OK) and `amc_check.py diff` against `amc/d0002/phase-3`, all ok (whole repo: `leak check: 0 hits; run-time names: read`); suites ran with `TMPDIR=~/Projects/amc-probes/d0002-p3-gate-w1-r4` and `PYTHONDONTWRITEBYTECODE=1`. Open notes given: Codex lap 2's L2-1 and L2-2. Diff: `git -C <worktree> diff b47317e0..HEAD -- <the brief's files>`.

Recheck round 4: pass.

I read only the diff output and the script at HEAD, and ran no probes.

read: diff

**L2-1 [blocking] resolved.**
- Each of the first two scan commands is followed by `[ $? -lt 2 ] || echo !`. With `set -o pipefail`, grep's or git grep's no-match status of 1 stays below 2. A status of 2 or more emits a `!` marker.
- The xargs/awk step gets `|| echo !`. That covers an unreadable file (awk exits 2, xargs 123) and any other failure there.
- The final awk sets `e=1` on any line that does not end in a tab and digits, which covers the `!` marker and any stderr text, now merged in by `2>&1`. It exits with `e` in its END block.
- The substitution's failure then prints `leak check: the scan failed` and exits 2, with no summary.
- A clean run still reaches the `0 hits` summary and exit 0, because every no-match status is 1. An empty `$words` passes `[ -z ]`, and an empty `$list` gives grep status 1.
- The `[ ! -f "$f" ] || printf` change is correct. A last tracked entry that is not a regular file no longer leaves the while loop with status 1 under pipefail.
- The new test `test_a_file_that_cannot_be_read_fails_the_scan` in `tools/test_leak_grep.py` chmods a tracked file to 0 and asserts exit 2 and the single failure line, with the private list read and absent. Root is skipped.
- Unchanged: the exit-2 check for an untracked PATH, in `tools/leak-check.sh` lines 12-15, and its message. `set -o pipefail` does not change line 14, whose `head -n 1` closes the pipe early but is only used for its output. The same goes for the `$(... | awk)` at line 62.

**L2-2 [minor] resolved.**
- `sub(/\r$/, "", s)` now runs before whitespace normalization in the brk awk (`tools/leak-check.sh` line 49), so `prev` and `s` carry no carriage return.
- `test_the_line_break_form_across_a_crlf_break` in `tools/test_leak_grep.py` expects hits on `a.md:2` and `a.md:4`, the first word's line, which is the case the note asked for.
- The same-line rule is unaffected by CRLF.

**New notes:** none.
- The joined-name case decision is untouched: no pattern generation (lines 23-41) changed.
- The brief's limits hold: the script is 80 lines, with no `mktemp`, no file written and no `/tmp`. `2>&1` is a descriptor redirect, not a path, and `/dev/null` is not used.
- The diff for `docs/BACKLOG.md` and for the `docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/` file produced no output.
- The builder's unsettled exit-2 choice and the newline-path candidate are left to the orchestrator.

pass
