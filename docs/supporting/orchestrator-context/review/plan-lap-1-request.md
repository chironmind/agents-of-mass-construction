---
type: supporting
summary: The request to Codex for review lap 1 of the plan for group 9a of the map of open work (orchestrator context: S1, S4, C10) - what to read, what to judge, how findings are classed and the shape of the reply. Written 2026-11-19 and queued, not run; it runs at the maintainer's word after Codex's reset (2026-11-21 10:22 UTC), behind the laps already queued.
---

# Review request: plan lap 1

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/orchestrator-context/plan.md` in this repository, as it is in the
working tree, committed or not. It is a plan: none of its changes has been made. You run
read-only. Write no file, and launch no other agent or session.

## What the plan must do

Three items from `docs/supporting/claude-usage-feedback/changes.md`: S1 (clear after every
wave), S4 (what the session says) and C10 (the orchestrator's model). The plan proposes:

1. Every build wave that leaves another ends the run, so the next wave starts in a fresh
   context: `common/reference/stages/build.md`, `session.md`, `stage-common.md`,
   `common/GLOSSARY.md`, and the Claude edition's `claude/reference/host-claude.md` →
   "Clear".
2. A shared section "Telling the user" in `stage-common.md`: a lap line, wave start and end
   lines, and no narration; wired from "Review lap" step 3, `stages/build.md` → "Waves" and
   `host-claude.md` → "Subagent".
3. No plugin change for C10; an addendum line for the maintainer.

Decided by the maintainer and not under review: the split of group 9 (Q1), the clear by
the user at every wave end with no compaction and no probe (Q2), the addendum line only
(Q3), procedures only for S4 (Q4). Under review:

- whether the plan's account is true;
- whether each change does what it says without breaking what works, on either edition;
- whether the scope claim (nothing for the Codex edition to adapt) holds.

The plan builds on work your laps have not yet reviewed: group 4 (`03e1d119` to
`80bc8c1d`), group 11 (`ba4f3bd3` to `ba5f2a23`), group 15 (`f6a39536` to `a7441a1b`), and
group 8's plan (`docs/supporting/status-and-bookkeeping/plan.md`, not built). Judge this
plan against the files as they are now, and name any part of those that would change it.

## Read

- The plan, in full.
- `common/reference/stages/build.md`, in full.
- `common/reference/session.md` lines 195 to 247 ("The loop", "Finishing a stage").
- `common/reference/stage-common.md` lines 254 to 345 ("Review lap"), 400 to 422 ("Asking
  the user"), 532 to 551 ("Progress page", "Finishing").
- `claude/reference/host-claude.md` lines 36 to 53 ("Subagent") and 153 to 237 ("Clear").
- `common/GLOSSARY.md` line 65; `common/CHARTER.md` RULE-1, RULE-2 and RULE-27;
  `claude/CHARTER.md` lines 15 to 22 and 37 to 41.
- `common/scripts/amc_check.py` lines 1429 to 1447 (`compact_status`).
- Your edition: `codex/reference/host-codex.md` lines 405 to 420, and anything of yours
  that reads `stages/build.md`'s wave paragraph or `stage-common.md`'s "Asking the user"
  and "Finishing".
- Tests: `common/tests/test_common_layer.py` lines 18 to 62;
  `claude/tests/test_host_layer.py` lines 27 to 115.
- `docs/supporting/claude-usage-feedback/changes.md`: S1, S4, C10.
- To check the figures, as far as you choose: project-a's transcripts under
  `~/.claude/projects/-home-user-Projects-project-a/` (read-only). Say
  what you could not check.

## Judge

1. **The account.** Is every statement the plan makes about the current files, records
   and figures true? Name any that the files or the transcripts do not bear out.
2. **Design 1.**
   - Does every wave end that leaves another reach "Finishing" and the clear, with and
     without a wave stop, and does the last wave still reach the stage's own "Finishing"
     once?
   - Does a fresh context resume the next wave correctly from the markers, including after
     a wave stop's continue commit, a usage stop, and an interrupted merge?
   - Do the run lock, the progress page and the clear form's `Deliverable:` pin hold at a
     wave end as at a stage end?
3. **Design 2.**
   - Can the session give each line from what it already reads, within RULE-2?
   - Does the section name any host-only step or model alias, or clash with the progress
     page's update moments or the batch line it absorbs?
4. **Design 3.** Does anything in either edition depend on the addendum's "Opus is
   recommended"?
5. **Your edition.**
   - Does it have anything to adapt to designs 1 and 2?
   - Does the plan leave your suite's failing set as it is?
   - If something needs adapting, report it as a finding.
6. **Tests and verification.** Do T1, T2 and the existing guards show that the changes
   work and that nothing regressed?
7. **Choices and open items.** Are the six "Choices of this session" sound? Is the "Not
   verified, and open" list complete? Should the change wait on any item in it?

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when one of these holds:

- evidenced impact prevents this change from working as planned, or prevents the next
  authorized step from proceeding;
- it violates an essential release constraint;
- it is an unintended regression of previously working required behaviour.

Other defects and defensive improvements are MINOR: they are recorded for later and
require no fix or extra lap. A defensive safeguard against credible serious harm can still
block.

Report at most 10 findings, most important first. Give each one its file, its line (null
if none) and one concrete remedy in `fix`. In `problem`, state the workflow or
requirement, the trigger, the impact, the evidence and the reason for the severity. Label
anything you could not check. The orchestrator records the final disposition.

## Reply

This is lap 1, so `resolved` is an empty list. The verdict is "ready", "ready with edits"
or "not ready". Use "ready" when no blocking edit is required, even with MINOR findings.
The reply must match the JSON schema you were given.
