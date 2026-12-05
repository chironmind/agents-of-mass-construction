---
type: brief
summary: Write README.md (slogan, what AMC is, how a deliverable runs, install and first run for both editions, the Claude commands, licence and links) and CONTRIBUTING.md (how issues and PRs are taken); both new, text only, no check command.
phase: 2
wave: 2
model: sonnet
effort: medium
depends_on: [wave-1/add-the-licence-code-owners-security-policy-and-code-of-conduct, wave-1/add-the-ci-workflow]
files: [README.md, CONTRIBUTING.md]
test: "set -e; test -f README.md; test -f CONTRIBUTING.md; grep -qxF 'Builder of worlds, devourer of tokens' README.md; for c in intake spec plan briefs build merge pbbm settings; do grep -qF \"/amc:$c\" README.md; done; grep -qF '$amc:intake' README.md; for l in LICENSE CONTRIBUTING.md SECURITY.md CODE_OF_CONDUCT.md; do grep -qF \"]($l)\" README.md; done; for s in 'https://github.com/chironmind/agents-of-mass-construction' 'claude --plugin-dir <path>/claude' 'python3 codex/scripts/amc_package.py' 'codex plugin marketplace add \"$PWD/codex\"' 'codex plugin add amc@amc-local'; do grep -qF -- \"$s\" README.md; done; for s in 'becomes a backlog entry' \"Claude edits only the Claude Code edition's area and Codex only the Codex edition's area\" 'How changes are made' 'Areas and who edits them' '## Commands' '.github/workflows/ci.yml' '](SECURITY.md)' '](CODE_OF_CONDUCT.md)'; do grep -qF -- \"$s\" CONTRIBUTING.md; done; for f in README.md CONTRIBUTING.md; do for t in $(grep -oE '\\]\\([^) ]+\\)' $f | sed -E 's/^\\]\\((.*)\\)$/\\1/; s/#.*$//' | grep -vE '^(https?:|mailto:|$)'); do git ls-files -- \"$t\" | grep -q . || { echo \"broken link $f $t\"; exit 1; }; done; done; mkdir -p $HOME/Projects/amc-probes/d0002-p2-b4; export TMPDIR=$HOME/Projects/amc-probes/d0002-p2-b4; out=$(claude plugin validate claude 2>&1); echo \"$out\" | grep -q 'Validation passed'; if echo \"$out\" | grep -qE 'README_|LICENSE_'; then echo \"validate code\"; exit 1; fi; python3 tools/leak_check.py README.md CONTRIBUTING.md | grep -qxF 'leak check: 2 files, 0 hits; run-time names: read'"
status: merged
---

# write-the-readme-and-contributing-guide

## Task

Create `README.md` and `CONTRIBUTING.md` at the repo root, with the content below. Both are new:
neither is tracked on the phase branch today. Commit both (the test needs them tracked). Change
no other file; read `codex/README.md`, never edit it. The test makes (`mkdir -p`) a scratch folder at
`~/Projects/amc-probes/d0002-p2-b4` (`TMPDIR` for the validation); remove it by hand afterwards.

`README.md`, in this order:

- a title, then the line `Builder of worlds, devourer of tokens` alone on its line, exactly;
- what AMC is: spec-driven development with an audit trail, in two editions, every decision in
  committed markdown (wording from `AGENTS.md` lines 6-9 and `claude/.claude-plugin/plugin.json`
  `description`, line 4);
- how a deliverable runs: intake, spec, then per phase plan, briefs, build and merge; one vendor
  builds and the other reviews: Claude Code edition, Claude builds and Codex reviews; Codex
  edition, Codex builds and Claude reviews;
- needs: Git, Python 3, Claude Code and the Codex CLI, both signed in. No version numbers;
- Claude Code edition: clone `https://github.com/chironmind/agents-of-mass-construction`; from
  the project's root run `claude --plugin-dir <path>/claude` (`<path>` = the clone); first run
  `/amc:intake` with an idea or a file; then the eight commands `/amc:intake`, `/amc:spec`,
  `/amc:plan`, `/amc:briefs`, `/amc:build`, `/amc:merge`, `/amc:pbbm`, `/amc:settings`, one line
  each, condensed from the `description` in each `claude/skills/<name>/SKILL.md`;
