---
type: risks
summary: The designer's Artifact-in-/tmp exception rests on an unprobed tool fact, and the usage-windows brief touches 12 files; no high risks
phase: 1
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.337, Codex 0.174.0
high: 0
medium: 2
low: 4
---

# Risk report: phase 1's plan

## 1. Safeguards

- **Risk level:** low
- **Evidence:** `phase-1/plan.md` rows edit AMC's own scripts, tests and procedure text. The issue route (row 8) drafts issues from maintainer notes; the plan removes the project's names, paths and people from drafts. Nothing fetched or stored is security-sensitive. The only content-sensitive part is the drafts: a note that quotes a user's file could carry private text into a public issue.
- **Mitigation:** none needed for safeguards. Row 8's brief should use neutral synthetic notes in its test, never a real project's.

## 2. Live content and sandbox limits

- **Risk level:** medium
- **Evidence:** Plan `### Open` and spec-change Changes 2 and 3: the designer's Artifact files stay in Claude Code's scratchpad under `/tmp`, against the spec's "nothing under `/tmp`". Whether the Artifact tool works from a project folder without a prompt was not probed, because the plan's writer had no Artifact tool. If the user refuses the exception, a new row and a probe are needed, so the plan and its briefs would change after approval. Row 8's filing step runs `gh issue create` against the public repo, which needs network and the user's login. `gh auth status` shows account chironmind logged in over HTTPS, and `gh label list -R chironmind/agents-of-mass-construction` returned `bug`. Tests need no network: they assert text and use temp folders.
- **Mitigation:** Probe the Artifact tool from a session that has it (read into and publish from a project folder) before the plan's approval, so the exception is a fact and not a prediction. Keep the `gh` filing outside tests: the test asserts only the command text and the failure path (a failed filing leaves the note).

## 3. Secrets

- **Risk level:** low
- **Evidence:** The only credential is the user's own `gh` login (keyring, no token file in the project). Row 8 asks for no token; the issue body must hold none. No test needs a secret.
- **Mitigation:** none needed. The drafts-file test could assert that no token-shaped string appears in a draft.

## 4. Missing tools

- **Risk level:** low
- **Evidence:** `command -v` found python3 (3.12.3), git 2.43.0, gh 2.45.0, claude 2.1.337 and codex 0.174.0. `.github/workflows/ci.yml` runs on ubuntu-24.04 with Node 24, sets `TMPDIR=$RUNNER_TEMP`, and pins `@anthropic-ai/claude-code@2.1.333` and `@openai/codex@0.172.0`. This machine runs newer builds (2.1.337, 0.174.0); python3 and git are not pinned. The CI steps also run `claude plugin validate claude` and a leak check; those are not touched by the plan's rows except through the files they scan. Row 5's `GIT_CEILING_DIRECTORIES` change fits CI, where the failing test passes today only because `$RUNNER_TEMP` is outside the repo.
- **Mitigation:** none needed. Note that a local pass on 2.1.337 does not prove the pinned 2.1.333 behaves the same; the CI run on the phase branch is the check.

## 5. Size and time

- **Risk level:** medium
- **Evidence:** Brief 1 (claude-usage-windows-unknown) lists 12 files, including two deletions, edits at about ten places in `claude/scripts/amc_host.py` (579 lines) and four separate ranges in `claude/tests/test_usage.py` (598 lines), plus docs, glossary and `session.md`. That is the largest brief and may not fit one subagent's context, and its removals need a repo-wide `git grep` afterwards. Other briefs touch one to four files. No suite is likely to approach 5 minutes: the plan's lookup ran common (137 tests), claude (59) and tools (27) in one session without a flagged delay (durations not recorded).
- **Mitigation:** Split brief 1 into two briefs: (a) script, defaults and tests (amc_host.py, statusline script and test, test_usage.py, defaults.json, test_amc_check.py:82); (b) text (host-claude.md, claude/AGENTS.md, GLOSSARY, session.md step 3 and the notice, CLAUDE.md, KNOWN-ISSUES), with (b) after (a).

## 6. Tool facts

- **Risk level:** low
- **Evidence:** `checked_with` (Claude Code 2.1.337, Codex 0.174.0) differs from `questions_for` (2.1.317, 0.166.0), and the plugin's `claude/AGENTS.md` "Verified tool facts" were last checked at 2.1.316 to 2.1.318. The plan relies on these: the transcript and session-file format is internal and "changes between versions" (usage gate and token report reads, amc_host.py:109-110, 318-353, 533-560); a `Read(<path>)` deny refuses Bash naming the path; a subagent cannot save the Artifact files outside the scratchpad without asking (not re-probed); a project cannot move the scratchpad (`CLAUDE_CODE_TMPDIR` scopes); the status line's `rate_limits` JSON, which row 1 stops using; `isolation: worktree` and `.git/amc-worktrees/`. The plan's own lookups ran on this machine on 2026-12-06 (git, gh), not the Artifact ones.
- **Mitigation:** Re-check the scratchpad and Artifact facts together with the probe in answer 2; the others need no change for this phase.
