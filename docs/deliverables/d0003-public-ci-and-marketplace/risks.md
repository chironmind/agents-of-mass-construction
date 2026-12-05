---
type: risks
summary: Medium risks only - Claude Code drift (CI pins 2.1.333, machine 2.1.337) and the spec's directory-validation claim, which no longer holds; no high risks.
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.337, Codex 0.172.0
high: 0
medium: 2
low: 4
---

# Risk report: the spec

## 1. Safeguards

- **Risk level:** low
- **Evidence:** Read `docs/deliverables/d0003-public-ci-and-marketplace/spec.md`. The subject is plugin packaging, CI, run rules and a reviewer role. Nothing fetched or generated is sensitive. The one new kind of content is a drafted GitHub issue from a project's maintainer note, and the spec already strips names and paths from it.
- **Mitigation:** none needed. Phase agent-rules should keep issue-drafting tests on neutral synthetic notes, not on real project text.

## 2. Live content and sandbox limits

- **Risk level:** medium
- **Evidence:** The spec's tests need no live network except: B122 (`gh workflow run CI --ref main`, a network call by hand); phase marketplace's check that a marketplace can point at a branch; and the release script, which makes a commit on a package branch, a git write that a read-only review lap or a sandbox may block. `gh auth status` shows a logged-in account here. The spec sets `TMPDIR` to the project's ignored temp folder, but `.gitignore` holds only `__pycache__/`. `docs/GLOSSARY.md` calls the folder ignored, and the agent files name `docs/supporting/temp/`. I did not open that folder, so I could not confirm that it is ignored. AGENTS.md lines 145-147 say the one common test fails with `TMPDIR` inside the repo, as the spec says.
- **Mitigation:** Make phase agent-rules confirm the temp folder is git-ignored, and add the ignore rule with a test if it is not. Build the release script and its tests on a local bare repo, so the package branch is proved offline and nothing is pushed. Keep the marketplace branch-pointing check as a documented by-hand step if the sandbox blocks network.

## 3. Secrets

- **Risk level:** low
- **Evidence:** The spec names no key or token. Public CI uses the default `permissions: contents: read` in `.github/workflows/ci.yml`. The issue route files issues through `gh`, which holds a keyring login here (`gh auth status`); it is not a repository secret. Directory submission is by hand.
- **Mitigation:** none needed. Tests of the issue route should stub `gh`, so they run without an account.

## 4. Missing tools

- **Risk level:** medium
- **Evidence:** `command -v` found python3 (3.12.3), git, bash, claude, codex, gh and jq. Versions: git 2.43.0, Claude Code 2.1.337, Codex 0.172.0. CI installs `@anthropic-ai/claude-code@2.1.333` and `@openai/codex@0.172.0` on `ubuntu-24.04` (git 2.56.1 per the spec). Two mismatches. (a) The machine's Claude Code is 4 patch releases past CI's pin, so `claude plugin validate claude` can differ between the two. (b) Git 2.43.0 here versus 2.56.1 on the runner is the cause of B119. It can also hide a difference in phase marketplace's branch-building code, which uses git heavily, and only CI would show it. Also, `claude plugin validate claude --profile directory` now exits 0 here with one warning (no `author`). The spec says it exits 1 for a missing README and licence. On this version the check finds both from the repository root (its own output says README.md and LICENSE were taken from the repo), so the spec's premise may be stale.
- **Mitigation:** Have phase marketplace's plan re-run the directory profile and write the real current failures into its tests. Add an `author` to the plugin manifest, as the spec already requires. Have the release script's tests avoid git behaviour that differs between 2.43 and 2.56, and bump CI's Claude Code pin to the checked version in the release re-check phase.

## 5. Size and time

- **Risk level:** low
- **Evidence:** Three phases. The repo holds 2933 lines of Python test code in the common and claude suites. Phase agent-rules edits many agent, skill and procedure files at once (run boundaries, carry-over, issue route, intake question, a Codex brief), so one brief could be large. No build or test looks slower than 5 minutes, since the suites are unit tests.
- **Mitigation:** Split phase agent-rules into briefs by area (boundaries, no carry-over, issue route) when planning. Each brief should not touch the same file as another.

## 6. Tool facts

- **Risk level:** low
- **Evidence:** `questions_for` (Claude Code 2.1.317, Codex 0.166.0) differs from `checked_with` (2.1.337, 0.172.0). Read `claude/AGENTS.md` "Verified tool facts" (checked on 2.1.316 and Codex 0.165.0). The spec relies on these: plugin agent names `amc:amc-*` (the settings role for the Claude reviewer), `codex exec --output-schema` (the Codex fallback detection and its review output), and the status line's `rate_limits` (the usage gate; the spec makes Claude's windows always unknown, so this reliance shrinks). It also relies on the plugin validator's behaviour, which has already changed (question 4). Question 2's sandbox assumptions are also unchecked on the new version.
- **Mitigation:** Phase marketplace's release re-check (B30) reruns every fact in "Verified tool facts", and phase same-vendor-reviewer should probe the agent naming for the new reviewer role on 2.1.337 before relying on it.
