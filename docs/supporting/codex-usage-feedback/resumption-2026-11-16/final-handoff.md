---
type: handoff
summary: P7 engineering handoff for product bfcac2d7; current offline evidence, completed paired code-review dispositions and remaining qualification/acceptance gates.
status: R7-pending-as-of-document-freeze
---

# Usage-feedback engineering handoff — 2026-11-16

This is the Codex-authored P7 delivery record for the approved [plan](../plan.md).
It records implemented behavior, tested scope and unresolved limits; it is not release or owner acceptance.
Both RC code-review dispositions are complete. R7 remains pending as of this document freeze; its later outcome belongs in companion records. RC3 aggregate qualification/settlement remains incomplete.

Product commit: `bfcac2d762d6afd8187abe6e2d75c15505a0a9b2`.
Portable Codex package: **96 files**, hash `2f0e3775509598cb1039a2cd690a6fce84945d8850654a3e156f0f2a7397fae9`.
Current checks: **576 tests passed** in separate processes: common 149, Claude 137, Codex 290.
Those suite results are reused from [current validation](../reviews/rc-integration/codex-lap-1/validation.json); writing this handoff did not rerun them.
The fresh source-denied package smoke below is additional current offline evidence.
The cancelled native campaign remains unrun; no replacement campaign is proposed.

## Delivered behavior and source

- Structured question choices preserve raw wording, correlate answers and reject stale, conditional or replayed approval.
- Qualified review budgets account for complete packets, required context, framing, failed attempts and original split quotas.
- Project deliverables have immutable IDs, resolved scope paths, journaled starts and legacy layout compatibility without moving historical records.
- Codex controllers, grants, reviews, decisions, markers and new usage records bind deliverable scope.
- Claude-owned adapters preserve scoped recording, host boundaries and legacy/nested takeover behavior.
- Reviewer interoperability carries findings across foreign laps, replaces incompatible continuation and serializes recording.
- Optional presentation keeps native/local fallback; selected local designs and exports are hashed and immutable.
- Standard SVG namespace exports and actual nested visual-record brief prefixes have focused regressions.
- Hosted Sites stays disabled; no deployment or access-control guarantee was demonstrated.

Exact source entry points and interfaces:

| Area | Source paths |
|---|---|
| Context and lifecycle | [amc_context.py](../../../../common/scripts/amc_context.py), [amc_check.py](../../../../common/scripts/amc_check.py) |
| Effective review disposition | [amc_readiness.py](../../../../common/scripts/amc_readiness.py), [policy adoption](../../review-policy.md) |
| Decisions and controller | [amc_questions.py](../../../../codex/scripts/amc_questions.py), [amc_run.py](../../../../codex/scripts/amc_run.py), [amc_pbbm.py](../../../../codex/scripts/amc_pbbm.py) |
| Host, settings and transitions | [amc_host.py](../../../../codex/scripts/amc_host.py), [amc_state.py](../../../../codex/scripts/amc_state.py), [amc_manage.py](../../../../codex/scripts/amc_manage.py) |
| Review admission and interoperability | [amc_review.py](../../../../codex/scripts/amc_review.py), [amc_review_session.py](../../../../codex/scripts/amc_review_session.py), [amc_review_budget.py](../../../../codex/scripts/amc_review_budget.py) |
| Claude-owned recording and boundary | [amc_codex_review.py](../../../../claude/scripts/amc_codex_review.py), [amc_host.py](../../../../claude/scripts/amc_host.py) |
| Presentation and portable design | [amc_sites.py](../../../../codex/scripts/amc_sites.py), [amc_assets.py](../../../../codex/scripts/amc_assets.py), [visual guidance](../../../../codex/reference/visuals.md) |
| Packaging and usage | [amc_package.py](../../../../codex/scripts/amc_package.py), [amc_usage.py](../../../../codex/scripts/amc_usage.py) |

These links identify source, not permission to install, migrate or publish it.
The [Codex README](../../../../codex/README.md) is unchanged P7 dependency text, not newly authored adoption instructions.

## Current offline validation

