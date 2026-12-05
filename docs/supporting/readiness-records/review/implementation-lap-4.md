---
type: review
summary: Implementation lap 4 of the readiness records (map group 4), the first lap on the change - ready; plan findings L2-2, L3-1 and L3-2 resolved, L1-6 standing as deferred; two new minor findings: a committed record outside the review ledger can still be written over, and a lap's metadata file that is not valid JSON stops status.
lap: 4
verdict: ready
reviewer: codex
codex_session: 01a1fef7-4718-7203-af81-2d198c83460a
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 15ede20c2f714579f871cc427a49b6a408b1f266
---

# Codex lap 4

## Prompt

# Review request: lap 4, the implementation

You are the independent reviewer (RULE-3, RULE-25) of the implementation of
`docs/supporting/readiness-records/plan.md` in this repository. The change is:

- the seven commits `03e1d119` to `80bc8c1d` (`git log --reverse cd4f0a9b..80bc8c1d`),
  under `common/`, `claude/` and `docs/`
- the commit `7b055e16`, which fixed a Claude pre-review's two findings on 2026-11-20
  (`implementation-lap-4-claude-prereview.md`; the handover note's last section describes
  it)

Laps 1 to 3 reviewed the plan (`docs/supporting/readiness-records/review/plan-lap-1.md` to
`plan-lap-3.md`). This is the first lap on the code, so it is a review of the whole
change, not a narrow lap. You run read-only. Write no file, and launch no other agent or
session.

Your own adaptation under `codex/` is not the subject of this lap. You made it in four
sessions on 2026-11-21, from `docs/supporting/readiness-records/codex-handover.md` and
`docs/supporting/one-policy/codex-handover.md`: `d8541ee4`, `4435cb29` and `459498e2`,
then the fixes `045c8dd8`, `10389ce5`, `228bcf49`, `c27464b8`, `3e80c3e5` and `f915dd04`.
A fresh Claude reviewer read it in three laps
(`docs/supporting/release-1/review/codex-adaptation-lap-1.md` to
`codex-adaptation-lap-3.md`). Report it only where it shows that the handover note or the
shared change is wrong.

Later work changed some of the same files after `80bc8c1d`, and is not the subject either:

- One review policy, `306ae7fa` to `1d14b024` and `060c59e2`, which you reviewed ready in
  its own lap 4 (`docs/supporting/one-policy/review/implementation-lap-4.md`). It made
  `review_admission` refuse a lap without the committed adoption record, made `policy()`
  and `effective()` report `None` where they said `legacy`, and took the legacy path out
  of the shared texts.
- Launches and usage (`b6a99ff4` and `9f37c777` in `stage-common.md`, `ba5f2a23` in the
  glossary) and the small Claude-edition items (`f6a39536` and `73b5c232` in
  `claude/templates/progress.html`). Their own laps come after this one.
- `5c4cf0b9`, the heading of RULE-36.

The release ships these files as they are at `HEAD`. So read this change in its own range
for what it did, and judge it as it stands at `HEAD`. Report later work only where it
breaks something this change must do.

The author ran the suites with these changes in the working tree, each as its own
process: common 142 of 142 and Claude 97 of 97 after every step from step 4 on. The Codex
suite passed 290 of 290 before step 1 and, after step 4 and before your adaptation, ran
290 with 50 errors in 47 tests, all listed in the handover note. At `HEAD`, after your
adaptation and the later work, all four suites pass, each as its own process with `TMPDIR`
outside the repository: common 150, Claude 104, Codex 297 and `tools` 31. A read-only
sandbox may not let you run them; judge by reading, and say so where a finding rests on
something you could not run.

## What the implementation must do

What the plan says, as the maintainer approved it (its "Review and approval state" holds
the approvals word for word), in seven steps of one commit each:

1. The triage row shrinks and gains `accepted` and `fixed`; nothing open completes the
   gate; a triage names the adoption record and its hash is not compared.
2. The proof files go: a removed known-issues line is resolved by the commit that removed
   it; a saved `settlements.json` is read without re-checking its proofs.
