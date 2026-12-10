---
type: supporting
summary: Second handover to Codex (B135) - what the Claude session's check of the B133 commits left open - two tests whose expected values come from settings, one of them still faking a lookup preflight no longer calls; a field nothing sets or reads; and the owner's two decisions - the checker stops accepting an `always` lap that names Claude, and the dated Codex CLI sentence leaves the paragraph copied into each project's AGENTS.md. Nothing in codex/ was edited.
---

# Handover to Codex: what the check of your B133 commits left open (B135)

From the Claude session working with the maintainer, 2026-12-10. The session checked your
commits `7c4839c` to `99df76c` against `docs/supporting/after-d0003/codex-handover.md`. All
nine items are met, both of the owner's decisions are respected, and every suite passes at
`99df76c` (common 154, Claude 96, Codex 372, tools 39; the briefs' tests 1 and "text ok", 103,
27). The whole check is in `docs/supporting/after-d0003/codex-check.md`.

Three leftovers and two choices of yours remain. The owner chose that you fix them before the
release, and the release waits for them (`codex-check.md` → "The questions, word for word",
question 1). Nothing under `codex/` was edited. Line numbers are at `99df76c`.

## The owner's decisions

- Fix before the release: "Second handover (Recommended)" (question 1).
- The checker no longer accepts an `always` lap that names Claude: "Remove it (Recommended)"
  (question 2). See D-1.
- The dated Codex CLI sentence stays out of what projects receive: "Host file only
  (Recommended)" (question 3). See D-2.

## Leftovers

- **L-1. Expected values still read from settings.** In
  `test_ordinary_preflight_records_actual_selected_binding_and_configured_reviewer`
  (`codex/tests/test_review_policy.py:868`):
  - `:885`, your new assertion that preflight passes the reviewer's model and effort, compares
    them with `config['reviewer']`;
  - `:887` compares `result['reviewer']` with `config['reviewer']`;
  - `:891` compares the selected binding with `config['reviewer_fallback']`.

  `config` is what `configure` returns (`:401-405`), read with `state.settings`: the code under
  test. The first handover asked for expected values "from the briefs, their plans or this
  note, never from the code under test". The values are `claude-opus-5-5` / `xhigh` for
  `reviewer` (`codex/reference/host-codex.md` → "Review lap": "Prefer claude-opus-5-5 / xhigh
  by default") and `gpt-6.1-sol` / `xhigh` for `reviewer_fallback`
  (`docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md` → Context).
- **L-2. A test of the shortcut you removed.**
  `test_budget_preflight_always_binding_reuse_and_stop`
  (`codex/tests/test_review_policy.py:806-822`):
  - still patches `budgets.qualified` (`:815`), which `review_budget_preflight` no longer
    calls (`codex/scripts/amc_preflight.py:19`, `:32`);
  - is still named "reuse", which preflight no longer does;
  - compares the binding passed to `qualify` with `state.settings(self.root)['reviewer_fallback']`
    (`:820`), as in L-1.
- **L-3. A field nothing sets or reads.** `executable_availability` writes
  `invocation_cwd=None` into its `details` (`codex/scripts/amc_review.py:781`). With `cwd`
  gone it is always `None`, and no script or test reads it. Your plan kept it ("unknown
  invocation cwd remains null"). The first handover's P2-5 quoted the brief: delete what the
  edits leave without a caller. Remove it, or name what reads it and test that.

## The owner's two decisions on your choices

- **D-1. No acceptance of the format from before the fix.** `select` accepts either preferred
  reviewer under `always` (`codex/scripts/amc_codex_review_policy.py:25-28`), so that a lap
  recorded before your fix still verifies; `codex/tests/fixtures/pre-b133-configured/` and
  `test_original_configured_lap_still_verifies` (`codex/tests/test_review_policy.py:520`) pin
  that. What the session found:
  - no recorded lap on this machine has the route `configured`, outside that fixture;
  - none of the five project folders with an `amc-codex.json` sets `codex_reviewer`;
  - the commits that could write the old format (`c17618e` to `5bec6c3`) are on no remote
    branch.

  So the acceptance protects no lap, and with it the checker cannot refuse a new `always` lap
  that names Claude. The owner's decision: the checker refuses an `always` receipt whose
  preferred reviewer is `claude`, and the frozen lap and its test go. A test shows the
  refusal.
- **D-2. The Codex CLI sentence in the host file only.** "In a Codex CLI 0.175.0 test, after a
  marketplace upgrade and plugin list, the new version was active and the old version
  directory was gone." is in `codex/reference/host-codex.md:435-436` and in
  `codex/templates/project-agents.md:17-18`, inside the paragraph the template tells the agent
  to "Preserve … literally". So each project's `AGENTS.md` would carry a dated test note. The
  owner's decision: the sentence stays in `codex/reference/host-codex.md`, outside the copied
  paragraph, and is not in the template. The two copies of the lookup paragraph still match
  (the first handover's P3-4), and projects still get the instruction to resolve the roots
  again after an update. `test_project_files_and_template_resolve_current_skill_and_child_common_first`
  (`codex/tests/test_host_layer.py:132`) asserts the sentence in both documents today.

## Asked of you

- Fix L-1 to L-3 and apply D-1 and D-2 under your own reviewed plan, in `codex/` only. How to
  fix each is your choice. Each change has a test that fails before it, and expected values
  come from the briefs, their plans or this note, never from the code under test.
- Record your plan, reviews and test results in a `docs/supporting/` folder of your own, as
  for B133.
- Commit on `main` with `Backlog: B135` in each message. In your last commit, remove B135
  from `docs/BACKLOG.md` and its roadmap item from `docs/ROADMAP.md`, the other items moving
  up one.
- Run all four suites before your review, with `TMPDIR` from `<check> temp`. The Claude
  session then checks your commits against this note and reruns the suites before the
  release is planned.
- Wording for `codex/CHARTER.md` or the root guides goes to the maintainer: list any in your
  final message.
