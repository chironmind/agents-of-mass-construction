---
type: brief
summary: Replace rule ids with words in the open entries' prose and B30's title in docs/BACKLOG.md, and drop the ids from the summaries of docs/GLOSSARY.md and docs/PROPOSALS.md and the "Codex handoff" row; Touches lines, done or closed entries and B17's prose stay.
phase: 2
wave: 3
model: sonnet
effort: medium
depends_on: [wave-2/write-the-lean-charter-and-its-claude-addendum, wave-1/stop-the-backlog-check-reading-touches]
files: [docs/BACKLOG.md, docs/GLOSSARY.md, docs/PROPOSALS.md]
test: "mkdir -p ~/Projects/amc-probes/b12 && TMPDIR=~/Projects/amc-probes/b12 python3 tools/backlog.py check && TMPDIR=~/Projects/amc-probes/b12 python3 -m unittest discover -s tools && awk '/^## /{s=$2;t=0} /^### /{t=($0 ~ /^### Touches/)} /RULE-[0-9]/ && !t && s !~ /^B(7|8|17|18)$/ {print FILENAME,FNR,$0; bad=1} END{exit bad}' docs/BACKLOG.md && ! grep -n 'RULE-[0-9]' docs/GLOSSARY.md docs/PROPOSALS.md; rc=$?; rm -rf ~/Projects/amc-probes/b12; exit $rc"
status: merged
---

# Remove rule ids from the backlog

## Task

In `docs/BACKLOG.md`, `docs/GLOSSARY.md` and `docs/PROPOSALS.md`, replace each rule id named below with words saying what the rule says; change nothing else.

## Context

- Plan: `docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md` → "Notes for the brief writers" (Brief 12), "The Touches decision", "B17", "Leftover checks" (row 12). Spec: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions` → "Rule ids", "Entries the intake did not name".
- Every `RULE-<n>` in these files means release 2's charter (`~/Projects/amc-release/common/CHARTER.md`, `claude/CHARTER.md`), not the lean charter's numbering. To word a rule, read that rule's bullet for its meaning; use its meaning in plain words, never the lean charter's number and never a new id. The lean charter (`common/CHARTER.md`, brief 5, merged before this) may be read to match its words, nothing more.
- Line numbers are at 6412db28, a hint only; find each by its words.

### Change in `docs/BACKLOG.md` (open entries only)
Prose lines (in `### What is known` / `### What is still missing`), one id each:
- B9 (paused): "RULE-13's list is shared with B15 (T24)." → say "the list of what a question may ask (charter rule on asking the user)" in words (386).
- B15: "RULE-13's list is shared with B9." (630), same wording.
- B24: "The charter's RULE-22 text is involved." (894) → "The charter's rule on where records live is involved."
- B41 (1343) "A RULE-16 correction fixed it."; B43 (1404) "a RULE-16 change to the phase 2 plan", (1409) "a RULE-16 change or merge fix"; B48 (1549) "an approved brief's RULE-16 change"; B49 (1577) "a RULE-16 change" → words: "a change to an approved document" (RULE-16 is the rule for changing approved documents).
- B58 (1834) "RULE-24's list is a project's `docs/PROPOSALS.md`…" → "The proposals list is …"; (1846) "RULE-24's new sentence" → "the charter's new sentence on the proposals files".
- B59 (1874) "RULE-25's new wording (B8)" → "the charter's new wording on how AMC is built (B8)"; (1876) "(RULE-37)" → "(the charter's rule on each vendor's own area)".
- B30's title (`## B30 · … (RULE-30, T14)`, 1049): drop "RULE-30, " so it ends `(T14)`. Section keys strip a heading's `(RULE-…)` list, so no Touches key changes (plan → "Where the ids are"); keep `T14`.
- Reword minimally: keep the sentence's other words, wrap nothing, add no new claim.

### Stays in `docs/BACKLOG.md` (do not touch)
- Every `### Touches` line (`- common/CHARTER.md → RULE-n`, `- … → AMC charter; RULE-…`, B17's 12 included): unchecked since brief 2, ids keep release 2's meaning.
- Done or closed entries: B7 (299-300), B8 (heading 308, 349), B18 (737).
- B17's prose, lines 698-707 (14 ids): the entry closes at this phase's merge; phase `backlog-and-records` handles it.
- Quoted owner words (`>` lines): none holds an id; none may change.

### Change in `docs/GLOSSARY.md` and `docs/PROPOSALS.md`
- `docs/GLOSSARY.md` summary (line 3): `amc's terms; each means only this in the project (RULE-14).` → drop ` (RULE-14)`.
- `docs/GLOSSARY.md` "Codex handoff" row (13): drop ` (RULE-37)`; keep the rest.
- `docs/PROPOSALS.md` summary (3): drop ` (RULE-24)`, keeping the closing period.

### Leftover check (after the test)
The last two steps of `test` fail on any leftover id, by content, not line number (a correct edit moves no line, and none may be rewrapped). In `docs/BACKLOG.md` a `RULE-<n>` line passes only when it sits under a `### Touches` heading, or inside the entries B7, B8, B17 or B18 (B7 299-300, B8 heading and 349, B17 prose 698-707, B18 737). Every other hit fails, B30's title included. In `docs/GLOSSARY.md` and `docs/PROPOSALS.md` no `RULE-<n>` may remain.
Ids that stay: Touches lines (33 ids, B17's 12 included); B7 299-300, B8 308 and 349, B18 737 (5 ids); B17's 14 prose ids. Any other hit is yours to remove; a hit you cannot remove is a blocker to report.

## Tests that pin this behaviour

none. `tools/test_backlog.py` reads fake fixtures, not `docs/BACKLOG.md`; `python3 tools/backlog.py check` (in `test`) validates the file, owner quotes included. Searched `git grep` over `tools`, `common/tests`, `claude/tests` for B30's title and the two summaries: no hit. `common/tests/test_amc_check.py` and `test_deliverables.py` name `docs/PROPOSALS.md` and `docs/GLOSSARY.md` only as paths of temp-dir fixtures, not the real files.

## New names

none
