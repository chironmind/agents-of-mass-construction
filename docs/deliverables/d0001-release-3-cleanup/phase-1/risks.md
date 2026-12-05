---
type: risks
summary: Medium - the build does not pause for Codex's handoff unless `wave` is added to `stops`, and brief 6 (the module merge) is large; no high risks.
phase: 1
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.330, Codex 0.167.2
high: 0
medium: 2
low: 3
---

# Risk report: phase 1's plan (unused-code)

One section per risk question, in the questions' order (RULE-29). Spec-level answers
(`../risks.md`) are not repeated unless the plan changes them.

## 1. Safeguards

- **Risk level:** none
- **Evidence:** read `plan.md`. The six briefs delete Python code, tests and guide lines and
  re-point backlog entries. No fixture content beyond code and markdown.
- **Mitigation:** none needed.

## 2. Live content

- **Risk level:** low
- **Evidence:** the plan's checks are the local suites and `tools/backlog.py check` (run just
  now: "61 entries, 0 errors"). The only outside dependency is Codex, which must change
  `codex/` between waves 1 and 2 (handoff 1), and the review laps, which need the network
  and Codex's usage limit. The usage gate's reading (`amc_check.py --host
  amc-release/claude budget --codex-laps 1`, run just now) printed `ok`; the reading
  moves, so it is a snapshot, not a promise for later laps.
- **Mitigation:** none to the design. RULE-32's usage gate repeats this reading before each
  batch; no step is added.

## 3. Secrets

- **Risk level:** none
- **Evidence:** the plan names no key, token or account. Suites are stdlib-only.
- **Mitigation:** none needed.

## 4. Sandbox limits

- **Risk level:** low
- **Evidence:** the plan names `TMPDIR=~/Projects/amc-probes/<dir>` for every brief and the
  handoff; `~/Projects/amc-probes` exists. Codex edits `codex/` in this checkout, which a
  sandbox may refuse. No GPU, server, browser or port is needed.
- **Mitigation:** none needed beyond the plan's. A refusal is put to the owner, not worked around.

## 5. Missing tools

- **Risk level:** none
- **Evidence:** `command -v` found `git`, `python3`, `claude` (2.1.330) and `codex` (0.167.2).
  The plan uses only these, `git grep` and `tools/backlog.py`.
- **Mitigation:** none needed.

## 6. Size and time

