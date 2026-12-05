---
type: log
summary: Pre-review gate of phase-1/brief/close-the-review-bypass-and-drop-unused-options: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): four minor notes, G1-1 to G1-4. All four go to a fresh writer and are fixed now, none deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. G1-1 was checked by the session against the plan before acting: the plan's `### Leftover checks`, row 4, searches `authorizations` and `source_revision` and lets no line of `common/tests/test_amc_check.py` stay, while the test its S11 row names as the pin (`ReviewRecords`, which today validates a saved scope carrying those keys) can only pin the removal by asserting such a scope is refused; row 5 of the same table already lets the field names stay "only in the row that" its test "asserts is refused", and row 4 lets the same kind of line stay in a Codex test. So the omission is the plan's, as the checker says. It is settled in the plan by a RULE-16 small correction that keeps the meaning (row 4 lets the `ReviewRecords` lines asserting the refusal stay), made by a fresh plan writer and rechecked in the plan's own gate record, and the brief's leftover list follows the corrected row. G1-2 to G1-4 are not checked by the session against the code; the writer reads the lines each names and, where its evidence says a note is wrong, leaves the brief and reports that evidence for the session to decide. No known-issues line is written.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/close-the-review-bypass-and-drop-unused-options.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/remove-unused-host-code.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, plus read-only checks beyond the list: ~/Projects/amc/common/scripts/amc_check.py, ~/Projects/amc/common/tests/test_amc_check.py, ~/Projects/amc/common/tests/test_common_layer.py, ~/Projects/amc/common/reference/readiness.md, and the head of the brief file in ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-3/

Extra check 1: the `wave` (2), the title and the `files` match the plan's row.
Extra check 2: both briefs say `## New names` is none, and they share no file and create no name. No note.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/close-the-review-bypass-and-drop-unused-options.md:91-101 — The leftover check contradicts the required tests. Trigger: the `ReviewRecords` test must assert that `authorizations=[...]` and `source_revision='a' * 40` are refused (lines 82-86), so `common/tests/test_amc_check.py` keeps `authorizations` and `source_revision` hits. Lines 94-101 list those two names for `git grep -nF`, allow only the hits at lines 96-99, and say "A hit in this brief's files is removed". Consequence: a builder who follows the last step literally either deletes the new refusal assertions, weakening a test, or reports a blocker for work the brief itself asked for. Evidence: code path, with the new test text against the leftover list. Origin: new in this work; the plan's `### Leftover checks` row 4 has the same omission. Fix: add to "Only these may remain" the lines of `common/tests/test_amc_check.py` that assert a saved scope key is refused (`authorizations=`, `split=`, `source_revision=`), alongside the Codex test lines.

G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/close-the-review-bypass-and-drop-unused-options.md:68-75 — `ReviewCommand.test_previous_and_resolved_numbers_are_checked` loses its lap 1 proof. Trigger: the brief makes the class a `GitRepo` with lap-N-1 committed in the ledger for admission. Its last case is `self.lap(1, ..., extra=["--previous", ...])`, which asserts only `code == 1` (test lines 457-460). The earlier cases in that test need a committed lap 1, so lap 1 is refused by `review_admission` ("Lap 1 is not the next lap of spec"). That refusal runs before `cmd_review` reaches `--previous must not be given for lap 1`. Consequence: the case passes without exercising the check it exists for, so the test is weakened (RULE-11). Evidence: code path in `cmd_review` (admission at the top, then the `--previous` checks) and `review_admission`'s `lap != highest + 1` branch. Origin: new in this work, caused by S4. Fix: have the brief say that this case runs in its own fresh ledger (no committed lap) or asserts the output text 'must not be given for lap 1', so the check is still pinned.

G1-3 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/close-the-review-bypass-and-drop-unused-options.md:70-74 — The brief does not say the committed previous laps need real frontmatter. Trigger: admission reads each committed lap through `_subject_laps`, which raises 'Review lap filename and metadata differ' unless the lap's frontmatter has `lap` equal to its number and a `verdict` in `VERDICTS`. The `ReviewCommand` fixtures write bare `prev.md` text with no frontmatter (test lines 316, 379, 418-422, 451). If a builder commits those as `lap-1.md`, every lap 2 call fails with code 1. The brief only says "commit the previous lap, as `LapPastTheLimit.laps` does", and that helper builds its laps with `render_lap`. Consequence: the builder has to work out for themselves how to keep the hand-written bodies (an open MINOR finding, a `## User decision` and `## Outcome` tail) and still pass admission. Evidence: code path, `amc_check.py` `_subject_laps` (lines 1120-1127). Origin: new in this work. Fix: add one sentence saying that a committed `lap-1.md` must carry frontmatter `lap: 1` and a valid `verdict` (for example prepended to the existing fixture body), that the `--previous` files for lap 2 are those committed ledger laps, and that `bare.md` stays outside the ledger.

G1-4 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/close-the-review-bypass-and-drop-unused-options.md:34-36, 66, 96-99 — The brief cites documents by line number alone, which RULE-2 forbids; section headings are required. Hits: `stage-common.md:298` (line 49), `docs/BACKLOG.md:127` (line 97), `reference/host-codex.md:166` (line 98), and `readiness.md` "88-90" (line 66, with no heading, unlike line 103's). Consequence: the citations drift when those files change, and several of those files are edited in this deliverable. Evidence: the text of those lines. Origin: new in this work. Fix: cite by heading, for example `stage-common.md` → its review-recording section, `docs/BACKLOG.md` → B3's `### Touches`, `reference/host-codex.md` → its section, and `readiness.md` → `## Committed triage records`, "A row saved with the earlier fields".

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed G1-1 to G1-4, after the plan's row was corrected (`518ac018`, rechecked in round 13 of `supporting/gates/phase-1/plan.md`). The writer read the lines G1-2 and G1-3 name and reports both notes right; it reported no note as wrong. The checker finds all four resolved and raises no new note: no note is open, so the gate passes. Nothing is deferred and no known-issues line is written.

All four open notes are resolved, and the diff raises no new note.

- G1-1: The brief's "Only these may remain" list now names `authorizations` and `source_revision` in `common/tests/test_amc_check.py`, only in the `ReviewRecords` lines that assert a refusal. That matches the plan's row for brief 4. The searched names are the same as the plan's, and `split` is not searched.
- G1-2: The last case of `test_previous_and_resolved_numbers_are_checked` must still reach `--previous must not be given for lap 1`. The brief says to run it in a fresh ledger with no committed lap, or to assert that output text.
- G1-3: The brief says a committed `lap-1.md` needs frontmatter `lap: 1` and a valid `verdict`, prepended to the existing fixture body. It also says the lap-2 `--previous` files are the committed ledger laps and that `bare.md` stays outside the ledger.
- G1-4: The headings the brief now cites all exist:
  - `## Review lap` in `common/reference/stage-common.md` (line 255).
  - B3's `### Touches` in `docs/BACKLOG.md` (line 121).
  - `## Review readiness` in `codex/reference/host-codex.md` (line 149).
  - `## Committed triage records` in `common/reference/readiness.md` (line 56).

notes:
G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved
