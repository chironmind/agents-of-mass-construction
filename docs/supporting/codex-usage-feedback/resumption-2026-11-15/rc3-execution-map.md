---
type: supporting
summary: Bounded execution map for the already-approved RC3 cross-host qualification and integration; existing evidence, missing cases, review allocations and work paths.
---

# RC3 execution map

This records the next checklist under the approved reviewer-continuity plan; it
does not add a proposal, review round, product scope, allowance or authority.
Prepared while RC2 qualification is active. `8d0fbf55` is the signed pre-correction
RC2 candidate; root is coordinating its narrow N1 fixture correction. RC2 code
reviews have not started. Do not treat that candidate or this map as RC2 settlement.
Claude test details below were read at `8d0fbf55`, avoiding claims about its ongoing
working changes. No tests, native probes, reviewers or historical activity audit
were run for this map.

## Existing authority and entry

- `../reviewer-continuity/plan.md`, approved by
  `../reviewer-continuity/approval.json` (plan SHA-256
  `c11274f855a0c5a11d5e09f07aff25d8f73806918596b13854685e208e114cb3`),
  defines RC3, the bounded inventory, review subjects and entry gates.
- `../../claude-reviewer-continuity/astra-model-amendment/lap-7/candidate.md`,
  section 14, **RC3 needs**, adds the concrete cross-host cases and B1 audit.
  Its source hash is `b6ee785a30eded42e19deea71cc4096d6a8a89ddc37e005c05e70a71cebb737d`.
- Apply the adopted `docs/supporting/review-policy.md` to findings and effective
  readiness. Preserve raw verdicts. Release blockers and regressions require
  attention; nonblocking findings are recorded for later rather than creating an
  automatic fix/re-review loop.

Start executable RC3 work after RC1 and RC2 settle together on one branch. Pin that
actual source, including any authorized changes root has landed by then. P3–P7
remain behind RC3. For each integration subject, the original plan requires the
complete first-review estimate and full-cycle forecast before coding, exact
complete serialization before dispatch, and remeasurement before a repair.
These are deterministic entry measurements, **not another sizing-review cycle**.
Retain the 600,000-byte complete ceiling including 12,000 reserve; no truncation,
silent partition, larger limit or reset is implied. Run all three suites separately
before implementation review. Normal measured usage and RULE-3 fallback apply.

| Existing subject | Original allocation | Reviewer preference | Scope and current evidence |
|---|---:|---|---|
| RC-code (RC1) | 5; 3 completed, 2 unused | Independent RULE-3 reviewer | `rc1-review-validation.json` records ready; stop at ready, do not spend spare laps. |
| RC2-code | 5 total: transport 2, host 2, docs 1 | Existing frozen qualified work route | Still pending; RC3 does not borrow, reset or replace these laps. |
| RC-integration/codex | 5 completed laps maximum | Claude | Codex-authored integration bytes and relevant shared interfaces, other edition evidence and actual qualification. |
| RC-integration/claude | 5 completed laps maximum | Codex | Claude-authored integration bytes and corresponding shared-boundary evidence. |

No RC-integration records/ledgers were found in the two existing work review
folders. These are the **already-declared separate integration subjects**, not an
extra plan-review allocation or the original P3–P5 RI budget. Both verdicts are
required; keep author ownership and counts separate.

## Reuse before adding work