- **Risk level:** medium
- **Evidence:** `wc -l`: `amc_check.py` 1759 lines, `amc_readiness.py` 269, `amc_context.py`
  518, `test_amc_check.py` 1338, `test_readiness.py` 519. Brief 6 (wave 4) merges
  `amc_readiness.py` into `amc_check.py` (renames four functions and every private helper),
  builds `committed()` for four sites, edits `amc_context.py`, three test files plus
  `test_host_layer.py`, and re-points four `docs/BACKLOG.md` Touches lines (`amc_readiness.py` in B3, B20, B21,
  B22: lines 128, 796, 824, 852; B4's line 189 stays). It is the biggest
  brief and has the plan's longest list of "keeps its error text" conditions
  (`plan.md` "S22 and S35"). One subagent's context may not hold it, and a miss leaves the
  old module or a duplicate helper behind, which is the owner's concern ("leftover code").
  Brief 5 (S6, S7, S10, S12) is smaller but also edits both big files. I did not run the
  suites, so build times are unchecked; none looks near 5 minutes.
- **Mitigation:** split brief 6 in two sequential briefs, S22 (`committed()` and its four
  callers) then S35 (the move and renames), with no handoff needed since brief 2's names
  already exist. Add to each of briefs 3 to 6 a leftover check: `git grep` of every name it
  removes (`cmd_deliverables`, `_saved_review_json`, `REVIEW_ROOT`, `OLDER`,
  `readiness_policy`, `amc_readiness`) over `common`, `claude`, `codex`, `tools`, the guides and
  `docs/` (outside `docs/supporting`) returns nothing but what the plan says stays
  (`docs/KNOWN-ISSUES.md`, `docs/BACKLOG.md` B4's line 189 and B44's prose, records).

## 7. Shared resources

- **Risk level:** medium
- **Evidence:** `amc.json` has `stops: [plan, merge]`, so the build does not pause after
  wave 1. The plan needs Codex to edit `codex/` in this same checkout and commit before wave 2
  (`plan.md` "Codex handoff 1"); if wave 2 starts first, brief 4 (S11) breaks
  `codex/tests/test_review_policy.py:268-278` and the Codex suite fails; I confirmed the
  Codex lines the plan lists are still present: `codex/scripts/amc_run.py:813, 850` read
  `status['review_policy']`, `codex/tests/test_iteration.py:601` uses `check.REVIEW_ROOT`,
  and `codex/scripts/amc_policy_adoption.py:15, 38, 136` call `check.readiness_policy`. The
  wave rules otherwise hold: wave 1 briefs share no file (brief 1: demo files, guides,
  `test_host_layer.py`, BACKLOG; brief 2: handoff file, `amc_check.py`, `test_readiness.py`)
  and so do wave 2's. Claude's briefs and Codex share the working tree and index, so they
  must not run together.
- **Mitigation:** recommend the plan's option (a), adding `wave` to `stops` before the build
  and removing it at the phase's merge; the owner chooses between (a) and (b) at the plan's
  stop, and no one edits `amc.json` before then. If the owner chooses (b) (keep `stops`), the
  build is stopped by hand once wave 1 has merged, and the handoff condition below applies
  unchanged. Also state in the handoff that wave 2 must not start
  until `git status` is clean and Codex's suite passes under `TMPDIR` in `amc-probes`.

## 8. Terms and licences

- **Risk level:** none
- **Evidence:** the plan deletes the project's own code; git history keeps it.
- **Mitigation:** none needed.

## 9. Tool facts

- **Risk level:** low
- **Evidence:** `questions_for` (Claude Code 2.1.317, Codex 0.166.0) differs from
  `checked_with` (2.1.330, 0.167.2). The plan relies on `claude/AGENTS.md` -> "Verified tool
  facts" for worktrees from the phase branch and the summary guard, both last checked on
  2.1.316/0.165.0, older than `questions_for` (block header of 2026-11-01 at
  `claude/AGENTS.md:110`). Brief 1 also edits that section (it removes the `audit.py` and
  `restart.py` clauses, which describe 2.1.316-era runs), so it deletes evidence dated before
  `questions_for`. I did not re-probe any fact.
- **Mitigation:** brief 1 keeps each fact's date and version when it removes only the
  demo-tool clauses; the release checklist re-checks the rest.

## Leftover-code check (the owner's concern)

Inspected, not a question: `git grep` of `restart.py`, `audit.py` and their tests outside
`docs/supporting` and the deliverable's `supporting/` finds, besides the four files, only
`claude/AGENTS.md` (lines 37, 53, 54, 180, 197, 198, 311), `docs/BACKLOG.md:909`
(`test_restart.py`), `docs/GLOSSARY.md:18` and this deliverable's own files. Two more places
come from the plan's list for brief 1, not from the grep: `claude/tests/test_host_layer.py:215`
(the `"demo"` folder scan) and root `AGENTS.md` lines 23 and 146 ("demo tools"). `codex/README.md:173, 209` name Codex's own `amc_audit.py`, which is not
the demo tool: a final grep for `audit.py` would false-hit it, so match the full `demo/audit.py`.
The plan's own residue is stated: `docs/KNOWN-ISSUES.md:22, 28, 32` and `docs/BACKLOG.md:189` (B4's Touches line)
and `docs/BACKLOG.md:1439` will name `amc_readiness.py` after brief 6 and stay until phase `backlog-and-records`.
