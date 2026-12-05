---
type: risks
summary: no high or medium risks; the CI workflow cannot run before publication, so its first real run is on GitHub
phase: 2
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.334, Codex 0.172.0
high: 0
medium: 0
low: 4
---

# Risk report: phase 2's plan (open-source-files)

## 1. Safeguards

- **Risk level:** low
- **Evidence:** `phase-2/plan.md` and `spec.md` read. The phase writes ordinary project files. The one
  text a model might hesitate over is the Contributor Covenant 3.0, which lists harassment
  behaviours in plain policy language; the plan has brief 1 copy it with three edits (brief 1). The
  other files are prose and YAML. No fixture, fetched page or generated content.
- **Mitigation:** none needed. If a builder balks at the Covenant, the plan already fixes its sha256,
  so the brief can say "write this file from the hash-checked upstream text" rather than ask the
  builder to compose it.

## 2. Live content and sandbox limits

- **Risk level:** low
- **Evidence:** every brief's test is local: sha256 sums, PyYAML loads, `git`-tracked link checks,
  `claude plugin validate claude` (run here, exit 0, no login) and the leak check. None needs the
  network. The plan's own probes (shallow clone under `env -i`, runner-like) passed all checks. The
  gap: `.github/workflows/ci.yml` cannot run in an agent sandbox or before the repo is public.
  Brief 3's test checks its structure only (keys, pins, commands), not that the runner accepts
  it. The unverified parts are `npm install -g` on the runner, `$RUNNER_TEMP` in `$GITHUB_ENV`
  and the action majors `v7`.
- **Mitigation:** add a line to the release's by-hand plan to open a draft PR on the public repo and
  read the `checks` job's first run before the branch rule requires it. Brief 3's test could also
  load the file with a YAML-schema check if one is available offline; the plan's structural
  test is otherwise enough.

## 3. Secrets

- **Risk level:** none
- **Evidence:** the workflow has `permissions: contents: read` and no `secrets.` (brief 3's test
  asserts it). The plan's runner-like run passed with no login and no private list. Private
  vulnerability reporting is a setting, not a secret; `gh api` showed it off on today's repo, which the
  plan puts in the by-hand plan.
- **Mitigation:** none needed.

## 4. Missing tools

- **Risk level:** low
- **Evidence:** `command -v`: `python3`, `node` (v24.14.0), `npm`, `git`, `claude`, `codex`, `gh`
  present. `python3 -c "import yaml"` gives 6.0.1, which the tests use. `npm view`: `@anthropic-ai/claude-code@2.1.333`
  and `@openai/codex@0.172.0` both exist. CI versus this machine: Python 3.12.3 on `ubuntu-24.04`
  per the plan matches; Node 24 via `setup-node` matches; the runner's Git 2.56.1 is newer than
  this machine's 2.43.0 (the suites passed in the plan's run on this machine's git; newer git is
  low risk). This machine's Claude Code is 2.1.334, CI installs 2.1.333, a one-release gap the
  spec accepted. `ubuntu-24.04` will age out of GitHub's images eventually. Not checked: the
  action releases `v7.0.1` and `v7.2.0` came from the plan's lookup, not re-run here.
- **Mitigation:** none needed for the phase. Backlog the pins (both CLIs, the image) as a
  re-check at each release.

## 5. Size and time

- **Risk level:** none
- **Evidence:** 4 briefs, 10 new files, no existing file changed; the longest is the 89-line
  code of conduct, copied by hash. The plan's full check run took 150 s (the Codex suite 143 s of
  it), under 5 minutes. `wc -l tools/*.py` shows the existing code is untouched by this phase.
- **Mitigation:** none needed.

## 6. Tool facts

- **Risk level:** low
- **Evidence:** the versions differ: Claude Code 2.1.317 against 2.1.334, Codex 0.166.0 against
  0.172.0. `claude/AGENTS.md` → `## Verified tool facts` carries several dated blocks (Claude Code 2.1.316
  to 2.1.328, Codex 0.165.0 to 0.167.2); the latest were checked with Claude Code 2.1.328
  (2026-11-19) and Codex 0.167.2 (2026-11-17), so the gap to `checked_with` is six Claude Code
  patch releases (2.1.328 to 2.1.334) and 0.167.2 to 0.172.0 for Codex. The plan relies on none
  of those facts. It does rely on `claude plugin validate`
  reporting `README_MISSING` and `LICENSE_MISSING`, exit 0, and keeping `ICON_MISSING`; I
  re-ran the command on 2.1.334 here: exit 0 with warnings, and both
  codes still show, so brief 1's "no longer holds `LICENSE_MISSING`" test fails before the build, as the
  plan requires. It also relies on `codex/tests` counts (315) from the plan's run, which a newer
  CLI does not change. These questions were written for 2.1.317 and 0.166.0; none depends on a
  changed behaviour.
- **Mitigation:** none needed. The plan's validate-output tests are tied to the validator's text
  (`README_`, `LICENSE_`), so a later release that renames the codes would fail them: re-run the
  command in each brief's build.
