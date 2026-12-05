---
type: review
summary: Codex lap 2 on the v1.5 plan: not ready, lap 1's 8 resolved, 2 blocking and 1 minor, all fixed.
lap: 2
verdict: not ready
codex_session: 01a1a9dd-8075-75d2-a690-628dae818412
---

# Codex lap 2

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation plan for the AMC Claude Code plugin in this repository, lap 2. Read only: <plan> (the plan), CHARTER.md, GLOSSARY.md, AGENTS.md, defaults.json, everything under reference/, skills/ and agents/, templates/project-agents.md, templates/project-claude.md, scripts/amc_check.py, tests/, docs/supporting/v1.5-build/run4-report.md, the "Later decisions" section of docs/supporting/v1.4-build/plan.md, docs/supporting/v1.4-build/review/impl-lap-3.md and impl-lap-4.md, codex/PROPOSALS.md, and, read-only, ~/Projects/project-t/archive/amc-v1.4/docs/supporting/amc-notes.md. Do not look anywhere else, and change nothing.

What this plan must do: release v1.5 of the plugin from demo run 4. (a) At a stop that ends its stage, and at the merge stop, make Claude Code plan mode's approval dialog the stop's approval, so one answer approves, clears context and carries on; after an approved merge the fresh context goes on to the next phase's plan (Charter Draft 8, RULE-27); keep a working path when the approval comes through Remote Control, which has no clear option. (b) Run the Codex preflight alone, and keep the session and subagents away from paths the project's settings deny. (c) Make full checker rounds read their required inputs and show it, with one automatic redo; code rounds read the brief, its inputs and the project glossary (Charter Draft 8, RULE-11). (d) Lower default_spawn_pct to a measured value. (e) Save the design's support file. Changes are to the Claude edition only; the Codex edition gets proposals. The interview record at the end of the plan is the maintainer's words; do not review it.

Lap 1 raised these findings; the plan's "Codex review of this plan" section gives what was done with each. Check each: resolved, or still open.
1. [BLOCKING] The approval record substituted fixed options and an abbreviated answer instead of what was actually exchanged (RULE-1).
2. [BLOCKING] An interruption inside `amc_check.py approve`, between writing statuses and committing, could select the next stage without a committed approval.
3. [BLOCKING] The lock was re-taken only for a plain Yes; change requests and the fallback question acted without it.
4. [BLOCKING] An incomplete checker reply was discarded, losing its notes and the record of the retry; a second incomplete reply could stand at resume.
5. [BLOCKING] A plain approval merged in the merge stage's context, contradicting Draft 8's merge wording.
6. [BLOCKING] tests/test_amc_check.py test_stop_when_the_batch_does_not_fit would fail at 0.75.
7. [BLOCKING] Recovery through /amc:pbbm cannot resume an interrupted spec approval.
8. [MINOR] GLOSSARY.md's checker entry would contradict the Draft 8 checker reading.

Review as an adversary, but only for what matters:
1. The approve-and-clear stop: steps that could lose or misrecord the approval, leave the run lock held or taken twice, skip the spec-change proposal, run a merge without approval, start the next stage before the approval is committed, or leave the run unable to continue.
2. The checker change: a gate that could pass without the required reading, loop, or misrecord rounds.
3. Contradictions with the charter (including the Draft 8 text), the glossaries, AGENTS.md's verified facts, or the scripts and tests; gaps that leave the implementer unable to act.
4. Keys, tokens or other secrets (RULE-17).
Suggest no speculative edge cases: a failure that has not happened and is no different from today's is not a finding.

A finding is BLOCKING only if it would change behaviour (a broken stage, a lost record, wrong numbers, a failing run); anything else is MINOR (RULE-12). No prose style. At most 8 new findings, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

`resolved` lists each lap-1 finding by number with RESOLVED or OPEN and one line of evidence.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — <plan>:101-105 records the received approval signal and explicitly identifies unavailable dialog labels instead of inventing them.
2. **RESOLVED** — Withdrawn under RULE-20: <plan>:221-222 identifies this as an unchanged, unobserved interruption case, outside this review's scope.
3. **RESOLVED** — <plan>:97-100 requires every same-session action to reacquire the lock and places fresh-context handling after lock acquisition.
4. **RESOLVED** — <plan>:139-144 commits incomplete replies verbatim, records missing inputs, and prevents incomplete rounds from standing at resume.
5. **RESOLVED** — <plan>:64-66 limits the fresh-context merge requirement to approvals that clear context, matching the plain-approval path at lines 108-109.
6. **RESOLVED** — <plan>:151-154 updates the test to totals of 89.5% for two writers and 90.25% for three against the strict 90% limit.
7. **RESOLVED** — <plan>:88 explicitly selects /amc:spec for recovery before spec approval is committed.
8. **RESOLVED** — <plan>:145-147 updates the checker glossary entry with Draft 8's code-reading exception.

### Findings

1. **BLOCKING** — `<plan>:87` — The handoff now precedes approval, but the existing next-command calculation in reference/session.md:144-145 uses the current status, which still returns /amc:spec for a draft spec. After the fresh context commits approval, loop step 5 rejects the resulting plan stage for that command and stops instead of continuing. Fix: Explicitly set the approval handoff's Next command to /amc:pbbm for these stops, keeping the stop's own command exclusively for recovery before approval commits.
2. **BLOCKING** — `<plan>:143` — The retry is full, but the existing full-task and reply contracts do not carry unresolved notes from earlier rounds. If the retry returns pass, last-round-only resume in reference/stage-common.md:21-26 loses any blocking note from the incomplete round and can advance despite the instruction that its notes stay open. Fix: Extend the full-retry task and reply to carry prior note IDs and unresolved statuses into every subsequent round record until a recheck or recorded user decision closes them.
3. **MINOR** — `<plan>:139` — Omitting the plugin glossary from code-checker tasks contradicts CHARTER.md:100-102, where RULE-14 still requires every agent to receive it. Draft 8 changes the reading requirement in RULE-11 but leaves this separate requirement unchanged. Fix: Include an explicit code-checker exception to RULE-14 in the proposed Draft 8 text.

**Verdict:** not ready
