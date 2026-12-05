---
type: log
summary: Pre-review gate of phase-2/brief/remove-rule-ids-from-the-backlog: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full, incomplete)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Missing: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-scripts-templates-and-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-scripts-and-their-tests.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md (listed on the `read:` line, not opened, by the reply's own account)
- Disposition (orchestrator, 2026-11-23): the reply says seven of the `Must read:` paths were not opened. The round is recorded as incomplete. Round 2 runs as `full` with a fresh checker, without asking, and settles G1-1 first; G1-1 stays open until then. Checked meanwhile: `docs/BACKLOG.md` has 65 ids, 33 of them under `### Touches` headings, and one on each of lines 299, 300, 308, 349 and 737. No known-issues line is written.

I found one minor note. The wave, title and `files` match the plan's row, and `## New names` is `none`. It overlaps no sibling: the sibling glossary brief edits the plugin's `common/GLOSSARY.md` and `claude/GLOSSARY.md`, not `docs/GLOSSARY.md`.

I checked every id and line the brief names against the current `docs/BACKLOG.md`, `docs/GLOSSARY.md` and `docs/PROPOSALS.md`. All match: 386, 630, 894, 1049, 1343, 1404, 1409, 1549, 1577, 1834, 1846, 1874, 1876, 698-707, the two summaries and the "Codex handoff" row. The 14 prose ids of B17 and its 12 Touches ids are also correct. Renaming B30's title to `(T14)` changes no section key, because `_heading` in `tools/backlog.py` strips only a trailing `(RULE-…)` group and no Touches line names B30's heading.

The one fault is in the leftover-check count, and I reproduced it with `git grep -oE` over `docs/BACKLOG.md`. The brief's `### Leftover check` expects "28 Touches ids (B17's 12 included), the done/closed lines and B17's 14". The file has 65 ids in total. Of those, 33 sit on Touches lines (not 28), 5 on done or closed lines 299, 300, 308, 349 and 737 (the plan counts 10), 14 in B17's prose, 12 in the entries to change and 1 in B30's title. The plan's 28 and 10 sum to 38, the same as the actual 33 and 5. The brief's own list of line ranges is correct, so the builder can still check by line. A builder who reads "expected 28" as a count would see a mismatch and might report a blocker, since the brief says "anything else is a blocker".

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-scripts-templates-and-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-other-agents-skills-and-templates.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-scripts-and-their-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/fix-the-plugin-glossaries-to-match-the-lean-charter.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