3. Split reviews, the shared receipt check and the old `review-admit` go together.
   `review_admission` admits the next lap after the highest committed one and, past
   `review_laps`, needs the owner's recorded answer in committed lap k-1. One pattern
   reads an appendix heading in all three places.
4. `status` reports a subject it cannot settle and carries on.
5. One sentence of RULE-36 and the glossary's "known issue" entry, as approved.
6. 19 lines leave `docs/KNOWN-ISSUES.md`.
7. The handover note and this request.

## Where the implementation departs from the plan

Stated by the author, for you to judge:

- The pointer in step 6 of "Review lap" (`common/reference/stage-common.md`) to the
  removed section of `readiness.md` was rewritten at step 2, not step 3: two reference
  tests failed without it.
- The `status` tests are in `common/tests/test_readiness.py` (class `UnsettledStatus`),
  where the adoption and triage fixtures are, not in `test_amc_check.py`.
- The author was told not to read `docs/supporting/codex-work-review/findings.md`. "F1's
  three states" were therefore taken from the code as the states in which the readiness
  check still raises in ordinary use: a triage written and not committed, a deferral
  whose line was never listed, and a triaged finding whose text a later lap changed.
- Choices inside step 1 that the plan left open: `policy` in a triage is `{path}`, with a
  saved `sha256` allowed; `fix_commit` is a full hash in the history of the revision read
  or, since `7b055e16`, on a local branch; for a checker or worker row the reviewer's
  severity is the tag in the quote, and a quote with no tag needs no `reason`.
- `resolved_findings` carries `{id, line_removed_in}`.
- The "after" state of step 6 was checked in a throwaway clone where the removal was
  committed, because a removal counts only once it is committed.

## Read

- The plan, in full, as it is now.
- `git diff --stat cd4f0a9b..80bc8c1d -- common claude docs`, then that range's diff of
  each changed file under `common/` and `claude/`, and of `docs/KNOWN-ISSUES.md`. Then
  `git show 7b055e16`.
- The files below as they are at `HEAD`.
- `common/scripts/amc_readiness.py`, whole. `common/scripts/amc_check.py`: `APPENDIX`,
  `_immutable_review_data`, `validate_review_scope`, `cmd_review`, `_review_hash`,
  `_owner_answer`, `review_admission`, `_reviews`, `_phase`, `_stage`, `project_status`,
  `compact_status`, `issue_provenance`.
- `common/tests/test_readiness.py`: classes `SmallRow`, `ResolutionLifecycle`,
  `UnsettledStatus`, and the two changed tests of `Readiness`.
  `common/tests/test_amc_check.py`: classes `LapPastTheLimit` and `ReviewRecords`.
- `common/reference/readiness.md`: "Committed triage records" and "Accepted, fixed, and
  removing a line". `common/reference/stage-common.md`: "Review lap" and "Known issues".
  `common/CHARTER.md`: RULE-36 and RULE-12. `common/GLOSSARY.md`: "known issue".
- `docs/supporting/readiness-records/codex-handover.md`, and your own edition where it or
  the plan makes a claim about it.
- `docs/supporting/readiness-records/review/plan-lap-1-triage.md` to
  `plan-lap-3-triage.md`.

Read further only where a finding needs it.

## Judge

1. The row: does `triage` accept exactly what the plan's table says for each disposition,
   keep the 13-field rows valid and refuse any other key? Is an `accepted` row's answer
   and a `fixed` row's commit checked as the plan says?
