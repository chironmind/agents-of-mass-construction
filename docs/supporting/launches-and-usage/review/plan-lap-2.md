---
type: review
summary: Plan lap 2 of launches and usage (map group 11) - ready; lap 1's three findings resolved (the landing rule, the label pattern's reach, the counts); no new finding.
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a1f450-c318-7b21-9e87-6e2ad2b933d4
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

## Prompt

# Review request: plan lap 2

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/launches-and-usage/plan.md` in this repository, as it is in the working
tree: the plan, the lap 1 records and this file are not committed. It is a plan: none of
its changes has been made. You run read-only. Write no file, and launch no other agent or
session.

This is lap 2; the plan has changed since lap 1. A fresh session reviewed lap 1
(`docs/supporting/launches-and-usage/review/plan-lap-1.md`); its triage is
`review/plan-lap-1-triage.md` beside it.

## What the plan must do

C1 puts role, model, effort and brief in each subagent launch's label, which is also the
key `usage` attributes a subagent's tokens by. C2 makes the usage gate use the default
until 10 launches of a role are measured, ignore a measurement spanning over 5 hours, and
answer "fits k of n" so the largest batch that fits starts instead of a refusal.

Decided by the maintainer and not under review: C2's two parts as worded in the plan's
"Your answers", and answer A1 (the 5-hour limit).

Under review: whether each change resolves its finding without breaking something that
stays, and anything in the plan that lap 1 missed.

## Findings open after lap 1, and what the plan changed

1. **L1-1, BLOCKING: landing with Codex's suite failing.** "Verification" now gives the
   suites' baseline measured at `060c59e2` (common 148 and Claude 97 pass; Codex 290 with
   58 failing, listed by name in the triage) and a **Landing** bullet: the branch merges
   only when all three suites pass (RULE-37), which waits on Codex's adaptation to groups
   4 and 5; this group must add no Codex failure, and any new one goes to Codex in this
   group's handover note. "Codex's side" points to it.
2. **L1-2, MINOR: the label pattern.** The plan now uses `(?=:|\Z)`, states that a
   description counts for the stage it starts with when that start is followed by `:` or
   nothing, states the parent-chain fallback, and its tests cover a loose suffix and a
   trailing newline. It keeps the prefix match instead of the complete grammar; the triage
   gives the reason (a loosely worded label is still that stage's launch).
3. **L1-3, MINOR: counts.** 738 of 742 launches; this repo's ledger 25 records when
   measured and 26 now; 22 refused Codex calls and one admitted writer call after the
   second admitted lap.

Also changed, not from a finding: the question A1 said "0 of 529 pairs", which was not
measured. The plan adds a correction under the answer (537 consecutive pairs, 505 from an
admitted record, none over 5 hours) and keeps the question word for word. The triage also
records a stale bytecode cache that made the first common run fail one test.

## Read

- The plan, in full.
- Lap 1 and its triage.
- `AGENTS.md` (root), lines 27 to 35; `common/CHARTER.md` RULE-37.
- `claude/scripts/amc_host.py` lines 186 to 225 (`claude_transcripts`, `stage_of`).
- Anything else the first request named, as far as you need it.

## Judge

1. Is each of lap 1's findings resolved by the change described?
2. Does any change break something the plan keeps, or contradict another part of the
   plan?
3. Is anything in the plan still untrue of the files, or missing, that lap 1 did not
   report?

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

In `resolved`, give each of the three findings of lap 1 by its id (L1-1, L1-2, L1-3) with
RESOLVED or NOT RESOLVED and one sentence of evidence. Verdict: "ready", "ready with
edits" or "not ready". Use "ready" when no blocking edit is required, even with MINOR
findings open or deferred. The reply must match the JSON schema you were given.

## Reply

### Earlier findings

1. **RESOLVED** — L1-1: docs/supporting/launches-and-usage/plan.md:242-246 requires all three suites to pass before merge and hands new Codex failures to Codex; the reported suite baseline was not independently rerun in this read-only review.
2. **RESOLVED** — L1-2: docs/supporting/launches-and-usage/plan.md:116-123 explicitly defines intentional prefix attribution, uses strict \Z, and preserves parent fallback, with matching test cases at lines 230-233.
3. **RESOLVED** — L1-3: docs/supporting/launches-and-usage/plan.md:18,33-34,47 now correctly distinguishes 738 AMC labels from 742 launches and the 25/26-record snapshots, consistent with the metadata and historical ledger counts checked.

### Findings

None.

**Verdict:** ready

## Open findings

None.
