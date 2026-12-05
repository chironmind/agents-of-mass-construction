---
type: risks
summary: No high risks; medium - Claude and Codex share one working tree across the handoff, so its order must hold; and Codex's change is made before rows 6 and 7 land, so its suite meets their result only afterwards.
phase: 5
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.330, Codex 0.167.2
high: 0
medium: 2
low: 4
---

# Risk report: phase 5's plan

One section per risk question, in the questions' order (RULE-29).

## 1. Safeguards

- **Risk level:** none
- **Evidence:** Read the plan and spec. The phase edits scripts, tests and texts of the plugin. The new tests use
  neutral values (`First`, `Second`, `first`, `x`, `a`*32, `../escape`); no fetched or generated third-party content.
- **Mitigation:** none needed.

## 2. Live content

- **Risk level:** none
- **Evidence:** Every check in the plan is a local `unittest` run, `claude plugin validate claude` or `tools/backlog.py
  check`; the new tests use a temporary git repository. The Codex suite runs locally. The Codex handoff step starts a
  Codex session, which needs its provider's network; that is the work's own tool, covered in 4. Reviews run read-only.
- **Mitigation:** none needed.

## 3. Secrets

- **Risk level:** none
- **Evidence:** No row reads or writes a key, token or account; the plan's test values are not secrets.
- **Mitigation:** none needed.

## 4. Sandbox limits

- **Risk level:** low
- **Evidence:** Every brief sets `TMPDIR` to `~/Projects/amc-probes/<name>/`; `ls -d ~/Projects/amc-probes` shows it
  exists. A sandboxed builder may block that write. Row 4's lock test and row 1's tests use a temporary repository
  and a local `O_EXCL` file, with no device, port or browser. The Codex suite needs `PYTHONDONTWRITEBYTECODE=1`;
  `codex/tests/__pycache__` exists and `git check-ignore -v` shows `codex/.gitignore:1:__pycache__/` ignores it.
  The Codex handoff needs a Codex session reaching its provider and writing and committing in `codex/`; I did not
  start one. `claude/AGENTS.md` "Verified tool facts" records two real Codex 0.167.2 review laps (2026-11-17); they
  were read-only reviews, so they do not show that a session can write and commit in `codex/`. Phase 4 does:
  `phase-4/closeout.md` says the owner ran Codex on `phase-4/codex-handoff-1.md` and its change (`e039a853` through
  `d7027dd5`, 19 files under `codex/`) landed on the phase branch; `git log --format='%h %ad %an %s' --date=short main
  -- codex` lists the `codex/` commits from `e039a853` (`d7027dd5` touches no `codex/` file; the closeout gives the range through it) (2026-11-24, author ChironMind, the owner's identity, so the author does not tell
  Codex's from the owner's; the closeout does). A handoff of this shape ran and committed; on this machine's
  sandbox rules it is not re-proved here.
- **Mitigation:** if the Codex session cannot start or commit, the session stops and asks the owner; wave 3 does not
  start. Row 3's handoff already says Codex does not start and says so when a start condition fails; a probes-folder
  write failure is a stop, not a reason to move the folder.

## 5. Missing tools

- **Risk level:** none
- **Evidence:** `command -v python3 git claude codex` found all four: Python 3.12.3, Claude Code 2.1.330, codex-cli
  0.167.2. The scripts are standard library only; row 7 removes `hashlib` use and no row adds an import.
- **Mitigation:** none needed.

## 6. Size and time

- **Risk level:** low
- **Evidence:** The plan is 298 lines. `wc -l`: `amc_check.py` 1487, `amc_context.py` 508, `test_deliverables.py` 310,
  `test_amc_check.py` 1369, `test_takeover.py` 280. Row 1 (about 260 lines out of CTX, 280 of `test_takeover.py`, nine
  TD tests, six new tests, three files edited) and row 7 (six files, a layout change across CHK, HOST and two fixture
  files) are the likeliest to outgrow one builder's context. The plan states each fits 150 lines. The suites, with
  the Codex suite in rows 1 and 4 to 8, were not timed. The row 8 sweep runs nine searches.
- **Mitigation:** if the row 1 or row 7 brief exceeds 150 lines in the briefs stage, split it as script change then
  test change, in that order; flag any single run over 5 minutes before launching it.

## 7. Shared resources

