---
type: supporting
summary: Handover note to Codex on one review policy (map group 5) - no review lap is admitted or recorded without the owner's committed adoption record; `policy()` reports `None` where it said `legacy`; session.md's adoption check asks a project past intake before its next stage; the legacy review path is gone from the shared texts, templates and charter; what the Codex edition has to adapt before the merge, with line numbers checked at this commit, and the Codex tests that fail until it does.
---

# Handover to Codex: one review policy

From the Claude session working with the maintainer, 2026-11-19. Source:
`docs/supporting/one-policy/plan.md`, approved by the maintainer on 2026-11-19 with its
five wordings; your reviews of it are `review/plan-lap-1.md` to `plan-lap-3.md`. The
change is `306ae7fa` (step 1) to the commit that adds this note. Nothing under `codex/`
was edited.

This change builds on the readiness records (map group 4,
`docs/supporting/readiness-records/codex-handover.md`), which your edition has not yet
adapted to. Both notes are for the same session of yours, on this branch and before the
merge (`AGENTS.md`). Your review of this change is requested in
`review/implementation-lap-4-request.md`.

**Your suite.** At `1edf6b07`, before step 1: 290 run, 50 errors, the ones group 4's note
lists. After step 6, at `a38e4a2d`: 290 run, 58 failing, the 50 and 8 more, listed at the
end. Every new failure is the refusal described below, reached by a fixture with no
adoption record.

## What changed in the shared code

Line numbers are of the files as this change leaves them.

- **`review_admission(root, subject, lap)`** (`common/scripts/amc_check.py:1138`). Before
  the lap-number check it reads `docs/supporting/review-policy.md` with
  `readiness_policy.policy`, from the working tree, which must equal `HEAD`, as `status`
  reads it. Not adopted: `CheckError` "No review policy is recorded for this project: ask
  the owner the policy question (readiness.md, "The project's policy") and commit
  docs/supporting/review-policy.md". A record on disk and not committed gives "Missing
  committed review evidence: docs/supporting/review-policy.md"; a committed record changed
  in the working tree gives "Readiness evidence must be committed and unchanged: …"; a
  malformed one gives its parse error ("Expected one valid amc-review-policy record", or
  "Review policy needs its recorded owner question and answer"). `cmd_review` calls it
  before recording a lap under a reviews folder, so `review` refuses the same way and
  writes nothing.
- **`policy()`** (`common/scripts/amc_readiness.py:41`): a missing record returns
  `{'policy': None, 'adopted': False}`. JSON shows `null` where it showed `"legacy"`, in
  `readiness --root` and in `status`'s `review_policy`.
- **`effective()`** (`amc_readiness.py:178`): a review recorded before the adoption, with
  no triage beside it, reports `policy: None` and its raw gate, as it did under the name
  `legacy`. In a project with no record it also reports `policy: None` and the raw gate.
  `status` and `readiness --review` still read an unadopted project without error.
- Comments only: `known_issue()` (`amc_readiness.py:164`) and `project_status`
  (`amc_check.py:1419`).

## What changed in the shared texts

- `common/reference/session.md`: a new section "Adoption check" (RULE-36) in three parts:
  Recover (a policy record, or a `docs/supporting/project-decisions/*-review-policy.md`
  decision record, left uncommitted by an interrupted run: keep, stop or stash, and keep
  commits it alone and unchanged); Read (`readiness --root`; `FAIL` stops); Adopt (copy a
  record committed on another branch of the deliverable unchanged, found by listing
  branches, or ask the policy question; "Adopt" commits the record alone as
  `policy: adopt release-readiness-v1`; "Stop" is recorded with
  `<check> decision --project --label review-policy`, committed as `policy: not adopted`,
  and ends the run). "The loop" runs it at step 4, right after the lock and before a
  carried approval or change request is acted on, and its parts 2 and 3 again at step 7
  when the stage's branch step changed the branch. Setup step 4's `readiness` read no
  longer stops the run. "Asking the user" and the progress page's own questions gain the
  policy question.
- `common/reference/readiness.md`: "Select the project policy" is now "The project's
  policy": what the question tells the owner, two options (adopt, or stop the run), and a
  "stop" answer is not reused. The section "Legacy projects before adoption" is deleted.
- `common/reference/stage-common.md`: the preamble (no stage without the record; earlier
  reviews never reinterpreted), `review-admit` needs the committed record, "Review lap"
  step 6 names the three choices at the lap limit and the record each leaves, and "Known
  issues" speaks of "an acceptance that is not a triage row".
- `common/reference/stages/`: `intake.md` asks the same single question and a "no" stays
  in the interview; the branch steps of `spec.md`, `plan.md`, `briefs.md`, `build.md` and
  `merge.md` point to the adoption check; `merge.md` stops the phase merge when both sides
  hold different policy records.
- `common/templates/`: the three review templates say `Project policy:
  release-readiness-v1.` and lose both "Under legacy" sentences; `known-issues.md` follows
  RULE-36.
- `common/CHARTER.md`: RULE-12, RULE-36 and RULE-13 as approved; `common/GLOSSARY.md`:
  "readiness policy" and "follow-up lap". Neither addendum changed.

## What your edition has to adapt

