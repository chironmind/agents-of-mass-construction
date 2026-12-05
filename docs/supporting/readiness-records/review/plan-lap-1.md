---
type: review
summary: Plan lap 1 of the readiness records - not ready; five blocking findings on the step order, known_issue, the fixed row, the recorded answer and the policy read, and three minor ones.
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a1ec68-c9d0-71a1-b1ce-52f9b0d55e54
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

---
type: supporting
summary: The request to Codex for review lap 1 of the plan for the readiness records - what to read, what to judge, how findings are classed and the shape of the reply.
---

# Review request: plan lap 1

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/readiness-records/plan.md` in this repository, as it is in the working
tree: the plan and this file are not committed. It is a plan: none of its changes has been
made. You run read-only. Write no file, and launch no other agent or session.

## What the plan must do

In one change: remove split reviews and the proof files for retiring a known issue; make
`status` report an unsettled subject and carry on; shrink the triage row and let an
acceptance recorded by `<check> decision` count; remove the shared receipt check for a lap
past the limit while saved laps that carry `authorizations` stay readable; and remove 16
known-issues lines. The Codex edition adapts afterwards from a handover file, on the same
branch.

Decided by the maintainer and not under review: that these things go (answers D4 and D5 in
`docs/supporting/codex-work-review/findings.md`, and the receipt in
`docs/supporting/lap-past-limit/plan.md`), and the four answers A1 to A4 in the plan's
"Review and approval state". Whether the plan's account of the code is right, whether its
design carries those answers out without breaking something that stays, and the five
"Choices of this session inside the plan" are under review.

## Read

- The plan, in full.
- `docs/supporting/codex-work-review/findings.md`, only these parts: piece 2 F1 (line
  344), F3 and F4 (lines 365 to 381), F9 (line 410); the "Remove" and "Simplify" lists
  (line 1135); answers D4 and D5 (line 1183); step 3 of "Order of the work" (line 1225).
- `docs/supporting/lap-past-limit/codex-handover.md`, and your own finding L1-1 in
  `docs/supporting/lap-past-limit/review/plan-lap-1.md`.
- `common/scripts/amc_readiness.py`, whole.
- `common/scripts/amc_check.py`: `cmd_decision`, `issue_provenance`, `review_limit`,
  `validate_review_scope`, `cmd_review`, the functions from `_review_bytes` to
  `review_admission`, `_reviews`, `_phase`, `_stage`, `project_status`, `compact_status`.
- `common/reference/readiness.md`, whole. `common/reference/stage-common.md`: "Review
  lap" from "k is the lap's number" to the end of "Review partitions", and "Known issues".
- `common/CHARTER.md`: RULE-12, RULE-36. `common/GLOSSARY.md`: "known issue".
- `common/tests/test_readiness.py` and, in `common/tests/test_amc_check.py`, the classes
  `ReviewPartitions`, `LapPastTheLimit` and `DecisionsAndKnownIssues`, as far as a finding
  needs them.
- Your own edition wherever the plan makes a claim about it: `codex/scripts/amc_review.py`
  (lines 294 to 380, 670 to 720, 780 to 795), `codex/scripts/amc_review_session.py` (lines
  240 and 568), `codex/reference/host-codex.md` (lines 272 to 277 and 304 to 312), and the
  tests the plan names.

Read further only where a finding needs it.

## Judge

1. **The account of today's code** ("What is true today"). Is each statement right? Name
   any reader, writer or caller the plan missed, in either edition, of: `review_admission`,
   `review_limit`, any `_split_*` function, `_review_decision`, `SPLIT_ROOT`,
   `settlements.json`, `.resolutions.json`, `extra-lap-*.json`, or the `authorizations`,
   `split` and `source_revision` keys of a scope.
2. **The row** (part 1). Can an orchestrator write a triage and have it validated without
   guessing? Do the 29 saved files with 13-field rows keep validating under the rules as
   stated? Does `issues` still pass for a line whose `decision:` is an old triage, a new
   triage with a `deferred` row, and a `<check> decision` record named by an `accepted`
   row? Is anything RULE-12 or RULE-36 requires lost with the dropped fields, beyond the
   one sentence the plan proposes to edit?
3. **A removed line** (part 2). Is "the line was once in `docs/KNOWN-ISSUES.md`, by
   `git log -S` on its issue and location, and is absent now" a sound test that an issue
   was resolved and not merely never listed? Name a realistic case where it gives the
   wrong answer: a line reworded and not removed, a triage read from another branch or
   revision, a deliverable's own layout.
4. **The gate** (part 3). With "nothing open means complete", is there a state in which a
   gate opens that RULE-12 keeps closed? With the adoption record's hash no longer
   compared, what is lost?
5. **`review-admit`** (part 4, answer A1). Would the new check wrongly refuse a flow that
   works today in either edition: a lap whose file is written and not yet committed, a
   retry after a failed attempt, a change reviewed from a brief's worktree, a nested
   deliverable, a takeover between editions, a continued reviewer session, the plugin's
   own review folders outside `docs/supporting/reviews/`? Is a `## User decision` section
   in the committed lap k-1 a sound sign of the maintainer's answer?
