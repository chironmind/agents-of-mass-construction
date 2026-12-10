---
type: supporting
summary: The step after d0003 (2026-12-10) - the check of Codex's three Codex briefs against its commits, with the suites and the gaps found; each run note of 2026-12-01 to 2026-12-07 and each idea in docs/PROPOSALS.md with where it went in docs/BACKLOG.md; the four questions asked, word for word, with their answers. Holds no backlog entries; entries quote it.
---

# After d0003: the check of Codex's briefs, and the read-in

Done on 2026-12-10 in a Claude Code session on this repo, after d0003 ("Public CI and the
marketplace") had merged all three phases and Codex had built its three Codex briefs on `main`
(11 commits after `564652a`). Nothing was pushed. The plan for this step was approved in plan
mode's dialog.

## The request, as pasted into the session

> Codex has built d0003's three Codex briefs on local main. Check its commits since 564652a against each brief and run all four suites. Then do the backlog step before release: d0003's six entries go from planned to done and are removed with their roadmap lines, and the run notes and proposals are read into the backlog. Plan it first; nothing is pushed.

## The check of Codex's three briefs

Run on `main` at `f0ffcdf`, every suite with `TMPDIR` from `<check> temp`:

- Suites: common 154 tests, Claude 96, Codex 363, tools 39: all OK.
- Each Codex brief's own `test:` passes: phase 1, 1 test and "text ok"; phase 2, 96 tests;
  phase 3, 25 tests.
- The briefs' leftover greps find nothing; `claude plugin validate claude` passes;
  `python3 tools/backlog.py check` 91 entries, 0 errors; `bash tools/leak-check.sh` 0 hits.
- `amc/d0003/phase-1` to `phase-3` are merged into `main`; no phase branch is open.
- Every Codex commit stays inside its brief's `files`, plus its records under
  `docs/supporting/codex-d0003-phase-<n>/` and the maintainer's `codex/CHARTER.md` wording
  (`eae26a7`).

Gaps, by brief. "Confirmed" means read in the code at `f0ffcdf`.

**Phase 1** (`phase-1/codex-brief.md`): matches the brief.

**Phase 2** (`phase-2/codex-brief.md`, the Codex reviewer every lap):
- P2-1. "Claude cannot run" counts only when the `claude` executable is proven absent; a failed
  preflight, a failed `claude` command or a non-zero exit stays a blocker. The brief left this to
  Codex's plan. Confirmed. Kept by the owner (question 2).
- P2-2. `codex/reference/host-codex.md` → "Settings" says to skip "the common settings page's
  Claude-edition reviewer choice and reviewer role binding"; `common/reference/settings.md`
  offers neither. `codex/tests/test_host_layer.py` `CodexReviewerSettings` pins the sentence.
  Confirmed.
- P2-3. A lap under `always` records `preferred_reviewer: claude`
  (`codex/scripts/amc_review_records.py:159`, from the receipt's `basis.preferred`). Confirmed.
- P2-4. Behaviour beyond the brief: the continuity qualification returns `unavailable` when the
  selected reviewer is not Claude, so under a Claude usage stop too
  (`codex/scripts/amc_review_session.py:624-628`, confirmed); `review_budget_preflight` reuses a
  saved qualification (`codex/scripts/amc_preflight.py:33`); `preflight`'s synthetic review no
  longer passes model and effort; the lap's start line says "independent Codex reviewer"
  (`codex/scripts/amc_review.py:921`). The last three were confirmed in `c17618e`'s diff while
  the handover was written.
- P2-5. `executable_availability`'s `path` and `cwd` branches (`codex/scripts/amc_review.py:779-797`)
  are reached only by tests: its one production call (`:830`) passes neither. Confirmed.
- P2-6. Tests weaker than the brief asked:
  - the `amc.json` refusal asserts a bare `check.CheckError`
    (`codex/tests/test_review_policy.py:418`), which an unknown key raised before the change
    (confirmed);
  - "under the default a Claude `stop:` still falls back and `never` still stops" is not in
    `CodexReviewerChoice`;
  - the `always` binding is compared with `state.settings(...)['reviewer_fallback']` (`:494`),
    read from the code under test, not with the brief's `gpt-6.1-sol`/`xhigh`;
  - `CodexReviewerSettings` checks `fallback` and ` (Recommended)` separately, not
    `fallback (Recommended)` (`codex/tests/test_host_layer.py:254`).

**Phase 3** (`phase-3/codex-brief.md`, the Codex marketplace package):
- P3-1. `codex/reference/offerings.md:14` still says "No marketplace publication in this
  iteration". Confirmed.
- P3-2. The "Project files" roots text rests on an update removing the old install folder,
  which no record shows observed; Codex's plan says cache clean-up "were not exercised"
  (`docs/supporting/codex-d0003-phase-3/plan.md:25`).
- P3-3. The package and its identity hash include `claude/.claude-plugin/icon.png`
  (`codex/scripts/amc_package.py:16`, `EXTRA_FILES`). Confirmed.
- P3-4. Tests: "never `claude-package`" is asserted only on the discovered marketplace file
  (`codex/tests/test_shared_runtime.py:532`), not on the package builder; nothing asserts that a
  build leaves no tag or extra ref in its destination; the roots paragraph is written twice, in
  `codex/reference/host-codex.md` and `codex/templates/project-agents.md`.
- P3-5. Codex's proposed root `README.md` and `AGENTS.md` wording
  (`docs/supporting/codex-d0003-phase-3/review.md` → "Maintainer wording and remaining
  boundaries") is not applied: question 3.

Codex's follow-ups (questions 1 and 2) are B133, handed over in
`docs/supporting/after-d0003/codex-handover.md`; Codex's root wording (question 3) is B134.

## The run notes and the proposals

`docs/supporting/amc-notes.md` lines 121 to 141 (2026-12-01 to 2026-12-07), and the four ideas
then in `docs/PROPOSALS.md`, each checked against `main` at `f0ffcdf`.

| Note | Where it went |
|---|---|
| line 121, absolute paths in records | fixed: `common/reference/stage-common.md:93` "Never an absolute path" (d0002 phase 3); recorded only |
| line 122, the decision body and known-issue lines | B44, a fact |
| line 123, bulk rewrites too large to read | B39, a fact |
| line 124, a builder hands back while its command runs | B124, new |
| line 125, a checker quotes private names | B125, new |
| line 126, a round read through the diff's hunks | B39, a fact |
| line 127, a placeholder builder report | B105, a fact |
| line 128, a builder removed a probe folder | fixed: d0003 phase 1 removed the clean-up rule (`0f9d2b5`) and added "Run boundary" (`cdf9495`); recorded only |
| line 129, known-issue lines in fresh words | B44, a fact |
| line 130, a decision made before lap 1 | B13, a fact |
| line 131, a reviewer may quote a removed private name | B125, new |
| line 132, review inputs beyond "Read only" | B13, a fact |
| line 133, a known-issue line breaks a later brief's test | B53, a fact |
| line 134, `read:` names a file not opened | B39, a fact |
| line 135, the merge question and "local" | B126, new |
| lines 136 and 137, the progress page without the Artifact tools | B127, new |
| lines 138 and 139, charter and procedure changes in AMC's own runs | B128, new |
| line 140, a Codex brief's file outside `codex/` | B61, a fact |
| line 141, `pass` with no `read:` line | B39, a fact |

The ideas, word for word as they stood in `docs/PROPOSALS.md` (removed when read):

- 2026-12-03 — pin the CI workflow's actions by commit SHA, not by major tag — supply-chain hardening for the public repo; neither the spec nor intake asks for it
  - B130, new.
- 2026-12-07 — `claude/AGENTS.md` → "At each new Claude Code or Codex release" step 1 also names CI's version pins (`.github/workflows/ci.yml` "Install the CLIs") — d0003 phase 3's briefs writer saw the procedure leave them out; phase 3 bumps them by hand (row 5) and no step asks for it again
  - B129, new.
- 2026-12-07 — refresh the tool versions `codex/AGENTS.md` and `codex/reference/host-codex.md` name (Codex 0.166.0, Claude Code 2.1.319) — d0003 phase 3's briefs writer saw them behind the installed 0.174.0 and 2.1.337; the Codex edition's area, for Codex to plan
  - B131, new.
- 2026-12-07 — the build stage could start each builder with the Agent tool's `isolation: worktree` and the setting `worktree.baseRef: "head"` (docs `worktrees.md` → "Choose the base branch"), not `git worktree add` — d0003 phase 3's tool-facts re-check found the setting on Claude Code 2.1.337; it branches from the session's `HEAD`, never a named branch, and AMC names each brief's branch and worktree path itself
  - B132, new.

## The questions, word for word

Asked with AskUserQuestion in the same session, all four at once. Each option is given as its
label, then its description.

- Question: "Codex's d0003 work passes every suite and its brief tests, but my check found small gaps its briefs didn't catch. Reviewer setting: a Codex settings line skips a Claude choice the shared settings page never offers; an 'always Codex' lap still records Claude as the preferred reviewer; four tests are weaker than the brief asked; some code only tests can reach. Marketplace: codex/reference/offerings.md still says 'No marketplace publication in this iteration'; Codex's package hashes Claude's icon; two package tests are weaker than asked; it never saw an update remove the old install folder. Nothing is pushed. What happens to these?"
  - Options: "Codex fixes before release (Recommended)" — "I write a handover file for Codex, with a Now backlog entry pointing at it (as for the CI test fix). You start Codex, and I check its commits before the release. The release waits for this."; "Backlog entry, Next" — "One entry in the Codex edition's area lists them, and the release goes ahead without them."; "Release as is" — "They stay recorded in this step's notes only, with no entry."
  - Answer: "Codex fixes before release (Recommended)" (option you chose)
- Question: "In Codex's reviewer change, 'Claude cannot run' counts only when the claude program is proven missing. A failed preflight, a failed claude command or a non-zero exit stays a blocker that stops and asks you. The Claude edition switches to its own reviewer in all three cases. The brief left this choice to Codex's plan, and Codex's review passed it. Keep Codex's narrower rule?"
  - Options: "Keep it (Recommended)" — "An error that may be passing stops and asks you, rather than the run switching reviewer quietly. Nothing changes."; "Widen to match Claude's" — "Codex also switches to its own reviewer on a failed preflight, a failed command or a non-zero exit. This goes to Codex with the gaps above."
  - Answer: "Keep it (Recommended)" (option you chose)
- Question: "Codex proposes two texts only you can add. Root README: once the Codex package is published, install it with `codex plugin marketplace add chironmind/agents-of-mass-construction`, then `codex plugin add amc@amc-codex`. Root AGENTS.md: a release step that builds the codex-package branch with codex/scripts/amc_package_release.py into a local bare repo under codex/.package/, which you then push. Neither is applied. Here a change to AGENTS.md is made as a deliverable. Where does it go?"
  - Options: "Backlog entry, Now (Recommended)" — "Whichever release first publishes the Codex package needs both texts. Until then the guide's step, where Codex rebuilds and reinstalls its package locally, stays true."; "Backlog entry, Next" — "The same entry, but publishing the Codex package is not tied to the next release."; "Apply both by hand now" — "I edit README.md and AGENTS.md on main in this step, citing your answer. This bypasses the deliverable rule for these lines."
  - Answer: "Backlog entry, Now (Recommended)" (option you chose)
- Question: "The 21 new run notes and 4 proposals give nine new backlog entries. Another 12 notes add facts to six existing entries: review inputs, what a change's full round reads, known-issue lines, known-issue fixes, a brief built by the other vendor, and placeholder builder reports. Two notes are already fixed. Proposed Next: builders hand back while a command still runs; private names copied word for word into records; the merge question says the merge is local; the progress page through the claude-artifacts tools; charter and procedure changes a phase makes in AMC's own runs; the release re-check bumps CI's version pins. Proposed Later: CI's actions pinned by commit; refreshing the tool versions Codex's guide names; builder worktrees through the Agent tool. Agree?"
  - Options: "As proposed (Recommended)" — "Each Next item cost a d0002 or d0003 run a retry, a resume or a question of yours. The Later three are ideas that have cost nothing yet."; "All nine Next" — "The three ideas join the Next list too."; "Merge question Now" — "As proposed, but the merge question saying 'local' moves to Now, so it goes in before the next deliverable."
  - Answer: "As proposed (Recommended)" (option you chose)