| Existing evidence | What it establishes and its limit |
|---|---|
| `reviewer-continuity/rc1-review-validation.json` | RC1 ready at review source `99b251fa`, tested source `20f9e976`, 3/5 laps. Its 430-test and native receipts are historical evidence, not results for a future RC3 candidate. |
| `reviewer-continuity/rc1-native-validation.json` | Codex-edition fresh Claude and fresh Codex routes plus Claude-provider continuation: baseline, process restart, complete fix delta, history/control/context checks, per-request accounting and canonical recording. Receipt package identity is `4dbbee7b…`; revalidate exact current CLI/package/profile/evidence bindings before reuse. A current-package mismatch is not repaired by renaming the old receipt. |
| Same native validation, `codex_continuity` | Native Codex resume cannot establish `dynamicTools`, `selectedCapabilityRoots` and `allowProviderModelFallback`; continuation is unavailable. RC3 does not implement or qualify Codex continuation. The Codex **edition's** qualified chain is its Claude-provider route. |
| `common/tests/test_common_layer.py::test_legacy_and_continued_chain_across_host_neutral_validation` | Legacy standalone metadata, baseline/continued validation, changed identity/provider/subject/turn/hash rejection. Handcrafted metadata; it does not run both host adapters. |
| `codex/tests/test_review_sessions.py::ProductionSession` | Existing production-function fixtures cover restart/deltas, deleted context, replacement segments, interruption/recovery, split isolation, idempotent usage and provider fallback/return. The native provider is mocked; reuse the tests rather than recreate them. Relevant exact cases: `test_restart_complete_delta_omitted_boundary_and_canonical_chain`, `test_known_terminal_failure_replaces_segment_without_consuming_a_lap`, `test_stopped_timeout_replaces_same_pending_lap_with_full_baseline`, `test_recovery_imports_native_completion_after_process_dies_before_reply_files`, `test_usage_is_per_result_once_including_failed_and_accepted_import`, `test_usage_fallback_and_return_keep_latest_findings_and_all_boundaries`. |
| `claude/tests/test_codex_review.py::Compatibility.test_mixed_subjects_and_continued_metadata` | At `8d0fbf55`: a legacy prior lap followed by Claude-host fresh recording; a handcrafted chain followed by Claude-host recording; invalid continuation after a standalone lap; missing-sidecar refusal. Useful partial coverage, not native cross-host qualification or a Codex-host legacy fallback test. |
| Same Claude test file, `Lock`, `Recovery`, `Recording`, `Activity` | Same-host contention; import/running/replacement recovery; interruption at recording writes; tool-item/server-request and final-history rejection. Reuse once RC2's final correction and N1–N7 have settled. Do not copy Claude code into Codex. |
| `claude/tests/test_usage.py::IsolatedAttribution.test_mixed_legacy_and_isolated_threads`; Codex session usage test above | Each edition has isolated/legacy or per-result deduplication coverage. Neither proves both usage readers see one mixed-host subject without loss or duplication. |
| `codex/tests/test_shared_runtime.py::Bundle.test_cache_layout_is_self_contained_and_transition_uses_explicit_target`; `test_host_layer.py::test_runtime_root_paths_resolve_in_both_package_layouts` | Built-cache imports and explicit transition targets, plus path allowlists. The existing cache test imports review code but does not execute RC3's mixed review/continuation sequence without source checkout access. |
| RC2 `resumption-2026-11-15/implementation-validation.json` | 483 tests at the signed pre-correction hashes plus plugin checks. Reuse as baseline provenance, then use root's final correction/qualification validation for the settled RC2 source. `rc2-native-qualification.json` and `rc3-handoff.md` remain required actual deliverables. |

Read-only comparison found the RC1 recorded `amc_preflight.py`, `amc_review.py`,
`amc_review_codex.py`, `amc_usage.py` and `test_review_sessions.py` bytes unchanged.
`amc_review_session.py` has the later approved readiness-status addition; its
transport logic is unchanged in the inspected diff. Common/package identity has
changed since RC1. Preserve old reviews and receipts; distinguish current binding
validation from historical coverage instead of rerunning unchanged reviews.

## Concrete remaining cross-host cases

Use isolated synthetic projects and the real common CLI with each edition's host
root; no live-project migration. Reuse current fake transports for deterministic
failure cases. Native evidence is required for the routes actually claimed, under
their own exact binding. Do not use mocked success as native qualification.

