---
type: supporting
summary: RULE-12 and parent aggregate context for the final focused plan review.
---

# Focused source context

## common/CHARTER.md
SHA256: `6c7876a8b579274d4b9a2536865e528734b418e3d70aff66717a01b3604c1e05`.

Original lines 94-105:
```text
94: - **RULE-12 Reviews stop.** At most five review laps per document, brief set or change by
95:   default. From the third lap, a lap checks only the earlier findings and the fix's diff.
96:   Only a finding that would change behavior blocks. Every open minor finding is fixed
97:   before approval or merge, and the checks run again. While laps remain, a fix also gets
98:   another lap, a fix of minor findings or minor checker notes included, because fixing a
99:   minor finding can introduce a major one. Laps stop when every finding is resolved or
100:   accepted and no follow-up lap is due; unused laps are not a target. After the lap limit,
101:   minor fixes get the checks without another lap, and the record and any approval question
102:   covering them say they were not re-reviewed. A minor finding is left unfixed only by the
103:   user's recorded decision. A blocking finding still open after the last lap comes to the
104:   user as one plain question: accept it as is, apply a proposed fix, or run one more lap.
105:   This limit and RULE-11's are settings the user can change.
```

## docs/supporting/codex-usage-feedback/contracts.md
SHA256: `9acaf2a3cbf57c5507374f5aca01012c87588c8ac9c91522f29869ba87573d9a`.

Original lines 270-322:
```text
270: and required reduction. No completed lap/false reviewer verdict is recorded. Deduplication
271: stores one full canonical text plus aliases; omitted unique evidence cannot be replaced
272: by a hash or reference that the tool-free reviewer cannot open. The preplanned subjects
273: and their timing/budgets are in `review-subjects.md`. A later split requires a recorded
274: user decision naming parent, children, each starting lap, allocated remaining quota and
275: every carried finding ID's single owning child. Resolved/accepted history is preserved.
276: Children plus their cross-part subject share the parent's remaining completed-lap budget;
277: their allocations cannot sum above it without explicit additional-lap authorization.
278: Cross-part review is a RULE-12 `change` for code, `document` for document splits and
279: `brief set` for brief-set splits, with its allocation recorded before dispatch. It checks integration
280: of the parts and cannot erase another child's open finding. Invalid or exhausted
281: allocations block dispatch; regression tests cover split after lap 2 and no orphaned IDs.
282: P2 adds a shared committed split declaration linked to the user decision: parent subject,
283: completed parent laps, each child/cross-part subject type, starting lap, allocated quota
284: and owned finding IDs. Common admission and `cmd_review` validate it before dispatch or
285: recording; the Codex wrapper still calls the common command. Both editions use that check.
286: `_reviews` reports last effective lap = starting_lap + completed_child_laps - 1, alongside
287: completed_child_laps, allocation, child_remaining and shared_parent_remaining; an unstarted
288: child has no last lap. Unsplit legacy subjects keep their existing output. Counting
289: completed siblings consumes the shared parent budget even if a local filename starts at
290: lap 3. The shared stage procedure uses these budget fields, never directory length alone.
291: A declared parent reports `status: split`, shared_parent_remaining, all child/cross-part
292: statuses and a derived aggregate_verdict plus gate_complete. Preserve its historical
293: laps/verdict unchanged as history, not as the current stage gate. Required child and
294: cross-part reviews must each finish under RULE-12: every finding settled and no follow-up
295: due. Settled means reviewer-resolved, explicitly accepted, or fixed with passing required
296: checks after the child's quota or shared remainder is exhausted. A blocking finding uses
297: that last path only after the user's recorded apply-fix choice. A checked fix while both
298: budgets permit another lap still requires that lap; checker success cannot replace it.
299: For each exhausted-budget fix, child and parent status report its ID, fix commit, check
300: evidence and `not re-reviewed: lap limit reached`; retain that disclosure in the outcome
301: and any approval question. Do not label such a fix reviewer-resolved or accepted, alter
302: the reviewer's verdict, or waive any still-required child/cross-part review. An explicitly
303: authorized extra lap makes its follow-up due again until completed. Only when every
304: required review has finished is gate_complete true and aggregate_verdict ready; accepted
305: findings retain their decisions and original reviewer verdicts. Missing,
306: unstarted, blocked or follow-up-due reviews keep gate_complete false and aggregate_verdict
307: not ready; otherwise unaccepted minor findings yield ready with edits and a false gate.
308: The stage gate consumes this aggregate, including cross-part completion; it cannot pass
309: on one ready child or remain blocked solely by the parent's pre-split verdict. Once a
310: split is declared, common admission and `cmd_review` refuse any new parent lap at both
311: dispatch and recording, so only declared allocations consume the shared remainder.
312: Common tests cover brief-set splitting after lap 2, correct child/parent status, an
313: unstarted cross-part review, aggregate completion after all required reviews settle,
314: accepted findings/follow-up rules, direct-parent dispatch/record refusal and refusal
315: beyond either the child quota or shared remainder. Exhausted-quota/shared-remainder cases
316: complete after checked minor fixes (or blocking fixes with the recorded apply-fix choice),
317: report not-re-reviewed coverage and preserve verdicts; missing checks/decisions or required
318: cross-part reviews still block, and a newly authorized follow-up must complete.
319:
320: ## C4 — Sites ownership and data
321:
322: Host sidecar adds closed `presentation` settings: progress `native|sites` (default native)
```
