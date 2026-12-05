---
type: log
summary: Pre-review gate of phase-2/brief/remove-rule-citations-from-claudes-other-agents-skills-and-templates: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): one minor note, G1-1. It goes to a fresh writer and is fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. Checked first: the draft's `test` (line 10) joins the suites with `;` and ends `! git grep …`. No known-issues line is written.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-other-agents-skills-and-templates.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-scripts-templates-and-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-scripts-and-their-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/fix-the-plugin-glossaries-to-match-the-lean-charter.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

Extra checks:
1. The brief's `wave`, title and `files` match its row in the plan.
2. No other wave-3 brief creates anything the same. Every brief's `## New names` says `none`, and the `files` lists are disjoint.

The brief's per-file id counts and line numbers match `git grep` on the branch.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-other-agents-skills-and-templates.md:10 — Trigger: any unittest failure in the `test` command. It runs `unittest … ; unittest … ; rm -rf …; ! git grep …`, so the command's exit status is only the negated `git grep`. A suite failure does not change it. Consequence: the brief's test passes while a suite fails, so a pinned string broken by an edit goes unnoticed at this brief's gate. Evidence: code path (shell `;` and `&&` sequencing; the unittest results are not captured). Origin: new in this brief. Brief 10's `test` captures `rc=$?` and tests it. — Capture the suites' status as brief 10 does, e.g. `rc=0; …unittest… || rc=1; … ; rm -rf …; [ $rc -eq 0 ] && ! git grep …`.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed the open notes. The checker finds each resolved and raises no new note: the gate passes. Nothing is deferred and no known-issues line is written.

G1-1 is resolved. The fix wraps the three unittest runs in `{ …; } || rc=1`, so a failure in any suite sets rc=1. The `rm -rf` cleanup still runs. The final `[ $rc -eq 0 ] && ! git grep …` then makes the command's exit status nonzero on a suite failure, which is what the note asked for. If `mkdir` itself failed, rc=1 would also be set, because `a && {…} || rc=1` short-circuits to the `||`. The diff changed only that one `test:` line, so I raised no new notes.

notes:
G1-1 [minor] resolved
