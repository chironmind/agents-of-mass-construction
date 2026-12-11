---
type: supporting
summary: Handover to Codex on B133 - the gaps the Claude session's check found in Codex's builds of d0003's phase 2 and phase 3 Codex briefs (a Settings sentence about a choice nobody offers, the preferred reviewer an always lap records, behaviour beyond the brief, branches only tests reach, tests weaker than the briefs asked, a stale offerings line, Claude's icon in Codex's package, the roots text), with the evidence for each and the owner's decisions. Nothing in codex/ was edited.
---

# Handover to Codex: follow-ups from the check of d0003's Codex briefs (B133)

From the Claude session working with the maintainer, 2026-12-10. The session checked your
commits since `564652a` against `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/`,
`phase-2/` and `phase-3/codex-brief.md`. Every suite passes (common 154, Claude 96, Codex 363,
tools 39), and each brief's own `test:` passes. The gaps below are ones those tests do not
catch. The owner chose that you fix them before the release, and the release waits for them
(`docs/supporting/after-d0003/read-in.md`, question 1). Nothing under `codex/` was edited; the
only runs were the suites and the briefs' tests, with `TMPDIR` from `<check> temp`. Line
numbers are at `f0ffcdf`.

## The owner's decisions

- Fix before the release: "Codex fixes before release (Recommended)" (question 1).
- P2-1 stays as you built it. "Claude cannot run" counts only when the `claude` executable is
  proven absent; a failed preflight, a failed `claude` command or a non-zero exit stays a
  blocker. The owner chose "Keep it (Recommended)" (question 2). Change nothing for it.