[Validation V576](../reviews/rc-integration/codex-lap-1/validation.json) binds product and suite commands/log hashes; the package receipt below binds the copied-package identity.
Focused regressions first failed on old source, then passed for the R4 chain and R6 SVG/visual-scope corrections.
The current package was freshly built outside the source checkout; every copied file hash matched its manifest.
The existing [package smoke](../resumption-2026-11-15/package-smoke.py) ran **once**, with source reads denied by its audit hook.
It passed bundled imports, two consecutive deliverables, history preservation, static export and clean-fixture assertions.
[Current package receipt](../reviews/rc-integration/codex-lap-1/package-validation.json) records exact commands, source/script hashes, outcome and log hashes.
The retained bundle is scratch under `~/Projects/amc-probes/`, not an installation.
Fixture-local Git writes were authorized; no AMC checkout Git mutation occurred in that smoke.

The [eight RC3 offline probes](../reviewer-continuity/rc3/offline-validation.json) retain their older source/package binding.
They cover real host wrappers with scripted providers, recording orders, cross-process locks, replacement and packaged recovery.
They are not a current native cross-host qualification receipt.
Current tests include real CLI takeover commands in both directions and both legacy/nested layouts.
Mocks, direct-hook assertions, scripted servers and real commands remain distinguishable in their test bodies.

## Review disposition index

Counts below retain each subject's recorded allocation; unused laps are not automatic work.
Effective readiness is attributed orchestrator triage, not a rewrite of raw reviewer history or individual owner acceptance.

| Subject | Recorded count | Current disposition and exact record |
|---|---:|---|
| R0 capability/profile | 11/11 | Latest ready; [ledger](../reviews/r0-ledger.json). Historical bindings do not qualify this product. |
| R1 selectable questions | 4/5 | Independently ready; [P1 closeout](../p1/review-closeout.md). |
| RF1 plan / code | 2/5; 3/5 | Ready; [plan ledger](../reviews/rf-plan-ledger.json), [code ledger](../reviews/rf-code-ledger.json). |
| R2-A / R2-B / R2-I | 3/3 each; parent 9/9 | Aggregate settled; [validation](../p2/r2-aggregate-validation.json). R2-B disclosure below remains controlling. |
| RC-plan / RC-code | 4/5; 3/5 | Ready at their recorded sources; [plan ledger](../reviews/rc-plan-ledger.json), [RC1 validation](../reviewer-continuity/rc1-review-validation.json). |
| RC2 plan / code | 7/15; code 4/5 | Code children: transport 2/2, host 1/2, docs 1/1; effective settlement, [RC2 validation](../../claude-reviewer-continuity/rc2-review-validation.json). |
| R3 | 2/5 | Raw/effective ready; five findings policy-deferred; [closeout](../reviews/r3-lap-2/closeout.json), [triage](../reviews/r3-lap-2/triage.md). |
| R4 | 2/5 | Raw/effective ready; L1-2/L1-5 resolved, four findings deferred; [closeout](../reviews/r4-lap-2/closeout.json), [triage](../reviews/r4-lap-2/triage.md). |
| R5 / P5 | 1 completed | Raw **not ready** retained; owning-vendor H3 correction satisfies the component dependency, [disposition](r5-dependency-disposition.json). No new R5 verdict was invented. |
| R6 | 2/5 | Raw/effective ready; source/export fixes resolved and six findings deferred; [closeout](../reviews/r6-lap-2/closeout.json), [triage](../reviews/r6-lap-2/triage.md). |
| RI/Claude | 1/5 | Raw/effective ready; four MINOR findings deferred; [closeout](../reviews/ri/claude-lap-1/closeout.json), [triage](../reviews/ri/claude-lap-1/triage.md). |
| RI/Codex | 1/5 | Raw **not ready**, effective ready after two MINOR deferrals; [closeout](../reviews/ri/codex-lap-1/closeout.json), [triage](../reviews/ri/codex-lap-1/triage.md). |
| RC-integration/codex | 2/5 | Raw/effective **ready** at lap 2; L1-1/2/3 resolved, four MINOR findings deferred; [closeout](../reviews/rc-integration/codex-lap-2/closeout.json), [triage](../reviews/rc-integration/codex-lap-2/triage.md). Raw lap-1 not-ready history remains. |
| RC-integration/claude | 1/5 | Raw **not ready**, effective ready; two findings deferred, [closeout](../reviews/rc-integration/claude-lap-1/closeout.json), [triage](../reviews/rc-integration/claude-lap-1/triage.md). |
| R7/codex / Claude reviewer of this document | 0/5 | Pending original document review after final facts are frozen. |

