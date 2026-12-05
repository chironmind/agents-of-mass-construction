---
type: log
summary: Pre-review gate of phase-7/brief/trim-the-risk-questions: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): no blocking note. G1-1 and G1-2 are minor, as the checker tagged them, and are fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. They go to a fresh writer as send-back 1. No severity is changed. Orchestrator evidence: the draft's `test` line (`:10`) checks, in the risk questions file, the six names in order, the CI sentence and `**Missing tools.**`, and in the data file the two sentence openings and that `PROPOSALS` is gone (G1-1); the draft's text has no "outside the worktree", no `unsettled:` and no leftover-check line (G1-2). G1-2's line range `:16-48` runs past the draft's 43 lines; the note is about the brief's body. The gate's commands passed (`frontmatter`, `caps`; the spec's `doc_checks` is empty). The `read:` line holds every path under the task's `Must read:`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-1/trim-the-risk-questions.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-1/split-the-shared-stage-procedures-by-when-they-are-read.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-1/add-the-barrier-backlog-entries.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/common/reference/risk-questions.md, ~/Projects/amc/docs/supporting/risk-check-data.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261129T165238Z-plan-phase-7-missing-tools-question-stays-with-versions.md, ~/Projects/amc/AGENTS.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/risks.md, ~/Projects/amc/common/tests/test_amc_check.py, ~/Projects/amc/common/templates/risks.md, ~/Projects/amc/common/reference/stage-common.md, ~/Projects/amc/claude/agents/amc-scout.md

Summary of checks (full round r=1, brief trim-the-risk-questions):
- Check 1: wave 1, title and files match row 2.
- Check 2: no overlap with the other two wave-1 briefs (row 1 creates stage-documents.md; row 3 appends B63/B64; this brief creates nothing).
- Check 3: depends_on [] correct; model sonnet and effort low valid; test has the TMPDIR folder outside the worktree, valid bash with &&, folder removed last with exit status kept, all five spec checks, and S4 as the plan gives it (fails on the base, passes on a correct build; needs bash for <(...)). Pinning tests complete (only common/tests/test_amc_check.py:165-189 RisksReport, frontmatter only). All path and line-range facts verified (risk-questions.md items, risk-check-data.md :8-10/:12-14/:16 and 12 rows, templates/risks.md:14, claude/AGENTS.md:287-288). Wording matches the plan and the owner's answer word for word (six questions, Missing tools kept with the CI-version sentence).
- Check 4: (a) the plan sets no per-brief effort; it gives the new wording in full (Q4's body by reference), so effort low is consistent. (b) Supported: the plan keeps the frontmatter and opening unchanged, with no questions_for or version line; the diff of lines 1-7 against 39f7a348 is right. (c) Supported: the plan changes only :8-9 and adds the legend sentence; the file is a record, so line 3 stays. (d) Supported: row 8 drops claude/AGENTS.md:288's last sentence, and S5 covers it.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-1/trim-the-risk-questions.md:10 — Trigger: a builder merges Q2 and Q4 but drops "Reviews run read-only", or the sandbox list (GPU devices ... a fixed port), or changes a "text as is" item (Safeguards, Secrets, Size and time, Tool facts). Consequence: the `test` still passes, because it checks only the six bold names, the CI sentence and the frontmatter. In `risk-check-data.md` it checks only the two sentence openings, so the rest of the legend note and the unchanged table and frontmatter are untested too. The wording the plan fixes word for word for question 2 is the one part of the task with no check. Evidence: code path, the `test` line read as bash. Origin: new in this work. — Add a collapsed-whitespace `grep -qF` for the full Q2 text and for the legend sentence's body, with the expected strings taken from the plan, not from the built file. Optionally add a `git diff` check that nothing else in the two files changed.

G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-1/trim-the-risk-questions.md:16-48 — Trigger: the plan's Approach → "Leftover check" makes the S4 search each brief's last step, with a hit outside its files going in `unsettled:`. Its Approach → "Checks" has the `test` say its folder is outside the worktree. The brief text has neither. The `test` runs the S4 search, but nothing tells the builder that it is a last step or where a hit outside `risk-questions.md` is reported. The brief's Context never says the folder is outside the worktree (the sibling briefs state it). Consequence: a builder who gets an S4 failure on a file it cannot edit has no instruction. The folder statement is a plan requirement missing from the text. Evidence: plan.md Approach → "Leftover check" and "Checks" compared with the brief. Origin: new in this work. — Add to Context a leftover-check line (S4's pattern, with only `common/reference/risk-questions.md`'s `**Missing tools.**` line left, run last after the suites, a hit outside going in `unsettled:`) and a line that the `test` writes only under `~/Projects/amc-probes/trim-the-risk-questions/`, outside the worktree and `/tmp`, removes it last and keeps the exit status.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): pass; G1-1 and G1-2 are resolved and no new note is raised. O1-1 is the orchestrator's own point, sent to the fix writer with the notes and rechecked here: the draft's `test` value held a lone backslash (sed's `\1`) and did not decode as a double-quoted scalar (Python's `json.loads`: "Invalid \escape"), unlike seven of the phase's nine briefs; one gate runs the phase's nine `test` lines and must decode them one way. It is resolved: the writer replaced the `sed` with `cut -d: -f1`, and the value now decodes. The fix writer's own report, kept here: it did not add the optional `git diff` check that nothing else changed, and compares the unchanged parts with the fixed base `39f7a348` instead; it tested the question 2 pattern against a hand-wrapped copy of the plan's text; the brief is 45 lines; its temp folder under `docs/supporting/temp/` is removed. The gate's commands passed (`frontmatter`, `caps`), and the orchestrator decoded the `test` value with `json.loads` and ran `bash -n -c` on the result: both pass. The writers' stray check for this batch passed.

Recheck round 2 on trim-the-risk-questions. I found no new notes, and G1-1, G1-2 and O1-1 are all resolved. I did not run anything; this is from reading the diff, plan.md and the two files at base 39f7a348.

G1-1 [minor] resolved:
- The Q2 text the `test` now requires matches the plan's word for word after whitespace collapse. That includes "Reviews run read-only (the host file's "Review lap")." and the sandbox list. The decoding of `\"` and `'"'"'` is correct.
- The legend sentence matches the plan's from "From release 3 (B32)…" to "`Applied`.".
- The line ranges 15-19, 22-23, 27-29, 30-31 and 36-38 at base are Q1, Q3, Q5, Q6 and Q9. The plan leaves those texts unchanged apart from their numbers. Q5's only addition, the CI sentence, is checked separately and sits before "Never install anything."
- The `sed` strips the leading number, the surrounding spaces and Q5's trailing " Never install anything.", so a renumbered item still matches.
- The `grep -qF -f` check runs in a subshell with `exit 1`, so a mismatch breaks the `&&` chain.
- The data file's lines 1-5 and its `^|` table rows are compared with base, and `PROPOSALS` is still excluded.

G1-2 [minor] resolved: the brief's Context now has both lines. One gives the S4 leftover check: S4's pattern, last after the suites, only the `**Missing tools.**` line left, a hit in another file reported in `unsettled:`. The other gives the probe folder: under `~/Projects/amc-probes/trim-the-risk-questions/`, outside the worktree and `/tmp`, removed last with the exit status kept. Both match plan Approach → "Leftover check" and "Checks".

O1-1 resolved: `cut -d: -f1` gives the same path as the old `sed`, because `git grep -n` prints `path:line:text`. The check still allows only `common/reference/risk-questions.md`. The `test` keeps every old check, and the chain still ends with `s=$?; rm -rf $D; exit $s`. The only change to the head is `D=… && mkdir`, which is harmless. The line has no remaining backslash outside `\"`.

read: diff, plan.md, risk-questions.md@39f7a348, risk-check-data.md@39f7a348

pass