- **Risk level:** medium
- **Evidence:** Claude briefs and Codex's handoff share one working tree and index on `amc/d0001/phase-5`. The plan
  orders them (waves 1-2 merge, Codex hands in, then wave 3) and gives the start and end conditions as commands.
  `git status --short` is clean at 48313ed2; `git worktree list` shows only the main checkout; `git branch --list
  'amc/d0001/brief/*'` is empty. Rows 1 and 2 share no file; rows 1, 4, 6 and 7 share CTX, CHK and TD in four
  different waves; rows 4 and 5 share none. The probes folders are one per brief. The Codex suite could write
  `__pycache__` under `codex/` without the flag, which the plan sets.
- **Mitigation:** the plan's wave-3 condition (a `codex/` commit after row 3's merge, a clean main checkout, no other
  worktree) is the control; every brief's Codex suite run carries `PYTHONDONTWRITEBYTECODE=1`. Add to row 3's handoff end
  that Codex touches nothing in `common/`, `claude/` or `tools/`, which `git diff --stat <start>..HEAD -- common claude
  tools` shows empty.

## 8. Terms and licences

- **Risk level:** none
- **Evidence:** The phase removes code and text; nothing is fetched or republished.
- **Mitigation:** none needed.

## 9. Tool facts

- **Risk level:** low
- **Evidence:** `checked_with` (Claude Code 2.1.330, Codex 0.167.2) differs from `questions_for` (2.1.317, 0.166.0).
  `grep -n "^Checked 20" claude/AGENTS.md` lists blocks from 2026-11-01 (2.1.316, Codex 0.165.0) to 2026-11-19 (2.1.328);
  the Codex block is 2026-11-17 at 0.167.2, equal to `checked_with`. The plan relies on worktrees under
  `.git/amc-worktrees/` and branch names `amc/<id>/brief/phase-<N>/<slug>` (2.1.316 facts), and on `claude plugin
  validate` (the checks). The questions at stake are 4 (sandbox limits) and 7 (shared resources), which rest on the
  2.1.316 worktree facts and on the Codex handoff. No fact is known to have changed, but none was re-probed on
  2.1.330 or 0.167.2; I only read `claude/AGENTS.md`.
- **Mitigation:** none needed beyond the maintainer's re-check of the questions at release; this deliverable's final
  review on Codex 0.167.2 is the live check.

## Further findings

### Codex's change precedes rows 6 and 7, which it must survive (medium)

- **Risk level:** medium
- **Evidence:** The plan's "Codex in step" says Codex tests against common "as wave 2 leaves it, rows 4, 6 and 7 only as
  the handoff words them". Rows 6 and 7 remove `require_current_context`, `.index_hash`, `.pin`, `.layout` and the
  legacy `d0001` after Codex's commit. `git grep` over `codex/` for those names gives 43 lines in 12 files (C1; matches
  the plan's count), plus Codex's test fixtures without an index (C4's 106). Codex's `Controller.recover` has more
  call sites than row 3 lists: `git grep -n '\.recover(' -- codex` gives 22 (`amc_run.py` 1, `test_iteration.py` 5,
  `test_pbbm.py` 3, `test_questions.py` 4, `test_runtime.py` 9); row 3 names `amc_run.py:330` (the definition, not a
  hit), `amc_run.py:753` and 7 test lines, so it lists 8 of the 22 and 14 are unlisted (also the plan checker's G2-1, `supporting/gates/phase-5/plan.md` → `## Round 2 (recheck)`).
  Rows 6 and 7 are checked against the Codex suite only after Codex's work, so a wrong prediction is a blocker.
- **Mitigation:** add to row 3's handoff that Codex lists, in `unsettled`, each Codex call it keeps that reads an
  index entry's `layout` key or a missing index (C4 lines it does not remove); row 7's `test` runs the Codex suite and
  names any failure under `unsettled:`. Add that row 3's handoff names all `.recover(` call sites by `git grep -n
  '\.recover(' -- codex`, or says "every call site", so Codex is not handed an incomplete list. The plan's blocker rule (fix brief or Codex handoff 2) covers the outcome.

### Line numbers are read at 2d72a935, not at HEAD (low)

- **Risk level:** low
- **Evidence:** `git diff --stat 2d72a935 HEAD` shows five files, all under `docs/deliverables/d0001-release-3-cleanup`
  (the plan, gate records, the spec change, issue candidates); no code moved. S1's 64 lines and C1's 43 recount as the
  plan states.
- **Mitigation:** none needed; each brief rechecks lines, and waves 3 to 6 edit files that earlier waves shift, so the
  briefs name ranges by function and content as well as line.