R2-B's final L3-1 correction was checked but **NOT RE-REVIEWED: LAP LIMIT REACHED**.
Its original ready-with-edits verdict remains; no retrospective reviewer resolution or acceptance is claimed.
[Aggregate P2 evidence](../p2/r2-aggregate-validation.json) and the [R2-B closeout](../p2/r2-b-review-closeout.md) preserve that boundary.
R5's original blocker was Codex-owned H3, corrected at `bad2b294`; unchanged Claude acceptance tests pass in V576.
The [R5 dependency disposition](r5-dependency-disposition.json) reuses actual R4 readiness without relabelling raw R5 history.
RI/Codex L1-1 retains its raw BLOCKING severity; the bounded investigation supports an attributed MINOR deferral.
[Paired RI aggregate](../reviews/ri/closeout.json) settles both effective verdicts at product `17ccc3aa`; it does not certify the later RC repair bytes.
R3, R4 and R6 verdicts likewise retain their exact earlier product/document bindings; the RC follow-up reviews the new integration repairs.

## Six signed corrections and their review bindings

These six corrections landed in three signed product commits. R6, R4 and RC follow-ups independently resolved their respective findings; their scopes remain bounded below.

| Correction | Commit, narrow scope and original review |
|---|---|
| SVG namespace | `068d66b7da4c974198de261a55d45622ab34e7ab`: `codex/scripts/amc_sites.py`, `codex/tests/test_sites.py`; R6 L1-1, original product `9ff7fe2a`. Exact standard SVG namespace exemption; conservative external-resource refusal remains. |
| Scoped visual records | Same `068d66b7`: `codex/reference/visuals.md`, `codex/reference/host-codex.md`, `codex/tests/test_iteration.py`; R6 L1-2 = R4 L1-5, one fix. Actual nested finish/diff regression. |
| Prior delivery chain | `17ccc3aab2843079b5e21b30562746b77a804284`: `codex/scripts/amc_host.py`, `codex/tests/test_deliverables.py`; R4 L1-2, original product `9ff7fe2a`. Complete marker and saved origin pin settle closed prior chains; unknown origins fail closed. |
| Preferred fallback evidence | `bfcac2d762d6afd8187abe6e2d75c15505a0a9b2`: `codex/scripts/amc_review.py`; RC/Codex L1-1, original product `17ccc3aa`. Preserve original prepared prompt/evidence and failed-preferred execution context. |
| Foreign deleted input | Same `bfcac2d7`: `codex/scripts/amc_review_session.py` and provenance in `amc_review.py`; RC/Codex L1-2. Attributed prior source/revision/hash tombstones preserve foreign missing-file evidence. |
| Legacy sidecar baseline | Same `bfcac2d7`: `common/scripts/amc_check.py`; RC/Codex L1-3. Missing legacy sidecar permits only baseline/null predecessor; sibling session/turn replay checks remain. |

RC regressions are in `codex/tests/test_review_sessions.py` and `common/tests/test_common_layer.py`.
[Focused validation](../reviews/rc-integration/codex-lap-1/repair-validation.json) records 39 passing cases.
[Validation explanation](../reviews/rc-integration/codex-lap-1/repair-validation.md) preserves the first new assertion failure and correction: no original assertion was weakened.
A direct Session after own fresh fallback lacked a retained before-image; its expected deletion wording was unsupported.
A possible qualified continuation after own standalone deletion remains untested/out of scope, not a demonstrated new regression.
[RC lap-1 raw findings](../reviews/rc-integration/codex-lap-1/reply.json) remain unchanged.
RC follow-up reviewed document source `a0ed4af3c1e0ac7ed61429fa7b3acabeaa2a3aa5`, product `bfcac2d7`, independently resolving all three required RC fixes.
R6 follow-up reviewed document source `7c1045e84cc2966a4a57bc0c18f7da177d68bd54`, product `068d66b7`; R4 follow-up reviewed `0572538a3bd5e75360882039c60c791b785e32a3`, product `17ccc3aa`.
Their closeouts preserve these exact bindings; neither reviewed the newer RC bytes.

## Acceptance evidence — A1–A22

