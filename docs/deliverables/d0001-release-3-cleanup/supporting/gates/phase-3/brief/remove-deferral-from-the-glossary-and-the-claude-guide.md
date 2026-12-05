---
type: log
summary: Pre-review gate of phase-3/brief/remove-deferral-from-the-glossary-and-the-claude-guide: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): no note, and the `read:` line names every path under `Must read:`: the gate passes. Nothing is deferred and no known-issues line is written.

I found nothing to note in the draft.

Extra check 1: the draft's wave (1), title and `files` (`common/GLOSSARY.md`, `claude/AGENTS.md`) match its row in the plan's `## Briefs` table.

Extra check 2: no overlap with the other wave-1 briefs. This brief's `## New names` is `none`. The only name any wave-1 brief creates is `TemplatesHoldNoDeferral`, in the templates brief. No other wave-1 brief edits these two files.

The brief's claims hold at HEAD:
- `common/GLOSSARY.md`: the `readiness policy` (`:44`) and `triage` (`:45`) rows, the `outcome` row (`:38`) and the `candidate issue` row (`:12`) are where the brief says. "awaiting orchestrator triage" and "or triage" are in the quoted text.
- `claude/AGENTS.md`: the bullet to replace runs `:81-86`. `:78` (`claude-review-readiness/`) and `:180` (`deferred_tools_record`) are the only other hits of the leftover grep, so its stated expectation is right.
- The only references to the two removed terms in those files are the rows being edited.
- `claude/tests/test_host_layer.py:210-218` reads `claude/AGENTS.md` only for the removed-route names, so the "no test pins this" claim holds.
- The new wording agrees with the charter's review rule, and the `outcome` contents match the plan's "Fixed between rows" step 8.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-glossary-and-the-claude-guide.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/restore-the-review-rule-in-stage-common.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-stage-files.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-agents-and-the-build-stage.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-templates.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/common/GLOSSARY.md (lines 10-13, 36-46 only), ~/Projects/amc/claude/AGENTS.md (lines 70-92 only), ~/Projects/amc/claude/tests/test_host_layer.py (lines 160-218 only)

pass

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-24): L1-1 is reported resolved. L1-2 stays open as blocking for this brief (incomplete earlier fix, same id): send-back 1 of 2 to a fresh writer. No severity is changed.

read: the brief, the diff, plan.md (row 5 and "Fixed between rows"), common/CHARTER.md → ## Review, common/GLOSSARY.md, claude/AGENTS.md

Checks (a), (c) and (d) hold, but (b) fails in one place. I inspected the commands and did not run the suites.

- (a) fails at HEAD. HEAD still has the old glossary rows and the old bullet, so the leftover grep finds hits other than the two allowed lines. `! git grep ... | grep -v ...` then exits 1.
- (b) the leftover grep passes after a correct build. The only hits left would be claude/AGENTS.md:78 and :180, and the test allows both by content.
- (b) the `outcome` and `candidate issue` assertions match the brief. Each asserted phrase is in the wording the brief fixes for those rows.
- (b) the claude/AGENTS.md bullet assertion fails on a correct build. The test asserts the plain text `adds a line to docs/KNOWN-ISSUES.md. Raw replies, ...`. The brief's required wording has backticks: "adds a line to `docs/KNOWN-ISSUES.md`. Raw replies". A builder who writes it as the brief says (and as the file's own style does) fails the assertion.
- (c) holds. `s=$?` follows the whole `&&` chain, which includes the suites and the added checks. `rm -rf $D; exit $s` then reports that status.
- (d) holds. The `outcome` wording matches row 5 and "Fixed between rows". The bullet matches the ## Review rule in common/CHARTER.md: every finding fixed, and only the user's recorded decision leaves one open, which lists it as a known issue.

notes:
L1-1 [blocking] resolved
L1-2 [blocking] open — the leftover grep and the wording assertions now exist and fail at HEAD, but the bullet assertion cannot pass after a correct build, so the test still gives no valid completion proof. The trigger is the plain `docs/KNOWN-ISSUES.md.` in the test against the backticked form the brief requires. The consequence is that a correct build fails its own `test`, so the gate blocks it or the builder has to depart from the brief. Evidence is `code path`: the python3 -c assertion `recorded decision leaves one open, which adds a line to docs/KNOWN-ISSUES.md. Raw replies, ...` against the brief's bullet text. The origin is an incomplete earlier fix, keeping its id. Fix: change the asserted string in the `test` to include the backticks, or split it into two substrings that don't span the file name, for example `recorded decision leaves one open, which adds a line to` and `. Raw replies, finding ids, lap limits and review stops stay as they are.`. Backticks cannot go straight into the double-quoted `python3 -c "..."`, because the shell would treat them as command substitution. Use \x60 in the Python string, or the split strings, and recheck the other assertions for the same problem.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-24): pass. L1-2 is reported resolved for this brief, checked against probe copies of the two files built as the brief requires, and no new note is raised; no note of this subject is open, deferred or accepted.

L1-2 [blocking] resolved. The diff replaces the one assertion that spanned the file name with two substrings that don't, so the backtick mismatch is gone.

I checked it against probe copies of `common/GLOSSARY.md` and `claude/AGENTS.md`, built exactly as the brief requires (backticks and exact wordings included).
- **Built copy:** the leftover grep (run as `grep -n -i -E`, equivalent to `git grep` on the copy), its `grep -v` filter and the whole `python3 -c` block exit 0. The grep finds only the `claude-review-readiness/` line and the `deferred_tools_record` line.
- **HEAD files:** the same checks exit non-zero.
- **Every assertion:** none of them contains backticks, `$` or double quotes, so none of them breaks inside the double-quoted `python3 -c`. The other substrings all matched the built copy.
- **Not run:** the unittest suites, `claude plugin validate` and `backlog.py check`, per the task.

One thing for the builder: the `candidate issue` assertion needs `A reported limitation, kept verbatim in`, with the comma directly after "limitation". A plain deletion of "awaiting orchestrator triage" from the row would leave "limitation , kept" and fail. The brief's stated result ("A reported limitation, kept verbatim in …") is correct. My first probe attempt dropped the comma and failed there. That was my own error and not a defect in the brief.

No new notes.

pass
