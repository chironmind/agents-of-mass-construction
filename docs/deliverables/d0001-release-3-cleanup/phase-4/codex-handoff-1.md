---
type: log
summary: Codex handoff 1 for phase 4 (Codex-only review code): the calls and pins Codex stops in codex/ before rows 4 and 5 remove that code and the controller and brief parameters from common, with its checkable end and what stays.
---

# Codex handoff 1

Base: `ebefb07a` (phase 4 after wave 1; wave 2's other briefs, if any, are this file only).
Every count and line below was re-measured there with `git grep -n`. No count and no line moved from the
plan's (measured at `0409a3fe`; wave 1 touched only texts, `amc_context.py`'s lock and two test files).
Work from this file, not from the plan.

## 1. Start condition

Codex runs these before it writes; if one fails it does not start and says so.

- Every brief record of waves 1 and 2 has `status: merged`:
  `grep -L '^status: merged' docs/deliverables/d0001-release-3-cleanup/phase-4/wave-1/*.md docs/deliverables/d0001-release-3-cleanup/phase-4/wave-2/*.md`
  prints nothing.
- `git worktree list` shows only the main checkout; `git branch --list 'amc/d0001/brief/*'` is empty (the
  build stage removes worktree and branch at a brief's merge); `git status --porcelain` is empty.
- Wave 3 (row 4) starts only when Codex's change is committed on `amc/d0001/phase-4`, meets the end below and
  `git status --porcelain` is empty.
- Codex writes only in `codex/` and its own `docs/supporting/<work>/` folders.

## 2. The one checkable end

All of:

- S3 returns nothing. S4 returns only lines that read Codex's own setting, each named in Codex's plan. S5
  returns none in `codex/tests` and in `codex/scripts` only lines Codex's plan names, each after the
  Codex-owned check that does the part row 4 removes.
- Codex's plan names the `codex/` function that now raises for
  `test_forged_provider_model_or_known_author_metadata_refused` (`codex/tests/test_review_policy.py:191-195`; for
  `provider='claude'` only the `validate_meta` block of `common/scripts/amc_check.py:718-737` refuses today) and
  for its 'redefines' assertion (`:229`, the only hit of `git grep -n -F redefines -- codex`).
- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests` passes at Codex's commit, so it
  passes after rows 4 and 5 (they run it); that commit is on `amc/d0001/phase-4` with `git status --porcelain`
  empty.

## 3. What common removes (rows 4 and 5; stop calling it)

Codex reaches the script through `codex/scripts/amc_core.py` (`check`, `__getattr__` `:22-23`), so
`from amc_core import review_policy` reads `amc_check.review_policy`.

- `common/scripts/amc_review_policy.py` (`select`, `receipt`, `policy_hash`, `validate_receipt`) and
  `amc_check.review_policy`; from `amc_check.py`: `immutable_review_text`, `_immutable_review_data`,
  `validate_review_scope`, `validate_review_session`.
- The shared `review` checks only `provider`, `model`, `effort`, `session_id` in a lap's metadata and ignores
  every other key; `validate_meta` keeps those four. It writes only `reviewer`, `<provider>_session`,
  `reviewer_model`, `reviewer_effort`, `reviewed` in the lap's frontmatter: no `bundle_hash`, `reviewed_base`,
  `reviewed_head`, `review_subject`, `review_lap_limit`, `preferred_reviewer`, `review_route`.
- `read_open_findings` reads the lap file alone: no `.meta.json` sidecar, no appendix refusal ('redefines').
- `review_fallback` is not in common's defaults; an `amc.json` holding it fails as an unknown key.
- `Context.branch(number)` only (no `brief`). `Lifecycle.start(title, slug, idea)` and `boundary(context)` take
  no `controller` and pass no `controller_pid`. Since wave 1's row 2, `locked` takes no flock on
  `.git/amc-controller.lock`, so a start inside Codex's `controller_lock` (`codex/scripts/amc_manage.py:22-28`,
  held at `codex/scripts/amc_run.py:890`) is not refused; the run lock stays.
- Removed from the shared texts by wave 1 (merged), checked at the base: `common/reference/stage-common.md`
  "Review lap" (`:243`) keeps its lap-3 sentence and has no fallback, route or vendor-switch sentence;
  `common/templates/review-document.md`, `review-briefs.md`, `review-change.md` have no continuation paragraph
  ("Report missing necessary context instead of guessing." stays); `common/reference/settings.md` has no
  review-fallback question or item. Codex's continued laps no longer get that text from common; any of it Codex
  still needs goes in its own area (`codex/reference/host-codex.md`).

## 4. Codex calls and pins

Each line to be stopped or replaced by Codex; the brief that removes the common side is row 4 (wave 3,
`remove-the-codex-only-review-code-from-the-check-script`) or row 5 (wave 4,
`remove-the-controller-and-brief-parameters-and-sweep-the-phase`).

| Call | Files and lines | Removed by |
|---|---|---|
| `review_policy` via `amc_core` | `amc_preflight.py:16, 23`; `amc_review.py:18, 175, 209, 566, 598, 742, 772, 810`; `amc_review_session.py:555, 583`; `test_review_policy.py:12-38`; `test_review_sessions.py:14, 129` | row 4 |
| `immutable_review_text`, `validate_review_scope`, `validate_review_session` | `amc_review.py:339, 352, 354`; `amc_review_session.py:247, 398, 412, 616, 618` | row 4 |
| `review_fallback` from shared settings | `amc_preflight.py:23`; `amc_review.py:730, 742, 772`; `amc_review_session.py:583, 597` | row 4 |
| `validate_meta`'s `revisions`, `selection`/receipt, `requested_binding`, `forbidden_sessions`, policy and session checks (`amc_check.py:718-737`) | `amc_review.py:140, 315, 600-601, 726, 818`; `amc_review_session.py:423, 525`; pin `test_review_policy.py:191-195` | row 4 |
| `read_open_findings`' sidecar hash and appendix refusal | `amc_review.py:310, 320`; `amc_review_session.py:396, 411`; pin `test_review_policy.py:229` | row 4 |
| Lap frontmatter `render_lap` writes from Codex's metadata | `amc_review.py:308, 329-333, 340`; `test_runtime.py:383`; `test_shared_runtime.py:91` | row 4 |
| `Context.branch(n, 'placeholder')` | `amc_run.py:65` | row 5 |
| `Lifecycle(...).start(..., controller=True)` | `amc_run.py:709` | row 5 |
| `controller_pid` read | `amc_host.py:105` | row 5 |

(All files are under `codex/scripts` or `codex/tests` as their names say; `amc_*.py` are scripts, `test_*.py`
are tests.)

- Other Codex tests reach these through `record_lap`, `verify_lap`, `prior_lap`, `subject_scope`
  (`test_review_policy.py` 18 lines, `test_review_sessions.py` 9, `test_deliverables.py` 5,
  `test_review_budget.py` 6, `test_iteration.py` 2) and, in `test_runtime.py:371-373` and
  `test_shared_runtime.py:73-76`, through `routed_fixture` of `test_review_policy.py`. These counts of lines
  matching those four names differ from the plan's per-file figures (26, 9, 7, 6; 2 each) because the plan
  counted other call forms; the files are the same. Codex's plan checks each still passes.
- Codex takes the review code it still needs into `codex/`, as its own plan judges (spec `## Decisions`,
  "Reviewer"). Its own, not touched by rows 4 and 5: the `review_fallback` and `reviewer_fallback` settings
  (`codex/codex-defaults.json:12`), its continuation and fallback texts (`codex/reference/host-codex.md`
  "Review lap", `:196-201`), `codex/tests/test_review_policy.py`.

