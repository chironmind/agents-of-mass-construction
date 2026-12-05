---
type: brief
summary: Point AGENTS.md, CLAUDE.md and the glossary's compact-status entry at the backlog tool cut to check and list and at a backlog without finished entries or tracking fields; drop the overlap rule and the show, overlaps, drift and commits commands; "each blocker" becomes "each blocking finding".
phase: 8
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [AGENTS.md, CLAUDE.md, docs/GLOSSARY.md]
test: "P=$HOME/Projects/amc-probes/point-the-guides-at-the-cut-backlog-tool; mkdir -p $P && export TMPDIR=$P && export PYTHONDONTWRITEBYTECODE=1 && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && grep -qF 'copy it from `docs/BACKLOG.md` into a file outside this repo, then' AGENTS.md && grep -qF '  - the area and the plan' AGENTS.md && grep -qF '`approved`: its plan, made by hand, is approved' AGENTS.md && grep -qF '`built`: a review or adaptation is pending' AGENTS.md && grep -qF 'A done or closed entry is removed from the file; git history is its record (d0001 intake Q25).' AGENTS.md && grep -qF 'each blocking finding' AGENTS.md && grep -qF 'Run `check` after any backlog edit (`AGENTS.md`' CLAUDE.md && grep -qF 'as opposed to the full form the progress page reads (d0001 intake Q14).' docs/GLOSSARY.md && [ \"$(grep -ci overlap AGENTS.md)\" = 0 ] && [ \"$(grep -hE 'overlaps|\\bdrift\\b|backlog\\.py (commits|show|touched)|Approved at|Touches|show B<n>|Shared with' AGENTS.md CLAUDE.md | grep -vc 'manages the drift between$')\" = 0 ] && [ \"$(grep -cE '\\bB(1|2|3|4|5|6|7|8|9|10|17|18|20|21|22|23|24|25|26|27|28|29|32|34|37|38)\\b' AGENTS.md CLAUDE.md docs/GLOSSARY.md | grep -vc ':0$')\" = 0 ] && [ \"$(grep -c 'each blocker' AGENTS.md CLAUDE.md docs/GLOSSARY.md | grep -vc ':0$')\" = 0 ]"
status: merged
---

# Point the guides at the cut backlog tool

## Task

Make `AGENTS.md`, `CLAUDE.md` and `docs/GLOSSARY.md` describe the backlog tool as row 1 leaves it (`check` and `list` only) and the backlog as rows 4 and 5 leave it (a done or closed entry removed, no Touches, Approved at or Commits). Make the edits below and no other. Every sentence you write is true at wave 1's end and after wave 3: write nothing that names a field, command or entry that exists only in the first.

If your permissions refuse a command this brief gives, try no other form: report the refusal in `unsettled:`, a blocker for the owner.

## Context

Lines are measured at HEAD of the phase branch; the three files are unchanged since the phase base `ba08956c` (`git diff --stat ba08956c HEAD -- AGENTS.md CLAUDE.md docs/GLOSSARY.md` is empty). Plan: `docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md` → "Waves" → "Wave 1" item 3; "Approach" → "The tool", "The owner's answers at the plan stop" (its "Told" list); "Leftover check". Rows 1, 2 and 9 run in parallel and share no file with this one; `depends_on` is empty. Row 4 (wave 2) later removes the fields from `docs/BACKLOG.md` and edits `docs/templates/` and `docs/PROPOSALS.md`: not your files.

Edit with exact string replacement (Edit tool). Each edit gives the text that goes (`OLD`) and the text that replaces it (`NEW`); the edits in "Fixed by the plan" use the plan's words, those in "Readings" are my wording of content the plan fixes (listed as readings in the report).

### `AGENTS.md`

