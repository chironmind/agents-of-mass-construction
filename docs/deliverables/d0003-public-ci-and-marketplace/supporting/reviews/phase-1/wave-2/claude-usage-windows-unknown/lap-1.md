---
type: review
summary: Lap 1 on claude-usage-windows-unknown: one minor finding, an unreachable unknown-window suffix in budget's partial-fit line
phase: 1
lap: 1
verdict: ready with edits
reviewer: codex
codex_session: 01a24c57-c7fc-7fc0-b2c3-cef46629ce30
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: fbd795d64269188cc2cc2141b639f6655869c974
---

# Codex lap 1

## Prompt

You are the adversarial reviewer of the change for one brief, in this worktree.
Read only: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/claude-usage-windows-unknown.md, the diff from `git diff amc/d0003/phase-1...HEAD`, the files that diff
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

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **MINOR** — `claude/scripts/amc_host.py:499` — The brief requires removing code used only by the old Claude path. This change leaves the unknown-window suffix on the partial-fit output unreachable: Claude checks no windows, while Codex checks one window, which cannot both admit a partial batch and be unknown. Previously, this suffix handled one readable and one unknown Claude window, as the deleted test demonstrated. This is incomplete cleanup introduced by the change, not a behavioral regression; MINOR because output remains correct. **Fix:** Remove the conditional unknown-window suffix from the partial-fit print statement.

**Verdict:** ready with edits

## Open findings

1. **L1-1** **MINOR** — `claude/scripts/amc_host.py:499` — The brief requires removing code used only by the old Claude path. This change leaves the unknown-window suffix on the partial-fit output unreachable: Claude checks no windows, while Codex checks one window, which cannot both admit a partial batch and be unknown. Previously, this suffix handled one readable and one unknown Claude window, as the deleted test demonstrated. This is incomplete cleanup introduced by the change, not a behavioral regression; MINOR because output remains correct. **Fix:** Remove the conditional unknown-window suffix from the partial-fit print statement.

## Outcome

2026-12-06.
- L1-1 (minor): fixed in 344c5ac (gate round 2, recheck, pass), committed 072b59e.
- Laps used: 1 of 5; left: 4.
- Reviewed: fbd795d; fixed: 344c5ac (after the phase branch was merged in at c3bad77).
- follow-up review: due (lap 2).
