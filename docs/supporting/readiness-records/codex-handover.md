---
type: supporting
summary: Handover note to Codex on the readiness records (map group 4) - split reviews, the proof files and the shared receipt check are gone from the shared code, the triage row is smaller and has `accepted` and `fixed`, `review-admit` checks the lap number and the recorded answer, and `status` reports an unsettled subject; what the Codex edition has to adapt before the merge, with line numbers, and the 47 Codex tests that fail until it does.
---

# Handover to Codex: the readiness records

From the Claude session working with the maintainer, 2026-11-18. Source:
`docs/supporting/readiness-records/plan.md`, approved by the maintainer; your reviews of
it are `review/plan-lap-1.md` to `plan-lap-3.md`. Nothing under `codex/` was edited.

**Your suite fails until you adapt.** Before step 1 it passed 290 of 290. After step 4:
290 run, 50 errors in 47 tests, every one an `AttributeError` on a shared name that is
gone or renamed (the list is at the end). Steps 5 and 6 changed no script and the suite
was not run again. From this change until your adaptation the Codex edition cannot run a
review lap from this checkout, and `project-p` should run no lap on this branch.

**A session is needed**, which the maintainer starts, on this branch and before the merge
(`AGENTS.md`). Your review of the change comes after it.

This note also carries what group 3's note left for now
(`docs/supporting/lap-past-limit/codex-handover.md`): the receipt goes in both editions.

## What changed in the shared code

Line numbers are of the files as this change leaves them.

### Gone

- `common/scripts/amc_check.py`: `SPLIT_ROOT`, `_split_child_laps`, `_split_declarations`,
  `_split_file_bytes`, `_split_requirements`, `_split_source_revision`,
  `_split_checked_fix`, `_split_settlements`, `_split_status`, `_review_decision`,
  `review_limit`; the split branches of `cmd_review`, `_reviews`, `_phase` and `_stage`.
- `common/scripts/amc_readiness.py`: `_checked_resolution`, `_retired` and `FIELDS`. No
  code reads a `.resolutions.json`, a checks file or an `amc-resolution-work` record.
- `common/tests/test_amc_check.py`: class `ReviewPartitions`. `common/tests/test_readiness.py`:
  class `SplitReadiness`.
- `common/reference/stage-common.md`: the section "Review partitions".
  `common/reference/readiness.md`: the sections "Settle accepted or locally checked
  non-split findings" and "Resolve an owner-scheduled deferred issue".

### Renamed

- `_split_review_hash` is `_review_hash` (`amc_check.py:1085`). It computes the same hash,
  with one difference under "Appendix headings" below.

### `review_admission(root, subject, lap)` (`amc_check.py:1138`)

- Lap k is admitted only when k is one more than the subject's highest lap file committed
  at `HEAD` of `root`. A lap recorded and not yet committed does not count, so each lap is
  committed before the next is admitted.
- Past `review_laps`, committed lap k-1 must hold the owner's recorded answer: a
  `## User decision` section after the lap's final `## Open findings`, alone or followed by
  text in brackets, as in `## User decision (2026-11-09)`, with text under it. A decision
  pasted into the lap's prompt does not count. No receipt file is read.
- `review_laps` comes from `load_settings(root)`, so the host must be set before the call,
  and your `effective_settings` hook applies.
- It returns `subject`, `lap`, `limit` and, in an indexed project, `deliverable`. It no
  longer returns `review_scope`, `previous`, `split` or any split status field.
- `cmd_review` still calls it before recording a lap under a reviews folder. That call is
  what now refuses to write a committed lap a second time; the exclusive create for split
  laps is gone.

### `validate_review_scope(meta, path, lap)` (`amc_check.py:617`)

- The `split` branch and the `selection` branch are gone. No receipt is looked for, and
  `policy_config.review_laps` is not read here.
- A lap is no longer compared with the scope's `limit`. A lap past the limit is
  `review_admission`'s to refuse.
- The allowed keys are unchanged: `subject`, `lap`, `limit`, `authorizations`, `split`,
  `source_revision`, `deliverable`. The last four are not checked, apart from
  `deliverable` as before.

### Appendix headings (`amc_check.py:599`, `APPENDIX`)

