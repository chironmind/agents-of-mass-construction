---
type: risks
summary: No high risks; medium - Claude and Codex share one working tree across the handoff, so its order must hold; and row 2 removes the controller flock beyond the spec's words, which the owner must answer.
phase: 4
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.330, Codex 0.167.2
high: 0
medium: 2
low: 4
---

# Risk report: phase 4's plan

One section per risk question, in the questions' order (RULE-29).

## 1. Safeguards

- **Risk level:** none
- **Evidence:** Read the plan and spec. The phase edits scripts, review texts and tests. The new tests use
  neutral values (`s-9`, `m-2`, `7c04e0d`, `x`); no fetched or generated third-party content.
- **Mitigation:** none needed.

## 2. Live content

- **Risk level:** none
- **Evidence:** Every check in the spec (`checks`) is a local `unittest`, `claude plugin validate claude` or
  `tools/backlog.py check`. The plan's new tests use a temporary project and a lock file. The Codex suite is
  run as a local suite. The Codex handoff step (wave 2 to wave 3) starts a Codex session, which needs its
  provider's network; that is the work's own tool, not fetched content, so it is covered in 4. Reviews of this phase run read-only through release 2's own check script.
- **Mitigation:** none needed.

## 3. Secrets

- **Risk level:** none
- **Evidence:** `git grep -n review_fallback -- '*.json'` outside `codex/tests` shows only `common/defaults.json:4`
  and old record metadata. No row reads or writes a key, token or account. The new test values are not secrets.
- **Mitigation:** none needed.

## 4. Sandbox limits

- **Risk level:** low
- **Evidence:** Every brief sets `TMPDIR` to `~/Projects/amc-probes/<name>/`, outside the worktree and
  `/tmp`. `~/Projects/amc-probes` exists here. A sandboxed builder may block that write. Row 2's test holds
  an `fcntl.flock`, a local file lock that needs no device or port. The Codex suite must run with
  `PYTHONDONTWRITEBYTECODE=1`; `claude/tests/__pycache__` exists but is git-ignored.
  The Codex handoff step needs two things a sandbox could block: a Codex session reaching its provider's
  network, and writes and commits in `codex/` and the phase branch's `.git`. I could not verify either
  (no Codex session was started); the spec's sequential-handoff rule requires the step, and row 4 waits on
  Codex's commit, so a block there stops wave 3. Level low: `claude/AGENTS.md` records two real Codex 0.167.2 review laps
  on this machine (2026-11-17), though not under a sandbox.
- **Mitigation:** if the Codex session cannot start or cannot commit, the session stops and asks the owner; it
  does not start wave 3 or work around the block. Each brief's `test` states the probes folder and `PYTHONDONTWRITEBYTECODE=1` for the Codex
  suite (the plan does); a failure to write the folder is a stop to ask about, not a reason to move it.

## 5. Missing tools

- **Risk level:** none
- **Evidence:** `command -v python3 git claude codex` found all four; Python 3.12.3, Claude Code 2.1.330,
  codex-cli 0.167.2. `claude plugin validate claude` passed, with one warning (no `author` in `plugin.json`).
  Scripts are standard library only. `fcntl` is removed from `amc_context.py`, not added.
- **Mitigation:** none needed for this phase. The validate warning is not caused by it; the owner decides where a
  `plugin.json` author line is fixed, since every note on this deliverable is fixed.

## 6. Size and time

- **Risk level:** low
- **Evidence:** The plan is 270 lines (cap 300). `amc_check.py` is 1625 lines and `test_amc_check.py` 1370.
  Row 4 removes about 140 + 40 + 100 lines and adds three tests across five files; it is the likeliest to
  outgrow one builder's context, because it needs the Codex-handoff outcome and many line ranges that
  shift. The three suites plus the Codex suite run in every row-2, 4 and 5 `test`; I did not time them.
- **Mitigation:** if the row 4 brief exceeds 150 lines, split it in the briefs stage into the script change
  and the test change, in that order; flag any single run over 5 minutes before launching it.

## 7. Shared resources