Line numbers of `codex/` were checked at this commit.

1. `codex/agents/amc-checker.md:9` and `:53`: your checker still has the `legacy` tag
   rule and "absent recorded adoption retains legacy policy". The Claude checker now has
   one tag rule, under `release-readiness-v1` (`claude/agents/amc-checker.md`).
2. Your run start, when the command is not an intake: the adoption check of `session.md`,
   before you act on a saved answer and before your stage routing. First recover and
   commit a policy record an interrupted run left uncommitted, then recompute status: your
   routing only marks dirty work as kept before it can pause (`amc_run.py:372` to `:375`,
   `:560` to `:562`), and an uncommitted record makes `status` select `spec`. Then
   `readiness --root`; on `adopted: false`, copy a record committed on another branch of
   the deliverable (found by listing branches: `amc_run.py:760` clears `active_phase` for
   a revision), else ask through your own question mechanism; record and commit as
   `readiness.md` says; "Stop" ends the run. Again after a stage's branch step changes the
   branch. Your mechanism saves an answer before acting on it (`amc_run.py:172`, and
   `:195` to `:204` keep the receipt): when an Adopt answer is saved and the record was
   not written, your recovery completes the record from that saved answer, word for word,
   and does not ask again (your plan lap 3, L3-1). To check: whether a question with no
   deliverable binding can be asked there (`amc_run.py:117`, `amc_questions.py:84`).
3. `review_admission` has the new refusal, raised before the lap-number check. Its
   callers: `amc_review.py:677` (which relies on a refusal of a declared parent), `:687`,
   `:784`, `:792`, and `amc_review_session.py:240`.
4. Your test fixtures that admit or record a lap need a committed adoption record. One of
   your 13 test files writes one today (`test_review_readiness.py`). The failing tests are
   listed at the end. The shared suite's helper is `GitRepo.adopt()` with
   `POLICY_RECORD` (`common/tests/test_amc_check.py`).
5. `amc_review_session.py:595` to `:606` (`_qualify`, run by `amc_preflight.py
   --review-continuity`, `codex/reference/host-codex.md:167`): its synthetic fixture has no
   adoption record. Lap 1 is dispatched without admission (`amc_review.py:574` to `:583`),
   then refused when recorded at `:638` to `:643`, after the native request is spent; lap
   2 is refused at `amc_review_session.py:240`. Its first commit (`:606`) needs a committed
   `docs/supporting/review-policy.md` whose `**Asked:**` and `**Answer:**` say it is
   synthetic, with the policy block. No test in your suite runs this probe, so the list at
   the end does not show it. Traced in the code, not run.
6. `amc_review_session.py:568` to `:570` copies `readiness['policy']`: `None` where it was
   `'legacy'`.
7. `amc_run.py:619` to `:622`: your prompt's "Under adopted policy" still reads true;
   whether to shorten it is your choice.
8. The charter and glossary wordings, for information: RULE-12 names the user's three
   choices at the lap limit; RULE-36 says a project with no recorded adoption is asked for
   it before its next stage and no review lap runs until it is recorded; RULE-13 lists
   that question.

Until you adapt, your edition cannot admit a lap in a project with no record, and a new
continuity qualification fails in every project after spending one native request (an
existing one is reused; without one its laps use a fresh baseline).

## The projects

- **project-a** (`~/Projects/project-a`, Claude edition) adopted on 2026-11-19 through
  the Claude edition's adoption check: `0b7a2d7` on `amc/phase-4`, the question and answer
  in that commit's body. Its `status` is unchanged apart from `review_policy`, and
  `review-admit` admits `phase-4/briefs` lap 2.
- **project-p** (your edition) has no record. Its stage is done; its next intake asks.
  From this checkout `review-admit --subject spec --lap 6` there prints the new refusal,
  and its `status` still reports stage done.

## Your tests that fail

Run at `a38e4a2d` (after step 6; steps 5 and 6 changed no script), with nothing else
editing the tree: 290 run, 58 failing (56 errors, 2 failures). 50 are the errors group 4's
note lists, unchanged. The 8 new ones are all in `test_review_sessions.ProductionSession`,
and each is the new refusal ("No review policy is recorded for this project"), reached
by a fixture that admits or records a lap with no adoption record:

- ERROR: `test_changed_runtime_history_or_author_identity_replaces_complete_baseline`
- ERROR: `test_deleted_boundary_remains_explicit_and_missing_before_image_stops`
- ERROR: `test_recovery_imports_native_completion_after_process_dies_before_reply_files`
- ERROR: `test_restart_complete_delta_omitted_boundary_and_canonical_chain`
- ERROR: `test_split_child_baselines_isolate_sessions_and_owned_findings`
- ERROR: `test_stopped_timeout_replaces_same_pending_lap_with_full_baseline`
- FAIL: `test_completed_canonical_record_survives_private_checkpoint_write_failure`
- FAIL: `test_recording_lock_refuses_then_retries_without_native_resend`

An earlier run after step 4 also failed
`test_review_budget.ReviewBudget.test_changed_cli_model_effort_package_or_candidate_profile_invalidates_receipt`
("Qualification binding changed during probes"): the author was editing `common/` while
it ran. Run alone afterwards, it passes, and it passes in the run above.
