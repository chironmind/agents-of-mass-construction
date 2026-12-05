---
type: risks
summary: no high or medium risks; low ones are the test file's temporary folders and git signing, tool-fact drift, CI's Claude Code pin one patch older than here, and brief 1's size
phase: 3
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.334, Codex 0.172.0
high: 0
medium: 0
low: 4
---

# Risk report: phase 3's plan (leak-check-rework)

## 1. Safeguards

- **Risk level:** none
- **Evidence:** Read the plan. The phase writes a shell script, one test file, wording for
  hand-in paths, an `AGENTS.md` line and one tool-fact bullet. The test file's names are made
  up (`Lantern`, `example-forge`, `EXF`, `example.*` emails) and home paths, emails and the user
  name are built at run time, so nothing sensitive is stored or generated. Ran
  `python3 -B tools/leak_check.py` on the plan: 0 hits, exit 0.
- **Mitigation:** none needed. Keep every fixture synthetic, as the plan has it.

## 2. Live content and sandbox limits

- **Risk level:** low
- **Evidence:** No network or live content: the script uses `git`, `grep`-style patterns, `awk`
  and `id -un`; the spec risk report (`## 2. Live content and sandbox limits`) measured the old
  check offline. Read-only laps can run the script (it writes no file, brief 1's test checks
  `TMPDIR` stays empty), and the plan's F5 shows Codex's sandbox reads the private list. Two
  setup traps in the new test file, which builds throwaway git repos under `tempfile`:
  `git config --get commit.gpgsign` prints `true` here, so a test that runs `git commit` would
  sign with GPG (a pinentry or agent step a sandbox may block, and CI has no key); and
  `tools/test_leak_check.py` and `tools/test_backlog.py` document running with `TMPDIR` outside
  `/tmp` and outside the repo, which the plan does not repeat for the new file.
- **Mitigation:** Brief 1's test file stages with `git add` only (`git ls-files` and
  `git grep` need no commit), or commits with `-c commit.gpgsign=false`; its docstring says to
  run it with `TMPDIR` set to a folder under `~/Projects/amc-probes/`, as
  `tools/test_leak_check.py` and `tools/test_backlog.py` do.

## 3. Secrets

- **Risk level:** none
- **Evidence:** Read the plan and `.github/workflows/ci.yml`: no key, token or account is added.
  The private list stays on the machine; CI has none, so the script's `skipped, no private
  list` line and exit 0 apply there (case 6 tests it). `permissions: contents: read` is kept.
- **Mitigation:** none needed.

## 4. Missing tools

- **Risk level:** low
- **Evidence:** `command -v` found `bash`, `git`, `python3`, `awk` and `ldd` here. `git
  --version` 2.43.0, linked to `libpcre2-8` (`ldd /usr/bin/git`); a `git grep -P` with `(?i:)`
  ran. `awk -W version` gave mawk 1.3.4, so rules the plan writes for mawk (F2) hold here. CI
  runs `ubuntu-24.04` (`ci.yml`), whose git and mawk I could not check from here; the plan's
  F1 to F4 were measured only on this machine. `ci.yml` installs `@anthropic-ai/claude-code@2.1.333`
  and `@openai/codex@0.172.0`: this machine has 2.1.334 and 0.172.0, so `claude plugin validate`
  (F9) is checked here on a release one patch newer than CI's. GNU grep's single-pattern `-P`
  limit (F1) is why the script must use `git grep`; CI's `grep` is the same GNU grep.
- **Mitigation:** Brief 2 could bump the CI pin to 2.1.334, or the first CI run is read for the
  script's test and the validate step before the merge; a failure there is a rework, not a block.

## 5. Size and time

- **Risk level:** low
- **Evidence:** Brief 1 is the largest: a script with five rules in PCRE and awk, a test file
  of 9 cases, and two small edits. The plan keeps its `## Context` to citations by heading. The
  rest are text edits. Timing: a 36-pattern `git grep -P` over 3451 tracked files took 0.07 s
  and the awk pair pass 1.9 s (plan F4); the old check took 7 s, and the three suites ran in
  under 4 s in the spec report. No build exceeds 5 minutes.
- **Mitigation:** none needed. If brief 1 is large for one subagent, split the test file's
  cases from the script at the brief stage; the plan's wave order allows it.

## 6. Tool facts

- **Risk level:** low
- **Evidence:** The versions differ (2.1.317 against 2.1.334, 0.166.0 against 0.172.0).
  The plan relies on: F6 (a subagent starts at the project root, and Read accepted a
  repo-relative path although its description asks for an absolute one; measured once, on
  2.1.334, and the C18 form depends on it); F9 (plugin validate with the root README, from the
  spec report); F5 (Codex sandbox, probed on 0.172.0 with `codex sandbox`, not in a
  `codex exec -s read-only` lap); and the "Verified tool facts" in `claude/AGENTS.md` on
  worktrees, `amc:amc-*` agent names and the write guard, last checked 2026-11-01 and
  2026-11-02. Brief 6 adds the F5 bullet. Questions 1 to 6 do not depend on a changed fact.
- **Mitigation:** No brief's test covers the F6 fallback: the plan's tests for briefs 3, 4
  and 5 check only that the removed "absolute" phrases are gone, the new form's words are
  present and the suite passes. If Read refuses a relative path in a later Claude Code, the
  subagent joins `pwd` as the plan says. Re-probe the facts at the next
  release, per `claude/AGENTS.md`.