| Case | Concrete completion evidence | Existing starting point / owner |
|---|---|---|
| Both orders | In one subject, record a Claude-edition fresh lap and a Codex-edition Claude-provider baseline/continued chain; repeat in reverse host order. Each runs through its actual common `review --host …` registration. Prove carried findings, subject/lap sequence, metadata pairs and no duplicate result. | Common chain test + Claude Compatibility + Codex ProductionSession. Both vendors author their own host-side extensions. |
| Foreign lap breaks continuation | Establish a Codex-edition chain, record the next lap through the Claude edition, then return to Codex. Reject a forged `continued` record across that intervening lap; the real next dispatch uses a full `baseline`, with latest findings and all previously delivered context, and unchanged remaining lap budget. | Codex provider-fallback test covers a same-edition switch, not this real foreign-host path. Codex-owned reader/session work. |
| Legacy missing sidecar | Create a valid legacy standalone prior review without `.meta.json`, preserve it unchanged, then exercise both hosts' next fresh review. Diagnose continuation unavailable; a qualified fresh review must remain possible without spending a lap merely on refusal. Do not invent or backfill verified legacy provenance. | Codex `Session.packet()` currently calls `verify_lap()` and then reads the prior sidecar unconditionally; this is a concrete missing compatibility case. Claude's existing test proves refusal of invalid continuation only. |
| Claude sidecar read by Codex | Feed an actual Claude-edition recorded lap/sidecar into Codex's previous-lap verification and next-baseline evidence path. Distinguish legitimate host-specific metadata from tampering; test changed sidecar, record hash and subject rejection. | `codex/scripts/amc_review.py::verify_lap`, `amc_review_session.py::packet`; current tests largely use Codex-native or handcrafted sidecars. |
| Cross-host lock and recovery | Hold `<git common dir>/amc-review-dispatch.lock` in one edition and attempt dispatch/qualification/recording in the other; repeat both directions. Refuse before send/write. After owned interruption/recovery, prove exactly one completed lap/sidecar and no accidental resend. | Both editions already name this same lock, but same pathname and same-host tests are not cross-process, cross-host evidence. |
| Mixed usage | Use actual accepted, interrupted and qualification session identities from the mixed fixtures; run each host's usage reader twice and again after recovery. Accepted work, native turns and interrupted/qualification work retain their defined categories and are counted once. | Existing per-host usage tests and RC2 N7. Codex must read Claude-edition isolated attempts/sidecars correctly. |
| Packaged behavior | Build the settled Codex package, copy it and synthetic evidence into an environment without the source checkout on import/search paths, and execute the relevant review/session/recovery paths. Assert all loaded AMC modules stay inside the package. Revalidate the package's actual receipt binding; retain unavailable Codex continuation and qualified fresh fallback. | Existing Bundle test supplies the packaging/import checks. Build entry point is `python3 -I -B codex/scripts/amc_package.py --out <isolated-package>`. No installation is needed. |
| B1 declaration/activity | Complete the bounded observation and historical coverage ledger below. State the observed isolation guarantee; declarations are not containment proof and are not by themselves invocation evidence. | Codex-owned; reuse the saved single-lap audit and existing adapter event filters. |

Extend existing approved tests first: `codex/tests/test_review_sessions.py`,
`test_shared_runtime.py`, `test_review_policy.py`, `test_evidence.py`,
`common/tests/test_common_layer.py` / `test_amc_check.py`, with Claude-owned
counterparts in its already-approved files. Product corrections, if demonstrated
necessary, stay within the original approved inventory and vendor ownership.
This table is a coverage map, not a finding that every listed boundary is broken.

## B1: finite observation and retained-lap audit

1. Reuse `docs/supporting/claude-reviewer-continuity/native-entry-amendment/saved-route-tool-audit.json`:
   it binds RC2-plan lap 3 and its native-history hash, records 10 declared tools
   and no observed invocation. It corroborates B1 for that saved Sol/xhigh review;
   it does not certify all other laps or the next package binding.
2. At the settled Codex-edition fresh-route binding, make the finite, synthetic
   declaration observation required by RC3 using its real controls. Record CLI,
   model/effort, source/package/profile binding, environment/isolation metadata,
   declaration names and hashes, and activity counts. Do not provoke tool use or
   claim a sample proves that offered tools are inert or absent. RC2's option B
   guarantee is an **accepted-record guarantee**, not proof that the thread lacked
   access or tools before rejection.
