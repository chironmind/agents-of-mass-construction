---
type: plan
summary: Phase 2 (open-source-files) adds the README, MIT licence, code-owners file, SECURITY.md, CONTRIBUTING.md, CODE_OF_CONDUCT.md, the issue forms and PR checklist, and a CI workflow running the four suites, the backlog check, the plugin validation and the leak check; 4 briefs in 2 waves, all new files, no code changed.
phase: 2
status: approved
ui: no
---

# Phase 2 plan: open-source-files

## Approach

Phase 2 adds files only; it changes no existing file. What it delivers is spec → `## Phases`,
open-source-files, with spec → `## Goals`, `## Constraints` and `## Decisions` setting the
content. Not here: the leak check stays `python3 tools/leak_check.py`, unchanged (spec →
`## Checks`); the grep script, the `AGENTS.md` line, B117, the known issues, C4 and C18 are
phase leak-check-rework's; the GitHub steps are the release's by-hand plan (spec → `## Non-goals`).

The new files, all tracked, at the repo root unless named: `README.md`, `LICENSE`, `CODEOWNERS`,
`SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `.github/ISSUE_TEMPLATE/bug_report.yml`,
`.github/ISSUE_TEMPLATE/feature_request.yml`, `.github/PULL_REQUEST_TEMPLATE.md`,
`.github/workflows/ci.yml`.

### Facts looked up (2026-12-03)

Probes ran under `~/Projects/amc-probes/d0002-p2-plan/` on clones of `amc/d0002/phase-2` at
`90d80485`; the folder was removed after.

- **Runner-like run.** A shallow (`--depth 1`), detached clone, run under `env -i` with a fresh
  `HOME` (no `~/Projects`, no private list, no git identity, `GIT_CONFIG_NOSYSTEM=1`), `PATH` of
  `/usr/bin:/bin` plus the two npm-installed CLIs below, `TMPDIR` a fresh folder outside the
  clone: every check exits 0. `common/tests` 137 tests, `claude/tests` 57, `codex/tests` 315
  (143 s), `tools` 48; `python3 tools/backlog.py check` 89 entries, 0 errors;
  `claude plugin validate claude` exit 0, warnings only, no login needed; `python3
  tools/leak_check.py` prints `leak check: 3406 files, 0 hits; run-time names: not checked (no
  private list)`, exit 0. Total 150 s.
- **The CLIs.** The four suites, the backlog check and the leak check pass with neither `claude`
  nor `codex` on `PATH` (same run, without the npm folder); only the plugin validation needs
  `claude`. `npm view`: `@anthropic-ai/claude-code@2.1.333` exists, engines `node >=22.0.0`, bin
  `claude`; `@openai/codex@0.172.0` exists, engines `node >=16`, bin `codex`. Installed together
  with `npm install -g --prefix <probe folder>` in 44 s; `claude --version` prints `2.1.333
  (Claude Code)`, `codex --version` prints `codex-cli 0.172.0`. This machine's Claude Code is now
  2.1.334; the spec pins 2.1.333, which the workflow keeps.
- **Runner image.** `actions/runner-images` README: `ubuntu-latest` is now Ubuntu 26.04;
  `ubuntu-24.04` (image 20261122.23.1, its `Ubuntu2404-Readme.md`) has Python 3.12.3, as this
  machine, Node.js 22.23.5 and Git 2.56.1.
- **Actions.** Latest releases (`gh api repos/<action>/releases/latest`): `actions/checkout`
  v7.0.1, `actions/setup-node` v7.2.0.
- **TMPDIR on the runner.** GitHub's contexts reference (docs.github.com, "Contexts", the
  availability table): `jobs.<job_id>.env` cannot read the `runner` context; `steps.env` and
  `steps.run` can. A step writes `TMPDIR=$RUNNER_TEMP` to `$GITHUB_ENV`; the runner's temp
  folder is outside the checkout, as `AGENTS.md` → `## Commands` asks.
- **Plugin validation.** `claude plugin validate claude` today reports `README_MISSING`,
  `LICENSE_MISSING` and `ICON_MISSING`, exit 0. With a `README.md` of 45 words and the MIT
  `LICENSE` at the clone's root, untracked, the first two go and `Validation passed with
  warnings`; a 30-word README gives `README_TRIVIAL` ("at least 40 are required").
  `ICON_MISSING` stays: directory readiness is B116 (spec → `## Non-goals`).
- **Licence text.** `github/choosealicense.com`, `_licenses/mit.txt`, body after its front
  matter, with `[year] [fullname]` as `2026 ChironMind`, is byte for byte
  `git show archive/chore/oss-readiness:LICENSE` (diff); sha256
  `12a40d65177dbbb68620ef070e187eef61e9582f925518032eea3e84b7517e74`.
