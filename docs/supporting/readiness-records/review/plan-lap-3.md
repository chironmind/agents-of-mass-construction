---
type: review
summary: Plan lap 3 of the readiness records - ready; the blocking finding L2-1 resolved; L1-6 standing as deferred, L2-2 not yet complete, and two new minor findings on the verification list and on a claim about saved hashes.
lap: 3
verdict: ready
reviewer: codex
codex_session: 01a1eceb-184b-7852-a6ab-da7a38e9f36b
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 3

## Prompt

---
type: supporting
summary: The request to Codex for review lap 3 of the plan for the readiness records - a narrow lap on the fix to the one blocking finding of lap 2, with the three carried findings and their standing dispositions.
---

# Review request: plan lap 3

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/readiness-records/plan.md` in this repository, as it is in the working
tree: the plan, the lap records and this file are not committed. It is a plan: none of
its changes has been made. You run read-only. Write no file, and launch no other agent or
session.

This is lap 3. Fresh sessions reviewed laps 1 and 2
(`docs/supporting/readiness-records/review/plan-lap-1.md` and `plan-lap-2.md`); the lap 2
triage is `docs/supporting/readiness-records/review/plan-lap-2-triage.md`.

## Findings open after lap 2

`resolved` uses their numbers:

1. **L1-6** **MINOR** — `docs/supporting/readiness-records/plan.md:93` — Historical occurrence plus current absence of the old issue/location strings does not establish resolution: correcting an entry's wording or moving its location can leave the same limitation listed while this rule reports it resolved. This is a MINOR disposition-reporting defect because the deferred or accepted finding already allowed progression, but it contradicts RULE-36's distinction between deferral and resolution. **Fix:** Match the finding's provenance when detecting surviving or reworded entries, and identify an actual removal within `src.ref` or HEAD ancestry before reporting resolution.
2. **L2-1** **BLOCKING** — `docs/supporting/readiness-records/plan.md:140` — The newly permitted dated decision heading is still rejected by the retained _immutable_review_data for selection-bearing metadata (common/scripts/amc_check.py:604–608), so prior_lap/read_open_findings prevent the next Codex lap despite successful admission. An in-memory render_lap check reproduced that refusal and confirmed that _split_review_hash (:1168–1174), which the plan only renames, includes dated appendices in legacy hashes; this blocks the promised dated-answer workflow and can invalidate previously bound triage. **Fix:** Align admission and both shared appendix readers on the permitted dated headings, testing successful next-lap recording and unchanged triage hashes with plain and selection-bearing metadata.
3. **L2-2** **MINOR** — `docs/supporting/readiness-records/plan.md:325` — The verification cannot show all 16 removals becoming resolved findings through readiness --review: seven entries belong to two amc-issue-triage records, and P5 links a prose-only plan without a triage block. Read-only calls on those source records reject them for lacking a review verdict; this is a MINOR verification-plan defect because the removals themselves remain implementable. **Fix:** List separate --review and --triage checks for the corresponding records and verify the prose-only P5 removal through Git/list history instead of expecting a readiness finding.

Standing dispositions, from the lap 2 triage:

- 1 (L1-6, MINOR): deferred under the adopted policy by the maintainer's answer, with no
  fix; its known-issues line is in `docs/KNOWN-ISSUES.md`. Report it NOT RESOLVED with
  that standing disposition, and do not reopen it unless evidence, impact or requirements
  have changed.
- 2 (L2-1, BLOCKING): fixed in the plan. This lap is for that fix.
- 3 (L2-2, MINOR): fixed in the plan at the maintainer's choice. Say whether it is
  resolved.

## The fixes, since lap 2

Nothing is committed, so there is no diff to run. The changed passages of the plan are:

- For L2-1: under "The design", part 4, the last bullet, which begins "One pattern for an
  appendix heading (L2-1)"; and under "Tests", the bullet that begins "Dated appendix
  headings (L2-1)".
- For L2-2: under "Verification", the bullet that begins "AMC's own records, before and
  after step 6 (L2-2)"; under "Steps", the end of step 6; and the `docs/KNOWN-ISSUES.md`
  row of the "Files" table.
- Records only: the summary and opening paragraph, the "Cost" table and the end of
  "Review and approval state".

## Read

Under `release-readiness-v1`, assess only the unresolved blocking finding, its fix and the
necessary affected-boundary evidence. Do not review the rest of the plan again.

- The passages named above, and the L1-4 bullet just before the L2-1 one (how the
  recorded answer is found).
- `common/scripts/amc_check.py`: `immutable_review_text`, `_immutable_review_data`,
  `read_open_findings`, `_open_findings_text`, `render_lap`, `_saved_review_text`,
  `_split_review_hash`. `common/scripts/amc_readiness.py`: `_review` and the places in
  `effective` that use the review hash.
- The boundary in your own edition: `codex/scripts/amc_review.py`, `prior_lap` and
  `verify_lap` (lines 294 to 380), and any other place that reads a saved lap's appendix
  or compares a lap's hash.
- For L2-2: the first lines of the two records it names and
  `docs/supporting/deliverables-claude/plan.md`, and `cmd_readiness`, only as far as you
  need to say whether the corrected list can be run.

## Judge

1. L2-1: with one pattern used by `review_admission`, `_immutable_review_data` and the
   renamed `_review_hash`, is a lap with a dated `## User decision (<date>)` or
   `## Outcome (<date>)` admitted, recorded, read for the next lap and hashed the same
   before and after the section is appended, with plain metadata and with `selection`
   metadata? Does any other reader of an appendix, in either edition, still know only the
   exact headings? Does recognising a dated heading change the hash of any saved record,
   against the plan's claim that it changes none? Are the tests named enough to pin it?