- **Risk level:** medium
- **Evidence:** Claude briefs and Codex's handoff work share one working tree and index on
  `amc/d0001/phase-4`. The plan orders them (waves 1-2 merge, Codex hands in, then waves 3-4) and states the
  start and end conditions. Rows 1 and 2 run in parallel and share no file. Rows 1 and 4 both edit
  `common/tests/test_common_layer.py`, in different waves. Rows 2 and 5 both edit `amc_context.py`, in
  different waves. The probes folders are one per brief. `git status` (clean at 87637210) shows the tree
  is clean now. The Codex suite runs in the tree and could write `__pycache__` under `codex/` without the
  flag.
- **Mitigation:** the session checks `git status` clean and no building brief before it starts Codex and
  again before wave 3; a Codex handoff's own end names the committed state. Every run of the Codex suite
  carries `PYTHONDONTWRITEBYTECODE=1`.

## 8. Terms and licences

- **Risk level:** none
- **Evidence:** The phase removes code and text; nothing is fetched or republished.
- **Mitigation:** none needed.

## 9. Tool facts

- **Risk level:** low
- **Evidence:** `checked_with` (Claude Code 2.1.330, Codex 0.167.2) differs from `questions_for` (2.1.317,
  0.166.0). `claude/AGENTS.md` "Verified tool facts" has several blocks, the first at 2.1.316 and Codex 0.165.0 (2026-11-01), the
  latest at Claude Code 2.1.328 (2026-11-19) and Codex 0.167.2 (2026-11-17). The latest check for what the
  plan relies on: the worktree facts at 2.1.316; the reviewer flags and `codex-meta` at Codex 0.167.2, which
  equals `checked_with`. The plan relies on the worktrees under `.git/amc-worktrees/`, `claude plugin validate claude` (it ran at 2.1.330
  and passed), and `codex_lap_meta` writing `provider`, `session_id`, `model`, `effort` (a script, not a tool
  fact). It does not rely on a tool fact that the newer versions are known to change.
- **Mitigation:** none needed beyond the maintainer's usual re-check of the questions at release; this
  deliverable's final reviewer run on Codex 0.167.2 is the live check.

## Further findings (medium)

### Row 2 removes the controller flock beyond the spec's words

- **Risk level:** medium
- **Evidence:** `common/scripts/amc_context.py:233-237` is the only user of `amc-controller.lock` in `common`
  and `claude`; `codex/scripts/amc_manage.py:23` takes it. The plan names this as its own choice for the
  owner at the plan stop. After row 2 a Codex controller between stages and a Claude start in another
  process are no longer kept apart by the flock; the run lock stays (`amc_context.py:238-247`).
  `git grep -n -E "\.locked\(" -- common claude codex tools` lists `amc_context.py:299, 439, 515` (`start`,
  `recover`, `resolve_boundary`, all on `Lifecycle`) and Codex's own `amc_sites.py:207, 220` (another class).
  `recover` and `resolve_boundary` call `self.locked()` with `controller=False`, so they take the flock today
  and also stop taking it when row 2 lands in wave 1; phase 5 removes both.
- **Mitigation:** the owner answers the plan stop's question explicitly; row 2's new test keeps both
  outcomes (start passes beside a held flock, raises on a held run lock), so the choice is visible in tests.
  If the owner declines, row 2 moves after Codex's change, with row 5.

### Source lines are read at 861aafe4, not at HEAD 87637210

- **Risk level:** low
- **Evidence:** `git diff --stat 861aafe4 HEAD` shows only the plan and its gate record changed, so the line
  numbers still hold. Wave 3 and 4 builders start after Codex's commits and rows 1 and 2. Only two files'
  ranges move: `test_common_layer.py` (row 1's edit, then row 4's) and `amc_context.py` (row 2, then row 5).
  `amc_check.py`, which row 4 mostly edits, is touched by neither rows 1 and 2 nor Codex, so its ranges hold;
  no wave 3 or 4 brief edits `stage-common.md`.
- **Mitigation:** the plan already tells each brief to recheck lines before editing; the briefs state ranges
  by function name and content, not by line alone.
