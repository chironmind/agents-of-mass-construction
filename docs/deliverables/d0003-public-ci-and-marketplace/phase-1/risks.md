---
type: risks
summary: The designer's project-only Artifact workflow (row designer-files-in-project) rests on behaviour nobody can probe before approval, and git 2.43.0 against the runner's 2.56.1 leaves test-temp-folder-in-project proved only on this machine; no high risks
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
- **Evidence:** `phase-1/plan.md` rows edit AMC's own scripts, tests and procedure text. The issue route (row issue-route-at-merge) drafts issues from maintainer notes; the plan removes the project's names, paths and people from drafts. Nothing fetched or stored is security-sensitive. The only content-sensitive part is the drafts: a note that quotes a user's file could carry private text into a public issue.
- **Mitigation:** none needed for safeguards. The brief for issue-route-at-merge should use neutral synthetic notes in its test, never a real project's.

## 2. Live content and sandbox limits

- **Risk level:** medium
- **Evidence:** Plan row designer-files-in-project moves the designer's Artifact work into a project folder (`<check> temp --label design`) and forbids anything under `/tmp`, the scratchpad included, so the spec's "nothing under `/tmp`" holds with no exception. The spec-change proposal is now Change 1 only. The plan's `### Open` proposes that the user accept, at approval, Artifact behaviour nobody could probe: no session or agent of this run has the Artifact tool, so no probe can run before approval. Unprobed: whether a `read` into a project folder asks the user (`claude/agents/amc-designer.md` "save" step 3 says so), whether that prompt reaches the user from the designer, and whether quickstart's instructions author in a given folder. Only documented: a publish from a project file raises no extra prompt. The row's failure path is a refused or failed call ending in `unavailable: <the call and its message>`, which intake records before going on, so the worst case is a design stage without a published page, not a stopped run. Tests assert the agent and host text only, so they cannot show the behaviour. The issue route's filing step (`gh issue create` against the public repo) needs network and the user's login. `gh auth status` shows account chironmind logged in over HTTPS, and `gh label list -R chironmind/agents-of-mass-construction` returned `bug`. Tests need no network: they assert text and use temp folders.
- **Mitigation:** No pre-approval probe is required: the plan records the acceptance, and the designer never answers or routes around a prompt. The first real design stage on a session that has the Artifact tool is the probe; record its result in `claude/AGENTS.md` "Verified tool facts" or as an `amc-notes` entry. Keep the `gh` filing outside tests: the test asserts only the command text and the failure path (a failed filing leaves the note).

## 3. Secrets

- **Risk level:** low
- **Evidence:** The only credential is the user's own `gh` login (keyring, no token file in the project). The issue route asks for no token; the issue body must hold none. No test needs a secret.
- **Mitigation:** none needed. The drafts-file test could assert that no token-shaped string appears in a draft.

## 4. Missing tools