6. **The scope** (part 4). Does every saved lap keep validating once `validate_review_scope`
   drops its `split` and `selection` branches and the comparison of lap with limit? Is a
   lap past the limit then recorded honestly?
7. **`status`** (part 5). After the change, does any of F1's three states still end in a
   `FAIL` line? Is holding the stage at an unsettled subject the right behaviour, and can
   an unsettled subject from long ago trap a project at an early stage?
8. **The order of steps.** Can each of steps 1 to 5 be one commit that leaves the common
   and Claude suites passing, given how `amc_readiness.py` and the split code call each
   other? Would another order be safer?
9. **Your side.** Is the list under "Codex's side" complete and are its line numbers
   right? Is the stated consequence right: that from step 3 until you adapt, your suite
   fails and your edition cannot run a review lap from this checkout? Is there a cheaper
   way to keep your edition working in between that the plan should take?
10. **The charter.** Is the claim right that only one RULE-36 sentence and one glossary
    entry need the maintainer's edit, and that neither addendum changes? Do the `fixed`
    row for a blocking finding (choice 1) or the saved settlement read without its proofs
    (choice 3) conflict with a rule?
11. Contradictions within the plan, gaps that would leave the implementer unable to act,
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
block.

Report at most 10 findings, most important first, each with its file, its line (null if
none) and one concrete remedy in `fix`. In `problem`, state the workflow or requirement,
the trigger, the impact, the evidence and the reason for the severity. Label anything you
could not check. The orchestrator records the final disposition.

## Reply

This is lap 1: `resolved` is an empty list. Verdict: "ready", "ready with edits" or "not
ready". Use "ready" when no blocking edit is required, even with MINOR findings. The reply
must match the JSON schema you were given.

## Reply

### Findings

