---
type: risks
summary: No high risks; medium - the Codex handoff is the last step and no review meets common after it, so its end condition and its start condition must hold exactly as the plan words them.
phase: 6
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.332, Codex 0.172.0
high: 0
medium: 1
low: 5
---

# Risk report: phase 6's plan

One section per risk question, in the questions' order (RULE-29).

## 1. Safeguards

- **Risk level:** none
- **Evidence:** Read the plan and spec. The phase edits scripts, tests, the page and texts of the plugin. The new tests
  use neutral values (`x`, `d0002`, `First`, `Second`, `../x`, `soon`); nothing is fetched or generated third-party
  content.
- **Mitigation:** none needed.

## 2. Live content

- **Risk level:** none
- **Evidence:** Every check is a local `unittest` run (the spec's `checks`) over temporary git repositories. Ran the
  three suites here (command and result in 6): all local. The re-measure in the plan is local Git. The Codex
  handoff needs a Codex session reaching its provider; that is the work's own tool (see 4). Reviews run read-only.
- **Mitigation:** none needed.

## 3. Secrets

- **Risk level:** none
- **Evidence:** No row reads or writes a key, token or account. Row 2 keeps `usage_status`'s windows, which come from
  the status-line snapshot, not a credential. The plan's test values are not secrets.
- **Mitigation:** none needed.

## 4. Sandbox limits

- **Risk level:** low
- **Evidence:** Each brief sets `TMPDIR` to `~/Projects/amc-probes/<name>/`; `ls ~/Projects/amc-probes` shows it
  exists (460K, earlier gate folders). A sandboxed builder may block that write; no row needs a device, port or
  browser. The Codex suite runs with `PYTHONDONTWRITEBYTECODE=1`. Row 5's handoff needs a Codex session that can write
  and commit in `codex/`; I did not start one. Phase 4 and phase 5 ran such handoffs (phase 5's report, section 4).
- **Mitigation:** none needed; the handoff's start condition already says Codex does not start, and says so, when a
  command fails.

## 5. Missing tools

- **Risk level:** none
- **Evidence:** `command -v python3 git` found both: Python 3.12.3, git at `/usr/bin/git`; `claude --version` 2.1.332,
  `codex --version` 0.172.0. The scripts are standard library only; no row adds an import (row 2 loads LINE's
  `_epoch` by path with `importlib.util`, removing HOST's copy, standard library).
- **Mitigation:** none needed.

## 6. Size and time

- **Risk level:** low
- **Evidence:** `wc -l`: `amc_check.py` 1500, `amc_host.py` 651, `progress.html` 640, `test_amc_check.py` 1388,
  `test_deliverables.py` 282, `test_usage.py` 614, `test_host_layer.py` 274. Row 1 (about 80 lines of CHK, eight tests,
  three files, S23-S31 across 1500 lines) is the largest; row 4 now also builds B10's compact-skips-usage item, in the
  same three files, which adds a small signature change and one test. Ran from the repo root with `TMPDIR=~/Projects/amc-probes/<dir>` (outside `/tmp` and this repo, removed
  after) and `PYTHONDONTWRITEBYTECODE=1`, as `python3 -m unittest discover -s <edition>/tests`: common 126 tests OK in
  2.7 s, Claude 55 OK in 0.8 s, Codex 304 OK in 147 s and 152 s (two runs). Rows 1 and 4 run all three, so each
  brief's checks stay under 5 minutes. `status --host claude` takes about 6 s per the plan's re-measure, which
  row 2 removes. An earlier run with `TMPDIR` inside this repository (`docs/supporting/temp/`)
  failed one common test, `test_revision_tracks_head_independently_of_working_tree` (`test_amc_check.py:622`); that
  was my setup, not the plan, and the timings above are from the compliant runs.
- **Mitigation:** none needed; if row 1's brief exceeds 150 lines in the briefs stage, split it as `_issue_parts` and
  `_list_items` (S26) first, then the laps and run lock (S23-S24, S27, S29-S31).

## 7. Shared resources

- **Risk level:** medium
- **Evidence:** Rows 1, 2 and 3 run in parallel in wave 1 and share no file (the plan's briefs table: CHK/TC/TD, HOST/TU,
  PAGE/host-claude.md/TH); row 4 shares CHK, TC and TD with row 1, in the next wave; each brief has its own probes folder.
  `git worktree list` shows only the main checkout and `git branch --list 'amc/d0001/brief/*'` is empty, `git status
  --porcelain` clean at `ccd15fec`. The shared resource is the one working tree on `amc/d0001/phase-6` that row 5's
  Codex session then writes in, with no Claude brief after it. The plan states the start commands and the end
  (`git diff --stat <HEAD before Codex writes>..HEAD -- common claude tools` empty). What no step then checks: Codex's
  change meets row 1 and row 4's results only as handoff 1 words them, and `codex/tests` pin `check.project_status`,
  `_reviews` and `issue_provenance` (the plan's table). Rows 1 and 4 run the Codex suite in their own `test`, so a failure caused by
  the Claude rows is found early. The residual risk is Codex's own change, the last step: a failure of the Codex suite
  or a non-empty `git diff --stat ... -- common claude tools` is found only after the Claude briefs have merged, and
  no Claude brief follows (row 5). That is medium: it can force a blocker and rework, and the Codex suite takes about
  150 s to rerun.
- **Mitigation:** in row 5's handoff bullet "one checkable end", add that Codex lists by name, in `unsettled:`, each
  Codex test it changed and each that fails against `common` as rows 1 and 4 leave it. A failure that needs a change
  in `common/`, `claude/` or `tools/` is a blocker for the owner, who chooses a fix brief (RULE-16) or Codex's
  adaptation from a handoff (the spec's Constraints); the plan has no wave for a fix brief after Codex.

## 8. Terms and licences

- **Risk level:** none
- **Evidence:** The phase removes and merges code and text; nothing is fetched or republished.
- **Mitigation:** none needed.

## 9. Tool facts

- **Risk level:** low
- **Evidence:** `checked_with` (Claude Code 2.1.332, Codex 0.172.0) differs from `questions_for` (2.1.317, 0.166.0).
  `grep -n "^Checked 20" claude/AGENTS.md` in the release lists blocks from 2026-11-01 (2.1.316, Codex 0.165.0) to
  2026-11-19 (2.1.328); the latest Codex block is 0.167.2 (2026-11-17). The plan relies on worktrees under
  `.git/amc-worktrees/` and brief branch names (2.1.316 facts), on the Codex handoff working as in phases 4 and 5,
  and on the HOST usage reader's transcript and session formats, which row 2 narrows to the status-line snapshot
  for `status`. No fact is known to have changed; none was re-probed on 2.1.332 or 0.172.0.
- **Mitigation:** none needed beyond the maintainer's re-check at release; the handoff's own end condition is the live
  check on Codex 0.172.0.

## Further findings

### `_lap_sessions` keeps its own lap-file pattern (low)

- **Risk level:** low
- **Evidence:** Row 1 makes one `LAP_FILE`, `lap-([1-9][0-9]*)\.md`, for the three common readers. HOST
  `_lap_sessions` (`amc_host.py:362`) reads `re.fullmatch(r"lap-(\d+)\.md", path.name)`, so HOST differs from
  `LAP_FILE` for `lap-0.md` and `lap-01.md`; of the old common readers only `_reviews` counted them (CHK `:987`), while
  CHK `:882` and `:933` already use `[1-9][0-9]*`. Row 2 and row 1 run in parallel, so row 2 cannot use row 1's
  constant; S3's leftover search does not cover it. HOST reaches the common module through the global `core` the
  loader sets (documented at `amc_host.py:4`; used in `_lap_sessions` at `:356`, with `# noqa: F821`).
- **Mitigation:** add HOST and the test file to row 4 (wave 2, after row 1 made `LAP_FILE`): `claude/scripts/amc_host.py`
  and `claude/tests/test_usage.py` (which pins `_lap_sessions` at `:179`, `:595-607`) join row 4's files, no overlap
  with row 3 or row 5. `_lap_sessions` matches `core.LAP_FILE.fullmatch(path.name)` and takes the lap from its group,
  with a test that `lap-0.md` and `lap-01.md` are not counted. Line 362 moves after row 2; cite the function. If row 4
  then exceeds the briefs stage's size, make it a row of its own in wave 2.

### Plan line numbers are read at `33b02e1d`, not at HEAD (low)

- **Risk level:** low
- **Evidence:** `git diff --stat 33b02e1d HEAD` shows four files, three under the deliverable's folder
  and `docs/PROPOSALS.md`; no file under `common`, `claude`, `codex` or `tools`, so no code moved. `docs/KNOWN-ISSUES.md` still has 64 list
  lines, all six parts when split with `" — "` (checked with Python). `WINDOWS` appears only at HOST `:47` and PAGE `:226,
  473`, as the plan says. Rows 2 and 3 shift lines in HOST and PAGE that S2's leftover list names by line.
- **Mitigation:** none needed; the leftover check lists lines, but each brief rechecks them and S1 to S4 are
  matched by content.