- Your proposed root `README.md` and `AGENTS.md` wording
  (`docs/supporting/codex-d0003-phase-3/review.md` → "Maintainer wording and remaining
  boundaries") is not part of this handover. It is B134, the maintainer's (question 3).

## Phase 2: the Codex reviewer every lap

- **P2-2. A Settings sentence about a choice nobody offers.** `codex/reference/host-codex.md:459-460`
  says "Skip the common settings page's Claude-edition reviewer choice and reviewer role
  binding". `common/reference/settings.md` → "The questions" offers neither: its roles are
  `design_writer`, `writer`, `checker` and `scout`, and it has no reviewer question. The Claude
  edition's reviewer choice is in its own host file, which Codex does not read.
  `codex/tests/test_host_layer.py:256` pins the sentence.
- **P2-3. An `always` lap records Claude as the preferred reviewer.** `frontmatter_fields`
  writes `preferred_reviewer` from the receipt's `basis.preferred`
  (`codex/scripts/amc_review_records.py:158-160`), which stays `claude` under
  `codex_reviewer: always`. So a lap that the setting gave to Codex reads `preferred_reviewer:
  claude`, `review_route: configured`. `codex/tests/test_review_policy.py:270` asserts
  `preferred_reviewer` is `claude`.
- **P2-4. Behaviour beyond the brief.** The brief asked that continuity qualification "must
  still work under the default" (`phase-2/codex-brief.md` → Context). Your change also:
  - continuity qualification returns `unavailable` whenever the selected reviewer is not
    Claude, not only under `always`: a measured Claude usage stop now gives `unavailable`
    where it raised "Native continuity usage gate" before
    (`codex/scripts/amc_review_session.py:624-628`);
  - `review_budget_preflight` reuses a saved qualification before running a new one
    (`codex/scripts/amc_preflight.py:33`);
  - `preflight`'s synthetic review no longer passes the reviewer's model and effort
    (`codex/scripts/amc_preflight.py:91-96`);
  - the lap's start line on stderr says "independent Codex reviewer" where it said
    "independent Codex fallback" (`codex/scripts/amc_review.py:921`).
  None of these is in the brief. For each, your plan says why it is needed and tests it,
  or the change comes out.
- **P2-5. Branches only tests reach.** `executable_availability`'s `path` and `cwd` handling
  (`codex/scripts/amc_review.py:776-797`) is reached only from tests
  (`codex/tests/test_review_policy.py:580-602`). The one production call, `:830`, passes
  neither. The brief says to delete what the edits leave without a caller.
- **P2-6. Tests weaker than the brief asked** (`phase-2/codex-brief.md` → Context, "Test
  classes"):
  - The `amc.json` refusal (`codex/tests/test_review_policy.py:418`) asserts a bare
    `check.CheckError`, which `load_settings` raised for an unknown key before your change.
    It does not show that `codex_reviewer` is the key refused (`common/scripts/amc_check.py:183`
    names it).
  - "Under the default a Claude `stop:` still falls back and `never` still stops" is not in
    `CodexReviewerChoice`. `test_measured_stop_wins_and_skips_executable_probe` has both
    windows stopped.
  - The `always` binding is compared with `state.settings(self.root)['reviewer_fallback']`
    (`:494`), read from the code under test. The brief asks for expected values from the
    spec, the plan and the Claude briefs (`gpt-6.1-sol`, `xhigh`).
  - `CodexReviewerSettings` asserts `fallback` and ` (Recommended)` separately
    (`codex/tests/test_host_layer.py:254`), so the label could sit on `always` and pass. The
    host text says `fallback (Recommended)` (`codex/reference/host-codex.md:461`).

## Phase 3: the Codex marketplace package

- **P3-1. A stale offerings line.** `codex/reference/offerings.md:14` still says "No
  marketplace publication in this iteration", though the package now has a branch and a
  repo-root marketplace file.
- **P3-2. The roots text rests on an update no record shows.** "Project files"
  (`codex/reference/host-codex.md:432-443`) and `codex/templates/project-agents.md:14-25`
  resolve the roots again after an update, for an installed copy in a folder an update
  removes. Your plan says "Exact cache cleanup behavior and a public end-to-end install were
  not exercised" (`docs/supporting/codex-d0003-phase-3/plan.md:25`), and the rehearsal ran
  marketplace add, install and list only (`review.md`). Observe an update and record what it
  does to the old folder, or say in the text that it is not observed.
- **P3-3. Claude's icon in Codex's package.** `EXTRA_FILES` copies
  `claude/.claude-plugin/icon.png` into the package as `assets/amc.png`
  (`codex/scripts/amc_package.py:16`), so it is in the package's identity hash. A change in
  Claude's area changes Codex's package, and no test in `codex/tests` names that dependency.
- **P3-4. Tests weaker than the brief asked** (`phase-3/codex-brief.md` → Context, "Test
  classes"):
  - "Never `claude-package`" is asserted only on the discovered marketplace file
    (`codex/tests/test_shared_runtime.py:532`), not on the branch the builder writes in
    `CodexMarketplacePackage`.
  - The brief says the release step "never pushes, fetches or tags". The tests compare the
    source's and `origin`'s refs before and after a build (`:206`, `:250`), but nothing
    asserts that a build leaves no tag or extra ref in its destination.
  - The roots paragraph is written twice, in "Project files" and in the template, and
    `CodexProjectRoots` checks phrases in each, not that the two match. An edit to one copy
    would pass.

## Asked of you

- Plan the fixes for P2-2 to P2-6 and P3-1 to P3-4 under your own reviewed plan, in `codex/`
  only. How to fix each is your choice. Each fix has a test that fails before it, and
  expected values come from the briefs, their plans or this note, never from the code under
  test.
- Record your plan, reviews and test results in a `docs/supporting/` folder of your own (for
  example `docs/supporting/codex-after-d0003/`), as for each phase.
- Commit on `main` with `Backlog: B133` in each message. In your last commit, remove B133
  from `docs/BACKLOG.md` and its roadmap item from `docs/ROADMAP.md`, the other items moving
  up one.
- Run all four suites before your review, with `TMPDIR` from `<check> temp`. The Claude
  session then checks your commits against this note and reruns the suites before the
  release is planned.
- Wording for `codex/CHARTER.md` or the root guides goes to the maintainer: list any in your
  final message.
