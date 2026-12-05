---
type: review
summary: Codex's review lap 2 of the change for d0001 phase 1's third brief: the fix of C12 (the repeated assertion in the boundary test)
phase: 1
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a20823-3aa4-7f31-b618-6b67f06466fe
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 5e6b9bf9cffd9debdb85983e10d05b6da7257209
---

# Codex lap 2

## Prompt

You are the adversarial reviewer (RULE-3) of the change for one brief, in this worktree.
Read only: docs/deliverables/d0001-release-3-cleanup/phase-1/wave-2/remove-unused-host-code.md, the diff from `git diff amc/d0001/phase-1...HEAD`, the files that diff
touches, and docs/GLOSSARY.md. Do not look anywhere else. The change has already passed its
brief's test, the project's checks, and the check that it changes only the brief's files
(RULE-9).

When the host identifies this as a continued reviewer session, use the verified retained
baseline together with every supplied delta. Check the stated lap scope; continuation
does not change it. Report missing necessary context instead of guessing. Do not request
another lap solely to remain active or to consume an allowance (RULE-3, RULE-12).

Review as an adversary, but only for what matters:
1. Behavior that differs from what the brief asks for.
2. Correctness bugs: inputs or states that produce a wrong result or a crash.
3. A test that would still pass if the task were not done.
4. Keys, tokens or other secrets in the diff (RULE-17).
Suggest no speculative edge cases, and do not ask for work outside the brief.

Project policy: release-readiness-v1.
Under release-readiness-v1 a finding is BLOCKING only when evidenced impact prevents the
agreed deliverable or next authorized stage, violates an essential release constraint,
or is an unintended regression of previously working required behaviour. Other defects
and defensive improvements are MINOR and are recorded for later; they require no fix or
extra lap. A defensive safeguard against credible serious harm can still block.

No style or formatting findings. Report at most 10 findings, most important first, each
with its file, line (null if none), and one concrete remedy in `fix`. In `problem`, state
workflow/requirement, trigger, impact, evidence and reason for severity; distinguish a
confirmed regression (before revision and changed behaviour), an incomplete earlier fix,
an existing limitation, new functionality, or unknown origin. Label untested recovery and
uncertainty. First reported now does not establish a regression. The orchestrator records
the final disposition; do not rewrite raw history or claim a deferred issue is fixed.

This is lap 2; the change has been revised since lap 1. Read
everything the first paragraph lists, in full. These findings were open after lap 1;
`resolved` uses their numbers:
None.
Standing decisions and dispositions for this subject: no finding was open after lap 1, so `resolved` is an empty list. After lap 1 the change (commit 519cc527) merged into amc/d0001/phase-1. A worker then reported one minor issue on it, recorded as C12: "candidate issue: Boundary test repeats one assertion; no trigger, a redundant line in `claude/tests/test_usage.py`; code path; new functionality; none needed — `claude/tests/test_usage.py` (`Boundary`)". The owner's standing decision for this deliverable is that every minor finding is fixed now, so C12 is fixed in this revision (commit 5e6b9bf9), on this brief's branch made again from the phase branch. `git diff amc/d0001/phase-1...HEAD` therefore holds only that fix; the rest of the brief's change is on the phase branch already. Check that the fix settles C12 and breaks nothing the brief asks for.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome (2026-11-23)

- Raw verdict: ready, unchanged. Effective readiness: ready (`readiness`: `gate_complete` true; nothing open, deferred, accepted or not re-reviewed).
- Laps: 2 used of 5, 3 left. No extra lap was asked for.
- What this lap reviewed: the fix of C12 (`supporting/issue-candidates.md`), commit `5e6b9bf9` on `amc/d0001/brief/phase-1/remove-unused-host-code`, a branch made again from the phase branch at `e6c1d3e7` after the change's merge (`081b033c`). Its diff against the phase branch is that fix alone: one repeated assertion removed from `claude/tests/test_usage.py` (the lap file was added in 30e4cac9).
- C12: fixed in `5e6b9bf9` by the owner's standing answer that minor findings are fixed now (`supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`). Round 2 of the gate found it resolved, and this lap reviewed the fix: ready, no finding. No known-issues line is written.
- New findings: none, so no triage record is written and `docs/KNOWN-ISSUES.md` gains nothing.
- Checks: at `5e6b9bf9` in the worktree the brief's `test`, the spec's five checks and `diff` pass (round 2 of `supporting/gates/phase-1/wave-2/remove-unused-host-code.md`).
- Follow-up: complete. No correction is waiting for a lap. The fix merges into the phase branch.