2. The fixes to your plan findings, in the code: L1-2 (`known_issue` reads the
   disposition first), L1-3 (a `fixed` row counts only for the lap its triage binds),
   L1-4 (a decision pasted into a prompt does not admit a lap), L1-5 (an adoption record
   that cannot be read is reported in both places and keeps the gates closed), L1-7 (an
   accepted row's line links the triage), L2-1 (one appendix pattern in three readers).
   Does each have a test that would fail without the fix?
3. The proofs: is a removed line resolved only by a commit that removed it, within the
   history of the revision read? Is a deferral never listed still an error?
4. `review_admission`: is lap k admitted exactly when the plan says, with committed laps
   only? Can a committed lap still be overwritten by any path through `cmd_review`?
5. `status`: does every state in which the readiness check raises now leave `status` at
   exit 0 with the subject reported and the stage held? Is any gate left open that should
   be closed?
6. Saved records: do a saved 13-field triage, a saved `settlements.json` and a saved lap
   whose scope carries `authorizations`, `split` or `source_revision` still read?
7. Was anything removed that a kept path still needs, in either edition's use of the
   shared code?
8. The reference text, the RULE-36 sentence and the glossary entry: applied as approved,
   and consistent with what the code now does?
9. The 19 known-issues lines that `30696687` removed: the 16 the plan names and
   "Readiness records L2-2", "L3-1" and "L3-2", with "Readiness records L1-6" kept.
10. The handover note: accurate about the shared code and about `codex/`, and complete as
    far as you can see?
11. Keys, tokens or other secrets in any file you read (RULE-17).

If you disagree with a choice the plan or this request states, report it as a finding; no
finding means you accept it. Suggest no speculative edge cases. No style or formatting
findings.

## The findings open after lap 3

`resolved` uses these numbers:

1. **L1-6** **MINOR** — `docs/supporting/readiness-records/plan.md:93` — Historical occurrence plus current absence of the old issue/location strings does not establish resolution: correcting an entry's wording or moving its location can leave the same limitation listed while this rule reports it resolved. This is a MINOR disposition-reporting defect because the deferred or accepted finding already allowed progression, but it contradicts RULE-36's distinction between deferral and resolution. **Fix:** Match the finding's provenance when detecting surviving or reworded entries, and identify an actual removal within `src.ref` or HEAD ancestry before reporting resolution.
2. **L2-2** **MINOR** — `docs/supporting/readiness-records/plan.md:325` — The verification cannot show all 16 removals becoming resolved findings through readiness --review: seven entries belong to two amc-issue-triage records, and P5 links a prose-only plan without a triage block. Read-only calls on those source records reject them for lacking a review verdict; this is a MINOR verification-plan defect because the removals themselves remain implementable. **Fix:** List separate --review and --triage checks for the corresponding records and verify the prose-only P5 removal through Git/list history instead of expecting a readiness finding.
3. **L3-1** **MINOR** — `docs/supporting/readiness-records/plan.md:347` — The corrected verification still fails for P5 implementation I1-2: a read-only cmd_readiness call with its review and triage rejects docs/supporting/deliverables-claude/review/implementation-lap-1.md for lacking an Open findings section. This remains a MINOR verification-plan defect because the line’s removal is implementable. **Fix:** Verify P5 implementation I1-2 through Git/list history alongside P5, leaving five review-triage checks covering seven removed lines.
4. **L3-2** **MINOR** — `docs/supporting/readiness-records/plan.md:155` — The claim that no saved record’s hash changes is too broad: applying the proposed matcher in memory to project-a’s docs/supporting/reviews/phase-1/wave-24/check-parity-coverage/lap-5.md, whose dated appendix starts at line 61, changes its computed review hash from 1e5e7138… to 74e5f7d3…. This is MINOR because the audited projects have no affected saved triage or settlement binding; the compatibility assertion overstates the evidence. **Fix:** State that existing dated legacy records receive different computed review hashes, while the audited saved triage and settlement bindings remain unaffected.

Standing dispositions (`plan-lap-3-triage.md`): L1-6 is deferred under the policy and its
known-issues line stays. L2-2, L3-1 and L3-2 were fixed in the plan at the maintainer's
choice, and step 6 removed their three lines. The removed line is now resolved through a
commit that removed it and that the revision read can reach, which is the second half of
the fix L1-6 proposes; a reworded line is still reported as resolved.

In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of
evidence. Then report new problems, at most 5.

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when evidenced impact prevents this change from working as
planned or the next authorized step from proceeding, violates an essential release
constraint, or is an unintended regression of previously working required behaviour.
Other defects and defensive improvements are MINOR: they are recorded for later and
require no fix or extra lap. A defensive safeguard against credible serious harm can still
block.

Each finding has its file, its line (null if none) and one concrete remedy in `fix`. In
`problem`, state the workflow or requirement, the trigger, the impact, the evidence and the
reason for the severity. Label anything you could not check. The orchestrator records the
final disposition.

## Reply

This is lap 4. Verdict: "ready", "ready with edits" or "not ready". Use "ready" when no
blocking edit is required, even with MINOR findings. The reply must match the JSON schema
you were given.

## Reply

### Earlier findings

1. **NOT RESOLVED** — common/scripts/amc_readiness.py:66 still matches the old issue/location strings, so rewording remains reported as resolution; docs/KNOWN-ISSUES.md:106 retains the agreed deferral.
2. **RESOLVED** — docs/supporting/readiness-records/plan.md:351 separates five --review checks from two --triage checks, and read-only execution reports their 14 removed lines against commit 30696687.
3. **RESOLVED** — docs/supporting/readiness-records/plan.md:359 sends both P5 lines, including implementation I1-2, to Git-history verification, and commit 30696687 removes both.
4. **RESOLVED** — docs/supporting/readiness-records/plan.md:153 explicitly distinguishes changed hashes for dated legacy appendices from unaffected audited triage and settlement bindings.

### Findings

1. **MINOR** — `common/scripts/amc_check.py:809` — Committed-lap protection is bypassed for pre-v1 outputs outside the canonical review directory: a read-only probe targeting the committed docs/supporting/readiness-records/review/plan-lap-1.md reached Path.write_text without admission, with the write intercepted. This leaves the overwrite protection incomplete, but is MINOR because it requires reusing a noncanonical output and is not a regression of the former writer. **Fix:** Reject an already committed output before the canonical-path conditional, while retaining support for fresh pre-v1 output paths.
2. **MINOR** — `common/scripts/amc_check.py:1194` — When a latest lap's metadata sidecar contains invalid JSON, _saved_review_text raises JSONDecodeError past this CheckError-only handler, so status aborts instead of reporting the subject unsettled and holding its stage. A read-only in-memory probe reproduced the escaping exception in readiness and _reviews; this is a MINOR malformed-record handling gap, with no demonstrated regression on normally generated metadata, and the suites were not rerun. **Fix:** Convert malformed sidecar JSON into CheckError in _saved_review_text and cover status returning exit 0 with the subject unsettled and its stage held.

**Verdict:** ready

## Open findings

1. **L1-6** **MINOR** — `docs/supporting/readiness-records/plan.md:93` — Historical occurrence plus current absence of the old issue/location strings does not establish resolution: correcting an entry's wording or moving its location can leave the same limitation listed while this rule reports it resolved. This is a MINOR disposition-reporting defect because the deferred or accepted finding already allowed progression, but it contradicts RULE-36's distinction between deferral and resolution. **Fix:** Match the finding's provenance when detecting surviving or reworded entries, and identify an actual removal within `src.ref` or HEAD ancestry before reporting resolution.
2. **L4-1** **MINOR** — `common/scripts/amc_check.py:809` — Committed-lap protection is bypassed for pre-v1 outputs outside the canonical review directory: a read-only probe targeting the committed docs/supporting/readiness-records/review/plan-lap-1.md reached Path.write_text without admission, with the write intercepted. This leaves the overwrite protection incomplete, but is MINOR because it requires reusing a noncanonical output and is not a regression of the former writer. **Fix:** Reject an already committed output before the canonical-path conditional, while retaining support for fresh pre-v1 output paths.
3. **L4-2** **MINOR** — `common/scripts/amc_check.py:1194` — When a latest lap's metadata sidecar contains invalid JSON, _saved_review_text raises JSONDecodeError past this CheckError-only handler, so status aborts instead of reporting the subject unsettled and holding its stage. A read-only in-memory probe reproduced the escaping exception in readiness and _reviews; this is a MINOR malformed-record handling gap, with no demonstrated regression on normally generated metadata, and the suites were not rerun. **Fix:** Convert malformed sidecar JSON into CheckError in _saved_review_text and cover status returning exit 0 with the subject unsettled and its stage held.