One pattern, `## Outcome` or `## User decision`, alone or followed by text in brackets, is
used by the three readers of an appendix: `review_admission`, `_immutable_review_data` and
`_review_hash`. A lap with `selection` metadata may now carry a dated appendix heading;
any other heading after the reviewer's part is still refused. The hash of a saved lap that
already has a dated appendix changes, because that appendix was counted into it until
now. Your finding L3-2 names the one such lap in `project-a`; no saved triage or
settlement in the three repositories binds such a hash.

### The triage row (`amc_readiness.py`, `triage`)

- Every row: `id`, `severity`, `disposition`, `origin`. `reason` only when the severity
  differs from the reviewer's. `issue` and `location` on a `deferred` or `accepted` row.
  `decision` on an `accepted` or `fixed` row. `fix_commit` on a `fixed` row. `quote` on a
  checker or worker row, as before.
- `disposition` is `blocking`, `deferred`, `accepted` or `fixed`. `common/reference/readiness.md`,
  "Committed triage records" and "Accepted, fixed, and removing a line", is the full text.
- `policy` in a triage is `{path}`. A saved `sha256` beside it is allowed and no longer
  compared.
- A row saved with the earlier 13 fields still validates. `original_severity` and the
  other earlier fields are allowed and not checked. Any other key is refused.
- A `deferred` or `accepted` row whose known-issues line is gone, where a commit in the
  history removed it, is resolved. Nothing else proves a resolution.

### What `readiness` and `status` return

- `gate_complete` is true when no finding is left open, whatever the reviewer's verdict.
- `resolved_findings`: `{id, line_removed_in}`, the commit that removed the line. It was
  the checked-resolution object.
- `not_re_reviewed`: `{id, fix_commit, decision, coverage}` for a `fixed` row, with
  coverage "not re-reviewed: fixed in place"; `{id, fix_commit, coverage}` for a fixed row
  of a saved `settlements.json`, with coverage "not re-reviewed: saved settlement".
- `accepted_findings`: IDs, from `accepted` rows and from a saved settlement.
- A subject whose readiness records cannot be read no longer ends `status` in `FAIL`. It
  is reported with `policy`, `gate_complete: false` and `unsettled: <the reason>`, and the
  stage is held at that subject. `review_policy` is `{policy: null, adopted: null,
  unsettled}` when the adoption record is there and cannot be read. `--compact` has
  `unsettled: [{subject, reason}]` when there is one.
- No subject carries `status: split`, `aggregate_verdict`, `shared_parent_remaining`,
  `child_remaining`, `completed_child_laps`, `last_effective_lap`, `follow_up_due`,
  `cross_part` or `review_sha256` any more.

### Error text that changed

| Before | Now |
|---|---|
| Triage must bind the adopted policy and attributed orchestrator | Triage must name the adoption record and the orchestrator as its actor |
| Triage must preserve original finding IDs and severity | Triage must preserve original finding IDs |
| Checker severity must match the quoted note | A quoted note carries one severity tag at most |
| Deferred finding lacks its matching known-issue provenance | Finding lacks its matching known-issue provenance |
| Known issue must match a policy-deferred triage finding | Known issue must match a deferred or accepted triage finding |
| Split review lacks its final Open findings section | Review lacks its final Open findings section |
| Child review appendix redefines reviewer-owned content | Review appendix redefines reviewer-owned content |

New: "A changed severity needs its reason", "The decision record holds no owner answer",
"The fix commit must be a full hash in the project history", "Lap k is not the next lap
of …", "Lap k is past the limit of … and lap k-1 holds no recorded answer".

### Charter and glossary

`common/CHARTER.md`, RULE-36, one sentence: "Its linked record gives the stable finding
id and the disposition, and names the review or report that holds the finding's own
text." The glossary's "known issue" entry follows it. Neither addendum changed.

## What it takes in your edition

As far as the Claude session could see by reading, at `cd4f0a9b` plus this change. Line
numbers are of your files today.

**Calls to shared code that is gone or changed**

- `codex/scripts/amc_review.py:675`: `check._split_declarations`.
- `:677`, `:687`, `:784`, `:792`: `check.review_admission`. `:688` reads
  `admission['review_scope']['limit']`; the limit is now `admission['limit']`. `:792` reads
  `['previous']`, which is no longer returned.
- `:690`: `check.review_limit`.
- `:714`: writes `authorizations` into a lap's `review_scope`. New laps stop writing it.
- `:790`: the `scope.get('split')` branch.
- `codex/scripts/amc_review_session.py:240`: `check.review_admission`.

