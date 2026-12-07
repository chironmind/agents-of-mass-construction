---
type: risks
summary: One medium risk - the release script's commit needs a git identity that this machine has globally and CI's runner lacks, so its tests would pass here and fail in CI; no high risks.
phase: 3
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.337, Codex 0.174.0
high: 0
medium: 1
low: 4
---

# Risk report: phase 3's plan (marketplace)

## 1. Safeguards

- **Risk level:** none
- **Evidence:** Read `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md` and the spec.
  The content is a git release script, a marketplace JSON file, a README, install texts, an icon and
  a re-check of tool facts. Test fixtures are small synthetic repos (a `claude/` with one skill, a
  `tests/` file, a script). The one non-text input is the owner's icon, a PNG of generated art
  (`~/Downloads/amc-icon.png`, 1,378,017 bytes, sha256 matches the plan's).
- **Mitigation:** none needed.

## 2. Live content and sandbox limits

- **Risk level:** low
- **Evidence:** The plan's tests need no network: the release script runs on a local bare repo and
  clone, and `claude plugin validate` ran offline here (0.7 s for `claude plugin validate claude
  --profile directory --json`, exit 0, one warning, no `author`). The lookups that needed the
  network are done and recorded in the plan. Three things a sandbox may block:
  (a) brief 1 reads `~/Downloads/amc-icon.png`, a file outside the project, and `claude plugin
  validate` may write its own files under `~/.claude`; I could not run either inside an agent
  sandbox, so neither is proved; the spec's run boundary limits only what AMC's agents write, not
  Claude Code's own files, and a read of a file the owner named is not a read of another repo;
  (b) the script's `-S` signing needs the owner's gpg key and agent, which exist only in the owner's
  own terminal at release (`git config --get-all commit.gpgsign` is `true` here); the tests never
  sign (fixtures set `commit.gpgsign` false, and one test sets `gpg.program=false` to prove the
  script stops); (c) the test temp folder: `docs/supporting/temp/` exists and holds probe folders,
  and the plan sets every fixture under the test's `TMPDIR`. The review laps run read-only and read
  files only.
- **Mitigation:** Brief 1 (plugin-manifest-readme) says its icon copy reads a path outside the
  project, and stops and reports if the file is unreadable, as the plan already does for a moved or
  different file. The release itself (signing and push) stays the owner's by hand, as the plan says.

## 3. Secrets

- **Risk level:** low
- **Evidence:** The plan names no key or token. The script never fetches or pushes, so it needs no
  credentials. Signing uses the owner's Ed25519 key through gpg, held outside the project; the key
  is never read by a test. The push at release uses `gh`'s HTTPS credential helper (the owner's
  setup). `.github/workflows/ci.yml` has `permissions: contents: read` and no secret. The icon and
  the author URL (`https://github.com/chironmind`) are public.
- **Mitigation:** none needed. The leak check (`bash tools/leak-check.sh`) already runs on every
  brief; brief 1 adds a 1.4 MB binary to tracked files, which that check scans with `grep -P
  --text`, so a random byte run could match an email or name pattern. I found no `/home/` path in
  the file; a hit, if any, shows in brief 1's own check run and is fixed there.

## 4. Missing tools

- **Risk level:** medium
- **Evidence:** `command -v` found python3 (3.12.3), git (2.43.0), bash, gh, jq, claude (2.1.337) and
  codex (0.174.0). Nothing the plan assumes is missing. CI (`.github/workflows/ci.yml`) pins
  `@anthropic-ai/claude-code@2.1.333` and `@openai/codex@0.172.0` on `ubuntu-24.04`; row 5 moves
  them to 2.1.337 and 0.174.0, the versions here, and `npm view` shows both exist on the registry.
  After that, only git differs (2.43.0 here, 2.56.1 on the runner), and the plan's tests avoid
  porcelain. One gap the plan does not cover: the script commits with `commit-tree`, which refuses
  to run without an author and committer identity. This machine has a global `user.name`, so the
  tests pass here. The plan's fixture sets `user.name` and `user.email` in the source repo only
  (as `claude/tests/test_usage.py` line 56 does), and the script runs in a bare clone, which does not
  copy repo-local config. CI's runner has no global identity (the existing suites set it per
  repo with `git config user.name t`), so the Tools tests step would fail there after the merge,
  though every gate here passes. Also the new tests call `claude` on `PATH`, which CI installs in the
  step "Install the CLIs", and `claude plugin validate claude` in CI's step "Plugin validation"
  will now find a README, an author and an icon inside `claude/`.
