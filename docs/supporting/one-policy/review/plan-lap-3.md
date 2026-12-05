---
type: review
summary: Plan lap 3 of one review policy (map group 5), narrow - ready; all five findings open after lap 2 resolved; one new minor finding on Codex's own saved answers (an Adopt answer saved before the record is written would be asked again).
lap: 3
verdict: ready
reviewer: codex
codex_session: 01a1f2cb-9de1-74a1-8e91-325ad3211fe9
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 3

## Prompt

# Review request: plan lap 3

You are the independent reviewer (RULE-3, RULE-25) of `docs/supporting/one-policy/plan.md`
in this repository, as it is in the working tree: the changed plan, the lap records and
this file are not committed. It is a plan: none of its changes has been made. You run
read-only. Write no file, and launch no other agent or session.

This is lap 3, and it is narrow (RULE-12): the fixes to the findings open after lap 2,
and anything those fixes broke. Fresh sessions reviewed laps 1 and 2
(`docs/supporting/one-policy/review/plan-lap-1.md` and `plan-lap-2.md`); the lap 2 triage
is `docs/supporting/one-policy/review/plan-lap-2-triage.md`.

The working tree also holds uncommitted work of another group (map group 12) and a
reworded heading of RULE-36 in `common/CHARTER.md`. Neither is under review here.

## Findings open after lap 2

`resolved` uses their numbers:

1. **L1-3** **BLOCKING** — a carried approval or change request is acted on at loop step
   4, before the policy question.
2. **L2-1** **BLOCKING** — an adoption interrupted before its commit makes `status` select
   `spec`, so loop step 5 refuses the command before "Resume" can recover the record.
3. **L2-2** **BLOCKING** — a carried answer runs before recovery and revalidation of a
   record changed or unreadable since the stop.
4. **L2-3** **MINOR** — the copy's source branch is `phase-<N>`, undefined when
   `active_phase` is empty.
5. **L2-4** **MINOR** — two branches that already hold different records are not compared,
   and the phase merge can conflict.

## What the plan changed

One procedure replaces the placement lap 2 read. In part 1 of "The design":

- A new section of `session.md`, "Adoption check", in three parts. **Recover:** a policy
  record, or a `policy: not adopted` decision record, left uncommitted by an interrupted
  run is shown and, on keep, committed alone, unchanged. **Read:** `readiness --root`; a
  `FAIL` stops the run. **Adopt:** when not adopted, copy a record committed on another
  branch of the deliverable, found by listing its branches, else ask.
- It runs at "The loop" step 4, right after the lock is taken, on the checked-out branch:
  before a carried approval or change request is acted on, and before step 5 reads
  `status` (findings 1, 2 and 3). If it stops the run, the carried answer is not acted on
  and the stop's command asks again.
- At step 7, when the stage file's branch step changed the branch, its Read and Adopt
  parts run again on that branch.
- Lap 1's change to "Resume" step 2 and to `stage-common.md` Setup step 5 is withdrawn:
  with recovery at step 4, no policy record is uncommitted by step 6.
- `stages/merge.md`: two different records stop the merge and the user says which stands
  (finding 5). Choice 3 limits the no-conflict claim to copied, identical bytes.
- "Codex's side", item 2, is rewritten for this placement and names `amc_run.py:372` to
  `:375`, `:560` to `:562` and `:760`.

Choices 1, 3 and 11 of "Choices of this session inside the plan" state the reasoning.

## Read

- The plan: part 1 of "The design", "The step in project-a", "Files", "Steps", "Codex's side",
  "Verification" and "Choices of this session inside the plan".
- Lap 2 and its triage.
- `common/reference/session.md`: "Setup", "Resume", "The loop".
- `claude/reference/host-claude.md`: "Approval", "Clear" (the handoff's failure line) and
  "An approval with the clear".
- In `common/scripts/amc_check.py`: how `status` selects the stage when a review is
  unsettled (the lines your lap 2 cited, `:1173` to `:1188` and `:1278` to `:1281`), and
  `cmd_readiness`.
- `common/reference/stages/merge.md`: the merge of a phase branch.
- Your own edition, for item 2 of "Codex's side": `amc_run.py` near `:372`, `:560` and
  `:760`.

## Judge

1. For each of the five findings: is it resolved by the plan as it now stands?
2. Does running the adoption check at step 4 break anything that stays: the lock, a
   carried answer that must be preserved or asked again, step 5's routing, "Resume" at
   step 6, or a command that step 5 then refuses?
3. Is the Recover part enough for an adoption interrupted at any point between the answer
   and the commit, on any branch, in both editions as the handover describes it?
4. Is anything in the changed text wrong about the files it names?

Do not reopen findings 1, 2, 4 and 5 of lap 1, which lap 2 reported resolved, unless a
change made since lap 2 broke one of them; if so, report it as a new finding and say
which change.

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
could not check. The orchestrator records the final disposition.

## Reply

In `resolved`, give each of the five numbers above with RESOLVED or NOT RESOLVED and one
sentence of evidence. Verdict: "ready", "ready with edits" or "not ready". Use "ready"
when no blocking edit is required, even with MINOR findings open or deferred. The reply
must match the JSON schema you were given.

## Reply

### Earlier findings

1. **RESOLVED** — docs/supporting/one-policy/plan.md:131 places the check after lock acquisition and before carried answers, with the existing handoff failure fallback specified at line 134.
2. **RESOLVED** — docs/supporting/one-policy/plan.md:112 requires committing recovered policy records before step 5 reads status, and line 357 requires the equivalent ordering in Codex.
3. **RESOLVED** — docs/supporting/one-policy/plan.md:117 requires fresh readiness validation after recovery and stops on failure before the carried-answer handling at line 132.
4. **RESOLVED** — docs/supporting/one-policy/plan.md:124 selects the highest-numbered qualifying deliverable branch by listing branches independently of active_phase.
5. **RESOLVED** — docs/supporting/one-policy/plan.md:141 requires owner reconciliation of differing records, while line 457 limits the conflict-free claim to identical copied bytes.

### Findings

1. **MINOR** — `docs/supporting/one-policy/plan.md:112` — Recovery covers published policy/refusal files but leaves unspecified an interruption after Codex saves an Adopt answer and before review-policy.md is written: codex/scripts/amc_run.py:172 saves the answer, and lines 195–204 retain its receipt while clearing pending. File-only recovery can consequently ask again instead of completing the saved adoption; this is MINOR because the identified consequence is duplicate questioning, not bypassed adoption enforcement, and the future adaptation was not executable for verification. **Fix:** Extend Recover and the Codex handover to identify saved adoption answers and receipts, complete the policy record from their exact contents, and reuse them before asking another adoption question.

**Verdict:** ready

## Open findings

1. **L3-1** **MINOR** — `docs/supporting/one-policy/plan.md:112` — Recovery covers published policy/refusal files but leaves unspecified an interruption after Codex saves an Adopt answer and before review-policy.md is written: codex/scripts/amc_run.py:172 saves the answer, and lines 195–204 retain its receipt while clearing pending. File-only recovery can consequently ask again instead of completing the saved adoption; this is MINOR because the identified consequence is duplicate questioning, not bypassed adoption enforcement, and the future adaptation was not executable for verification. **Fix:** Extend Recover and the Codex handover to identify saved adoption answers and receipts, complete the policy record from their exact contents, and reuse them before asking another adoption question.