1. Line 3, in the `summary:`. OLD `the backlog of open work and its overlap rule, the release branches` NEW `the backlog of open work, the release branches`. (Fixed: plan "no overlap rule".)
2. Lines 59-61. OLD (lines 60-61):
```
  the entry's text: `python3 tools/backlog.py show B<n> > <a file outside this repo>`,
  then `/amc:intake <that file>`. The process names each next command.
```
NEW:
```
  the entry's text: copy it from `docs/BACKLOG.md` into a file outside this repo, then
  `/amc:intake <that file>`. The process names each next command.
```
(Reading: the plan fixes "the entry's text is copied from BL into a file outside the repo, then `/amc:intake <that file>`".)
3. Commands block, lines 133-140. Delete lines 135 (`show`), 137 (`overlaps`), 138 (`drift`), 139 (`commits`). Keep 133, 134 (`list`), 136 (`check`), and the closing fence. Fixed.
4. "Backlog" → Contents, line 160. OLD `  - the area, the plan, and the sections it touches` NEW `  - the area and the plan`. Fixed.
5. "Backlog" → Statuses, lines 173-177 (and 178-184 after it; lines 171-172, the "**Statuses.**" heading and `open`, `paused`, `planned`, stay). OLD:
```
  - `approved`: `Approved at` names the commit that saved the approved plan
  - `built`: `Commits` are listed; a review or adaptation is pending
  - `done`: reviewed ready and merged to `main`
  - `closed`
- **Touches are section keys:**
```
and the lines 178-184 after it (the rest of the "Touches are section keys" item); the blank line 185 stays. NEW:
```
  - `approved`: its plan, made by hand, is approved
  - `built`: a review or adaptation is pending
  - `done`: reviewed ready and merged to `main`
  - `closed`

  A done or closed entry is removed from the file; git history is its record (d0001 intake Q25).
```
The new sentence is indented two spaces, as the Contents paragraph at line 162. Fixed.
6. "An entry as a deliverable", lines 186-198. Replace lines 186-198 so the section reads exactly:
```
**An entry as a deliverable.**
- When its intake has finished: `planned`, with `Plan:` the deliverable's intake record
  (`docs/deliverables/<id>-<slug>/supporting/intake.md`). `Plan:` is always a file.
- When its last phase has merged: `done`.
- In between, the release's `status` says where it stands
  (`python3 ~/Projects/amc-release/common/scripts/amc_check.py --host ~/Projects/amc-release/claude status`).
```
That drops: the `overlaps` bullet (187-188); ", because `overlaps` reads it" and the "Shared with B<m>" sentences (191-192); "with `Approved at` the commit that approved its spec and `Commits` its first and last commit on `main`. Then run `tools/backlog.py commits B<n>`." (193-195); and line 198 "`approved` and `built` are for plans made by hand." (Plan fixes the removals; "`Plan:` is always a file." and "`done`." as the kept remainder are a reading.)
7. "Overlapping entries", lines 200-216 (heading to "`overlaps` is run again.") and the blank line before `<!-- AMC:START -->` stays single: delete lines 200-217 so line 199's blank line is followed by `<!-- AMC:START -->`. Fixed (B60 holds it).
8. "Built with AMC", line 247. OLD `a few words on each blocker it found` NEW `a few words on each blocking finding`. Fixed (known-issues line 25).

Keep line 67-68 "manages the drift between the editions" and line 56 "(B11)", line 51 "(B59)", line 65 "(B61, Next)": the leftover check keeps them. Keep line 117 "no deliverable is part-way: each backlog entry going in is `done`" unedited: the approved plan's row names no change to the release conditions, `done` stays in the Statuses list (line 175, kept), and the sentence edit 5 adds says a done entry is then removed from the file. Do not reword it.

### `CLAUDE.md`

9. Lines 13-15. OLD:
```
- Open work is `docs/BACKLOG.md` (`python3 tools/backlog.py list`). Take it by priority. Run
  `tools/backlog.py overlaps` before planning and `check` after any backlog edit
  (`AGENTS.md` → "Backlog").
```
NEW:
```
- Open work is `docs/BACKLOG.md` (`python3 tools/backlog.py list`). Take it by priority.
  Run `check` after any backlog edit (`AGENTS.md` → "Backlog").
```
Fixed.
10. Line 24. OLD `until the next run from the release (known gap B38).` NEW `until the next run from the release.` Fixed (the sentence holds the fact).

### `docs/GLOSSARY.md`

11. Line 16. OLD `as opposed to the full form the progress page reads (B10).` NEW `as opposed to the full form the progress page reads (d0001 intake Q14).` Fixed (the plan's "Told").

`claude/AGENTS.md` names no backlog command (`grep -n -i backlog claude/AGENTS.md`: lines 40, 71 only): do not change it. Leave the glossary's "in step", "section tracking" and "Touches check" entries as they are (they name the removed tool and say so).

## Tests that pin this behaviour

none. `grep -rn` over `common/tests`, `claude/tests`, `codex/tests`, `tools` finds no test that reads `AGENTS.md`, `CLAUDE.md`, `docs/GLOSSARY.md` or the backlog text: the hits are fixtures (`common/tests/test_deliverables.py:136, 140, 221-224`) and `tools/test_backlog.py:208` (a `codex/GLOSSARY.md` key test, row 1's).

## Test and leftover check

`test` runs the spec's five checks with `TMPDIR` in `$HOME/Projects/amc-probes/point-the-guides-at-the-cut-backlog-tool/` (outside the worktree; it is not removed), then one check per new sentence (each requires the sentence's fixed words, absent today), then the leftover check over the three files as its last step: no line left of S1 (`overlaps|\bdrift\b|backlog\.py (commits|show|touched)|Approved at|Touches|show B<n>|Shared with`) in `AGENTS.md`, `CLAUDE.md` but the one hit at `AGENTS.md` line 67 ("manages the drift between", the line the filter `manages the drift between$` drops; line 68 "the editions." matches nothing), `grep -ci overlap AGENTS.md` 0, S2 (`\bB(1|2|…|38)\b`, the ids of the finished entries) and S5 (`each blocker`) none in the three files.

After the test passes, run S1, S2 and S5 once over `common claude tools codex AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md` (`grep -rnE` with the plan's patterns). A hit outside your three files (`tools/`, `docs/templates/`, `claude/templates/project-agents.md`: rows 1, 4, 9) is not yours: list it in `unsettled:`. Hits kept in your files: `AGENTS.md` line 67 "manages the drift between"; `docs/GLOSSARY.md` "in step", "section tracking", "Touches check".

## New names

none
