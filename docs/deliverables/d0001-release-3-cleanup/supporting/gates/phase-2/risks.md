---
type: log
summary: Pre-review gate of phase-2/risks: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): no blocking note. The four minor notes, G1-1 to G1-4, go to a fresh scout and are fixed now, none deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. The `read:` line holds every path under the task's `Must read:`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/risks.md, ~/Projects/amc-release/common/reference/risk-questions.md, ~/Projects/amc-release/common/templates/risks.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc-release/claude/AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/docs/GLOSSARY.md

Checked and found sound:
- Version figures: the report's `questions_for` and `checked_with` match the task's, and section 9's level (low, since the versions differ) is right.
- Counts: I re-ran the id counts (458, 221, 87, 65) and the line counts (1963, 386, 51); all match the report.
- File counts: brief 6 lists 30 files and brief 7 lists 24.
- Frontmatter tally: `high: 0`, `medium: 2`, `low: 2` agrees with the nine sections.
- Tools and folder: `python3`, `git` and `rg` are present, and `~/Projects/amc-probes` exists.
- Length: the report is 68 lines, within the 150-line cap.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/risks.md:65 — Trigger: the report says "Verified tool facts" was "last checked on 2.1.316 and 0.165.0, so those facts are older than both" versions. Consequence: the maintainer would re-check facts that are already newer than the report says, and would not see which ones are actually oldest. Evidence, code path: `claude/AGENTS.md` → "Verified tool facts" has later blocks. The agent names were rechecked 2026-11-03 on 2.1.317, the `codex/` deny on 2.1.318 and Codex 0.166.0 on 2026-11-06, Codex 0.167.2 on 2026-11-17, and Claude Code 2.1.325 and 2.1.328 on 2026-11-18 and 2026-11-19. Only the `git worktree add` fact is still at 2.1.316/0.165.0. The risk level (low) still stands. Origin: new in this work. — Name the dated block for each fact the plan relies on: worktree from the phase branch (2.1.316 and 0.165.0), agent names (2.1.317), `codex/` deny (2.1.318). Drop "last checked on 2.1.316 and 0.165.0".
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/risks.md:48 — Trigger: the mitigation for answer 6 splits brief 7 into "agents and skills, then host, statusline and tests". Consequence: `amc-checker.md` would land in the first brief while `claude/tests/test_host_layer.py:183` pins its `Tag each note (RULE-11, RULE-12), under ...` bullet. The first brief's required claude suite then fails at its gate until the second brief edits the test, and the plan makes brief 7 own that test edit. The `ReviewLap.section` helper in the same file (lines 199-202) and the host-claude `## Scratch (RULE-22)` pin (line 256) carry the same coupling. So the mitigation does not fit the plan as written. Evidence, code path: `test_host_layer.py:181-183, 199-202, 256`, and `plan.md` → "Notes for the brief writers", Brief 7. Origin: new in this work. — Split brief 7 so every pinned string and its test edit are in the same brief (put `amc-checker.md`, `host-claude.md` and `test_host_layer.py` together), and split the rest by file. Say that in the mitigation.
G1-3 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/risks.md:48 — Trigger: the mitigation for brief 5 asks for "the rule-by-rule table as a first output the checker reads before the prose is written". Consequence: the plan has no stage where a checker reads a builder's partial output. A builder is gated and checked once, on its finished change (`plan.md` → "The lean charter", "Wave 2"), so the step cannot be carried out and the size risk is left unmitigated. Evidence, code path: `plan.md` Wave 2 and "The owner's approval of the wording". Origin: new in this work. — Make it a change to the plan's structure: for example a first brief that writes only the rule-by-rule table, then a brief that drafts the charter from it. Alternatively, say the builder writes the table into its report and the gate's checker reads both.
G1-4 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/risks.md:53 — Trigger: the answer 7 evidence says a brief "started in that window would see a red suite" and rates it medium, with the mitigation "add that no brief starts in the window". Consequence: the plan already forbids this, so the risk is overstated and the mitigation is a duplicate. Evidence, code path: `plan.md` → "Codex handoff 1" ("Wave 3 starts once Codex's change is committed there, `git status` is clean ... and `backlog.py check` pass") and "Wave 2" (brief 5 alone). The one non-duplicate item is "each brief's `TMPDIR` is a distinct folder"; the plan's `<dir>` is per brief but not stated as distinct. Origin: new in this work. — Re-rate answer 7 as low (or justify medium by a gap the plan really has). Reduce the mitigation to the one concrete addition: the brief's `TMPDIR` folder name is unique per brief.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): pass. G1-1 to G1-4 are reported resolved and no new note is raised; no note of this subject is open, deferred or accepted. The report now has one medium answer (6, size and time), three low and no high.

All four notes are settled by the diff, and I found no new note.

- G1-1 [minor] resolved. Section 9 now names a dated block for each fact the plan relies on, with the worktree fact marked oldest. The phrase "last checked on 2.1.316 and 0.165.0" is gone. The mitigation now re-checks the worktree fact first.
- G1-2 [minor] resolved. The brief 7 split is now three-way, and I checked it against the plan's brief 7 file list (24 files, no file in two groups, so none shared within wave 3).
  - `amc-checker.md`, `host-claude.md` and `test_host_layer.py` are in one brief. That keeps the pins at `test_host_layer.py` lines 183, 199-202 and 256 each in the same brief as its test edit.
  - The other four agents, `PROPOSALS.md`, the 8 skills and 3 templates form the second brief.
  - `amc_host.py`, `amc_statusline.py`, `test_usage.py`, `test_amc_statusline.py` and `test_takeover.py` form the third.
  - The two-way split of brief 6 leaves nothing pinned apart from its test, since the plan says no test pins brief 6's ids.
- G1-3 [minor] resolved. The mitigation no longer asks for a partial-output read. It asks for the plan's brief 5 note to say the builder writes the rule-by-rule table into its report and the gate's checker reads that report with the two charter files. This fits the plan, where brief 5's builder already reports each rule's fate.
- G1-4 [minor] resolved. Answer 7 is re-rated low, the evidence now cites "Codex handoff 1" and wave 2, and the mitigation is reduced to making `<dir>` unique per brief.

The frontmatter counts (high 0, medium 1, low 3) match the answers. Answer 6 is medium, answers 4, 7 and 9 are low, and answers 1, 2, 3, 5 and 8 are none.

read: diff, docs/deliverables/d0001-release-3-cleanup/phase-2/risks.md, docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, claude/tests/test_host_layer.py

pass
