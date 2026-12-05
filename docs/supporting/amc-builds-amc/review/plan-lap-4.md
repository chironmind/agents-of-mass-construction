---
type: review
summary: Plan lap 4 of B8, the switch that lets AMC build AMC, on the plan after the maintainer's correction (a plan per vendor for now) - ready. Lap 3's L3-1 and L3-2 resolved, the hand-built Codex brief being gone; L3-3 stands as deferred (Codex's guide line and RULE-37's sentence on where records go). No new finding.
lap: 4
verdict: ready
reviewer: codex
codex_session: 01a200dc-3c66-7750-bcdc-f9f6a1f65c78
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 1bfb3bb4ade94fa0a7f257910333f01afa3d785d
---

# Codex lap 4

## Prompt

# Review request: plan lap 4

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/amc-builds-amc/plan.md` in this repository, as it is in the working tree.
It is a plan: none of its changes has been made. You run read-only. Write no file, and
launch no other agent or session.

This is lap 4; the plan has changed since lap 3. Fresh sessions reviewed laps 1 to 3
(`docs/supporting/amc-builds-amc/review/plan-lap-1.md` to `plan-lap-3.md`); their triages
are beside them.

## What the plan must do

Let AMC be built with its own process, starting with the Claude edition: RULE-25's new
wording, the branch names swapped in this repository, new guide texts,
`tools/backlog.py show B<n>`, B7's known-issues line removed, one line of the shared
procedure (the size check), a handover note for you, a small release 2, and the hand-off
of backlog entry B58 to `/amc:intake` as the first deliverable.

Decided by the maintainer and not under review (the plan's "The interview, word for
word", batches 1 to 5). The last one, batch 5 (lines 126 to 142), changed what laps 1 to 3
reviewed:

- The maintainer's design is one plan for both vendors, with Codex's brief built in the
  build stage by Codex's own build command, pointed at that brief. The process cannot do
  that yet; it is backlog entry B61, Next.
- Until then, in the maintainer's words: "a plan for the Claude change and a plan for the
  codex change, so they act independently and I will have to manage the drift".
- So nothing is left of the hand-built Codex brief that laps 1 to 3 examined: no plan
  section, no build by hand between two stages, no review file checked before the merge.

Under review: whether the plan as it now stands is true, consistent and workable against
the process as its procedures stand.

## Findings open after lap 3, and what became of them

1. **L3-1, BLOCKING: the review may not cover Codex's final change.** The by-hand review
   it was about is removed with the hand-built brief. Answer RESOLVED if nothing of that
   route is left in the plan's proposed texts, and say where if something is.
2. **L3-2, MINOR: the closeout.** Removed the same way.
3. **L3-3, MINOR: where records go.** Unchanged, deferred as before: `codex/AGENTS.md`
   line 18 is yours to change (design 10), and RULE-37's sentence is in the charter
   sitting (B17). Answer it NOT RESOLVED with its standing disposition unless that
   disposition is wrong.

## What the plan says now (design 4, lines 323 to 345)

- A deliverable run with the Claude edition changes `common/`, `claude/`, `tools/` and the
  guides. None of its briefs lists a file under `codex/`. The Codex edition's matching
  change is Codex's own plan.
- The spec's `checks` are the common, Claude and tools suites, `claude plugin validate
  claude` and `python3 tools/backlog.py check`; they run on every brief and at the merge.
- Before the merge question, the session runs the Codex suite on the phase branch and
  gives its result in the question (RULE-37). When it fails, the session asks the
  maintainer (a blocker), who decides between a fix brief for a regression in `common/`
  (RULE-16) and Codex's adaptation on the phase branch from a handoff note (RULE-37).

## Read

- The plan: batch 5 (lines 126 to 142), design 4 (lines 304 to 393), design 6 (from line
  417), design 10 (from line 483), design 12 (from line 535), "Progress" (the last
  section).
- The lap 3 record and its triage.
- `common/CHARTER.md`: RULE-25 and RULE-37.
- `common/reference/stages/merge.md`: "Checks on the phase branch" (from line 58) and
  "Approval" (from line 76).
- `docs/BACKLOG.md`: B61 (from line 1926).

## Judge

1. **Each finding.** Answer every one in `resolved`, by its number above (1 to 3), with
   what you checked.
2. **What is left.** Does any proposed text (designs 4 to 7, 10, 12) still describe the
   hand-built Codex brief, or contradict "one plan per vendor"?
3. **The Codex suite before the merge.** Is the rule workable where the merge stage would
   act on it, and does either choice the maintainer is given (a fix brief; your adaptation
   on the phase branch) lead to a state the phase cannot leave?
4. **RULE-37.** Is the workaround consistent with it as it is worded today?
5. **Anything laps 1 to 3 missed**, or that this change broke in what they found sound.

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when evidenced impact prevents this change from working as
planned or the next authorized step from proceeding, violates an essential release
constraint, or is an unintended regression of previously working required behaviour.
Other defects and defensive improvements are MINOR: they are recorded for later and
require no fix or extra lap. A defensive safeguard against credible serious harm can still
block. That the two editions may drift under the workaround is the maintainer's recorded
decision, not a finding.

Report at most 10 findings, most important first, each with its file, its line (null if
none) and one concrete remedy in `fix`. In `problem`, state the workflow or requirement,
the trigger, the impact, the evidence and the reason for the severity. Label anything you
could not check. The orchestrator records the final disposition.

## Reply

This is lap 4: `resolved` has one entry for each of lap 3's findings, numbered 1 to 3 as
above, with its status and what you checked. `findings` holds only what is open now.
Verdict: "ready", "ready with edits" or "not ready". Use "ready" when no blocking edit is
required, even with MINOR findings. The reply must match the JSON schema you were given.

## Reply

```json
{
 "verdict": "ready",
 "resolved": [
  {
   "finding": 1,
   "status": "RESOLVED",
   "evidence": "docs/supporting/amc-builds-amc/plan.md:141 supersedes the hand-built route, and the proposed texts at :323, :430, :493 and :560 consistently use separate vendor plans without a Codex brief, special review file or commit-matching gate."
  },
  {
   "finding": 2,
   "status": "RESOLVED",
   "evidence": "docs/supporting/amc-builds-amc/plan.md:335 removes the special review and closeout route; static inspection of common/reference/stages/merge.md:63 and an in-memory probe of common/scripts/amc_check.py:1274 also confirmed that fix-brief and committed-adaptation states can return to merge, although neither workflow was exercised end to end."
  },
  {
   "finding": 3,
   "status": "NOT RESOLVED",
   "evidence": "codex/AGENTS.md:18 and common/CHARTER.md:312 retain the records-location inconsistency, with the appropriate standing disposition preserved in docs/supporting/amc-builds-amc/plan.md:500 and docs/BACKLOG.md:701."
  }
 ],
 "findings": [
  {
   "severity": "MINOR",
   "file": "codex/AGENTS.md",
   "line": 18,
   "problem": "L3-3 remains deferred: this guide and common/CHARTER.md:312 direct all records to docs/supporting/<work>/, conflicting with deliverable-scoped records when AMC builds AMC. This remains a documentation inconsistency without a demonstrated runtime blocker; design 10 identifies the Codex edit and B17 retains the maintainer-owned charter correction.",
   "fix": "Have Codex apply design 10’s distinction between manual and deliverable records, retaining the RULE-37 correction for B17."
  }
 ]
}
```
