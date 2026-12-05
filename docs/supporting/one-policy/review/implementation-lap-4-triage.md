---
type: log
summary: Triage of Codex's lap 4 on the implementation of one review policy (map group 5) - verdict ready; plan lap 3's L3-1 resolved; one new minor finding (no test pins that the policy refusal comes before the lap-number check), fixed with one test at the session's discretion. In prose, with no machine block. No further lap.
---

# Implementation lap 4 disposition

The raw verdict is **ready**. It was the first lap on the change, `1edf6b07` to
`1d14b024`. Codex reports plan lap 3's L3-1 RESOLVED: the handover note's item 2 carries
the recovery of a saved Adopt answer. No blocking finding is open.

- **L4-1, MINOR, accepted, fixed.** The refusal tests asked for lap 1 with an empty
  ledger, and `LapPastTheLimit` always adopts, so moving the policy check below the
  lap-number check would have left every test passing. The plan's choice 5 is that the
  refusal names the real cause. `LapNeedsThePolicy.test_policy_refusal_comes_before_the_lap_number`
  asks for lap 2 with no record and no laps, and expects the policy error and not the
  lap-number one. With the check moved below the lap-number check it fails; restored, it
  passes. Common 148, Claude 97. Fixed and not listed, by the session's own decision on a
  minor finding (RULE-36): one test, no change to the code.

The fix has not been read by Codex. It is a test of an order Codex confirmed in the code
(`amc_check.py:1147`), the policy asks for no further lap, and Codex meets it again when
it adapts its edition.

## How the lap ran

With the line in `claude/reference/host-claude.md`, from the repository root, the prompt
being `implementation-lap-4-request.md` without its frontmatter; then
`<check> codex-meta --session 01a1f429-8074-7c33-9851-b0db442cd537` and `<check> review`
with `--lap 4 --previous plan-lap-3.md`. The change was committed at `1d14b024` and the
working tree was clean. The session records `gpt-6-astra` and `xhigh`. It ran 3 min 18 s
from 14:15 UTC and took 1,216,604 tokens: 1,210,348 input, of which 1,070,976 cached, and
6,256 output. The estimate given beforehand was 1.0M to 1.6M.

**The usage gate.** Before: `stop: codex_weekly 96% resets 2026-11-21T10:22:29+00:00`.
The maintainer had said "Codex can review whenever you need it, a plan or the finished
change: state the cost and its weekly reading, then run it." After: 97%. The four laps on
this work together took 4,758,439 Codex tokens and moved its weekly reading from 95% to
97%.
