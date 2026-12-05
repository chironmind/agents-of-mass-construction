---
type: supporting
summary: A Claude pre-review of group 11's build (B5), 2026-11-20, ahead of Codex's implementation lap 1, at the owner's request ("catch the obvious things out first, so that the codex [run] is quick"). Ready, 3 MINOR, all fixed by the orchestrator - a test where the weekly window holds the batch, the budget docstring, the plan's status. $2.55 at Opus list, measured. Not a review lap of record; Codex's lap 1 still runs.
---

# Pre-review of group 11 (launches and usage)

- **Asked by the owner (2026-11-20):** "Can we get opus sub agents to review what codes
  needs to review, to catch the obvious things out first, so that the codex tub is quick
  and hopefully doesn't return anything big".
- **Reviewer:** a fresh, read-only Opus 5.5 subagent of the backlog build session. Its
  instructions were `implementation-lap-1-request.md` beside this file, read as written for
  Codex.
- **Cost, measured from its transcript (57 requests):** $2.55 at list price.
  - re-reads: 5.28M tokens, $1.06
  - newly cached: 137k tokens, $0.69
  - output: 40k tokens, $0.80
- This is not a lap of record. Codex's implementation lap 1 still runs, and reads the fix
  commit too.

## The reply, as returned

```json
{"verdict": "ready", "resolved": [], "findings": [{"severity": "MINOR", "file": "claude/tests/test_usage.py", "line": 332, "problem": "Requirement: design 5 says the batch gets the smallest k over the windows, and the build's choice 2 says a stop names the window that holds the batch to none. Trigger: two windows both limit the batch. Evidence: every budget test limits only claude_five_hour. snapshot() always writes week=40, which never binds, so no test makes claude_weekly the held window. Example: five=85 and week=93 with 3 writers. Five-hour admits 2, weekly admits 0, so the new code says 'stop: claude_weekly ...' where the old code named claude_five_hour. No test pins this. Impact: if the min-over-windows logic or the window it names regressed, no test would catch it. The code itself is correct: I read it, and a replay by import gave project-a record 528 'fits 9 of 13' held by claude_weekly. Severity: MINOR, a gap in test evidence and not a defect.", "fix": "Add two cases to test_the_largest_batch_that_fits_starts or a new test. Case 1: five=85, week=94 with 3 writers gives 'fits 1 of 3: claude_weekly 94% ...' (weekly admits 1, five-hour admits 2). Case 2: five=85, week=93 gives 'stop: claude_weekly 93% ...', which pins choice 2."}, {"severity": "MINOR", "file": "claude/scripts/amc_host.py", "line": 12, "problem": "Requirement: the module docstring lists each host subcommand and what it prints. Trigger: step 1 added the 'fits <k> of <n>: ...' answer (exit 0). Evidence: lines 12-14 still say 'budget --role R --count N | --codex-laps N   the usage gate: ok, unknown ..., or stop: ... (exit 1)'. Impact: a reader of the script's own summary misses the new answer. host-claude.md 'Usage' and stage-common 'Usage gate' are correct. Severity: MINOR, stale documentation only.", "fix": "Change the docstring line to 'the usage gate: ok, unknown ..., fits k of n: ... (exit 0), or stop: ... (exit 1)'."}, {"severity": "MINOR", "file": "docs/supporting/launches-and-usage/plan.md", "line": 4, "problem": "Requirement: the record should match its state. The maintainer approved steps 1 to 4 on 2026-11-19 and the plan's own 'Review and approval state' says they are built. Evidence: the frontmatter still says 'status: draft' (line 4). Line 9 still says 'nothing under \"The design\" has been made ... steps 1 to 4 wait for your approval after the lap'. Most approved plans in docs/supporting use 'status: approved' (one-policy, backlog, readiness-records, v1.x-build). Some others are also left at draft, such as small-claude-items, so the convention is not uniform. Impact: a fresh reader of the frontmatter or opening paragraph is told the plan is unapproved and unbuilt. Severity: MINOR, bookkeeping only.", "fix": "Set 'status: approved' and change line 9's opening to say steps 1 to 4 are approved and built (pointing to 'Review and approval state'), or follow whichever status convention the maintainer prefers for built plans."}]}
```

## Triage (the orchestrator's, by context)

| # | Disposition |
|---|---|
| 1 | Fixed: `test_the_window_that_admits_fewest_holds_the_batch` pins the weekly window holding the batch, for a part (`fits 1 of 3`) and for a stop. The finding's example numbers were off: the weekly maximum is 95%, not 90%. So the test uses readings of 91% (one fits) and 92% (none). |
| 2 | Fixed: the docstring names the `fits k of n` answer. |
| 3 | Fixed: the plan's status is `approved`, and its opening says steps 1 to 4 are built. |
