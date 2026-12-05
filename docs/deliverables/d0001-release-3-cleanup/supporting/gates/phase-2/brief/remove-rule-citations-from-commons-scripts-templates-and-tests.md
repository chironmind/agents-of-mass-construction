---
type: log
summary: Pre-review gate of phase-2/brief/remove-rule-citations-from-commons-scripts-templates-and-tests: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): two minor notes, G1-1 and G1-2. Both go to a fresh writer and are fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. Checked first: `ls common/templates` lists 12 files; the draft's `test` (line 10) joins the three suites to the rest with `;` and ends `! git grep …`. No known-issues line is written.

I found two minor notes and no blocking ones. Both extra checks pass: the brief's `wave`, title and `files` match its row in the plan's `## Briefs` table, and its `## New names` is `none`. The other six wave-3 briefs create nothing under any name that it also creates, and their file lists don't overlap with its own.

I also checked the facts it cites against the project's source. Per-file `RULE-<n>` counts match, including `amc_check.py` 43 and `test_amc_check.py` 17. The `cmd_decision` summary at line 436 is as stated, and no test expects its text. The closeout heading `## Changes under RULE-16` is read by no script, test or reference text.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-scripts-templates-and-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-other-agents-skills-and-templates.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-scripts-and-their-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/fix-the-plugin-glossaries-to-match-the-lean-charter.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-scripts-templates-and-tests.md:3 — The summary says "fourteen templates", but `files` and the plan row list 12 templates: `brief`, `closeout`, `glossary`, `intake`, `known-issues`, `plan`, `proposals`, `review-briefs`, `review-change`, `review-document`, `risks` and `spec`. `common/templates/` also holds exactly those 12. A reader trusting the summary would look for two templates that don't exist. Evidence: code path (the frontmatter `files` list and `ls common/templates`). Origin: new in this work. — Change "fourteen templates" to "twelve templates".
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-scripts-templates-and-tests.md:10 — The `test` command is `a && b && c; rm -rf …; ! git grep …`. The `;` before `rm` and `!` means the exit status is the leftover grep's alone. A failing common, Claude or Codex suite is therefore not reported by the command. The brief relies on the suites to show that no behaviour changed, so a regression would pass the gate. Evidence: code path (shell semantics of the command string). Origin: new in this work. Brief 10's `test` avoids this by saving `rc`. — Save the suites' status, as brief 10 does: `…; rc=$?; rm -rf ~/Projects/amc-probes/b7; [ $rc -eq 0 ] && ! git grep -nE 'RULE-[0-9]+' -- common/schemas common/scripts common/templates common/tests`.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed the open notes. The checker finds each resolved and raises no new note: the gate passes. Nothing is deferred and no known-issues line is written.

G1-1 [minor] resolved
G1-2 [minor] resolved

The diff changes "fourteen templates" to "twelve templates" in the summary. It also changes the `test` command to save `rc=$?` after the three suites, run `rm -rf`, then `[ $rc -eq 0 ] && ! git grep …`. This matches the fix I proposed, so a failing suite now fails the command. I found no new notes on the changed lines.

pass
