---
type: log
summary: Pre-review gate of phase-3/brief/remove-the-readiness-code-from-the-check-script: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): no blocking note. The minor note G1-1 goes to a fresh writer and is fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. The `read:` line holds every path under the task's `Must read:`.

I found one minor note and no blocking ones. Extra check 1 passes: `wave` 3, the title and `files` match the plan's row. Extra check 2 passes: the other wave-3 brief creates only `codex-handoff-2.md`, and this brief creates only the class `MachineryGone`, so no new name is shared. I also checked the brief's line numbers and claims against `amc_check.py`, `test_amc_check.py`, `test_deliverables.py` and `test_host_layer.py` at `ddf51a43`, and they hold. Everything the brief says to delete is present at the stated lines. No other file calls `_review_hash`, `_bound_review_record` or `_saved_review_text`. `committed`, `NotCommitted`, `_review_bytes`, `APPENDIX` and `_open_findings_text` still have callers after the removal. Nothing outside the named files reads `status`'s `gate_complete`, `effective_verdict` or `unsettled` except `progress.html`, which is row 10's.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-3/remove-the-readiness-code-from-the-check-script.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-3/write-codex-handoff-2.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/common/scripts/amc_check.py, ~/Projects/amc/common/tests/test_amc_check.py, ~/Projects/amc/common/tests/test_deliverables.py, ~/Projects/amc/claude/tests/test_host_layer.py

notes:
G1-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-3/wave-3/remove-the-readiness-code-from-the-check-script.md:89-92 — The leftover check says S1's remaining hits in the brief's files are only the import, the receipt check, `policy_config`, the "Defer" answers "and the new class name, and no other". But the four `MachineryGone` tests it specifies must themselves contain S1 terms. Test 1 names `docs/supporting/review-policy.md`. Test 2 writes an adoption record at that path. Test 3 runs `readiness`. Test 4 uses a "triage"-shaped record. The plan's S1 allows "row 8's new class `MachineryGone`", meaning the whole class. A builder who reads the brief literally cannot reach "no other line", and the checker has no clear line to hold. Evidence: code path. The S1 regex matches those strings, and the tests' required content is in the brief at lines 76-88. Origin: new in this work. The consequence is a possible false leftover-check failure or needless rewording of the tests, not a blocked deliverable. Change the sentence to read "and the lines of the new class `MachineryGone`, which must name `review-policy.md`, `readiness` and a triage-shaped record", as the plan's S1 allows.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): pass. G1-1 is reported resolved and no new note is raised; no note of this subject is open, deferred or accepted.

G1-1 [minor] resolved. The diff replaces "the new class name, and no other" with "the lines of the new class `MachineryGone`, which must name `review-policy.md`, `readiness` and a triage-shaped record; no other". This is the wording the note asked for, and it matches the plan's S1 allowance for the whole class. I raised no new note, because the diff changes only that sentence.

pass
