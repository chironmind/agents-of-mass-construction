---
type: risks
summary: Medium - the grep script's prototype writes a names file outside the repo and cannot be tested against made-up folders as written, and phase 3 builds with the old absolute-path hand-in, so its own records may fail the new check.
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.334, Codex 0.172.0
high: 0
medium: 2
low: 3
---

# Risk report: the spec (revision 1, adding phase leak-check-rework)

## 1. Safeguards

- **Risk level:** none
- **Evidence:** Read the revised spec. Phase 3 replaces a leak check with a grep script, adds an
  `AGENTS.md` line, a tool-fact bullet and hand-in wording. Phases 1 and 2 are licence text, a
  code of conduct, a security policy and README prose, as in the earlier report. The grep
  script's tests run on made-up folders (`Lantern`, `example-forge`, `EXF`) and `example.*`
  emails; nothing fetched or generated is sensitive.
- **Mitigation:** none needed. Keep the new test file's folders, names and emails synthetic, as
  the spec's acceptance examples already are.

## 2. Live content and sandbox limits

- **Risk level:** medium
- **Evidence:** No network is needed by the phase: the three unit suites ran offline here
  (common 2.6 s, claude 0.8 s, tools 0.4 s, all OK) and `python3 tools/leak_check.py` ran in
  7 s (3402 tracked files, 0 hits). Read the prototype grep script (17 lines). Three
  points the spec's "prototype matched line for line" does not cover:
  1. On this machine it builds the name list by writing a file into its probe folder, outside
     the repo. A read-only review lap, or a CI runner, cannot write there, and the file would
     hold the user name and the other projects' names on disk.
  2. It hard-codes `~/.config/amc/leak-check-private.txt` and `~/Projects`, so a test that
     "runs the script on made-up folders" has no way to point it at synthetic ones unless
     the script takes the two locations from arguments or variables. The private list exists
     here (a file check only; 3 files in that folder).
  3. It reads file contents only; the spec adds the tracked path check, which the prototype
     lacks. It also uses `find -printf` and `<(...)`: fine in bash on Linux and a GitHub
     Ubuntu runner, not on macOS's find or in `sh`.
  The test file must build a throwaway git repo (git grep needs one), so it writes to a
  temporary folder; the existing suites already do that (they passed here).
- **Mitigation:** in the plan, have the script keep the name list in memory (a pipe or
  process substitution), never in a file, and take the folders root and the private list's
  path as optional arguments or variables so the test uses made-up ones; begin the script
  with `#!/bin/bash` and have the tests call it with `bash`. Add a test with the private
  list absent and one with an unreadable folders root (run-time names skipped, said in the
  output). A path check is part of the script's brief.

## 3. Secrets

- **Risk level:** low
- **Evidence:** No keys or tokens in the spec. CI runs on the default `GITHUB_TOKEN`. The
  prototype prints only `file:line` (its last stage is `cut -d: -f1,2`), so a hit does not
  echo the matched name into a log or record; the Python check's equivalent was the previous
  report's mitigation. Phase 3 deletes `tools/leak_check.py`, so that property is carried
  only by the script's own design. `claude plugin validate claude` ran here with no login
  prompt (result: passed with warnings).
- **Mitigation:** add a test that the script's output never contains the matched run-time
  name (a made-up name in a file; assert only `file:line` appears). Keep the workflow's
  permissions read-only.

## 4. Missing tools

- **Risk level:** low
- **Evidence:** `command -v` found `python3` (3.12.3), `bash`, `git`, `gh`, `node`, `npm`,
  `claude` (2.1.334) and `codex` (0.172.0); the grep script needs only bash, git, GNU
  `find`, `awk` and `grep`. No `.github/` exists yet (phase 2 adds CI). The spec pins
  `@anthropic-ai/claude-code@2.1.333` and `@openai/codex@0.172.0`: `npm view` shows both
  published, and this machine's `claude` is now 2.1.334, also published, so the pin is one
  patch behind the machine. The spec still says the machine's version is 2.1.333.
  `claude plugin validate claude` passes with warnings that say no README or LICENSE is at
  the root yet (phase 2's files); it does not fail on them.
- **Mitigation:** none needed to proceed. When phase 2's plan is written, pin 2.1.334 or
  keep 2.1.333 and say which, so the CI matches the version the checks were run with here.

## 5. Size and time

- **Risk level:** medium
- **Evidence:** Phase 3 gathers seven pieces of work: the script and its test file, removing
  `tools/leak_check.py` (562 lines) and its two test files (583 lines), the `checks` and CI
  edit, the `AGENTS.md` line, five lines out of `docs/KNOWN-ISSUES.md` (24 lines, 9 entries now;
  the five new ones are entries 5 to 9), B117, the sandbox bullet and C18. C18 alone touches
  about eleven text files in `common/` and `claude/` (the stage-common Documents bullet and
  Hand-in, the build stage's Waves step 2, five agent files, the intake host file), and a
  change to `common/` needs every suite to pass, the Codex one included. One risk is
  specific to this phase: it builds with the release's current hand-in, which still gives
  subagents absolute paths (`stage-common.md` line 51 and 84; the builder's step 1 asks for
  absolute worktree paths). Gate, review and closeout records written during the phase may
  therefore hold home paths, and once the new script is in `checks` it would flag them. No
  command or suite is near 5 minutes (all run in seconds).
- **Mitigation:** the plan puts the script and its test file in the first brief, so the new
  command runs in every later brief's worktree, as the spec requires; it gives the C18
  text edits their own briefs, split by file group (common, agents, intake host file); and
  it has each brief's test run the script on its own files. For the self-reference, the
  plan names how a record written under the old hand-in is cleaned before the merge (the
  session rewrites a home path to `~/…` in a record, by a step the plan lists) rather than
  leaving it to the merge stop.

## 6. Tool facts

- **Risk level:** low
- **Evidence:** `questions_for` (2.1.317, 0.166.0) differs from `checked_with` (2.1.334,
  0.172.0). The plugin's `claude/AGENTS.md` "Verified tool facts" were checked 2026-11-01 on
  2.1.316 and 0.165.0, and its latest entry is Claude Code 2.1.328 (2026-11-19), so the gap is
  six Claude Code patches and the Codex releases from 0.166 to 0.172. The revised spec
  relies on: (a) `claude plugin validate claude` counting a root README for a sub-folder plugin
  (probed on 2.1.333; the validator's wording here still says a root README counts, but no
  README exists yet, so it was not re-probed); (b) the build worktrees living under `.git/`
  (`## Verified tool facts`, first bullet, `isolation: worktree`; the worktree-path change in C18 depends on it; not re-probed); (c)
  Codex's read-only sandbox listing `~/Projects` and reading `~/.config` without writing
  (C4, one release only, not re-probed: phase 3 records it as a fact on that thin basis).
  All three remain unverified on this release.
- **Mitigation:** in phase 3's plan, re-probe (c) on Codex 0.172.0 before recording it in
  `## Verified tool facts`, and date the bullet with the version it was checked on; re-run
  `claude plugin validate claude` after phase 2's README lands and confirm (a).
