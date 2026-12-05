---
type: review
summary: Plan lap 1 of launches and usage (map group 11) - ready with edits; one blocking finding: the verification accepted Codex's 58 failing tests where RULE-37 lands a common/ change only when every suite passes; two minor: the label pattern also attributes malformed suffixes and the parent fallback was left unsaid, and three counts in the account were off.
lap: 1
verdict: ready with edits
reviewer: codex
codex_session: 01a1f444-efd1-7bb0-8862-678da264f781
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

# Review request: plan lap 1

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/launches-and-usage/plan.md` in this repository, as it is in the working
tree, committed or not. It is a plan: none of its changes has been made. You run
read-only. Write no file, and launch no other agent or session.

## What the plan must do

Two problems from a live project's run on the Claude edition (project-a):

- **C1.** Every subagent launch was labelled only `amc <stage>[ phase <N>]`, so the
  maintainer could not see which model each one ran on. The plan puts role, model, effort
  and brief in the label. The label is also the key by which `usage` attributes a
  subagent's tokens to a stage, so its pattern changes too.
- **C2.** The usage gate refused a stage of 26 writers at 4% of the five-hour window,
  having learnt 4% per writer from one sample. In this repository the same estimate says a
  Codex lap "needs 39.5%" while a lap moves Codex's week by about one point. The plan uses
  the default until 10 launches of a role are measured, ignores a measurement spanning
  over 5 hours, and lets the gate answer "fits k of n" so the largest batch that fits
  starts instead of a refusal.

Decided by the maintainer and not under review: C2's two parts as worded in the plan's
"Your answers" (the default until about 10 launches, then the largest batch that fits),
and answer A1 (the 5-hour limit is added). Under review: whether the plan's account is
true, whether the design does what it says without breaking what works, the wording of
every proposed text, and whether the plan is right about what `common/` and your edition
need.

## Read

- The plan, in full.
- `claude/scripts/amc_host.py`: lines 45 to 60, 186 to 225 (`claude_transcripts`) and
  502 to 571 (`_read_log`, `_estimate`, `cmd_budget`).
- `claude/tests/test_usage.py`: the budget tests (from about line 280) and the
  attribution tests that build `.meta.json` descriptions (from about line 115).
- `claude/reference/host-claude.md`: "Subagent" (line 26), "Usage" (line 99) and the
  designer's launch in "Design" (lines 282 to 290).
- `common/reference/stage-common.md`: "Subagents" (line 51) and "Usage gate" (line 100).
- `common/reference/stages/briefs.md` lines 14 to 18; `common/reference/stages/build.md`
  lines 40 to 50.
- `common/GLOSSARY.md`: the *usage gate* row.
- `common/tests/test_common_layer.py`: the rules the shared text must keep.
- `docs/supporting/claude-usage-feedback/changes.md`: C1 and C2 (lines 116 to 122); the
  maintainer's words F1 and F7 in `interview.md` (lines 25 and 35).
- The ledgers the measurements come from: this repository's `.git/amc-usage-log.jsonl`
  and `~/Projects/project-a/.git/amc-usage-log.jsonl`. Check
  any figure you choose; say which you could not read.
- Your own edition, as far as you need it to confirm or correct "Codex adapts nothing":
  `codex/reference/host-codex.md` ("Subagent", "Usage") and `codex/scripts/amc_usage.py`.

## Judge

1. **The account.** Is every statement the plan makes about the current code, texts,
   tests and ledgers true? Name any that the files do not bear out.
2. **What the gate learns (design 4).** Do the two rules give the stated results on both
   ledgers? Does either one stop the gate from ever learning a role it should learn, or
   let a bad pair back in?
3. **The largest batch that fits (design 5).** Is k computed correctly against the
   current stop condition, across windows, with unknown windows? Is recording `count: k`
   right for later estimates? Does anything read `budget`'s output expecting only `ok`,
   `unknown` or `stop`?
4. **The shared procedures (design 6).** With "fits", do the briefs and build stages
   still do the right thing: writers' snapshot and stray check per batch, build markers,
   the rest of a batch gated after these return? Does the wording keep
   `test_common_layer.py`'s rules?
5. **The label (designs 1 to 3).** Does the new pattern attribute old and new labels and
   nothing else? Is the label well defined for every launch the procedures make? Is the
   batch line (design 2) worded so a session can say it?
6. **The glossary row (design 7).** Is the proposed wording true of both editions?
7. **Codex's side.** Is the plan right that `budget` is not shared, and that your edition
   has nothing to adapt? If it has, report it as a finding.
8. **Choices and open items.** Are the six "Choices of this session" sound? Is the list
   under "Not verified, and open" complete, and is any item on it something the change
   should not go ahead without?

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when evidenced impact prevents this change from working as
planned or the next authorized step from proceeding, violates an essential release
constraint, or is an unintended regression of previously working required behaviour.
Other defects and defensive improvements are MINOR: they are recorded for later and
require no fix or extra lap. A defensive safeguard against credible serious harm can still
block.

Report at most 10 findings, most important first, each with its file, its line (null if
none) and one concrete remedy in `fix`. In `problem`, state the workflow or requirement,
the trigger, the impact, the evidence and the reason for the severity. Label anything you
could not check. If your edition has something to adapt, report it as a finding. The
orchestrator records the final disposition.

## Reply

This is lap 1: `resolved` is an empty list. Verdict: "ready", "ready with edits" or "not
ready". Use "ready" when no blocking edit is required, even with MINOR findings. The reply
must match the JSON schema you were given.

## Reply

### Findings

1. **BLOCKING** — `docs/supporting/launches-and-usage/plan.md:225` — The verification plan accepts 58 failing Codex tests when landing shared changes, but AGENTS.md and codex/AGENTS.md require all three suites to pass; matching failure names does not satisfy that essential landing constraint. The claimed baseline failures remain unverified because this read-only review did not execute suites that write files. **Fix:** Require all three suites to pass before landing shared changes, with unresolved Codex failures handed to Codex for investigation.
2. **MINOR** — `docs/supporting/launches-and-usage/plan.md:112` — The proposed matcher also attributes malformed descriptions such as `amc build: unrelated`, `amc build:` and `amc build\n`, contradicting the promise that only old and new labels attribute; unchanged parent-chain fallback also means other descriptions need not become `session`. This is MINOR because these counterexamples demonstrate an attribution gap, but no affected live launch was found. **Fix:** Match exact legacy labels or the complete new label grammar using a strict end anchor, preserve and document parent fallback, and cover malformed suffixes and trailing newlines in attribution tests.
3. **MINOR** — `docs/supporting/launches-and-usage/plan.md:18` — The measured account overstates its counts: project-a has 738 matching AMC labels and four inventory/survey labels, while the cited first 25 repository ledger records contain two admitted Codex calls, 22 refused Codex calls and one admitted writer. Both ledgers were readable, and the headline replay results reproduce, so these inaccuracies are MINOR rather than design blockers. **Fix:** Correct the launch breakdown and distinguish the original 25-record snapshot from the current 26-record ledger, which contains the additional Codex refusal.

**Verdict:** ready with edits

## Open findings

1. **L1-1** **BLOCKING** — `docs/supporting/launches-and-usage/plan.md:225` — The verification plan accepts 58 failing Codex tests when landing shared changes, but AGENTS.md and codex/AGENTS.md require all three suites to pass; matching failure names does not satisfy that essential landing constraint. The claimed baseline failures remain unverified because this read-only review did not execute suites that write files. **Fix:** Require all three suites to pass before landing shared changes, with unresolved Codex failures handed to Codex for investigation.
2. **L1-2** **MINOR** — `docs/supporting/launches-and-usage/plan.md:112` — The proposed matcher also attributes malformed descriptions such as `amc build: unrelated`, `amc build:` and `amc build\n`, contradicting the promise that only old and new labels attribute; unchanged parent-chain fallback also means other descriptions need not become `session`. This is MINOR because these counterexamples demonstrate an attribution gap, but no affected live launch was found. **Fix:** Match exact legacy labels or the complete new label grammar using a strict end anchor, preserve and document parent fallback, and cover malformed suffixes and trailing newlines in attribution tests.
3. **L1-3** **MINOR** — `docs/supporting/launches-and-usage/plan.md:18` — The measured account overstates its counts: project-a has 738 matching AMC labels and four inventory/survey labels, while the cited first 25 repository ledger records contain two admitted Codex calls, 22 refused Codex calls and one admitted writer. Both ledgers were readable, and the headline replay results reproduce, so these inaccuracies are MINOR rather than design blockers. **Fix:** Correct the launch breakdown and distinguish the original 25-record snapshot from the current 26-record ledger, which contains the additional Codex refusal.