2. L2-2: can the corrected verification list be run as written?
3. New problems in the passages named above only, at most 5.

If you disagree with a choice the plan states, report it as a finding; no finding means
you accept it. Suggest no speculative edge cases. No style or formatting findings.

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when evidenced impact prevents this change from working as
planned or the next authorized step from proceeding, violates an essential release
constraint, or is an unintended regression of previously working required behaviour.
Other defects and defensive improvements are MINOR: they are recorded for later and
require no fix or extra lap. A defensive safeguard against credible serious harm can still
block. First reported now does not establish a regression.

Each new finding has its file, its line (null if none) and one concrete remedy in `fix`.
In `problem`, state the workflow or requirement, the trigger, the impact, the evidence and
the reason for the severity. Label anything you could not check. The orchestrator records
the final disposition.

## Reply

In `resolved`, give each of the three numbers with RESOLVED or NOT RESOLVED and one
sentence of evidence. Verdict: "ready", "ready with edits" or "not ready". Use "ready"
when no blocking edit is required, even with MINOR findings open or deferred. The reply
must match the JSON schema you were given.

## Reply

### Earlier findings

1. **NOT RESOLVED** — docs/supporting/readiness-records/plan.md:110–114 retains L1-6 under the maintainer’s standing MINOR deferral, recorded at docs/KNOWN-ISSUES.md:128; no changed evidence warrants reopening it.
2. **RESOLVED** — docs/supporting/readiness-records/plan.md:145–155 aligns the affected readers, with tests at :248–251; source tracing and an in-memory model confirm appendix acceptance, preserved findings and stable post-append hashes for plain and selection metadata, pending implementation validation.
3. **NOT RESOLVED** — docs/supporting/readiness-records/plan.md:345–348 corrects the record-type distinction but still specifies readiness verification for P5 implementation I1-2, whose bound review lacks the required Open findings section.

### Findings

1. **MINOR** — `docs/supporting/readiness-records/plan.md:347` — The corrected verification still fails for P5 implementation I1-2: a read-only cmd_readiness call with its review and triage rejects docs/supporting/deliverables-claude/review/implementation-lap-1.md for lacking an Open findings section. This remains a MINOR verification-plan defect because the line’s removal is implementable. **Fix:** Verify P5 implementation I1-2 through Git/list history alongside P5, leaving five review-triage checks covering seven removed lines.
2. **MINOR** — `docs/supporting/readiness-records/plan.md:155` — The claim that no saved record’s hash changes is too broad: applying the proposed matcher in memory to project-a’s docs/supporting/reviews/phase-1/wave-24/check-parity-coverage/lap-5.md, whose dated appendix starts at line 61, changes its computed review hash from 1e5e7138… to 74e5f7d3…. This is MINOR because the audited projects have no affected saved triage or settlement binding; the compatibility assertion overstates the evidence. **Fix:** State that existing dated legacy records receive different computed review hashes, while the audited saved triage and settlement bindings remain unaffected.

**Verdict:** ready

## Open findings

1. **L1-6** **MINOR** — `docs/supporting/readiness-records/plan.md:93` — Historical occurrence plus current absence of the old issue/location strings does not establish resolution: correcting an entry's wording or moving its location can leave the same limitation listed while this rule reports it resolved. This is a MINOR disposition-reporting defect because the deferred or accepted finding already allowed progression, but it contradicts RULE-36's distinction between deferral and resolution. **Fix:** Match the finding's provenance when detecting surviving or reworded entries, and identify an actual removal within `src.ref` or HEAD ancestry before reporting resolution.
2. **L2-2** **MINOR** — `docs/supporting/readiness-records/plan.md:325` — The verification cannot show all 16 removals becoming resolved findings through readiness --review: seven entries belong to two amc-issue-triage records, and P5 links a prose-only plan without a triage block. Read-only calls on those source records reject them for lacking a review verdict; this is a MINOR verification-plan defect because the removals themselves remain implementable. **Fix:** List separate --review and --triage checks for the corresponding records and verify the prose-only P5 removal through Git/list history instead of expecting a readiness finding.
3. **L3-1** **MINOR** — `docs/supporting/readiness-records/plan.md:347` — The corrected verification still fails for P5 implementation I1-2: a read-only cmd_readiness call with its review and triage rejects docs/supporting/deliverables-claude/review/implementation-lap-1.md for lacking an Open findings section. This remains a MINOR verification-plan defect because the line’s removal is implementable. **Fix:** Verify P5 implementation I1-2 through Git/list history alongside P5, leaving five review-triage checks covering seven removed lines.
4. **L3-2** **MINOR** — `docs/supporting/readiness-records/plan.md:155` — The claim that no saved record’s hash changes is too broad: applying the proposed matcher in memory to project-a’s docs/supporting/reviews/phase-1/wave-24/check-parity-coverage/lap-5.md, whose dated appendix starts at line 61, changes its computed review hash from 1e5e7138… to 74e5f7d3…. This is MINOR because the audited projects have no affected saved triage or settlement binding; the compatibility assertion overstates the evidence. **Fix:** State that existing dated legacy records receive different computed review hashes, while the audited saved triage and settlement bindings remain unaffected.