The original [acceptance matrix](../risks-and-validation.md) remains authoritative; this table does not narrow it.
“Automated” identifies named tested scope, not native-host or owner acceptance. “Partial” means the whole criterion is not established.
Anchors: **Q** [question tests](../../../../codex/tests/test_questions.py); **B** [budget tests](../../../../codex/tests/test_review_budget.py).
**D** [common lifecycle tests](../../../../common/tests/test_deliverables.py), [Codex deliverable tests](../../../../codex/tests/test_deliverables.py).
**T** [real takeover tests](../../../../claude/tests/test_takeover.py); **S** [Sites tests](../../../../codex/tests/test_sites.py).
**P1/P2** are the historical component records above; all current named test files ran in V576.

| ID | Factual evidence and remaining limit |
|---|---|
| A1 | **Partial.** P1/Q prove label, terminal number, alias, Unicode/raw-answer mapping and a historical native schema round trip; physical host UI clicks and owner demonstration remain unverified. |
| A2 | **Automated passed.** Q conditional/conflicting-ID, stale-scope, replay, missing/multiple-answer and permission-replay cases pass; no new current native campaign is claimed. |
| A3 | **Partial.** Synthetic permission adapters preserve cancel/denial and request scope; actual current host permission interaction was not separately demonstrated. |
| A4 | **Automated passed.** B's sub-four-megabyte hash-packet regression refuses before qualification/provider calls; this is not an owner demonstration. |
| A5 | **Partial.** B counts escaping/schema/overhead and rejects stale bindings with exact resume behavior. Historical native receipts keep their bindings; current-product qualification remains unverified. |
| A6 | **Automated/packet proof passed.** B dedup/unique-body checks, P2 failed-attempt accounting and current lossless packet coverage pass; fit applies to exact frozen bytes, not every future packet. |
| A7 | **Partial.** D prove repeated scoped starts and a scripted B PBBM/fresh-thread/one-wave-renew cycle. No complete real-native A-to-B-to-C or owner campaign is established. |
| A8 | **Partial.** D/runtime cases cover no-index inspection, legacy pointer/history preservation and nested starts. Full current native legacy draft/revision/mid-wave campaigns remain unrun; R4's unpinned legacy-chain edge is deferred. |
| A9 | **Partial.** Malformed-index, escape, stale-context and interrupted-file refusals pass. RI's open-journal/later-commit recovery gap prevents a blanket interruption-recovery claim. |
| A10 | **Partial.** D prove grant/question/marker/ledger isolation. RI identifies an incomplete unrecorded Codex-result boundary; the full native result/takeover matrix is not proven. |
| A11 | **Partial.** T execute both clear takeover directions, legacy/nested source-root refusals and preservation/retry. H3 is settled; generated-guidance loss, inactive diagnostics and nested Codex pending-intent coverage remain deferred. |
| A12 | **Automated local behavior passed.** S prove closed settings, committed projection/revision and optional-presentation failure fallback; successful hosting remains unverified. |
| A13 | **Partial.** S cover stale/out-of-order relay identities and generic sensitive-question payloads. No hosted creation/update interruption trial or hosted leak-freedom guarantee exists. |
| A14 | **Partial/local export passed.** S prove selection hashes, portability, non-overwrite and standard SVG acceptance. Actual Site/version binding and later hosted-edit immutability remain unverified; conservative reference limits remain. |
| A15 | **Partial; current standalone smoke passed.** The exact current package resolves context, starts two deliveries and exports with checkout reads denied. V576 also covers cache layout; “all named actions/paths” is broader than these assertions. |
| A16 | **Partial.** D prove exact withdrawals, unapplied-input handling and corrected pinned-chain boundaries. Unrecorded-result guarding and the full nested Codex pending-intent matrix remain incomplete; results are not withdrawable intent. |
| A17 | **Partial.** Controller/D cases cover retained revisions, differing ideas and nested routing. Exhaustive real-host equality of every C1 skills/terminal/PBBM cell is unproven; paused/withdrawn state limitations remain. |
| A18 | **Partial.** Journal/resume/abandon/reserved-ID and modified-file preservation assertions pass. Recovery answer/action binding and RI's later-commit journal gap remain; no blanket manual-repair route is proven. |
| A19 | **Historical component evidence passed; current native criterion partial.** P0/P2 representative packet, in-flight and split-resume evidence retains exact sources/profiles. It does not qualify the newer product. |
| A20 | **Recorded P2 gate settled with disclosure.** Original splits/quotas total 9/9 and current split checks pass; the exhausted-lap R2-B correction remains checked/not re-reviewed, with unchanged verdict/finding ownership. |
| A21 | **Automated passed in named scope.** Q reject pre-index/null legacy scopes after indexing; D/Claude usage cases distinguish new IDs and legacy markers. Historical attribution and mixed-host usage reporting remain limited. |
| A22 | **Disabled-release/local branch passed.** S reject unqualified hosted settings; local/native/export stays available and binding preservation is offline tested. HOSTED_QUALIFIED remains false; hosted branch/access guarantees remain unverified. |

