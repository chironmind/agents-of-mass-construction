---
type: risks
summary: No high risks; the Claude reviewer is read-only by text only (medium), and claude-meta's transcript layout is proved only by fixtures.
phase: 2
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.337, Codex 0.174.0
high: 0
medium: 1
low: 3
---

# Risk report: phase 2's plan (same-vendor-reviewer)

## 1. Safeguards

- **Risk level:** none
- **Evidence:** Read the plan and spec. The phase edits plugin prose, a settings key, a host
  command and one agent file; fixtures are small JSON and jsonl files the briefs write. No
  security, exploit or other sensitive content, fetched or generated.
- **Mitigation:** none needed. Keep `claude-meta` fixtures synthetic (made-up ids and models).

## 2. Live content and sandbox limits

- **Risk level:** medium
- **Evidence:** The plan's "Read-only by text" bullet: plugin subagents ignore `permissionMode`
  (lookup 2), so the Claude reviewer's only limit is its `tools` line, which the plan sets to
  `Read, Glob, Grep, Bash, Write`. `claude/agents/amc-checker.md` has `tools: Read, Bash`: a
  checker cannot write. The reviewer can write and run any Bash anywhere, while Codex laps run
  in a read-only sandbox and the spec says reviews run read-only. Nothing in row 4 or 5 tests
  that a lap changed nothing. Other needs are offline: tests are fixtures, `claude-meta` reads
  `~/.claude/projects/<slug>/` (inside the run boundary). I read the three newest subagent
  transcripts there: each first assistant record has top-level `effort` and `message.model`,
  matching lookup 1. A live Opus xhigh lap is not run by any test.
- **Mitigation:** Row 4's brief must add a test that the agent's `tools` line has no `Edit`
  and that its text names `$P.json` as the only write. Row 5's host text must have the session
  run `git -C <dir> status --porcelain` after each Claude lap and treat any change beyond the
  reply file as a blocker, with a test asserting that sentence. Row 3's `claude-meta` tests must
  use a fixture copied in shape from a real `agent-<id>.jsonl` (first assistant record).

## 3. Secrets

- **Risk level:** none
- **Evidence:** The plan reads local session files and `amc.json`; no key, token or account is
  named. The Claude reviewer runs under the user's own login; the tests need none.
- **Mitigation:** none needed.

## 4. Missing tools

- **Risk level:** low
- **Evidence:** `command -v` finds `claude`, `codex`, `python3`, `git`. `claude --version`
  2.1.337, `codex --version` 0.174.0, `git --version` 2.43.0. `.github/workflows/ci.yml` line 26
  installs Claude Code 2.1.333 and Codex 0.172.0, so the machine is newer on both. Phase 2's
  suites are stdlib `unittest`; none runs `claude` or `codex`. I did not run the suites (the
  harness refused a test run), so their current state is unchecked. Row 3 depends on the
  `subagents/agent-<id>.jsonl` layout, seen on 2.1.337 and not on CI's 2.1.333.
- **Mitigation:** Row 3's `claude-meta` tests must read only fixture files under the project's
  temp folder and not depend on the installed Claude Code, so CI's older pin passes.

## 5. Size and time

- **Risk level:** low
- **Evidence:** `claude/tests/test_host_layer.py` has 408 lines and `claude/reference/host-claude.md`
  216; row 5 touches five files including both and the Layout and `ReviewLap` tests, and is the
  largest brief. The plan's cited lines were set at 13c86f5; `git diff --stat 13c86f5 HEAD` over
  `claude`, `common`, `codex` is empty, so they still hold. No test is expected near 5 minutes;
  not measured.
- **Mitigation:** Split row 5's brief into host-file text and common-file text plus tests if its
  brief outgrows one subagent; otherwise none needed. Wave 3's brief must reread the line
  numbers, since waves 1 and 2 shift `test_host_layer.py`.

## 6. Tool facts

- **Risk level:** low
- **Evidence:** `questions_for` (2.1.317, 0.166.0) differs from `checked_with` (2.1.337,
  0.174.0). `claude/AGENTS.md` "Verified tool facts" was checked on 2.1.316 and 0.165.0; its
  plugin-agent fact (`amc:amc-<name>`) is relied on by row 4 and is confirmed on 2.1.337 by
  the plan's lookup 1 and by `agentType: amc:amc-scout` in this session's subagent meta file.
  The plan relies on per-invocation `effort` (needs 2.1.292, lookup 2; met), and on Opus
  accepting `xhigh` (lookup 3; an unsupported level runs lower, so the lap records the
  transcript's effort). The "`codex exec`" and `codex login status` facts used by the preflight
  trigger were not re-probed here.
- **Mitigation:** Row 5 already adds a dated "Verified tool facts" entry; it must also give
  the `claude-meta` layout (first assistant record's `effort`, `message.model`) as a fact with
  its date and version, and the brief must reprobe `codex login status` exit behaviour on
  0.174.0 before the preflight text names it.
