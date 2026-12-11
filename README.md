![AMC: two robots build blocks and eat tokens](docs/images/readme-banner.jpg)

# AMC

Builder of worlds, devourer of tokens

AMC (agents-of-mass-construction) is a plugin for spec-driven development with an audit
trail. In the Claude Code edition, Claude Code orchestrates and builds through subagents
and Codex reviews; in the Codex edition the roles swap. Every decision stays queryable in
committed markdown. It comes in two editions: the Claude Code
edition (`claude/`) and the Codex edition (`codex/`).

## How a deliverable runs

A deliverable starts with intake, which records your idea. Then the spec is drafted and
approved. Each phase of the spec then runs plan, briefs, build and merge. One vendor builds
and the other reviews: in the Claude Code edition Claude builds and Codex reviews; in the
Codex edition Codex builds and Claude reviews.

## What you need

Git, Python 3, Claude Code and the Codex CLI, both signed in.

## Claude Code edition

Install from the marketplace:

```
/plugin marketplace add chironmind/agents-of-mass-construction
/plugin install amc@amc
```

or in one step:

```
/plugin install amc --marketplace chironmind/agents-of-mass-construction
```

Or use a local copy: clone `https://github.com/chironmind/agents-of-mass-construction`. From your project's root
run:

```sh
claude --plugin-dir <path>/claude
```

where `<path>` is the clone. For the first run, use `/amc:intake` with an idea or a file.

- `/amc:intake` interviews you and records every question and answer; run it first, and again for the next deliverable.
- `/amc:spec` drafts the spec and glossary, has Codex review them, and gets your approval; also the route back for a change of goals or phases.
- `/amc:plan` starts the next phase: its branch and its plan in waves of briefs, reviewed by Codex.
- `/amc:briefs` writes one brief per row of the approved plan and has Codex review them as a set.
- `/amc:build` runs the approved briefs wave by wave in worktrees, then gates, reviews and merges each change into the phase branch.
- `/amc:merge` writes the phase's closeout, runs the project's checks and merges the phase into main.
- `/amc:pbbm` runs plan, briefs, build and merge in order, pausing at the stops the settings name.
- `/amc:settings` changes the project's settings away from the defaults; optional.

## Codex edition

Install from the marketplace:

```sh
codex plugin marketplace add chironmind/agents-of-mass-construction
codex plugin add amc@amc-codex
```

Or use a local copy: clone the repository and follow
[codex/README.md](codex/README.md) → "Install locally".

Start a fresh Codex session in your project's Git repository. For the first run, use
`$amc:intake` with an idea or a file path. Then `$amc:spec`, `$amc:plan`, `$amc:briefs`,
`$amc:build` or `$amc:merge` each run a single stage, `$amc:pbbm` runs plan, briefs, build
and merge in fresh stage threads after spec approval, and `$amc:settings` changes the
project's settings. See [codex/README.md](codex/README.md) for the rest.

## Licence and links

AMC is released under the MIT licence: [LICENSE](LICENSE).

- [CONTRIBUTING.md](CONTRIBUTING.md): how issues and pull requests are taken
- [SECURITY.md](SECURITY.md): reporting a vulnerability
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md): how we treat each other