- **Code of conduct.** The current Contributor Covenant is 3.0:
  `https://www.contributor-covenant.org/version/3/0/code_of_conduct/code_of_conduct.md`, 93
  lines, sha256 `ed3f8089262ea04de59d089a267bfa0822b93c96ac5a65d0647fd767a25c8422`; it has two
  `[NOTE: …]` placeholders, the means of reporting and an editor's note before the enforcement
  ladder. The archive tag's copy is version 2.1, not used. The edit in brief 1 gives 89 lines,
  sha256 `7ad24dcd146efd3b7019b56be309cbac41d40957b246ca360c73ef65123a66d0`.
  `https://github.com/contact/report-abuse` answers 200.
- **Leak check on the new texts.** With the private list read (`run-time names: read`), the
  edited code of conduct, the licence, `* @ChironMind` and a draft of the workflow below each
  pass, 0 hits, once added to the index. On a path git does not track, the check prints
  `0 files, 0 hits` and exits 0: every brief's test asserts the file count.
- **GitHub.** `git remote -v` and `gh repo view`: `https://github.com/chironmind/agents-of-mass-construction`,
  default branch `main`; `gh api users/chironmind`: login `chironmind`, a user. The public
  snapshot keeps the name (intake Q2). `gh api repos/…/private-vulnerability-reporting` on
  today's repo: `{"enabled":false}`.
- **Issue forms.** docs.github.com, "Syntax for issue forms": top-level `name`, `description`,
  `body`, optional `labels` and `title`; "Syntax for GitHub's form schema": element types
  `checkboxes`, `dropdown`, `input`, `markdown`, `textarea`, `upload`. PyYAML 6.0.1 is on this
  machine (`python3 -c "import yaml"`); it reads the workflow's `on:` key as `True`.
- **Nothing ignored.** `git check-ignore -v` on every new path matches nothing (`.gitignore`
  holds `__pycache__/` only).

### What the tests pin, what is renamed

- `git grep` of `README`, `LICENSE`, `LICENCE`, `CODEOWNERS`, `.github`, `SECURITY`,
  `CONTRIBUTING`, `CODE_OF_CONDUCT` and `workflows` over `common/tests`, `claude/tests`,
  `codex/tests` and `tools`: every hit writes a `README.md` inside a temporary fixture repo
  (e.g. `common/tests/test_amc_check.py:244`, `claude/tests/test_usage.py:60`) or is
  `tools/leak_check.py`'s email domains. No test reads the repo root's files, so no row lists
  an existing test.
- No row deletes or renames a name, file or section; no code is left without a caller.
- No row adds a guard, recovery path or fallback.

### Every brief

- Its test fails before the build (the files are absent) and passes after, with the files
  committed in the brief's worktree. It never ends in `rm`.
- Its test runs `python3 tools/leak_check.py <its files>` and requires the exact line
  `leak check: <n> files, 0 hits; run-time names: read`, `<n>` its file count.
- The gate's checks are the spec's six (spec frontmatter `checks`), suites with `TMPDIR` outside
  `/tmp` and outside the repo (`AGENTS.md` → `## Commands`).
- No file holds an absolute path, the user name, an email or an other project's name; `~/…` and
  `<path>` stand for paths. No file names `tools/leak_check.py` or a check command except the
  workflow: the other files point to `.github/workflows/ci.yml` and `AGENTS.md` → `## Commands`,
  so phase leak-check-rework changes the check's command in one file of this phase.
- No brief lists a file under `codex/`; brief 4 reads `codex/README.md`.
- The archive tag's files are reference only: their facts (0.1.x versions, `pytest`, `ruff`,
  `mypy`, `docs/CONSTITUTION.md`, Python 3.10 to 3.13) are stale and none is copied, except
  the licence, checked above.

### Brief 1: the licence, code owners, security policy and code of conduct

- `LICENSE`: the MIT text above, sha256 `12a40d65…e74`.
- `CODEOWNERS`, at the root (spec → `## Goals`, "at the repo root"): the one rule
  `* @ChironMind` (spec → `## Constraints`, code owners), no other non-comment line.
- `SECURITY.md`: report a vulnerability privately through GitHub's private vulnerability
  reporting, **Security** → **Report a vulnerability**, never a public issue (spec →
  `## Decisions`, intake Q9). Supported: the latest release, the `release` branch, tagged
  `release-YYYY-MM-DD` (`AGENTS.md` → `## How changes are made`, "Branches and releases"). No
  email, no response time.
