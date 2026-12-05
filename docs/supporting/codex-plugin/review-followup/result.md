---
type: log
summary: Minor fixes receive follow-up review within budget; approval brief and walkthrough prepared, Claude ready, live package unchanged.
status: reviewed source change; next package update
---

# Result

The maintainer's direction is implemented in the independent Codex source. Only
RULE-12 changes in its charter: minor fixes, including checker notes fixed in the
review loop, receive another Claude lap while budget remains. The five-lap default,
focused reviews from lap three, last-lap handling, user-edit-at-approval exception,
RULE-16 and one-shot authority remain unchanged. Unused laps are not a target.

Approval questions show an inline brief, current review coverage and lap count,
and offer a read-only walkthrough. Reader work happens only when a question will be
shown, and a walkthrough is never approval. The original review verdict is retained;
post-cap fixes are accurately described as checker-verified without a new Claude lap.

The shared procedure covers spec, phase-plan and brief-set approvals. The maintainer
explicitly confirmed plan coverage after observing the same issue during run 6;
see [plan observations](../demo-run-6/plan-observations.md). The reviewed source already
covers that case; the running demo still uses the unchanged installed package.

Each lap's outcome records fixes, gates, accepted findings and review coverage.
Outcomes are committed before another task or merge. Later document-review diffs
use the lap's creation commit, so appending audit records cannot hide a fix.
Resume retains standing accept-as-is and leave-unfixed decisions across all of the
subject's laps, and reuses an unchanged saved fix before its due follow-up review.

## Charter parity

The maintainer has now agreed this policy for both editions; the decision and port
instructions are in the [Claude handoff](../claude-handoff.md). Claude implementation
remains pending after the demos. The original Claude charter and plugin were not changed. The
walkthrough is a presentation improvement under existing informed-approval rules.

The initial proposal was narrowed after the maintainer asked about drift and Claude
identified overreach: no general new requirement to review user edits, no changed
post-cap stop policy, and no runtime/schema changes.

## Evidence and delivery boundary

- Claude Opus 5.5 / xhigh: **ready**, [implementation lap 3](reviews/implementation-lap-3/reply.json).
- 137 Codex tests pass; final reference checks and both synthetic CLI/Git probes pass.
- The parser probe preserves finding IDs with outcome/decision sections. The Git probe
  demonstrates the old latest-touch baseline loses the fix and the creation baseline
  retains it. See [validation](validation.md).
- [Final verification](final-verification.json) binds all five source files to their
  reviewed hashes and rechecks 51 unchanged original Claude files and 74 unchanged
  installed Codex 0.1.1 files.
- Prompts, replies, input hashes and model/effort evidence are retained in `reviews/`;
  raw scratch/transport and synthetic fixtures remain under ignored `private/`.

No version bump, installation, commit, push, or live demo mutation was performed.
Run 6 stays on its existing package. The new workflow and presentation still need
demonstration after the next package update; unit tests are not that acceptance.