- **Mitigation:** In brief 3 (release-script), the tests set `user.name` and `user.email` in the
  bare clone the script runs in, and for the real-content test too, and a test runs the script
  with `HOME` set to an empty folder in the test's temp folder and `GIT_CONFIG_GLOBAL=/dev/null`,
  so the identity must come from the repo; the script, when `commit-tree` fails for a missing
  identity, exits non-zero with git's message. The plan's wording ("tests as `test_usage.py` makes
  them") then covers the bare clone.

## 5. Size and time

- **Risk level:** low
- **Evidence:** Six briefs in three waves, each touching 1 to 7 files. The largest are brief 4
  (install-route-texts: 7 files, mostly short wording edits, plus one test class in
  `claude/tests/test_host_layer.py`) and brief 6 (the tool-facts re-check: many probes, one
  `codex exec` after the usage gate; Codex's weekly window is at 97%). Brief 4 and brief 6 both edit
  `claude/tests/test_host_layer.py` in different waves, so no clash. The tests run in seconds (the
  validator took 0.7 s); the real-content test makes one clone and a few validator calls. The
  repository's `.git` is 43 MB; the icon adds 1.4 MB once, and again in every package commit only
  as the same blob, so the package branch stays small. Brief 6's probe step is the one that could run
  long, and the plan puts it in a brief of its own.
- **Mitigation:** none needed. If Codex's usage gate stops brief 6's `codex exec` probe, that fact
  keeps its date marked "not re-checked", not a stall; the brief says so.

## 6. Tool facts

- **Risk level:** low
- **Evidence:** `questions_for` (Claude Code 2.1.317, Codex 0.166.0) and `checked_with` (2.1.337,
  0.174.0) differ. Read the repo's `claude/AGENTS.md` "Verified tool facts": its latest checks are
  Claude Code 2.1.337 (2026-12-07, transcript and subagent facts) and Codex 0.172.0 (2026-12-03).
  Facts this plan relies on, and how they stand (those older than 2.1.337 are stale):
  `${CLAUDE_PLUGIN_ROOT}` substituted in `SKILL.md` text (the rewrite to `${CLAUDE_PLUGIN_ROOT}/common`
  depends on it, last checked 2.1.318, stale: 2.1.318; the real-content test only proves the validator and the
  check script, not a skill reading `common/reference` through the rewritten path); agents loading
  as `amc:amc-*` (`claude plugin validate claude --profile directory --json` today lists 8 skills and
  6 agents on 2.1.337, matching the plan's test numbers; the repo's 2026-11-06 fact, "8 skills, 5 agents"
  (2.1.318), is stale, and the plan's row `tool-facts-recheck` re-checks it); a marketplace `github`
  source with `ref` (plan lookup 1, 2.1.337);
  the 14-day cache cleanup and `installPath` (docs, plan lookup 6, 2.1.337). The re-check this phase
  runs (rows 5 and 6) is the mitigation for the rest. A fact not covered: no test or probe in the
  plan loads the built package as a marketplace install and runs a skill from it.
- **Mitigation:** Brief 6's re-check adds one probe: `claude --plugin-dir <a clone of the package
  branch> plugin details amc` in the brief's temp folder, which lists 8 skills and 6 agents and reads
  `common/reference/settings.md` through the rewritten path by a read-only `claude -p` call. If the
  call cannot run in the sandbox, the fact is marked "not re-checked", as decision 2 does for screen
  facts.
