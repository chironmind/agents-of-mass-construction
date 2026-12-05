---
type: risks
summary: Medium - the private list the leak check needs does not exist yet and only the user can write it; brief 2 is the largest single brief.
phase: 1
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.334, Codex 0.172.0
high: 0
medium: 2
low: 4
---

# Risk report: phase 1's plan (personal-data)

## 1. Safeguards

- **Risk level:** low
- **Evidence:** Read the plan and the spec. The content is source code, records and synthetic
  fixtures (`Lantern`, `example-forge`, `EXF`, `example.invalid` emails); the plan builds
  synthetic home paths and emails at run time. Nothing fetched or generated is sensitive. The
  low is the 110 files of Codex-plugin records brief 3 rewrites (`docs/supporting/codex-plugin/`):
  past records of reviews may quote refusal or safeguard text, which a builder would only
  rewrite by script, not act on. Not read here (barred).
- **Mitigation:** none needed. Keep the builders to the script's summary lines, not the
  record text.

## 2. Live content and sandbox limits

- **Risk level:** medium
- **Evidence:** No network step; the plan sends nothing to GitHub. The plan checked the Codex lap
  sandbox itself (`codex exec -s read-only`): Python lists `~/Projects`, reads `~/.config`, cannot
  write there. I did not re-run it (no Codex launch allowed). `git grep`-free checks: no
  `sandbox` key in the user's or the project's Claude Code settings files (`grep -c`, 0 in each),
  so builders' Bash is unsandboxed. The step that needs something outside the repo: the
  rewrite writes `~/.config/amc/leak-check-labels.txt` from five parallel wave 3 builders (an
  `fcntl` lock and `os.link`, both present here), and every leak check run reads
  `~/.config/amc/leak-check-private.txt`. `ls ~/.config/amc` shows the folder does not exist, so
  there is no private list. The plan knows (wave 2's test fails without it, the session asks
  the user), but until the user writes it wave 2 and its test cannot pass. If a builder's
  worktree or a later sandbox hides `~/.config`, the check reads that as "no private list" and
  passes on committed patterns only: a silent weaker pass.
- **Mitigation:** the user writes the private list before the plan stop's approval (the session's
  procedure puts the plan's requirements to the user at the stop), so wave 2 is not held at its
  test. The plan already has brief 2's test run `python3 tools/leak_check.py tools` and require
  exit 0 with `run-time names: read`, and each cleanup brief's test 2 require the same, and it
  says "run-time names: read" for brief 8's whole-repo run. Nothing else is missing.

## 3. Secrets

- **Risk level:** low
- **Evidence:** No key or token is used. The private list and the labels file hold the names the
  phase removes, so they are secrets of a kind: both live outside the repo, at `~/.config/amc/`,
  never tracked. The plan's output rule withholds matched text, the user name and project names,
  with a stdout test. The risk is a builder pasting the private list into a brief report or a
  gate record: the d0001 gate records show quoted paths get committed (149 files per the plan).
- **Mitigation:** none needed beyond the plan's tests; tell builders in each brief never to
  print the private or labels file.

## 4. Missing tools

- **Risk level:** low
- **Evidence:** `command -v`: `python3` (3.12.3), `git`, `gh`, `claude` (2.1.334), `codex`
  (0.172.0). The plan uses only the standard library (`fcntl`, `os.link`, `getpass`, `re`),
  all present on Linux. `tools/` holds `backlog.py` and `test_backlog.py`, so the new files
  sit in an existing test folder. No `.github/` exists, so no CI file to compare yet; the spec's
  CI install pins `claude` 2.1.333, this machine is now 2.1.334 (phase 2's concern, not this
  one's). The CI mode (committed patterns only) is tested by the plan's absent-private-list case.
- **Mitigation:** none needed in this phase. Phase 2's plan re-checks the pins.

## 5. Size and time

- **Risk level:** medium
- **Evidence:** Plan read. Brief 2 is the largest: six rewrite rules, a link check before and after
  across a temp git repo, a labels file with locking and an append rule, `git mv`, a rescan, and its
  own test file, in files brief 1 also holds. Brief 1 has seven test groups. The cleanup briefs are
  sized in the plan: 110, 175, 152, 123 files; script-run, so a builder's context holds
  summaries, but a scan prints one line per hit (1239 lines for brief 3) and a builder that
  reads all of them would fill its context. Time: the whole-repo scan took 2.1 s on 3308
  files (plan's figure; `git ls-files | wc -l` now gives 3312). Each cleanup test also runs the
  four suites, five at once in wave 3; I did not time them. No single run seems near 5 minutes.
- **Mitigation:** split brief 2 in two (the rewrite's text rules and rename, then the links
  check and labels file) at the cost of a wave, or give it an explicit list of what the builder
  must not print. Tell cleanup builders to read only the scan's summary and `| head`.

## 6. Tool facts

- **Risk level:** low
- **Evidence:** `questions_for` (Claude Code 2.1.317, Codex 0.166.0) differs from `checked_with`
  (2.1.334, 0.172.0); `claude --version` and `codex --version` confirm the latter. The plugin's
  `claude/AGENTS.md` "Verified tool facts" begin at 2.1.316 and 0.165.0. The plan relies on:
  worktrees from the phase branch under `.git/amc-worktrees/` (a verified fact); `codex exec -s read-only`
  (`host-claude.md`'s review lap) and the plan's own sandbox read/write probe, which is not
  among the verified facts and was done on one release; `stops` holding `wave` (`amc.json`
  holds `plan`, `wave`, `merge`: matches); `claude plugin validate claude` as a check. None
  is a fact changed by the new releases that I can see.
- **Mitigation:** not this phase's work. Record the plan's sandbox probe in the project's
  maintainer notes (`docs/supporting/amc-notes.md`), so that at the next release re-check the
  owner can decide whether to add it to the "Verified tool facts" (`claude/AGENTS.md` in this
  source repository; agents never write to the plugin's folder during a run, charter RULE-25).
