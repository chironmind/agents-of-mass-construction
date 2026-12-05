---
type: log
summary: Triage of Codex's lap 1 on the plan for group 11 (launches and usage) - verdict ready with edits; the one blocking finding (landing with Codex's suite failing) confirmed as a gap in the plan's text and fixed by stating that the branch merges only when all three suites pass; both minor findings fixed, the label pattern's remedy only in part; the suites' baseline measured, after a stale bytecode cache was found and removed. In prose, with no machine block: nothing is committed yet.
---

# Plan lap 1 disposition

The raw verdict is **ready with edits**: one BLOCKING finding and two MINOR ones. The
Claude session that wrote the plan checked each against the files and the suites.

- **L1-1, BLOCKING, confirmed, fixed.** The plan's verification read "Codex's has the
  same 58 failing tests before and after, compared by name" and never said when the change
  lands. RULE-37 and the root `AGENTS.md` (line 32) land a `common/` change only when every
  suite passes. The plan never meant to land with failures (groups 4 and 5 left the same
  58 waiting for Codex's adaptation on this branch), but it did not say so. Fixed:
  "Verification" now gives the measured baseline and a **Landing** bullet: the branch
  merges only when all three suites pass, which waits on Codex's adaptation to groups 4
  and 5; this group adds nothing to that wait, and any new Codex failure goes to Codex in
  this group's handover note. "Codex's side" points to it. The baseline Codex could not run
  read-only was measured (below).
- **L1-2, MINOR, confirmed in part, fixed in part.** True: the proposed pattern
  `(?=:|$)` also attributes `amc build: unrelated`, `amc build:` and a trailing newline,
  and the plan's "anything else is session" left out the parent-chain fallback that
  `stage_of` already has. Fixed: the plan now says a description counts for the stage it
  starts with when that start is followed by `:` or nothing, states the parent fallback,
  uses `\Z` (no trailing newline), and the tests cover a loose suffix and a newline. Not
  taken: matching the complete new grammar. A label the orchestrator words loosely after
  its colon is still that stage's launch, and a strict pattern would move its tokens to the
  parent's stage or "session"; attributing it is the purpose of the key. This is the
  session's own decision on a minor finding.
- **L1-3, MINOR, confirmed, fixed.** 738 of project-a's 742 launches carry the stage label; the
  other four are Explore agents ("Inventory current repo", "Survey unmerged branches",
  "Survey CUDA indicator library", "Inventory old repo"). This repo's ledger had 25
  records when measured and has 26 now, with step 0's own gate call; after the second
  admitted lap there were 22 refused Codex calls and one admitted writer call, not "23
  calls refused". All three are corrected in the plan.

## Found during triage

- **A figure of this session's.** The question A1 said "In project-a, 0 of 529 pairs are that
  long". 529 was not measured. Measured now: 537 consecutive pairs, 505 of them from an
  admitted record; none over 5 hours, the longest 4 h 35 min. The conclusion stands. The
  question stays word for word in the plan, with a correction under the answer.
- **A stale bytecode cache.** The first run of the common suite failed
  `LapNeedsThePolicy.test_policy_refusal_comes_before_the_lap_number`. The source is right:
  `common/scripts/__pycache__/amc_check.cpython-312.pyc` was written at 14:19:19.31 and
  the source at 14:19:19.34 on 2026-11-19, in the same second and at the same size (84,718
  bytes), so Python took the cache as current. It held the build of `060c59e2`'s check
  that the order test fails when the policy check is moved down. The cache file (ignored
  by git) was deleted and the suite passed. Any checkout that ran the suite in that second
  has the same cache.

## The suites at `060c59e2`

Run with `TMPDIR=~/Projects/amc-probes/launches-lap/tmp`: common 148, OK (after the
cache above); Claude 97, OK; Codex 290, FAILED (failures=2, errors=56). The 58 by name,
the same in two runs:

- ERROR `test_deliverables.DeliverableRuntime.test_grants_questions_reviews_and_markers_do_not_cross_deliverables`
- ERROR `test_deliverables.DeliverableRuntime.test_nested_native_fixture_review_records_in_its_own_ledger`
- ERROR `test_iteration.ReviewIntegration.test_bare_parent_pair_is_refused_before_either_native_adapter`
- ERROR `test_iteration.ReviewIntegration.test_both_hosts_and_mixed_native_routes_preserve_shared_split_ledger`
- ERROR `test_iteration.ReviewIntegration.test_historical_overflow_reprepares_complete_children_and_resumes_same_lap`
- ERROR `test_iteration.ReviewIntegration.test_legacy_status_and_admission_remain_unchanged_on_both_hosts`
- ERROR `test_iteration.ReviewIntegration.test_second_effective_child_lap_carries_own_finding_across_providers`
- ERROR `test_review_budget.ReviewBudget.test_finite_native_qualification_commits_receipt_and_preserves_other_staging`
- ERROR `test_review_budget.ReviewBudget.test_host_subject_admission_uses_common_partition_start_and_parent_refusal`
- ERROR `test_review_budget.ReviewBudget.test_resume_only_next_unfinished_scoped_lap_including_changed_dispatch_binding`
- ERROR `test_review_budget.ReviewBudget.test_routed_base_review_records_for_both_providers_with_distinct_diff_bytes`
- ERROR `test_review_budget.ReviewBudget.test_safe_legacy_packet_shapes_and_inflight_subject_remain_admitted`
- ERROR `test_review_budget.ReviewBudget.test_split_resume_survives_checkpoint_and_qualification_commits`
- ERROR `test_review_budget.ReviewBudget.test_sub_four_megabyte_hash_packet_refuses_before_any_qualification_or_provider_call`
- ERROR `test_review_budget.ReviewBudget.test_submission_recomputes_budget_from_dispatched_prompt_and_provider`
- ERROR `test_review_budget.ReviewBudget.test_unqualified_refusal_preserves_subject_lap_and_exact_resume_without_dispatch`
- ERROR `test_review_budget.ReviewBudget.test_unsupported_model_retains_packet_and_specific_resume_before_dispatch`
- ERROR `test_review_policy.RoutedReview.test_copied_lap_and_injected_findings_cannot_advance_ledger`
- ERROR `test_review_policy.RoutedReview.test_fallback_and_mixed_vendor_ledger_cannot_reset_or_repeat_unrecorded_lap`
- ERROR `test_review_policy.RoutedReview.test_forged_provider_model_or_known_author_metadata_refused`
- ERROR `test_review_policy.RoutedReview.test_interrupted_first_qualification_is_scoped_and_blocks_live_child_retry`
- ERROR `test_review_policy.RoutedReview.test_negative_preferred_verdict_never_tries_fallback`
- ERROR `test_review_policy.RoutedReview.test_new_review_cannot_downgrade_to_legacy_or_drop_its_subject`
- ERROR `test_review_policy.RoutedReview.test_owner_extra_lap_is_subject_bound_and_cannot_reset_count`
- ERROR `test_review_policy.RoutedReview.test_record_rejects_changed_prompt_or_reply_for_both_routes`
- ERROR `test_review_policy.RoutedReview.test_usage_stop_preserves_an_attempt_without_model_call`
- ERROR `test_review_readiness.ReadinessSessionStatus.test_deferred_review_reports_ready_without_rewriting_transport_or_reply`
- ERROR `test_review_sessions.ProductionSession.test_changed_runtime_history_or_author_identity_replaces_complete_baseline`
- FAIL `test_review_sessions.ProductionSession.test_completed_canonical_record_survives_private_checkpoint_write_failure`
- ERROR `test_review_sessions.ProductionSession.test_deleted_boundary_remains_explicit_and_missing_before_image_stops`
- ERROR `test_review_sessions.ProductionSession.test_foreign_committed_deletion_retains_exact_previous_source`
- ERROR `test_review_sessions.ProductionSession.test_foreign_committed_rename_retains_attributed_tombstone_and_records`
- ERROR `test_review_sessions.ProductionSession.test_foreign_host_context_and_findings_survive_fresh_baseline`
- ERROR `test_review_sessions.ProductionSession.test_foreign_lap_breaks_existing_chain_without_resetting_laps`
- ERROR `test_review_sessions.ProductionSession.test_foreign_metadata_tampering_and_native_missing_sidecar_refuse` (change='inputs')
- ERROR `test_review_sessions.ProductionSession.test_foreign_metadata_tampering_and_native_missing_sidecar_refuse` (change='json')
- ERROR `test_review_sessions.ProductionSession.test_foreign_metadata_tampering_and_native_missing_sidecar_refuse` (change='missing')
- ERROR `test_review_sessions.ProductionSession.test_foreign_metadata_tampering_and_native_missing_sidecar_refuse` (change='subject')
- ERROR `test_review_sessions.ProductionSession.test_foreign_missing_context_must_be_a_proven_committed_deletion`
- ERROR `test_review_sessions.ProductionSession.test_foreign_plugin_is_explicit_and_new_host_can_record_followup`
- ERROR `test_review_sessions.ProductionSession.test_legacy_lap_without_sidecar_is_readable_but_never_verified`
- ERROR `test_review_sessions.ProductionSession.test_legacy_session_baseline_records_without_sidecar_or_native_resend`
- ERROR `test_review_sessions.ProductionSession.test_native_quota_fallback_after_foreign_keeps_original_unsorted_packet`
- ERROR `test_review_sessions.ProductionSession.test_native_quota_fallback_after_legacy_keeps_original_unsorted_packet`
- ERROR `test_review_sessions.ProductionSession.test_native_quota_fallback_does_not_allow_another_execution_record`
- ERROR `test_review_sessions.ProductionSession.test_native_quota_fallback_does_not_allow_other_dirty_project_input`
- ERROR `test_review_sessions.ProductionSession.test_ready_followup_and_scope_change_use_canonical_admission`
- FAIL `test_review_sessions.ProductionSession.test_recording_lock_refuses_then_retries_without_native_resend`
- ERROR `test_review_sessions.ProductionSession.test_recovery_imports_native_completion_after_process_dies_before_reply_files`
- ERROR `test_review_sessions.ProductionSession.test_restart_complete_delta_omitted_boundary_and_canonical_chain`
- ERROR `test_review_sessions.ProductionSession.test_split_child_baselines_isolate_sessions_and_owned_findings`
- ERROR `test_review_sessions.ProductionSession.test_stopped_timeout_replaces_same_pending_lap_with_full_baseline`
- ERROR `test_review_sessions.ProductionSession.test_usage_fallback_and_return_keep_latest_findings_and_all_boundaries`
- ERROR `test_runtime.FinalReviewFixes.test_raw_bundle_is_private`
- ERROR `test_runtime.ReviewFixes.test_metadata_is_required_and_recorded_automatically`
- ERROR `test_shared_runtime.SharedHost.test_bad_metadata_uses_common_failure_diagnostic`
- ERROR `test_shared_runtime.SharedHost.test_common_cli_cannot_bypass_strict_metadata_and_pair`
- ERROR `test_shared_runtime.SharedHost.test_failed_shared_writer_rolls_back_both_new_outputs`

## How the lap ran

With the line in `claude/reference/host-claude.md`, from the repository root:
`codex exec --json -s read-only -C <repo> -m gpt-6-astra -c model_reasoning_effort=xhigh -c model_context_window=500000 --output-schema common/schemas/review.schema.json -o "$P.json" - < "$P" > "$P.events"`,
then `<check> codex-meta --session 01a1f444-efd1-7bb0-8862-678da264f781 --out "$P.meta.json"`
and `<check> review` with `--lap 1`. The prompt was `plan-lap-1-request.md` without its
frontmatter; the plan was in the working tree, not committed, so the lap file has no
`reviewed` commit. The session (Codex CLI 0.167.2) records `gpt-6-astra` and `xhigh`. It
ran from 14:45:22 to 14:49:55 UTC, 4 min 33 s, and took 845,474 tokens: 834,497 input, of
which 742,272 cached, and 10,977 output. The estimate given beforehand was 0.5M to 1.3M.

**The usage gate.** Before: `stop: codex_weekly 97% resets 2026-11-21T10:22:29+00:00
(needs 39.5% + reserve 3%, max 95%)`, the misjudgement this plan fixes. The maintainer had
opened Codex review for this plan in the session's opening message. Codex's weekly reading
was 97% at the lap's start and end.

## Next

L1-1's fix is a blocking correction, so a follow-up lap reviews it while laps remain
(RULE-12): lap 2, run under the same opening.
