---
type: review
summary: Plan lap 2 of the readiness records - not ready; seven of lap 1's eight findings resolved and L1-6 standing as deferred; one new blocking finding on dated appendix headings and one minor on the verification list.
lap: 2
verdict: not ready
reviewer: codex
codex_session: 01a1ecde-1aca-7481-917e-6d9504d23fad
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

## Prompt

---
type: supporting
summary: The request to Codex for review lap 2 of the plan for the readiness records - the plan as revised after lap 1, the eight carried findings with their standing dispositions, what to judge and the shape of the reply.
---

# Review request: plan lap 2

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/readiness-records/plan.md` in this repository, as it is in the working
tree: the plan, the lap 1 records and this file are not committed. It is a plan: none of
its changes has been made. You run read-only. Write no file, and launch no other agent or
session.

This is lap 2; the plan has changed since lap 1. A fresh session reviewed lap 1
(`docs/supporting/readiness-records/review/plan-lap-1.md`); its triage is
`docs/supporting/readiness-records/review/plan-lap-1-triage.md`.

## What the plan must do

In one change: remove split reviews and the proof files for retiring a known issue; make
`status` report an unsettled subject and carry on; shrink the triage row and let an
acceptance recorded by `<check> decision` count; remove the shared receipt check for a lap
past the limit while saved laps that carry `authorizations` stay readable; and remove 16
known-issues lines. The Codex edition adapts afterwards from a handover file, on the same
branch.

Decided by the maintainer and not under review: that these things go (answers D4 and D5 in
`docs/supporting/codex-work-review/findings.md`, and the receipt in
`docs/supporting/lap-past-limit/plan.md`); the four answers A1 to A4 and the three answers
of interview 2 in the plan's "Review and approval state", among them that A1 stands as
answered with the project-a case known. Whether the plan's account of the code is right, whether
its design carries those answers out without breaking something that stays, and the five
"Choices of this session inside the plan" are under review.

## Findings open after lap 1

`resolved` uses their numbers:

1. **L1-1** **BLOCKING** — `docs/supporting/readiness-records/plan.md:221` — The promised passing commit sequence breaks at step 3: deleting `_split_declarations` leaves `review_admission` calling it at common/scripts/amc_check.py:1550 until step 4, so ordinary admission and canonical recording raise NameError. Removing `ReviewPartitions` also leaves the retained acceptance test calling its `owner` helper at common/tests/test_readiness.py:185; these block the common suite, beyond the acknowledged temporary Codex break. **Fix:** Combine split removal with the admission and scope rewrites, and move surviving test helpers out of `ReviewPartitions` before deleting it.
2. **L1-2** **BLOCKING** — `docs/supporting/readiness-records/plan.md:70` — The smaller row requires adapting `known_issue`, which the plan omits: common/scripts/amc_readiness.py:207 indexes `issue` and `location` before checking disposition. An in-memory check confirmed that a valid small blocking row preceding a deferred row raises KeyError('issue'), blocking the required `issues` check. **Fix:** Update `known_issue` to select deferred rows before accessing their issue fields, and cover mixed small rows alongside legacy rows through `issue_provenance`.
3. **L1-3** **BLOCKING** — `docs/supporting/readiness-records/plan.md:83` — The new `fixed` disposition has no stated expiry when a later authorized lap reports the finding NOT RESOLVED: existing triage carry-forward compares only finding ID, severity and body at common/scripts/amc_readiness.py:267-270. Unlike today's fixed settlement, which must match the current review hash at :260-262, carrying this old disposition forward would clear a reviewer-confirmed blocker and violate RULE-12. **Fix:** Apply a fixed row only to the review bound by its triage, and test that a later NOT RESOLVED reply requires a fresh fix disposition.
4. **L1-4** **BLOCKING** — `docs/supporting/readiness-records/plan.md:120` — A1 requires the preceding lap's recorded answer, but the plan does not distinguish its decision appendix from decisions copied into its prompt: `render_lap` embeds the prompt verbatim at common/scripts/amc_check.py:841, and stage-common.md:280-281 requires carrying standing decisions. An in-memory rendering confirms that an earlier `## User decision` can therefore satisfy a whole-file heading check without a new answer, permitting an unauthorized extra lap. **Fix:** Recognize only a nonempty question-and-answer section in the committed owner appendix after the final Open findings section, excluding copied prompt content.
5. **L1-5** **BLOCKING** — `docs/supporting/readiness-records/plan.md:126` — Catching subject readiness errors does not guarantee that status carries on while the adoption record is being edited: `project_status` separately calls `policy` without protection at common/scripts/amc_check.py:1817. An uncommitted adoption edit still fails `_saved` at amc_readiness.py:16-17 and reaches the CLI's FAIL path, so removing the triage hash comparison leaves this ordinary editing state outside the promised status behavior. **Fix:** Handle policy-read failures in `project_status` as explicit unsettled state while retaining closed gates, and test an uncommitted adoption-record edit in both status formats.
6. **L1-6** **MINOR** — `docs/supporting/readiness-records/plan.md:93` — Historical occurrence plus current absence of the old issue/location strings does not establish resolution: correcting an entry's wording or moving its location can leave the same limitation listed while this rule reports it resolved. This is a MINOR disposition-reporting defect because the deferred or accepted finding already allowed progression, but it contradicts RULE-36's distinction between deferral and resolution. **Fix:** Match the finding's provenance when detecting surviving or reworded entries, and identify an actual removal within `src.ref` or HEAD ancestry before reporting resolution.
7. **L1-7** **MINOR** — `docs/supporting/readiness-records/plan.md:78` — An ordinary `<check> decision` record naming the issue and location can pass `issues` without containing the stable finding ID or a review/report link; `cmd_decision` writes only the supplied question, options and answer at common/scripts/amc_check.py:416-440. Because the accepted issue links that record rather than its triage, this leaves a MINOR provenance gap against the plan's proposed RULE-36 wording. **Fix:** Require an attributed finding ID, acceptance disposition and review-or-triage link in the acceptance record while preserving the owner's question and answer verbatim.
8. **L1-8** **MINOR** — `docs/supporting/readiness-records/plan.md:242` — The adaptation inventory misses split readers in codex/scripts/amc_review_session.py:188, :328-332 and :435, the scope comparison in codex/scripts/amc_preflight.py:39, and split tests in codex/tests/test_review_budget.py:291 and :400 and test_review_sessions.py:220. These are MINOR handover omissions because adaptation and a complete suite run remain scheduled, but the stated list is incomplete. **Fix:** Add these readers and tests to the handover, distinguishing removed split behavior from historical session identity that must remain readable.