3. Enumerate retained fresh-Codex laps from canonical metadata/ledgers and their
   exact execution manifests/native session IDs. The current starting inventory is
   13 Codex review metadata records under `claude-reviewer-continuity/reviews/`
   (RC2-plan 1–7; sizing-plan 1–6), plus 16 under `codex-usage-feedback/reviews/`
   (RF-plan 1–2, RF-code 1–3, R0 8–11, R1 1–4, R2-A 1–3). Add subsequent RC2-code
   laps and any retained product-fixture laps of that same route. Reconcile the
   final inventory against ledgers; the count above is a starting index, not a
   completed or exhaustive activity audit.
4. Inspect the exact bound `codex.events.jsonl`, execution metadata and retained
   native rollout for each covered thread. Check every retained turn, including
   acknowledgements, for an item other than `userMessage`, `agentMessage` or
   `reasoning`; any tool-call record; and any server request, refused or answered.
   Bind the observations to file hashes and record availability per evidence
   channel. `observed_tool_items: []` in a metadata summary alone is insufficient.
   In particular, `amc_rpc.AppServer.pump()` routes server requests separately from
   notification `event_handler`; an empty notification log is not proof that no
   server request occurred. Use retained evidence where it exists; mark an
   unavailable/ambiguous channel unknown rather than filling that gap with a claim.
5. Keep reasoning opaque. An audit extractor may read only record/event type,
   method, item type, declaration name, session/turn IDs and status/control fields.
   Skip reasoning records and reasoning delta/summary payloads without printing or
   dereferencing their text/content/encrypted content. Hash opaque raw files/rows
   for provenance. Do not dump raw streams or request argument/result bodies into
   model context. Publish only the structural facts and evidence hashes needed to
   support the activity conclusion.
6. Actual attempted/executed activity reopens the affected verdict beside the
   preserved historical record. Declarations alone do not. Missing retained events
   or rollout is **unknown**, for the owner; it neither reopens nor clears that
   verdict. Do not rewrite RC1 receipts, past reviews or validations. No blanket
   rerun of historical reviews follows from missing evidence.

## Next checklist and record locations

1. Finish RC2's actual correction, N1–N7, code reviews and effective-readiness
   settlement. Obtain Claude's promised `docs/supporting/claude-reviewer-continuity/rc3-handoff.md`.
2. Pin the settled joint source. Reuse verified receipts where their bindings still
   match; record precisely which current bindings need native qualification. Build
   the complete first-packet estimate/full-cycle forecast for each already-defined
   integration subject. Do not restart the stopped RC2 sizing review.
3. Add only missing cross-host cases, then run the three suites separately. Exercise
   finite native cases for supported routes and the B1 observation/audit; retain
   all failures and unknowns. Codex continuation remains unavailable in both editions.
4. Assemble complete subject-specific actual evidence, measure it, and obtain the
   two original RC-integration verdicts under their separate five-lap ceilings.
   Triage using the adopted readiness policy. Do not build a work-record continuation
   bridge: formal work reviews keep the existing qualified fresh route.
5. Commit the integration validation, original verdicts, attributed dispositions
   and known issues. Only then release the existing RC-before-P3 gate. Local
   engineering completion does not imply installation, push, merge, publication,
   live-project migration or owner acceptance.

Candidate durable Codex work paths, within the plan's existing record location:
`docs/supporting/codex-usage-feedback/reviewer-continuity/rc3/entry.json`,
`case-matrix.json`, `native-declaration-observation.json`, `activity-audit.json`,
`package-validation.json`, `integration-validation.json`, and per-subject packet/
review records retaining the canonical `RC-integration/codex` and
`RC-integration/claude` identities. They are proposed filenames for existing work,
not new subjects or allocations. Claude writes its own handoff/evidence folder;
Codex does not edit Claude product files. Private fixtures/logs belong under the
existing ignored `docs/supporting/codex-usage-feedback/dump/` work area, with native
reviewer directories outside Git checkouts. Do not read or alter unrelated
`docs/supporting/claude-usage-feedback/`.
