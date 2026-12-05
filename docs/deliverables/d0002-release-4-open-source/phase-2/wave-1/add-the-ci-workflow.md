---
type: brief
summary: Adds .github/workflows/ci.yml, one job `checks` on ubuntu-24.04 that runs the four suites, the backlog check, the plugin validation and the leak check on every PR and on pushes to main.
phase: 2
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [.github/workflows/ci.yml]
test: "python3 -c 'import yaml; t=open(\".github/workflows/ci.yml\").read(); d=yaml.safe_load(t); o=d[True]; j=d[\"jobs\"][\"checks\"]; s=j[\"steps\"]; q=chr(34); cmds=[\"python3 -m unittest discover -s common/tests\",\"python3 -m unittest discover -s claude/tests\",\"python3 -m unittest discover -s codex/tests\",\"python3 -m unittest discover -s tools\",\"python3 tools/backlog.py check\",\"claude plugin validate claude\",\"python3 tools/leak_check.py\"]; assert o[\"push\"][\"branches\"]==[\"main\"]; assert o[\"pull_request\"] in (None,{}); assert d[\"permissions\"]=={\"contents\":\"read\"}; assert list(d[\"jobs\"])==[\"checks\"]; assert j[\"name\"]==\"checks\" and j[\"runs-on\"]==\"ubuntu-24.04\"; assert \"secrets.\" not in t; assert len(s)==11; assert s[0][\"uses\"]==\"actions/checkout@v7\"; assert s[1][\"uses\"]==\"actions/setup-node@v7\" and str(s[1][\"with\"][\"node-version\"])==\"24\"; assert s[2][\"run\"].strip()==\"echo \"+q+\"TMPDIR=$RUNNER_TEMP\"+q+\" >> \"+q+\"$GITHUB_ENV\"+q; assert s[3][\"run\"].strip()==\"npm install -g @anthropic-ai/claude-code@2.1.333 @openai/codex@0.172.0\"; assert [x.get(\"run\",\"\").strip() for x in s[4:]]==cmds; assert all(x.get(\"if\")==\"${{ !cancelled() }}\" for x in s[4:])' && python3 tools/leak_check.py .github/workflows/ci.yml | grep -qxF 'leak check: 1 files, 0 hits; run-time names: read'"
status: merged
---

# add-the-ci-workflow

## Task

Create `.github/workflows/ci.yml`, a GitHub Actions workflow whose single job `checks` runs the
spec's six checks plus the Codex suite. Change no other file. Add no guard, matrix or fallback.

## Context

- Source: `docs/deliverables/d0002-release-4-open-source/phase-2/plan.md` → `### Brief 3: the CI
  workflow`; facts in `### Facts looked up`; `### Every brief` binds this brief.
- The spec's `checks` list is `docs/deliverables/d0002-release-4-open-source/spec.md` → `## Checks`.
  The Codex suite stays out of `checks` and runs in CI, so its command is the workflow's seventh.
  The leak check's command stays `python3 tools/leak_check.py` (spec → `## Checks`); phase
  leak-check-rework changes it in this one file, so name it nowhere else.
- Pinned values, write them as given:
  - `name: CI`.
  - `on`: `push` with `branches: [main]`; `pull_request` with no `branches` and no `paths`
    (plan → `### Brief 3: the CI workflow`, the `name: CI`; `on` bullet), so the check runs on every PR and a branch rule can require it.
  - `permissions: contents: read`; no secrets, no `secrets.` text anywhere (plan → `### Brief 3: the CI workflow`, the `permissions` bullet).
  - One job, id `checks` and `name: checks` (the status check name a branch rule requires; plan →
    `### Brief 3: the CI workflow`, the "One job" bullet, and `### For the release's by-hand plan`, the branch rule
    bullet). `runs-on: ubuntu-24.04`, not `ubuntu-latest` (plan → `### Facts looked up`, "Runner
    image", and `### Readings where the spec and intake are open`). No
    matrix. Python is the image's `python3` (3.12.3): no setup-python step.
  - Steps, in order:
    1. `actions/checkout@v7`
    2. `actions/setup-node@v7` with `node-version: "24"`
    3. a `run` of `echo "TMPDIR=$RUNNER_TEMP" >> "$GITHUB_ENV"` (`jobs.<id>.env` cannot read the
       `runner` context, so a step sets it; the runner temp folder is outside the checkout, as
       `AGENTS.md` → `## Commands` asks; plan → `### Facts looked up`, TMPDIR on the runner)
    4. a `run` of `npm install -g @anthropic-ai/claude-code@2.1.333 @openai/codex@0.172.0`
    5. to 11. one step each, each with `if: ${{ !cancelled() }}`, `run` exactly:
       `python3 -m unittest discover -s common/tests`,
       `python3 -m unittest discover -s claude/tests`,
       `python3 -m unittest discover -s codex/tests`,
       `python3 -m unittest discover -s tools`,
       `python3 tools/backlog.py check`,
       `claude plugin validate claude`,
       `python3 tools/leak_check.py`.
  - Give each step a short `name`. A `run` holds only its command, on one line.
- Only the plugin validation needs `claude`; no check needs a login (plan → `### Facts looked up`, "The CLIs").
- Later briefs of this phase (README, contributing guide, PR checklist) point to this file by its
  path and to `AGENTS.md` → `## Commands`; the file names the commands itself and holds no
  absolute path, user name or email.
- Part of the plan is unverified here: the runner's `npm install -g`, `$RUNNER_TEMP` and the `v7`
  actions (plan → `### For the release's by-hand plan`, the first-hosted-run bullet). Do not work around it.
- The `test` loads the file with PyYAML, which reads the `on:` key as `True`. It must pass when
  run from the repo root with the file committed in the worktree; it ends in no `rm`.
- Run the test with `TMPDIR` outside `/tmp` and outside this repo (`AGENTS.md` → `## Commands`).
  If you make a probe folder, put it under `~/Projects/amc-probes/<slug>` and remove it by hand
  afterwards.

## Tests that pin this behaviour

none (`git grep` over `common/tests`, `claude/tests`, `codex/tests` and `tools` for `.github`,
`workflows` and `ci.yml` finds no hit; plan → `### What the tests pin, what is renamed`). The brief's own `test` is the check.

## New names

- `.github/workflows/ci.yml`: the CI workflow, `name: CI`.
- job `checks`: the one job; its name is the status check the release's branch rule requires.
- steps: checkout, setup-node, set `TMPDIR`, install the two CLIs, then one step per check
  (seven), each with `if: ${{ !cancelled() }}`.
