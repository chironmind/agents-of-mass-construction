---
type: review
summary: Lap 1 of the wave 1 change test-temp-folder-in-project
phase: 1
lap: 1
verdict: ready with edits
reviewer: codex
codex_session: 01a24c02-2ad8-70a1-8c93-402df3007c0a
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: a46556117816dc5e712a02bd915ecf80672e9739
---

# Codex lap 1

## Prompt

You are the adversarial reviewer of the change for one brief, in this worktree.
Read only: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-1/test-temp-folder-in-project.md, the diff from `git diff amc/d0003/phase-1...HEAD`, the files that diff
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

1. **MINOR** — `common/tests/test_amc_check.py:651` — Confirmed regression in test isolation: unittest runs TempDir.tearDown (lines 85–87) before registered cleanups, so the outer environment patch stops before ceiling.stop. The latter restores its saved snapshot, reintroducing AMC_CLAUDE_PROJECTS, AMC_CODEX_SESSIONS and AMC_CLAUDE_USAGE pointing at the deleted fixture. Previously teardown restored the incoming environment; subsequent tests now inherit stale overrides. An in-memory reproduction confirms this leak despite a passing test. MINOR because no downstream suite failure or stage blocker is demonstrated. **Fix:** Wrap this test's body in a mock.patch.dict context manager so the ceiling patch exits before TempDir.tearDown restores the outer environment.

**Verdict:** ready with edits

## Open findings

1. **L1-1** **MINOR** — `common/tests/test_amc_check.py:651` — Confirmed regression in test isolation: unittest runs TempDir.tearDown (lines 85–87) before registered cleanups, so the outer environment patch stops before ceiling.stop. The latter restores its saved snapshot, reintroducing AMC_CLAUDE_PROJECTS, AMC_CODEX_SESSIONS and AMC_CLAUDE_USAGE pointing at the deleted fixture. Previously teardown restored the incoming environment; subsequent tests now inherit stale overrides. An in-memory reproduction confirms this leak despite a passing test. MINOR because no downstream suite failure or stage blocker is demonstrated. **Fix:** Wrap this test's body in a mock.patch.dict context manager so the ceiling patch exits before TempDir.tearDown restores the outer environment.

## Outcome

2026-12-06.
- L1-1 (minor): fixed in eebee739d0974da153af7ea876587da23e37194f (the ceiling patch is a `with` block around the test's body, so it ends before `TempDir.tearDown`); gate round 3 (recheck, pass), which also resolved the gate's minor note G2-1, the same problem.
- Laps used: 1 of 5; left: 4.
- Reviewed: a46556117816dc5e712a02bd915ecf80672e9739; fixed: eebee739d0974da153af7ea876587da23e37194f.
- follow-up review: due (lap 2, on the fixed change).