- `CODE_OF_CONDUCT.md`: the Covenant 3.0 file above, with three edits: the leading and trailing
  blank lines removed (one final newline); in the line beginning `When an incident does occur`,
  `**[NOTE: describe your means of reporting here.]**` replaced by
  `contact the maintainer, @ChironMind, privately through this repository's private vulnerability reporting (**Security** → **Report a vulnerability**) or through GitHub's [report abuse](https://github.com/contact/report-abuse) form.`;
  the paragraph beginning `**[NOTE: The remedies` and the blank line after it removed. Result:
  89 lines, sha256 `7ad24dcd…6d0`.
- Test: both sha256 sums; the `CODEOWNERS` rule; `SECURITY.md` holds `Report a vulnerability`
  and `private vulnerability reporting`; `claude plugin validate claude` output no longer holds
  `LICENSE_MISSING`; the leak check, 4 files.

### Brief 2: the issue forms and PR checklist

- `.github/ISSUE_TEMPLATE/bug_report.yml`, an issue form: `name: Bug report`, a `description`,
  `labels: [bug]` (a GitHub default label). Body: a `markdown` note (no secrets and no personal
  data, such as home paths or emails; a vulnerability goes to `SECURITY.md`'s private
  reporting, not an issue); a required `dropdown` edition (Claude Code edition, Codex edition);
  a required `input` AMC version (release tag or commit); an `input` Claude Code and Codex CLI
  versions; required `textarea`s what happened and steps to reproduce; `textarea`s expected
  behaviour and relevant records or output.
- `.github/ISSUE_TEMPLATE/feature_request.yml`: `name: Feature request`, a `description`,
  `labels: [enhancement]`. Body: a `markdown` note (the owner decides what goes in; an accepted
  idea becomes a backlog entry that AMC builds through its own process, spec → `## Decisions`,
  intake Q9); a `dropdown` edition (Claude Code, Codex, both); required `textarea`s problem and
  proposal; a `textarea` alternatives.
- `.github/PULL_REQUEST_TEMPLATE.md`: what and why, a linked issue, then a checklist of
  `- [ ]` items: the checks of `.github/workflows/ci.yml` pass locally; each edition's files were
  edited only by its own vendor, so one PR may hold both vendors' work when the other edition
  must adapt (`AGENTS.md` → `## Areas and who edits them`); no personal data or secrets;
  read `CONTRIBUTING.md` (by name: a relative link does not resolve in a PR body), which says
  the owner may rebuild the change through AMC's process.
- Test: PyYAML loads each form; `name`, `description` and a non-empty `body`; each element's
  `type` is one of the six; each non-`markdown` element has an `id` and `attributes.label`;
  labels `bug` and `enhancement`; the PR template has at least four `- [ ]` lines and names
  `.github/workflows/ci.yml`; the leak check, 3 files.

### Brief 3: the CI workflow

