---
type: review
summary: Codex lap 2 on vendor-split step 1 (the fix aec7e96f): ready; S1-L1-1 resolved, S1-L1-2 left as the maintainer accepted it.
lap: 2
verdict: ready
codex_session: 01a1b14f-cf80-7993-b5d2-2256a71cb214
reviewed: aec7e96f
---

# Codex lap 2 on step 1

## Prompt

You are the adversarial reviewer (RULE-3) of one implementation step in the AMC repository in the current directory. This is lap 2 on step 1 of the vendor split. Read only: docs/supporting/vendor-split/plan.md (the approved plan, "Step 1"), docs/supporting/vendor-split/review/step1-lap-1.md (lap 1, its User decision and Outcome), the fix's diff `git show aec7e96f`, the step's original diff `git show -M c156b18d` where you need it, and files under common/ and claude/ as they now stand. Do not read other docs/supporting/ files.

Lap 1's open findings, verbatim:
1. S1-L1-1 BLOCKING common/reference/session.md:37 — The status-line repair runs only during Project setup, which existing projects skip when resuming a stage. Their installed command still points to the removed scripts/amc_statusline.py, so snapshots become stale and the budget gate admits work as unknown even when Claude usage exceeds its limits. Fix: Run the host's idempotent Usage setup at session entry before the first usage gate.
2. S1-L1-2 BLOCKING common/reference/session.md:49 — Existing generated AGENTS.md and CLAUDE.md sections retain the old status and launch commands because this branch skips them unconditionally. Those commands reference the removed scripts/amc_check.py and the former plugin root, and even rerunning settings leaves them broken. Fix: Migrate existing generated AMC sections on resume or setup to the common check script with --host and the claude plugin root, preserving user-owned text.

The maintainer accepted S1-L1-2 as is (the User decision in the lap file): do not reopen it unless something new makes it worse; report it RESOLVED/NOT RESOLVED honestly but note the acceptance.

First, for each finding in order, say RESOLVED or NOT RESOLVED with evidence. Then report only new problems that the fix (aec7e96f) itself introduces and that would change behaviour. Suggest no speculative edge cases. Also flag keys, tokens or other secrets in any file you read (RULE-17).

A finding is BLOCKING only if it would change behaviour; anything else is MINOR (RULE-12). Report at most 5 findings, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — common/reference/session.md:22 now requires host Usage setup before any usage gate; claude/scripts/amc_statusline.py:91 repairs the moved path idempotently, confirmed by in-memory checks.
2. **NOT RESOLVED** — common/reference/session.md:51 still preserves existing generated sections unchanged, but the maintainer explicitly accepted this in docs/supporting/vendor-split/review/step1-lap-1.md:53; it is not reopened.

### Findings

None.

**Verdict:** ready

## Open findings

1. **S1-L1-2** **BLOCKING** — accepted as is by the maintainer (lap 1's User decision).

## Outcome

2026-11-06. Laps used: 2 of 5. S1-L1-1 resolved by Codex review of aec7e96f. S1-L1-2 accepted as is (lap 1, User decision); it is not a fixed finding.
follow-up review: complete