- Codex edition: the package step and the local marketplace commands (`python3
  codex/scripts/amc_package.py`, `codex plugin marketplace add "$PWD/codex"`, `codex plugin add
  amc@amc-local`) from `codex/README.md` lines 7-15, first run `$amc:intake` and the stage
  commands from its `## Run a deliverable` (lines 36-79), and a link to `codex/README.md` for
  the rest;
- licence: MIT, a link `[LICENSE](LICENSE)`; links `[CONTRIBUTING.md](CONTRIBUTING.md)`,
  `[SECURITY.md](SECURITY.md)`, `[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)`. No badge.
- At least 40 words (the plugin validation warns `README_TRIVIAL` below that).

`CONTRIBUTING.md`: issues and PRs are welcome; the owner decides what goes in; AMC builds its
own changes through its process, so an accepted idea or PR becomes a backlog entry built as a
deliverable and the owner may rebuild a PR's change that way (`AGENTS.md` → `## How changes are
made`); each edition's area and its vendor (`AGENTS.md` → `## Areas and who edits them`); the
checks are the CI workflow's, `.github/workflows/ci.yml`, run locally as `AGENTS.md` →
`## Commands` says; no personal data or secrets in any file (CI's leak check flags home paths
and emails other than GitHub noreply addresses); links to `SECURITY.md` (vulnerabilities go
there, never a public issue) and `CODE_OF_CONDUCT.md`.

Write these strings word for word in `CONTRIBUTING.md` (the test requires them):
`becomes a backlog entry` (in the sentence on accepted ideas and PRs);
`Claude edits only the Claude Code edition's area and Codex only the Codex edition's area`;
`How changes are made`, `Areas and who edits them` and `## Commands` (each in its `AGENTS.md`
reference); `.github/workflows/ci.yml`; links `[SECURITY.md](SECURITY.md)` and
`[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)`. In `README.md` write word for word:
`https://github.com/chironmind/agents-of-mass-construction`, `claude --plugin-dir <path>/claude`,
`python3 codex/scripts/amc_package.py`, `codex plugin marketplace add "$PWD/codex"` and
`codex plugin add amc@amc-local`.

## Context

- Plan: `docs/deliverables/d0002-release-4-open-source/phase-2/plan.md` → `### Brief 4: the README
  and contributing guide`, `### Every brief`, `### Readings where the spec and intake are open`.
- Spec: `docs/deliverables/d0002-release-4-open-source/spec.md` → `## Constraints` (slogan, install,
  commands, validation counts a root README and LICENSE) and `## Decisions` (README, contributing).
- Check commands live only in `.github/workflows/ci.yml` (wave-1 brief). Write no check command
  (no `unittest`, `leak_check`, `backlog.py check`, `plugin validate`) in either file; point to
  the workflow and to `AGENTS.md` → `## Commands`. Phase 3 replaces the leak check's command
  and this text must stay true. A single-sentence mention that CI has a leak check is fine.
- Wave 1 has merged: `LICENSE`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `.github/workflows/ci.yml`
  exist. `SECURITY.md` takes vulnerability reports through GitHub's private vulnerability
  reporting; `CODE_OF_CONDUCT.md` is the Contributor Covenant 3.0.
- This brief does not depend on the issue forms or the PR checklist; link neither.
- No absolute path, user name, email (GitHub noreply only), or other project's name in either
  file; use `~/…` and `<path>`. Do not copy the archive tag's README: its versions, tools and
  `docs/CONSTITUTION.md` are stale.
- Terms as `docs/GLOSSARY.md` and `~/Projects/amc-release/common/GLOSSARY.md` define them
  (deliverable, phase, stage, brief, builder, reviewer).
- The test: both files exist; slogan line, eight `/amc:` commands, `$amc:intake`, the four links,
  the five install strings (above) in `README.md`; the eight strings (above) in `CONTRIBUTING.md`;
  every relative link of both files tracked (`git ls-files`), `claude plugin validate claude` holds no `README_`
  or `LICENSE_` code, leak check on the 2 files with the exact line
  `leak check: 2 files, 0 hits; run-time names: read`. Needs `claude` on `PATH`.

## Tests that pin this behaviour

none. `git grep` of `README_`, `LICENSE_`, `CONTRIBUTING` over `common/tests`, `claude/tests`,
`codex/tests` and `tools` finds nothing; the tests that name `README.md` write it into a
temporary fixture repo (plan `### What the tests pin, what is renamed`).

## New names

- `README.md`: the repo's front page, both editions.
- `CONTRIBUTING.md`: how issues and PRs are taken.
