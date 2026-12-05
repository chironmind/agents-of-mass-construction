---
type: log
summary: Pre-review gate of phase-2/brief/remove-rule-citations-from-claudes-scripts-and-their-tests: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full, incomplete)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Missing: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-scripts-templates-and-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-other-agents-skills-and-templates.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/fix-the-plugin-glossaries-to-match-the-lean-charter.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md (searched with `grep -n`, not read whole)
- Disposition (orchestrator, 2026-11-23): the `read:` line lists every path the task's `Must read:` names, but the reply says the six sibling briefs were searched, not read in full, and the task asks for all of each. The round is recorded as incomplete and its `pass` is not the gate's. Round 2 runs as `full` with a fresh checker, without asking. No note is open.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-scripts-and-their-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-scripts-templates-and-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-other-agents-skills-and-templates.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/fix-the-plugin-glossaries-to-match-the-lean-charter.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

Caveat on the sibling briefs: I did not read them in full. I used `grep -n` across them for this brief's five files and read the matching lines. None of the six creates or edits a file this brief changes, and sibling brief 8 leaves the three tests here to briefs 6 to 10.

- Extra check 1: the draft's `wave` (3), title and `files` match its row in the plan's `## Briefs` table.
- Extra check 2: the brief's `## New names` is "none" and its tasks create nothing, so no sibling creates the same thing.
- Hit list: the draft's list of hits (lines and files) matches `git grep -nE 'RULE-[0-9]+'` over `claude/scripts` and the three tests on the current tree. No hit falls outside the five files.
- Test command: the leftover check in `test` covers the same hits.

pass

## Round 2 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): the `read:` line names every `Must read:` path and the reply reports no partial read: the round is complete. One minor note, G2-1. It goes to a fresh writer and is fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. Checked first: release 2's `common/CHARTER.md` heads its rules "RULE-5 Intake" (line 53), "RULE-20 The plugin starts small" (184) and "RULE-21 Markdown first" (187), while the draft's line 29 maps 5 to "deliverable boundary" and 20 and 21 to "host layer/install checks". No known-issues line is written.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-scripts-and-their-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-scripts-templates-and-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-other-agents-skills-and-templates.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/fix-the-plugin-glossaries-to-match-the-lean-charter.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

Extra checks: the wave, title and files match the plan's row. No sibling creates a name this brief creates, since every brief's `## New names` is `none` and no file is shared. The hit lines the draft lists match the current tree (a `git grep` of the five files confirmed them).

notes:
G2-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-scripts-and-their-tests.md:30 — The Context bullet gives the old ids' subjects as "5 deliverable boundary, 20 and 21 host layer/install checks", but release 2's charter says otherwise. RULE-5 is Intake, RULE-20 is "The plugin starts small" and RULE-21 is "Markdown first" (scripts use the standard library only). Trigger: a builder takes this mapping literally for `amc_host.py:2` (RULE-21) or `test_amc_statusline.py:108` (RULE-20). Consequence: it may write an inaccurate gloss in a comment. The wrong word is limited to comments and docstrings, and the brief tells the builder to phrase from the line's own context, so tests are unaffected. Evidence: code path, from the charter bullets and the hit lines. Origin: new in this work. — Drop the mapping sentence, or correct it. RULE-5 and RULE-33 go with the deliverable-boundary hooks, RULE-21 with the standard-library-only scripts, and RULE-20 with nothing in the line, so its parenthesis is just dropped.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed G2-1 by dropping the mapping sentence, the note's first option. The checker finds it resolved and raises no new note: the gate passes. Nothing is deferred and no known-issues line is written.

The diff removes the mapping sentence from the Context bullet. The bullet now reads "No old-to-new mapping is used: ids become words. Phrase from the line's own context; do not look the lean charter up." That settles G2-1. I found no new note on the changed lines.

notes:
G2-1 [minor] resolved