- **Risk level:** medium
- **Evidence:** `command -v` found python3 (3.12.3), git 2.43.0, gh 2.45.0, claude 2.1.337 and codex 0.174.0. `.github/workflows/ci.yml` runs on ubuntu-24.04 with Node 24, sets `TMPDIR=$RUNNER_TEMP`, and pins `@anthropic-ai/claude-code@2.1.333` and `@openai/codex@0.172.0`. This machine runs newer builds (2.1.337, 0.174.0); python3 is not pinned. The runner's git is 2.56.1 against this machine's 2.43.0 (spec `## Constraints`; B119 was a Codex suite test that failed only on the newer git). On 2.43.0 the plan's `### Lookups` ran only the `GIT_CEILING_DIRECTORIES` fix on the "No repository yet" test (137 tests OK) and a `git worktree remove` probe. The `git check-ignore` assertion (a new test, plan row 5) has run on neither git version. On git 2.56.1 the existing common suite, run unchanged now with a local 2.56.1 build (`~/Projects/amc-probes/git-2.56.1-build/install/bin` first on `PATH`, `TMPDIR` in the project's ignored temp folder), ran 137 tests with 1 failure: `test_revision_tracks_head_independently_of_working_tree` ("No repository yet" returned a revision), which is not B119 (that was the Codex suite's auto-GC test, not in the common suite, fixed and removed from the backlog before phase 1) but the `TMPDIR`-in-project problem the plan's `### Lookups` already reproduced on 2.43.0 and that row test-temp-folder-in-project fixes with `GIT_CEILING_DIRECTORIES`. The fix is unproved on 2.56.1. The CI steps also run `claude plugin validate claude` and a leak check; the plan's rows touch those only through the files they scan.
- **Mitigation:** No CI run happens on the phase branch: the spec has `merge: local` and excludes any push, and `.github/workflows/ci.yml` runs only on a push to main, a pull request or a manual dispatch, so the first CI run on 2.56.1 comes only after the owner pushes main, after the merge. Before the merge question, run the common suite (and the phase's new `git check-ignore` test) on the local 2.56.1 build, with `PATH` and `TMPDIR` as above: the "No repository yet" test must pass and the `git check-ignore` assertion must pass on both 2.43.0 and 2.56.1. The unchanged suite fails that test on both gits until row 5's `GIT_CEILING_DIRECTORIES` change is in. Record the result with the phase's merge evidence; the first CI run after the owner's push is then a confirmation, not the first proof. Claude Code 2.1.333 against this machine's 2.1.337 stays unproved until that CI run. Keep the new tests to `GIT_CEILING_DIRECTORIES` and `git check-ignore` on a fresh repo, with no assertion on message text or defaults that differ between the two git versions.

## 5. Size and time

- **Risk level:** low
- **Evidence:** The largest brief is claude-usage-windows-unknown: six files, two of them deletions, seven edits in `claude/scripts/amc_host.py` (579 lines: `:18` docstring, `:47` `SNAPSHOT_MAX_AGE`, `:57-64`, `:76-81` with the `_epoch` move, `:398-428`, `:482-485`) and five pinned spots in `claude/tests/test_usage.py` (598 lines: `:39`, `:74-85`, `:112`, `:385-390`, `:393-548`), with a repo-wide `git grep` afterwards for what the removal leaves. The plan already splits its text (claude-usage-windows-text, wave 3), so it should fit one subagent's context. Other briefs touch one to six files. No suite is likely to approach 5 minutes: the plan's lookup ran common (137 tests), claude (59) and tools (27) in one session without a flagged delay (durations not recorded).
- **Mitigation:** none needed beyond the plan's split and the wave order (test-temp-folder-in-project alone in wave 1, claude-usage-windows-text after claude-usage-windows-unknown).

## 6. Tool facts

- **Risk level:** low
- **Evidence:** `checked_with` (Claude Code 2.1.337, Codex 0.174.0) differs from `questions_for` (2.1.317, 0.166.0). The plugin's `claude/AGENTS.md` "Verified tool facts" has entries from 2.1.316 to the latest checks: Claude Code 2.1.328 (2026-11-19) and Codex 0.172.0 (2026-12-03), so the newest is nine versions behind for Claude Code and two behind for Codex. The plan and spec cite these facts: the transcript and session-file format is internal and "changes between versions" (usage gate and token report reads, amc_host.py:109-110, 318-353, 533-560); a subagent cannot save the Artifact files outside the scratchpad without asking, and `claude -p` offers no Artifact tool ("Headless runs"), neither re-probed; a project cannot move the scratchpad (`CLAUDE_CODE_TMPDIR` scopes); the status line's `rate_limits` JSON, which row claude-usage-windows-unknown stops using. The plan's own lookups ran on this machine on 2026-12-06 (git, gh, the documentation page on Artifacts), not the Artifact tool itself.
- **Mitigation:** Re-check the Artifact and scratchpad facts when the Artifact tool is first available (answer 2); the others need no change for this phase.