## 5. What stays

- `_Core` (`amc_run.py:709`, `test_deliverables.py:13`, `test_iteration.py:549`; `amc_core.py:19` `set_host`);
  the direct `Lifecycle(check._Core(), ...).start` call, its arguments less `controller=True`.
- `context --boundary`, both boundary hooks and Codex's `Controller.recover` (phase 5's handoff); "index hash"
  in Codex's texts (C24, phase 5).
- `REVIEWERS` with `"claude"`, `render_lap(meta=None)`, `review-admit`, `--reviewed`.
- `cmd_review`'s previous-lap check, now for every lap and any metadata (Codex's laps already pass it,
  `amc_review.py:258-268`).

## 6. Searches

`git grep -n -P "<pattern>" -- codex`, at the base `ebefb07a`; after Codex's change as stated.

- S3 `\b(check|core|amc_core)\.(immutable_review_text|_immutable_review_data|validate_review_scope|validate_review_session|review_policy)\b|import .*\breview_policy\b|'placeholder'\)|controller=True|controller_pid`
  S3: 16 lines in 7 files now (`amc_host.py:105`; `amc_preflight.py:16`; `amc_review.py:18, 339, 352, 354`;
  `amc_review_session.py:247, 398, 412, 555, 616, 618`; `amc_run.py:65, 709`; `test_review_policy.py:12`;
  `test_review_sessions.py:14`). After: 0.
- S4 `review_fallback`
  S4: 9 lines in 5 files now (`host-codex.md:198, 201`; `amc_preflight.py:23`; `amc_review.py:730, 742, 772`;
  `amc_review_session.py:583, 597`; `test_review_sessions.py:130`). After: only Codex's own setting, each named
  in its plan.
- S5 `\b(check|core|amc_core)\.(validate_meta|read_open_findings)\b|import .*\bvalidate_meta\b`
  S5: 10 lines in 3 files now (`amc_review.py:140, 310, 315, 320, 600, 726`; `amc_review_session.py:396, 411,
  423`; `test_review_policy.py:229`). After: none in `codex/tests`; in `codex/scripts` only lines Codex's plan
  names.

If Codex finds a count or line that differs, or cannot finish a part, it says so in `unsettled` when it hands
back.