## Material limitations and recovery boundaries

- R3 retains misbound acceptance, recovery answer/action binding, reserved-path adoption, unborn-settings and glossary limitations in its actual triage.
- R4 retains interrupted controller bookkeeping, paused/withdrawn state, inactive-host diagnostics and the pre-P4 unpinned-chain edge.
- R5 retains unknown reviewer-attempt classification and the disclosed recovery-needed boundary limitation.
- R6 retains export-directory collision, redaction/coverage, namespace/reference and absent local pending-decision limits.
- RI retains journal stranding, unrecorded-result guarding, generated-guidance loss and nested pending-intent coverage gaps.
- RC3's older offline evidence retains mixed-host usage-reporting and historical server-request coverage limits.
- RC/Claude retains duplicate-result boundary blocking and unknown-state classification; [optional future handover](claude-review-handover.md) authorizes no implementation or new session.
- RC/Codex defers four MINOR findings: L1-4 interrupted cross-host continuation recovery; L2-1 incomplete retained-index legacy-baseline coverage; L2-2 existing qualified-own-standalone deletion coverage; L2-3 newly introduced defensive foreign-revision validation risk.
- L2-3 can pass malformed/hostile committed revision text to Git as an option, including an output-file option that writes after the clean-tree check. The later content hash prevents a false tombstone but not that filesystem side effect. No hostile-command probe or normal full-commit-ID regression was demonstrated; this new risk is not described as an old limitation.

The [RI/Codex investigation](../reviews/ri/codex-lap-1/investigation.json) confirms a normal standalone validated-unrecorded state and duplicate-admission opportunity.
Incomplete required delivery still blocks its next start; transfer back succeeds before a successor starts.
Result stranding was demonstrated only for an extra/post-completion result, not a complete ordinary required-review campaign.
No paid duplicate call, valid native import or repair of an already stranded result was fabricated.
The raw blocker remains; [parent triage](../reviews/ri/codex-lap-1/triage.md) records the bounded effective-MINOR rationale.
The different RI open-journal/later-commit gap has no proven blanket manual repair.
R4's separately investigated post-commit bookkeeping case has only its specifically verified backed-up private-state reconciliation.
Preserve private results, journals, decisions and committed delivery history; do not reset an index to force recording.

## Qualification, ownership and next action

[Native campaign status](p5-native/status.md): **declined and unrun**, not failed; historical receipts keep their source bindings.
Existing frozen fresh Claude/Codex review producers are separately qualified; that does not qualify this product.
Native continuation limitations, accepted-record guarantees and unknown activity channels retain their original meanings.
A code or document ready verdict does not establish current native qualification, hosted qualification, leak freedom or owner acceptance.
No isolated real-user question/large-packet/two-deliverable demonstration, project-p/project-t trial or artistic/UI acceptance is claimed.
Hosting, installation, live-project migration, merge, push, publication and version changes remain separately unauthorized.

This is one new **Codex-authored** P7 handoff, requiring **R7/codex** (Claude reviewer), lap 1/5.
There is no new Claude-authored P7 delivery text; unchanged historical Claude handbacks do not create an extra R7/claude call.
If new Claude-authored final text is later added, its exact delta needs its existing counterpart review allocation.
Do not review raw reviewer replies merely to create a review-of-review loop.

[Paired RC disposition](../reviews/rc-integration/paired-review-disposition.json) completes the original code-review gates only; current-product native qualification remains declined/unverified and RC3 aggregate settlement remains incomplete.
Next authorized action: parent freezes and dispatches the original R7/codex document review through the existing qualified Claude producer.
The R7 pending statement is an as-of-freeze fact; the later review result and attributed triage belong in outcome companions without rewriting the reviewed handoff.
The complete R7 document/evidence packet must fit the unchanged route/reserve; its document verdict cannot waive native qualification or settle RC3 aggregate readiness.
Record the actual result and any attributed triage; do not predict readiness or start another campaign to fill a disclosed limitation.
Owner acceptance and adoption/release decisions remain later, separate actions.