1. **BLOCKING** — `docs/supporting/readiness-records/plan.md:221` — The promised passing commit sequence breaks at step 3: deleting `_split_declarations` leaves `review_admission` calling it at common/scripts/amc_check.py:1550 until step 4, so ordinary admission and canonical recording raise NameError. Removing `ReviewPartitions` also leaves the retained acceptance test calling its `owner` helper at common/tests/test_readiness.py:185; these block the common suite, beyond the acknowledged temporary Codex break. **Fix:** Combine split removal with the admission and scope rewrites, and move surviving test helpers out of `ReviewPartitions` before deleting it.
2. **BLOCKING** — `docs/supporting/readiness-records/plan.md:70` — The smaller row requires adapting `known_issue`, which the plan omits: common/scripts/amc_readiness.py:207 indexes `issue` and `location` before checking disposition. An in-memory check confirmed that a valid small blocking row preceding a deferred row raises KeyError('issue'), blocking the required `issues` check. **Fix:** Update `known_issue` to select deferred rows before accessing their issue fields, and cover mixed small rows alongside legacy rows through `issue_provenance`.
3. **BLOCKING** — `docs/supporting/readiness-records/plan.md:83` — The new `fixed` disposition has no stated expiry when a later authorized lap reports the finding NOT RESOLVED: existing triage carry-forward compares only finding ID, severity and body at common/scripts/amc_readiness.py:267-270. Unlike today's fixed settlement, which must match the current review hash at :260-262, carrying this old disposition forward would clear a reviewer-confirmed blocker and violate RULE-12. **Fix:** Apply a fixed row only to the review bound by its triage, and test that a later NOT RESOLVED reply requires a fresh fix disposition.
4. **BLOCKING** — `docs/supporting/readiness-records/plan.md:120` — A1 requires the preceding lap's recorded answer, but the plan does not distinguish its decision appendix from decisions copied into its prompt: `render_lap` embeds the prompt verbatim at common/scripts/amc_check.py:841, and stage-common.md:280-281 requires carrying standing decisions. An in-memory rendering confirms that an earlier `## User decision` can therefore satisfy a whole-file heading check without a new answer, permitting an unauthorized extra lap. **Fix:** Recognize only a nonempty question-and-answer section in the committed owner appendix after the final Open findings section, excluding copied prompt content.
5. **BLOCKING** — `docs/supporting/readiness-records/plan.md:126` — Catching subject readiness errors does not guarantee that status carries on while the adoption record is being edited: `project_status` separately calls `policy` without protection at common/scripts/amc_check.py:1817. An uncommitted adoption edit still fails `_saved` at amc_readiness.py:16-17 and reaches the CLI's FAIL path, so removing the triage hash comparison leaves this ordinary editing state outside the promised status behavior. **Fix:** Handle policy-read failures in `project_status` as explicit unsettled state while retaining closed gates, and test an uncommitted adoption-record edit in both status formats.
6. **MINOR** — `docs/supporting/readiness-records/plan.md:93` — Historical occurrence plus current absence of the old issue/location strings does not establish resolution: correcting an entry's wording or moving its location can leave the same limitation listed while this rule reports it resolved. This is a MINOR disposition-reporting defect because the deferred or accepted finding already allowed progression, but it contradicts RULE-36's distinction between deferral and resolution. **Fix:** Match the finding's provenance when detecting surviving or reworded entries, and identify an actual removal within `src.ref` or HEAD ancestry before reporting resolution.
7. **MINOR** — `docs/supporting/readiness-records/plan.md:78` — An ordinary `<check> decision` record naming the issue and location can pass `issues` without containing the stable finding ID or a review/report link; `cmd_decision` writes only the supplied question, options and answer at common/scripts/amc_check.py:416-440. Because the accepted issue links that record rather than its triage, this leaves a MINOR provenance gap against the plan's proposed RULE-36 wording. **Fix:** Require an attributed finding ID, acceptance disposition and review-or-triage link in the acceptance record while preserving the owner's question and answer verbatim.
8. **MINOR** — `docs/supporting/readiness-records/plan.md:242` — The adaptation inventory misses split readers in codex/scripts/amc_review_session.py:188, :328-332 and :435, the scope comparison in codex/scripts/amc_preflight.py:39, and split tests in codex/tests/test_review_budget.py:291 and :400 and test_review_sessions.py:220. These are MINOR handover omissions because adaptation and a complete suite run remain scheduled, but the stated list is incomplete. **Fix:** Add these readers and tests to the handover, distinguishing removed split behavior from historical session identity that must remain readable.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/supporting/readiness-records/plan.md:221` — The promised passing commit sequence breaks at step 3: deleting `_split_declarations` leaves `review_admission` calling it at common/scripts/amc_check.py:1550 until step 4, so ordinary admission and canonical recording raise NameError. Removing `ReviewPartitions` also leaves the retained acceptance test calling its `owner` helper at common/tests/test_readiness.py:185; these block the common suite, beyond the acknowledged temporary Codex break. **Fix:** Combine split removal with the admission and scope rewrites, and move surviving test helpers out of `ReviewPartitions` before deleting it.
2. **L1-2** **BLOCKING** — `docs/supporting/readiness-records/plan.md:70` — The smaller row requires adapting `known_issue`, which the plan omits: common/scripts/amc_readiness.py:207 indexes `issue` and `location` before checking disposition. An in-memory check confirmed that a valid small blocking row preceding a deferred row raises KeyError('issue'), blocking the required `issues` check. **Fix:** Update `known_issue` to select deferred rows before accessing their issue fields, and cover mixed small rows alongside legacy rows through `issue_provenance`.
3. **L1-3** **BLOCKING** — `docs/supporting/readiness-records/plan.md:83` — The new `fixed` disposition has no stated expiry when a later authorized lap reports the finding NOT RESOLVED: existing triage carry-forward compares only finding ID, severity and body at common/scripts/amc_readiness.py:267-270. Unlike today's fixed settlement, which must match the current review hash at :260-262, carrying this old disposition forward would clear a reviewer-confirmed blocker and violate RULE-12. **Fix:** Apply a fixed row only to the review bound by its triage, and test that a later NOT RESOLVED reply requires a fresh fix disposition.
4. **L1-4** **BLOCKING** — `docs/supporting/readiness-records/plan.md:120` — A1 requires the preceding lap's recorded answer, but the plan does not distinguish its decision appendix from decisions copied into its prompt: `render_lap` embeds the prompt verbatim at common/scripts/amc_check.py:841, and stage-common.md:280-281 requires carrying standing decisions. An in-memory rendering confirms that an earlier `## User decision` can therefore satisfy a whole-file heading check without a new answer, permitting an unauthorized extra lap. **Fix:** Recognize only a nonempty question-and-answer section in the committed owner appendix after the final Open findings section, excluding copied prompt content.
5. **L1-5** **BLOCKING** — `docs/supporting/readiness-records/plan.md:126` — Catching subject readiness errors does not guarantee that status carries on while the adoption record is being edited: `project_status` separately calls `policy` without protection at common/scripts/amc_check.py:1817. An uncommitted adoption edit still fails `_saved` at amc_readiness.py:16-17 and reaches the CLI's FAIL path, so removing the triage hash comparison leaves this ordinary editing state outside the promised status behavior. **Fix:** Handle policy-read failures in `project_status` as explicit unsettled state while retaining closed gates, and test an uncommitted adoption-record edit in both status formats.
6. **L1-6** **MINOR** — `docs/supporting/readiness-records/plan.md:93` — Historical occurrence plus current absence of the old issue/location strings does not establish resolution: correcting an entry's wording or moving its location can leave the same limitation listed while this rule reports it resolved. This is a MINOR disposition-reporting defect because the deferred or accepted finding already allowed progression, but it contradicts RULE-36's distinction between deferral and resolution. **Fix:** Match the finding's provenance when detecting surviving or reworded entries, and identify an actual removal within `src.ref` or HEAD ancestry before reporting resolution.
7. **L1-7** **MINOR** — `docs/supporting/readiness-records/plan.md:78` — An ordinary `<check> decision` record naming the issue and location can pass `issues` without containing the stable finding ID or a review/report link; `cmd_decision` writes only the supplied question, options and answer at common/scripts/amc_check.py:416-440. Because the accepted issue links that record rather than its triage, this leaves a MINOR provenance gap against the plan's proposed RULE-36 wording. **Fix:** Require an attributed finding ID, acceptance disposition and review-or-triage link in the acceptance record while preserving the owner's question and answer verbatim.
8. **L1-8** **MINOR** — `docs/supporting/readiness-records/plan.md:242` — The adaptation inventory misses split readers in codex/scripts/amc_review_session.py:188, :328-332 and :435, the scope comparison in codex/scripts/amc_preflight.py:39, and split tests in codex/tests/test_review_budget.py:291 and :400 and test_review_sessions.py:220. These are MINOR handover omissions because adaptation and a complete suite run remain scheduled, but the stated list is incomplete. **Fix:** Add these readers and tests to the handover, distinguishing removed split behavior from historical session identity that must remain readable.