`.github/workflows/ci.yml` (spec → `## Phases`, `## Constraints`, "CI must be a check outside
PRs can be required to pass"):

- `name: CI`; `on`: `push` with `branches: [main]`, and `pull_request` with no branch or path
  filter, so the check runs on every PR and can be required.
- `permissions: contents: read`; no secrets: no check needs a login (runner-like run above).
- One job, id and `name` `checks` (the status check a branch rule names), `runs-on:
  ubuntu-24.04`, no matrix. Python is the image's `python3`, no setup step.
- Steps: `actions/checkout@v7`; `actions/setup-node@v7` with `node-version: "24"` (this machine
  runs v24.14.0; Claude Code needs 22 or later); `echo "TMPDIR=$RUNNER_TEMP" >> "$GITHUB_ENV"`;
  `npm install -g @anthropic-ai/claude-code@2.1.333 @openai/codex@0.172.0` (spec → `## Phases`);
  then one step each, each with `if: ${{ !cancelled() }}` so every result shows:
  `python3 -m unittest discover -s common/tests`, `… -s claude/tests`, `… -s codex/tests`,
  `… -s tools`, `python3 tools/backlog.py check`, `claude plugin validate claude`,
  `python3 tools/leak_check.py`.
- Test: PyYAML loads it; `on` (key `True`) has `push.branches == ["main"]` and `pull_request`
  empty; `permissions == {"contents": "read"}`; the only job is `checks`, `runs-on`
  `ubuntu-24.04`; the steps' `run` lines include the seven commands exactly and the npm line
  with both pins; the file holds no `secrets.`; the leak check, 1 file.

### Brief 4: the README and contributing guide

- `README.md` (spec → `## Decisions`, the README; `## Constraints`, slogan and install):
  - a title, then the slogan exactly: `Builder of worlds, devourer of tokens`;
  - what AMC is: spec-driven development with an audit trail in two editions, every decision
    in committed markdown (`AGENTS.md`, its opening; `claude/.claude-plugin/plugin.json`
    `description`);
  - how a deliverable runs: intake, spec, then plan, briefs, build and merge per phase; one
    vendor builds, the other reviews (Claude Code edition: Claude builds, Codex reviews; Codex
    edition: Codex builds, Claude reviews);
  - needs: Git, Python 3, Claude Code and the Codex CLI, both signed in;
  - Claude Code edition: clone `https://github.com/chironmind/agents-of-mass-construction`, then
    from the project's root `claude --plugin-dir <path>/claude`; first run `/amc:intake` with
    an idea or a file; its commands `/amc:intake`, `/amc:spec`, `/amc:plan`, `/amc:briefs`,
    `/amc:build`, `/amc:merge`, `/amc:pbbm`, `/amc:settings`, one line each from each
    `claude/skills/<name>/SKILL.md` description;
  - Codex edition: the package step and local marketplace commands of `codex/README.md` →
    `## Install locally`, first run `$amc:intake` and its commands from `## Run a deliverable`,
    a link to `codex/README.md` for the rest;
  - the licence: MIT, linked to `LICENSE`; links to `CONTRIBUTING.md`, `SECURITY.md`,
    `CODE_OF_CONDUCT.md`. No version numbers, no badge.
- `CONTRIBUTING.md` (spec → `## Decisions`, intake Q9): issues and PRs are welcome; the owner
  decides what goes in; AMC builds its own changes through its process, so an accepted idea or
  PR becomes a backlog entry built as a deliverable (`AGENTS.md` → `## How changes are made`);
  each edition's area (`AGENTS.md` → `## Areas and who edits them`); the checks are the CI
  workflow's, run locally as `AGENTS.md` → `## Commands` says; no personal data or secrets in a
  file (the leak check in CI flags home paths and emails other than GitHub noreply); links to
  `SECURITY.md` and `CODE_OF_CONDUCT.md`.
- Test: `README.md` holds the slogan line exactly, the eight `/amc:` commands, `$amc:intake`,
  and links `LICENSE`, `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`; every relative
  markdown link in both files resolves to a tracked file or folder; `claude plugin validate
  claude` output holds no `README_` or `LICENSE_` code; the leak check, 2 files.

### Readings where the spec and intake are open

- The code of conduct is Covenant 3.0, the current version; its means of reporting is
  GitHub's (private vulnerability reporting or report abuse) as no email may be committed. The
  owner may choose 2.1 or another channel at the plan stop; brief 1's text and hash then change.
- "Forms" (intake Q9) are GitHub issue forms (YAML), not markdown templates. No
  `ISSUE_TEMPLATE/config.yml`: the spec names the two forms and the checklist only.
- The workflow pins `ubuntu-24.04`, not `ubuntu-latest` (now 26.04): this machine's Python.
- `AGENTS.md` is not changed in this phase.

### For the release's by-hand plan (not this phase's work)

- Turn on private vulnerability reporting on the public repo: `SECURITY.md` and the code of
  conduct name it, and today's repo has it off (above).
- The branch rule's required status check is `checks` (spec → `## Decisions`, intake Q12).
- Before the branch rule requires `checks`: open a draft PR on the public repo and see the
  `checks` job's first hosted run pass; the runner's `npm install -g`, `$RUNNER_TEMP` and the
  `v7` actions are unverified here (this phase's `risks.md` → `## 2. Live content and sandbox limits`).

## Waves

### Wave 1

Briefs 1, 2 and 3 run in parallel: each adds its own new files and none reads another's.
`.github/` holds files of briefs 2 and 3 but no file is shared.

### Wave 2

Brief 4 links `LICENSE`, `SECURITY.md` and `CODE_OF_CONDUCT.md` (brief 1) and names
`.github/workflows/ci.yml` (brief 3), and its validation test needs brief 1's `LICENSE`.

## Briefs

| Wave | Title | Files |
|---|---|---|
| 1 | add-the-licence-code-owners-security-policy-and-code-of-conduct | `LICENSE`, `CODEOWNERS`, `SECURITY.md`, `CODE_OF_CONDUCT.md` |
| 1 | add-the-issue-forms-and-pr-checklist | `.github/ISSUE_TEMPLATE/bug_report.yml`, `.github/ISSUE_TEMPLATE/feature_request.yml`, `.github/PULL_REQUEST_TEMPLATE.md` |
| 1 | add-the-ci-workflow | `.github/workflows/ci.yml` |
| 2 | write-the-readme-and-contributing-guide | `README.md`, `CONTRIBUTING.md` |
