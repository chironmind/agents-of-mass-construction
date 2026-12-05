---
type: review
summary: Codex lap 2 on wave-1/add-the-grep-leak-check: not ready; context finding resolved, one blocking (a git read failure reported as a clean scan) and one minor (CRLF line breaks defeat rule 4's line-break form)
phase: 3
lap: 2
verdict: not ready
reviewer: codex
codex_session: 01a23c66-dda9-7b52-8aa7-7ae112682515
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: b47317e0213775261016cdf3f092879aed064152
---

# Codex lap 2

## Prompt

You are the adversarial reviewer of the change for one brief, in this worktree.
Read only: docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md, the diff from `git diff amc/d0002/phase-3...HEAD`, the files that diff
touches, and docs/GLOSSARY.md; and, by the user's decision after lap 1, the brief's cited inputs: docs/deliverables/d0002-release-4-open-source/phase-3/plan.md lines 17-143 (`### Facts looked up (2026-12-03)` and `### The grep script (brief 1)`), tools/leak_check.py lines 43-54, 99-123, 142-144, 182 and 205-214, and tools/test_leak_check.py lines 247-254. Do not look anywhere else. The change has already passed its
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

A standing decision of the user, made after the brief was approved, that the change follows: how a joined name's case is read (the plan's rule 5). Read it too: docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T143654Z-build-phase-3-candidate-c26-joined-name-case.md. Its answer was "Fix it now": a join without `_` counts only where the text's own case changes at the join.
The diff's removed line in docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-four-claude-edition-lines.md holds a private name: never quote that line or any part of it, and never read the leak check's private list or list the folders it reads at run time.

This is lap 2. The change is unchanged since lap 1 (the same commit); by the user's decision after lap 1 ("Lap 2 with sources"), this lap adds the brief's cited inputs above to what you read. Read everything the first paragraph lists, in full. These findings were open after lap 1;
`resolved` uses their numbers:
1. **L1-1** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:22` — Missing necessary review context: the brief requires following the plan’s rules 1–5 and cited facts, and preserving rules in the predecessor implementation, but those sources are outside the permitted reading scope. The supplied examples and glossary do not establish the complete matching contract, so compliance cannot be verified without guessing. This blocks completion of the review; it is not a confirmed implementation regression. **Fix:** Provide the cited plan sections and predecessor rule excerpts, or authorize reading those specific sources.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 10, since lap 1 reviewed none of the code.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — The authorized plan.md:17–143 and predecessor excerpts, including tools/leak_check.py:43–54 and 99–123, now provide the matching contract required by the brief’s line 22.

### Findings

1. **BLOCKING** — `tools/leak-check.sh:68` — Replacement regression in error handling: when Git cannot read a tracked file, the pipelines discard its failure and report a successful zero-hit scan. The predecessor raises on read failure at tools/leak_check.py:210–213. Injecting a Git read-error return into the unmodified script reproduced exit 0 and a zero-hit summary; an actual unreadable-file fixture was not run. This is blocking because switching to this replacement loses the existing refusal-on-read-error behavior and lets an incomplete leak scan pass. **Fix:** Propagate scan-command errors without printing a clean summary, distinguish grep’s ordinary no-match status from failure, and add a failed-read regression test.
2. **MINOR** — `tools/leak-check.sh:48` — New functionality gap: rule 4 requires detecting a name across one line break, but CRLF leaves a carriage return after the first word, defeating the suffix comparison. An in-memory probe using the actual generator and multiline matcher detected `see example\nforge notes\n` but missed `see example\r\nforge notes\r\n`. Thus Windows-format text can pass with the required two-word form present. This is minor because no existing multiline behavior or current-stage blocker was established. **Fix:** Normalize CRLF before matching adjacent lines and add a case asserting the hit is reported on the first word’s line.

**Verdict:** not ready

## Open findings

1. **L2-1** **BLOCKING** — `tools/leak-check.sh:68` — Replacement regression in error handling: when Git cannot read a tracked file, the pipelines discard its failure and report a successful zero-hit scan. The predecessor raises on read failure at tools/leak_check.py:210–213. Injecting a Git read-error return into the unmodified script reproduced exit 0 and a zero-hit summary; an actual unreadable-file fixture was not run. This is blocking because switching to this replacement loses the existing refusal-on-read-error behavior and lets an incomplete leak scan pass. **Fix:** Propagate scan-command errors without printing a clean summary, distinguish grep’s ordinary no-match status from failure, and add a failed-read regression test.
2. **L2-2** **MINOR** — `tools/leak-check.sh:48` — New functionality gap: rule 4 requires detecting a name across one line break, but CRLF leaves a carriage return after the first word, defeating the suffix comparison. An in-memory probe using the actual generator and multiline matcher detected `see example\nforge notes\n` but missed `see example\r\nforge notes\r\n`. Thus Windows-format text can pass with the required two-word form present. This is minor because no existing multiline behavior or current-stage blocker was established. **Fix:** Normalize CRLF before matching adjacent lines and add a case asserting the hit is reported on the first word’s line.

## Outcome

2026-12-03.
- L1-1 (blocking, missing review context): RESOLVED in this lap (the reading scope the user's decision added).
- L2-1 (blocking, a failed read reported as a clean scan): fixed in `46b91f8d` (refuses with `leak check: the scan failed`, exit 2; test `test_a_file_that_cannot_be_read_fails_the_scan`); gate round 4 (recheck), pass.
- L2-2 (minor, CRLF line breaks): fixed in `46b91f8d` (rule 4's line-break pass strips a trailing carriage return; test `test_the_line_break_form_across_a_crlf_break`); gate round 4 (recheck), pass.
- The fix builder's candidate issue (a tracked path holding a newline) is candidate C27, left open by the user's decision (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T151136Z-build-phase-3-candidate-c27-newline-path-scoped.md`) with a known issues line.
- Laps used: 2 of 5; left: 3.
- Reviewed: b47317e0213775261016cdf3f092879aed064152; fixed: 46b91f8d.
- follow-up review: due (lap 3, on the fix's diff).