Not every listed path was opened. The two sibling briefs on common's scripts and the checker file were not opened; I took their names and files from the plan's `## Briefs` table. The sibling brief on Claude's scripts and both charters and both plugin glossaries were not opened either. The `Must read:` line is therefore not fully met, so the gate's check of my `read:` line may fail.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md:49 — The leftover check expects "28 Touches ids (B17's 12 included), the done/closed lines and B17's 14". Counted with `git grep -oE 'RULE-[0-9]+'` at this branch (code path, evidence reproduced), `docs/BACKLOG.md` has 33 ids on Touches lines (B17's 12 included) and 5 ids on the done or closed lines 299, 300, 308, 349 and 737. The 28 comes from the plan's table, whose Touches and done/closed split (28 and 10) does not match the file. A builder who checks by count would find a mismatch and might report a blocker. The origin is unknown; the plan's table and the brief agree with each other, but both differ from the file. — Reword the expectation to "Touches lines (33 ids), lines 299-300, 308, 349 and 737 (5 ids), and B17's 14 prose ids", or drop the counts and keep the line list.

## Round 2 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): the `read:` line names every `Must read:` path and the reply reports no partial read: the round is complete. It settles round 1's G1-1 as open and raises no new note. G1-1 goes to a fresh writer and is fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. The counts were checked at round 1 (33 ids under `### Touches` headings, one on each of lines 299, 300, 308, 349 and 737). No known-issues line is written.

I checked G1-1 against the file and it is still open; the brief's leftover check still gives wrong counts. I found no new notes.

Checked against `docs/BACKLOG.md` with `git grep -oE 'RULE-[0-9]+'`, which gives 65 ids in total:
- Touches lines carry 33 ids (B17's 12 included).
- Lines 299, 300, 308, 349 and 737 carry 5 ids.
- B17's prose at lines 698-707 carries 14 ids.
- The 13 remaining ids are the open-entry prose ids and B30's title, which the brief has the builder remove.

The brief's line 49 still says "28 Touches ids ... and B17's 14". The line list is right, but the 28 is wrong. A builder who checks by count would see 33 and might report a blocker.

Both extra checks pass:
1. The brief's `wave` (3), title and `files` (`docs/BACKLOG.md`, `docs/GLOSSARY.md`, `docs/PROPOSALS.md`) match its row in the plan's `## Briefs` table.
2. The brief creates nothing. Its `## New names` says none, and no other wave-3 brief edits its three files.

The brief's other facts match the files:
- The ids it names for removal are at the places it lists: lines 386, 630, 894, 1049, 1343, 1404, 1409, 1549, 1577, 1834, 1846, 1874 and 1876.
- The `docs/GLOSSARY.md` summary and its "Codex handoff" row, and the `docs/PROPOSALS.md` summary, carry the ids it names.

I found no contradiction with the spec, the plan, the glossaries, the charter or the other six wave-3 briefs, no undefined term, and no citation by line number into another document.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-scripts-templates-and-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-other-agents-skills-and-templates.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-scripts-and-their-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/fix-the-plugin-glossaries-to-match-the-lean-charter.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] open — ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md:49 still says "Expected: 28 Touches ids (B17's 12 included), the done/closed lines and B17's 14". The file at this branch has 33 ids on Touches lines (B17's 12 included), 5 ids on lines 299, 300, 308, 349 and 737, and 14 ids in B17's prose, 698-707. The brief's wording is unchanged, so the same mismatch can still be reported as a blocker. Evidence: code path, reproduced with `git grep -oE 'RULE-[0-9]+'`. Origin: unknown. Change line 49 to "Touches lines (33 ids), lines 299-300, 308, 349 and 737 (5 ids), and B17's 14 prose ids", or drop the counts and keep the line list.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed G1-1. The checker finds it resolved, with the three counts reproduced, and raises no new note: the gate passes. Nothing is deferred and no known-issues line is written.

read: diff

G1-1 resolved. Line 49 of ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md now reads "Touches lines (33 ids, B17's 12 included), lines 299-300, 308, 349 and 737 (5 ids), and B17's 14 prose ids". I counted the ids on the current docs/BACKLOG.md with `git grep -noE` and got the same three numbers.

- Touches lines: 33 ids on lines 123, 177, 357, 394, 557, 558, 572, 606, 642, 677, 714, 715, 904 and 1849. The B17 Touches lines 714 and 715 hold 12 of them.
- Done/closed lines: 5 ids on lines 299, 300, 308, 349 and 737.
- B17 prose: 14 ids on lines 698-707.

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 2
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed L2-2 of review lap 2 (`supporting/reviews/phase-2/briefs/lap-2.md`, triage in `triage.md` beside it) and proved the new `test` on scratch copies of the three files (current files exit 1, allowed ids only exit 0, a failing step exit 1). The checker finds it resolved and raises no new note: the gate passes. Review coverage: not re-reviewed until lap 3. No known-issues line is written.

L2-2 is resolved. The new assertion now fails on leftover ids, and it allows exactly the ids the brief keeps.

- **Shell chain:** `check && unittest && awk … && ! grep …; rc=$?; rm …; exit $rc` is sound. The awk exits 1 on any hit, which stops the chain with a nonzero rc. A clean awk passes through to `! grep`, which exits 0 only when no `RULE-<n>` remains in GLOSSARY.md or PROPOSALS.md. Cleanup of the probe directory still runs either way.
- **Awk behaviour today:** I ran it read-only on the current BACKLOG.md. It prints 14 hits and exits 1: lines 386, 630, 894, 1049, 1343, 1404, 1409, 1549, 1577, 1834, 1846, 1874 and 1876. Those are the unedited citations the builder must remove, and B30's title at 1049 is among them. The ids the brief keeps are not printed. Those are the Touches lines, B7 299-300, B8 308 and 349, B18 737, and B17's prose at 698-707. GLOSSARY.md and PROPOSALS.md still hold 2 and 1 matching lines, so `! grep` would also fail today. The test therefore fails now and can only pass once the cleanup is done.
- **Is allowing by entry and section wider than the brief's list?** Yes, but not in a way that matters. B7, B8, B17 and B18 allow any id in their prose, not only the listed lines. Today the only non-Touches ids in those four entries are exactly the listed ones. The ids at B8 357 and B17 714-715 sit under `### Touches`. So the wider rule lets nothing through that the brief forbids. Its only gap is a new id added by hand inside one of those four entries, which is unlikely.
- **Matching:** `$2` of a `## B<n> · …` heading is `B<n>`, so the entry match works. The `t` flag resets at each `## ` heading, so Touches state cannot carry into the next entry.

pass

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 3
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed L3-2 of review lap 3 (the incomplete fix of L2-2; `supporting/reviews/phase-2/briefs/lap-3.md`, triage in `triage.md` beside it) and proved the command as `parse_frontmatter_text` returns it on scratch copies (current files exit 1, allowed ids only exit 0, a failing step exit 1). The checker finds L2-2 and L3-2 resolved and raises no new note: the gate passes. Review coverage: not re-reviewed until lap 4. No known-issues line is written.

The diff fixes both blockers, so I'm marking L2-2 and L3-2 resolved.

- **L3-2:** The awk action is now `print FILENAME,FNR,$0`. The `test` string as AMC parses it has no embedded double quotes, so stripping the surrounding frontmatter quotes can no longer break awk.
- **L2-2:** I ran the awk program read-only over the current `docs/BACKLOG.md`. It prints the leftover lines (386, 630, 894) and exits 1. A synthetic input with a RULE id inside Touches and one outside gives the same result, flagging only the outside line. `grep` on `docs/GLOSSARY.md` and `docs/PROPOSALS.md` finds RULE ids there (exit 0), so `! grep` fails on the current files, as it should before the cleanup. The command therefore rejects leftovers, and the cleanup is yet to be done.
- **Not verified:** I did not run the cleaned-state acceptance case on real files, because they are not cleaned yet.

No new notes.

pass