**Readers of a split in your own code** (your finding L1-8)

- `codex/scripts/amc_review_session.py:188` and `:435`: the session key hashes
  `scope.get('split')`.
- `:328-332`: a child's first lap and its owned findings (`admission.get('split')`,
  `completed_child_laps`, `owned_finding_ids`).
- `codex/scripts/amc_preflight.py:39`: the pending-scope comparison that sets
  `source_revision` aside.

Two things are separate here. The split behaviour goes. The session identity of saved
records must stay readable: a key computed for a saved session with no split hashes
`None` in that place today, and whether you keep that element is your design.

**Your reference**

- `codex/reference/host-codex.md:272`: "the approved partition process".
- `:276-278`: "An existing active split uses common `review-admit`: carry its complete
  `review_scope` …".
- `:304-312`: the `extra-lap-N.json` receipt paragraph. One pointer to step 6 of "Review
  lap" in `common/reference/stage-common.md` takes its place.

**Your tests**

- `codex/tests/test_iteration.py:596` and the split tests after it (`:654-795`): they
  build the deleted `ReviewPartitions` fixture.
- `codex/tests/test_review_budget.py:294` and `:404`: the same fixture.
- `codex/tests/test_review_sessions.py:163` (`.get('previous')`) and `:232-233` (a patched
  admission with `split`).
- `codex/tests/test_review_policy.py:255`: the receipt test,
  `test_owner_extra_lap_is_subject_bound_and_cannot_reset_count`. In its place: lap
  `review_laps + 1` is admitted and recorded on the recorded answer, with no receipt file.
- `codex/tests/test_review_readiness.py:33`: `check._split_review_hash`, renamed.

## Saved records stay readable

- A saved lap whose scope carries `authorizations`, `split` or `source_revision` still
  passes `validate_review_scope`: `common/tests/test_amc_check.py`, class `ReviewRecords`,
  covers it, with and without `selection` metadata. A Codex test that `prior_lap` and
  `verify_lap` still read such a lap is yours (your finding L1-1 on group 3).
- A saved `settlements.json` is still read. Its proof files are not checked again, and
  nothing writes a new one.
- On 2026-11-18 `project-a` and `project-p` hold no triage, settlement, split,
  resolution or receipt file, and no saved lap in any of the three repositories carries
  `authorizations` or `split`.

## Asked of you

1. Adapt the calls, the split readers, the three reference passages and the tests above,
   so that your suite passes on this branch.
2. Stop writing `extra-lap-N.json` and `authorizations`. The owner's answer under
   `## User decision` in the committed previous lap is what admits a lap past the limit,
   in both editions.
3. Say in your own records if a list above is wrong or incomplete.

The 50 errors are only the first thing each test meets. Once the names resolve, a test
may fail on the new behaviour instead: `review_admission` counts committed laps only, and
it returns fewer keys.

## Codex tests failing after step 4

290 run, 50 errors, 126 s. Three missing names account for all of them:
`_split_declarations`, `_split_review_hash`, and the class `ReviewPartitions` loaded from
`common/tests/test_amc_check.py`.

- `test_deliverables.DeliverableRuntime` (2):
  `test_grants_questions_reviews_and_markers_do_not_cross_deliverables`,
  `test_nested_native_fixture_review_records_in_its_own_ledger`.
- `test_iteration.ReviewIntegration` (5):
  `test_bare_parent_pair_is_refused_before_either_native_adapter`,
  `test_both_hosts_and_mixed_native_routes_preserve_shared_split_ledger`,
  `test_historical_overflow_reprepares_complete_children_and_resumes_same_lap`,
  `test_legacy_status_and_admission_remain_unchanged_on_both_hosts`,
  `test_second_effective_child_lap_carries_own_finding_across_providers`.
