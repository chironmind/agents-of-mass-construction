---
type: review
summary: Codex lap 1 on wave-1/add-the-grep-leak-check: not ready, one blocking finding that the prompt's reading scope lacks the plan's rules and the old check
phase: 3
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a23c5f-4f6c-7bf3-b2fe-afe25cb6d3ff
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: b47317e0213775261016cdf3f092879aed064152
---

# Codex lap 1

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

A standing decision of the user, made after the brief was approved, that the change follows: how a joined name's case is read (the plan's rule 5). Read it too: docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T143654Z-build-phase-3-candidate-c26-joined-name-case.md. Its answer was "Fix it now": a join without `_` counts only where the text's own case changes at the join.
The diff's removed line in docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-four-claude-edition-lines.md holds a private name: never quote that line or any part of it, and never read the leak check's private list or list the folders it reads at run time.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:22` — Missing necessary review context: the brief requires following the plan’s rules 1–5 and cited facts, and preserving rules in the predecessor implementation, but those sources are outside the permitted reading scope. The supplied examples and glossary do not establish the complete matching contract, so compliance cannot be verified without guessing. This blocks completion of the review; it is not a confirmed implementation regression. **Fix:** Provide the cited plan sections and predecessor rule excerpts, or authorize reading those specific sources.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:22` — Missing necessary review context: the brief requires following the plan’s rules 1–5 and cited facts, and preserving rules in the predecessor implementation, but those sources are outside the permitted reading scope. The supplied examples and glossary do not establish the complete matching contract, so compliance cannot be verified without guessing. This blocks completion of the review; it is not a confirmed implementation regression. **Fix:** Provide the cited plan sections and predecessor rule excerpts, or authorize reading those specific sources.

## User decision

Decision record: `supporting/decisions/20261203T145440Z-build-phase-3-lap-1-missing-context.md`.

Question: Codex's first review of the grep leak check came back "not ready" without reviewing the code.
Now: its prompt lets it read only the brief, the diff and the glossary. The brief says to follow the plan's rules and the old Python check's lines, so Codex reported missing context and found no fault in the code itself.
Suggested (by Codex): give it those sources.
I recommend running a second review on the unchanged change, with the plan's two sections and the old check's cited lines added to what Codex may read. That is lap 2 of 5, with no builder or gate needed, since the code is unchanged.
What should happen?
Options: Lap 2 with sources (Recommended) — Re-run Codex's review on the same code, also letting it read the plan's two sections the brief cites and the old check's cited lines. Uses one more of the 5 laps. | Stop — Save the work, write the handoff note and end this run.
Answer: Lap 2 with sources (Recommended)

## Outcome

2026-12-03.
- L1-1 (blocking, missing review context): no fix commit; the change is unchanged. By the user's decision above, lap 2's prompt adds to the reading scope the brief's cited inputs: the phase 3 plan's `### Facts looked up (2026-12-03)` and `### The grep script (brief 1)`, `tools/leak_check.py:43-54, 99-123, 142-144, 182, 205-214` and `tools/test_leak_check.py:247-254`. Gate: round 3 (pass) still stands, `Checked: b47317e0`.
- Laps used: 1 of 5; left: 4.
- Reviewed: b47317e0213775261016cdf3f092879aed064152; fixed: none.
- follow-up review: due (lap 2, on the unchanged change).