Standing dispositions, from the lap 1 triage:

- 1 to 5 (L1-1 to L1-5, BLOCKING): fixed in the plan; each fix is marked with its ID.
  Judge each fix.
- 7 and 8 (L1-7, L1-8, MINOR): fixed in the plan at the maintainer's choice. Judge each
  fix.
- 6 (L1-6, MINOR): deferred under the adopted policy by the maintainer's answer, with no
  fix. Report it NOT RESOLVED with that standing disposition, and do not reopen it unless
  evidence, impact or requirements have changed.

## Read

- The plan, in full, as it is now.
- The lap 1 triage.
- The code and reference text the fixes rest on: `common/scripts/amc_readiness.py`
  (`triage`, `known_issue`, `effective`, `_saved`, `policy`); in
  `common/scripts/amc_check.py`: `issue_provenance`, `render_lap`, `_open_findings_text`,
  `cmd_review`, `review_admission`, `_reviews`, `_stage`, `project_status`,
  `compact_status`; `common/reference/stage-common.md`, "Review lap" steps 1 and 6.
- For the fix to finding 4: how answers are recorded in real lap files, if you can read
  `../project-a/docs/supporting/reviews/phase-1/wave-24/check-parity-coverage/lap-5.md`
  from your sandbox. The plan describes them under "What is true today"; label the claim
  unchecked if you cannot read the file.
- Your own edition where the plan's "Codex's side" now names it:
  `codex/scripts/amc_review_session.py` (lines 188, 328 to 332, 435),
  `codex/scripts/amc_preflight.py` (line 39), `codex/tests/test_review_budget.py` (lines
  291 and 400), `codex/tests/test_review_sessions.py` (line 220).
- Everything else lap 1 listed, as far as you need it to review the whole plan again:
  lap 2 reviews the complete subject, not only the fixes.

## Judge

1. Each carried finding: RESOLVED or NOT RESOLVED, with one sentence of evidence citing
   the plan's line.
2. Whether a fix brings a new problem. In particular:
   - a `fixed` row that counts only for the review its triage binds, beside `deferred` and
     `accepted` rows in the same triage that carry forward to later laps;
   - an accepted line that links the triage, read by `issue_provenance` through
     `known_issue`;
   - the answer read only after a lap's final `## Open findings`, with a dated heading
     allowed, against how `render_lap` and `_open_findings_text` lay a lap file out;
   - a failed read of the adoption record reported as unsettled, against a project with no
     adoption record (legacy) and against `_stage`;
   - split removal, `review-admit` and the receipt in one commit (step 3), and whether
     each of steps 1 to 4 can now leave the common and Claude suites passing.
3. The complete plan again, for anything lap 1 did not report: its account of the code,
   the design, the tests, the charter claim, your side's list and the stated consequence
   for your edition.
4. Contradictions within the plan, gaps that would leave the implementer unable to act,
   and keys, tokens or other secrets in any file you read (RULE-17).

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

Report at most 5 new findings, most important first, each with its file, its line (null if
none) and one concrete remedy in `fix`. In `problem`, state the workflow or requirement,
the trigger, the impact, the evidence and the reason for the severity. Label anything you
could not check. The orchestrator records the final disposition.