- `test_review_budget.ReviewBudget` (10):
  `test_finite_native_qualification_commits_receipt_and_preserves_other_staging`,
  `test_host_subject_admission_uses_common_partition_start_and_parent_refusal`,
  `test_resume_only_next_unfinished_scoped_lap_including_changed_dispatch_binding`,
  `test_routed_base_review_records_for_both_providers_with_distinct_diff_bytes`,
  `test_safe_legacy_packet_shapes_and_inflight_subject_remain_admitted`,
  `test_split_resume_survives_checkpoint_and_qualification_commits`,
  `test_sub_four_megabyte_hash_packet_refuses_before_any_qualification_or_provider_call`,
  `test_submission_recomputes_budget_from_dispatched_prompt_and_provider`,
  `test_unqualified_refusal_preserves_subject_lap_and_exact_resume_without_dispatch`,
  `test_unsupported_model_retains_packet_and_specific_resume_before_dispatch`.
- `test_review_policy.RoutedReview` (9):
  `test_copied_lap_and_injected_findings_cannot_advance_ledger`,
  `test_fallback_and_mixed_vendor_ledger_cannot_reset_or_repeat_unrecorded_lap`,
  `test_forged_provider_model_or_known_author_metadata_refused`,
  `test_interrupted_first_qualification_is_scoped_and_blocks_live_child_retry`,
  `test_negative_preferred_verdict_never_tries_fallback`,
  `test_new_review_cannot_downgrade_to_legacy_or_drop_its_subject`,
  `test_owner_extra_lap_is_subject_bound_and_cannot_reset_count`,
  `test_record_rejects_changed_prompt_or_reply_for_both_routes`,
  `test_usage_stop_preserves_an_attempt_without_model_call`.
- `test_review_readiness.ReadinessSessionStatus` (1):
  `test_deferred_review_reports_ready_without_rewriting_transport_or_reply`.
- `test_review_sessions.ProductionSession` (15 tests, 18 errors):
  `test_foreign_committed_deletion_retains_exact_previous_source`,
  `test_foreign_committed_rename_retains_attributed_tombstone_and_records`,
  `test_foreign_host_context_and_findings_survive_fresh_baseline`,
  `test_foreign_lap_breaks_existing_chain_without_resetting_laps`,
  `test_foreign_metadata_tampering_and_native_missing_sidecar_refuse` (its four subtests),
  `test_foreign_missing_context_must_be_a_proven_committed_deletion`,
  `test_foreign_plugin_is_explicit_and_new_host_can_record_followup`,
  `test_legacy_lap_without_sidecar_is_readable_but_never_verified`,
  `test_legacy_session_baseline_records_without_sidecar_or_native_resend`,
  `test_native_quota_fallback_after_foreign_keeps_original_unsorted_packet`,
  `test_native_quota_fallback_after_legacy_keeps_original_unsorted_packet`,
  `test_native_quota_fallback_does_not_allow_another_execution_record`,
  `test_native_quota_fallback_does_not_allow_other_dirty_project_input`,
  `test_ready_followup_and_scope_change_use_canonical_admission`,
  `test_usage_fallback_and_return_keep_latest_findings_and_all_boundaries`.
- `test_runtime` (2): `FinalReviewFixes.test_raw_bundle_is_private`,
  `ReviewFixes.test_metadata_is_required_and_recorded_automatically`.
- `test_shared_runtime.SharedHost` (3):
  `test_bad_metadata_uses_common_failure_diagnostic`,
  `test_common_cli_cannot_bypass_strict_metadata_and_pair`,
  `test_failed_shared_writer_rolls_back_both_new_outputs`.

## Added 2026-11-20: two fixes from a Claude pre-review

A Claude pre-review of this change ran while your week was used up
(`review/implementation-lap-4-claude-prereview.md`). Two fixes landed in common code, in the
commit that adds this section. Your failing set did not change: 58 before and after,
compared by test id.

- **`amc_readiness._answered`** now accepts a `fixed` row's `fix_commit` when it is in the
  history of the ref read **or on a local branch**, because a change's fix sits on its brief
  branch until the brief merges. When the ancestry check fails, it calls
  `git for-each-ref --contains <hash> --format=%(refname) refs/heads` through the host's
  `git` hook. Your hook's archive-exclusion list (`codex/scripts/amc_host.py`:26) classifies
  neither that command nor the `merge-base --is-ancestor` already called here as a read.
  Under `exclude_archives`, a `fixed` row therefore fails on your edition until you
  classify both.
- **`cmd_review`** refuses, before admission, an `--out` whose file is not
  `lap-<--lap>.md` ("Review output must stay in the shared subject ledger: --out names …").
  Your wrapper calls `cmd_review`; check that `_record_lap` always passes matching names.
