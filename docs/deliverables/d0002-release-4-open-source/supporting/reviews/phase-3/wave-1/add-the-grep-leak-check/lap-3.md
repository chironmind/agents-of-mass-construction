---
type: review
summary: Codex lap 3 on wave-1/add-the-grep-leak-check: ready; lap 2's two findings resolved, no new findings
phase: 3
lap: 3
verdict: ready
reviewer: codex
codex_session: 01a23c76-80cb-7dc3-ac11-6b167d33fe81
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 46b91f8d74a84870d2a7f49b701b6525bccb301c
---

# Codex lap 3

## Prompt

You are the adversarial reviewer of the change for one brief, in this worktree.
Read only: docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md, the diff from `git diff amc/d0002/phase-3...HEAD`, the files that diff
touches, and docs/GLOSSARY.md. Do not look anywhere else. The change has already passed its
brief's test, the project's checks, and the check that it changes only the brief's files.

Report missing necessary context instead of guessing.

Review as an adversary, but only for what matters:
1. Behavior that differs from what the brief asks for.
2. Correctness bugs: inputs or states that produce a wrong result or a crash.
3. A test that would still pass if the task were not done.
4. Keys, tokens or other secrets in the diff.
5. Code the change leaves without a caller, or adds where changing or removing existing code would do.
Suggest no speculative edge cases, and do not ask for work outside the brief.

A finding is BLOCKING when it stops the deliverable or its next stage (the next agent unable to act included), breaks a constraint of the spec, or breaks behaviour that worked; any other finding is MINOR.

No style or formatting findings. Report at most 10 findings, most important first, each
with its file, line (null if none), and one concrete remedy in `fix`. In `problem`, state
workflow/requirement, trigger, impact, evidence and reason for severity; distinguish a
confirmed regression (before revision and changed behaviour), an incomplete earlier fix,
an existing limitation, new functionality, or unknown origin. Label untested recovery and
uncertainty. First reported now does not establish a regression.

Standing decisions of the user on this change:
- How a joined name's case is read (the plan's rule 5), made after the brief was approved; the change follows it: docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T143654Z-build-phase-3-candidate-c26-joined-name-case.md. Its answer was "Fix it now": a join without `_` counts only where the text's own case changes at the join.
- After lap 1 ("Lap 2 with sources"): the reviewer may read the brief's cited inputs, docs/deliverables/d0002-release-4-open-source/phase-3/plan.md lines 17-143, tools/leak_check.py lines 43-54, 99-123, 142-144, 182 and 205-214, and tools/test_leak_check.py lines 247-254.
- A tracked path holding a newline makes the check stop with "leak check: the scan failed" (exit 2): left open by the user as a known issue (docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T151136Z-build-phase-3-candidate-c27-newline-path-scoped.md). It is not a new finding.
The diff's removed line in docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-four-claude-edition-lines.md holds a private name: never quote that line or any part of it, and never read the leak check's private list or list the folders it reads at run time.

This is lap 3. These findings were open after lap 2;
`resolved` uses their numbers:
1. **L2-1** **BLOCKING** — `tools/leak-check.sh:68` — Replacement regression in error handling: when Git cannot read a tracked file, the pipelines discard its failure and report a successful zero-hit scan. The predecessor raises on read failure at tools/leak_check.py:210–213. Injecting a Git read-error return into the unmodified script reproduced exit 0 and a zero-hit summary; an actual unreadable-file fixture was not run. This is blocking because switching to this replacement loses the existing refusal-on-read-error behavior and lets an incomplete leak scan pass. **Fix:** Propagate scan-command errors without printing a clean summary, distinguish grep’s ordinary no-match status from failure, and add a failed-read regression test.
2. **L2-2** **MINOR** — `tools/leak-check.sh:48` — New functionality gap: rule 4 requires detecting a name across one line break, but CRLF leaves a carriage return after the first word, defeating the suffix comparison. An in-memory probe using the actual generator and multiline matcher detected `see example\nforge notes\n` but missed `see example\r\nforge notes\r\n`. Thus Windows-format text can pass with the required two-word form present. This is minor because no existing multiline behavior or current-stage blocker was established. **Fix:** Normalize CRLF before matching adjacent lines and add a case asserting the hit is reported on the first word’s line.
An incomplete fix keeps its ID.
Instead of the first paragraph's list, read only the relevant findings' files (a finding
that names a document by its role means its path in the first paragraph's list) and the
fix's diff, `git diff b47317e0213775261016cdf3f092879aed064152..HEAD -- tools/leak-check.sh tools/test_leak_grep.py docs/BACKLOG.md docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-four-claude-edition-lines.md`,
and the named affected-boundary evidence: docs/deliverables/d0002-release-4-open-source/phase-3/plan.md lines 59-143 (the script's rules, output and exit codes), tools/leak_check.py lines 205-214 and 550-556 (the old check's read failure), and the brief's `## Context` (its limits). In `resolved`, give each number with RESOLVED or NOT RESOLVED and one
sentence of evidence. Then report new problems in that diff, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — tools/leak-check.sh:68 now propagates scan failures without a summary, confirmed by injected Git-error probes; the unreadable-file test at tools/test_leak_grep.py:150 was inspected but not rerun.
2. **RESOLVED** — tools/leak-check.sh:49 normalizes CRLF before matching, and tools/test_leak_grep.py:75 asserts first-word line numbers, confirmed by in-memory LF and CRLF probes.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome

2026-12-03.
- L2-1 (blocking): RESOLVED in this lap; fixed in `46b91f8d`, gate round 4.
- L2-2 (minor): RESOLVED in this lap; fixed in `46b91f8d`, gate round 4.
- No new findings. Standing decisions: the joined name's case (candidate C26, fixed within scope), lap 2's reading scope, and candidate C27 left open by the user with a known issues line.
- Laps used: 3 of 5; left: 2.
- Reviewed: 46b91f8d74a84870d2a7f49b701b6525bccb301c; fixed: none since.
- follow-up review: complete.