## Reply

In `resolved`, give each of the eight numbers with RESOLVED or NOT RESOLVED and one
sentence of evidence. Verdict: "ready", "ready with edits" or "not ready". Use "ready"
when no blocking edit is required, even with MINOR findings open or deferred. The reply
must match the JSON schema you were given.

## Reply

### Earlier findings

1. **RESOLVED** — docs/supporting/readiness-records/plan.md:256–264 combines split removal with admission and scope changes and requires surviving tests to move before their dependencies disappear.
2. **RESOLVED** — docs/supporting/readiness-records/plan.md:98–101 makes known_issue check disposition before accessing issue/location, with mixed-row provenance coverage at lines 222–224.
3. **RESOLVED** — docs/supporting/readiness-records/plan.md:94–97 limits fixed rows to their bound review while retaining deferred/accepted carry-forward, with a later-NOT-RESOLVED test at lines 220–221.
4. **RESOLVED** — docs/supporting/readiness-records/plan.md:137–142 excludes copied prompt decisions by requiring the answer after the final Open findings section; the readable project-a lap confirms the described appendix placement.
5. **RESOLVED** — docs/supporting/readiness-records/plan.md:151–154 catches adoption-read failures in both readers, requires closed gates and unsettled reporting, and preserves legacy behavior when no record exists.
6. **NOT RESOLVED** — docs/supporting/readiness-records/plan.md:110–114 explicitly retains the reworded-line limitation under the maintainer's standing MINOR deferral; no changed evidence warrants reopening it.
7. **RESOLVED** — docs/supporting/readiness-records/plan.md:88–100 links accepted issue lines to attributed triage containing the finding ID, disposition, review reference and owner-decision path.
8. **RESOLVED** — docs/supporting/readiness-records/plan.md:287–301 adds the omitted session/preflight readers and tests and distinguishes removed split behavior from preserved historical session identity.

### Findings

1. **BLOCKING** — `docs/supporting/readiness-records/plan.md:140` — The newly permitted dated decision heading is still rejected by the retained _immutable_review_data for selection-bearing metadata (common/scripts/amc_check.py:604–608), so prior_lap/read_open_findings prevent the next Codex lap despite successful admission. An in-memory render_lap check reproduced that refusal and confirmed that _split_review_hash (:1168–1174), which the plan only renames, includes dated appendices in legacy hashes; this blocks the promised dated-answer workflow and can invalidate previously bound triage. **Fix:** Align admission and both shared appendix readers on the permitted dated headings, testing successful next-lap recording and unchanged triage hashes with plain and selection-bearing metadata.
2. **MINOR** — `docs/supporting/readiness-records/plan.md:325` — The verification cannot show all 16 removals becoming resolved findings through readiness --review: seven entries belong to two amc-issue-triage records, and P5 links a prose-only plan without a triage block. Read-only calls on those source records reject them for lacking a review verdict; this is a MINOR verification-plan defect because the removals themselves remain implementable. **Fix:** List separate --review and --triage checks for the corresponding records and verify the prose-only P5 removal through Git/list history instead of expecting a readiness finding.

**Verdict:** not ready

## Open findings

1. **L1-6** **MINOR** — `docs/supporting/readiness-records/plan.md:93` — Historical occurrence plus current absence of the old issue/location strings does not establish resolution: correcting an entry's wording or moving its location can leave the same limitation listed while this rule reports it resolved. This is a MINOR disposition-reporting defect because the deferred or accepted finding already allowed progression, but it contradicts RULE-36's distinction between deferral and resolution. **Fix:** Match the finding's provenance when detecting surviving or reworded entries, and identify an actual removal within `src.ref` or HEAD ancestry before reporting resolution.
2. **L2-1** **BLOCKING** — `docs/supporting/readiness-records/plan.md:140` — The newly permitted dated decision heading is still rejected by the retained _immutable_review_data for selection-bearing metadata (common/scripts/amc_check.py:604–608), so prior_lap/read_open_findings prevent the next Codex lap despite successful admission. An in-memory render_lap check reproduced that refusal and confirmed that _split_review_hash (:1168–1174), which the plan only renames, includes dated appendices in legacy hashes; this blocks the promised dated-answer workflow and can invalidate previously bound triage. **Fix:** Align admission and both shared appendix readers on the permitted dated headings, testing successful next-lap recording and unchanged triage hashes with plain and selection-bearing metadata.
3. **L2-2** **MINOR** — `docs/supporting/readiness-records/plan.md:325` — The verification cannot show all 16 removals becoming resolved findings through readiness --review: seven entries belong to two amc-issue-triage records, and P5 links a prose-only plan without a triage block. Read-only calls on those source records reject them for lacking a review verdict; this is a MINOR verification-plan defect because the removals themselves remain implementable. **Fix:** List separate --review and --triage checks for the corresponding records and verify the prose-only P5 removal through Git/list history instead of expecting a readiness finding.
