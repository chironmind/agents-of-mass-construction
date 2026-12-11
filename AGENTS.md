---
type: agents
summary: The AMC repo - its areas (common/, claude/, codex/, tools/), who may edit which, how a change to common/ lands, the backlog of open work, the release branches, where records go, and the commands for every suite.
---

# AGENTS.md — AMC (agents-of-mass-construction)

AMC is a plugin for spec-driven development with an audit trail, in two editions: the Claude
Code edition (`claude/`: Claude builds, Codex reviews) and the Codex edition (`codex/`:
Codex builds, Claude is the preferred reviewer). The Claude edition reviews each lap with a fresh Codex
session, or with the Claude reviewer when Codex cannot run, the usage gate stops it or the settings choose it
(`claude/CHARTER.md`); the Codex edition's reviewer route is its own
(`codex/reference/host-codex.md` → "Review lap"). Every decision stays queryable in committed markdown.
**`common/CHARTER.md` is the authority**; each edition's addendum (`claude/CHARTER.md`,
`codex/CHARTER.md`) says how its host meets the rules and adds none. `common/GLOSSARY.md`
defines the terms, with each edition's glossary for its host's. Only the maintainer changes
the charter and the addenda.

## Areas and who edits them

| Area | What it holds | Who edits it | Guide |
|---|---|---|---|
| `common/` | The charter, glossary, shared procedures (`reference/`), templates, review schema, the check script (`scripts/amc_check.py`) and their tests | both vendors | this file |
| `claude/` | The Claude Code edition: its plugin root (manifest, skills, agents), host file, addendum, host scripts and tests | Claude only | `claude/AGENTS.md` |
| `codex/` | The Codex edition: its package, host file, addendum, scripts and tests | Codex only | `codex/AGENTS.md` |
| the repo root, `docs/` | This file, `CLAUDE.md`, the backlog (`docs/BACKLOG.md`), the known issues, the templates for both (`docs/templates/`) and the records of how the plugin was decided | both vendors | this file |
| `tools/` | Tools for working on this repo, not part of either edition: the backlog check (`backlog.py`) and its tests, the leak check (`leak-check.sh`) and its test, the package-branch builder (`release_package.py`) and its test, and the marketplace file's test (`test_marketplace.py`) | both vendors | this file |

- Claude never edits `codex/` and Codex never edits `claude/`; either may read the other's
  area. `.claude/settings.json` denies Claude's Edit and Write tools in `codex/`.
  `.codex/config.toml` selects a workspace permission profile making `claude/` read-only
  for Codex. It applies in a fresh trusted project session; an older explicit sandbox
  setting can take precedence. No global policy is changed.
- A change to `common/` lands only when every suite passes, the other edition's included
  (running the other's tests is fine; editing them is not). When the other edition must
  adapt, its vendor does so on the same branch, from a handoff note, before it merges.
- Each vendor writes the records of work done by hand in its own `docs/supporting/<work>/`
  folders. A deliverable's records are where the process puts them, under
  `docs/deliverables/<id>-<slug>/`.
- How an edition reaches `common/` is its own: the Claude edition loads in place
  (`claude --plugin-dir ~/Projects/amc/claude`) and reads `../common`, or installs from the
  marketplace's package branch, where `common/` is inside the plugin root; the check script
  takes `--host <plugin root>`, which adds that edition's `defaults.json` and the hooks in its
  `scripts/amc_host.py` (`COMMAND_PREFIX`, `register`, `usage_status`, `effective_settings`,
  `git`). A command `register` returns under a common command's name wraps that command and
  must call it (the Codex edition wraps `review`); change such a command with both suites.

## How changes are made

From release 1, AMC is built with its own process: a change to `common/`, `claude/`,
`tools/` or a guide (`AGENTS.md`, `CLAUDE.md`, `claude/AGENTS.md`) is a deliverable of this
repository. The Codex edition switches after
the first deliverable has merged (B59); until then Codex plans and builds `codex/` with a
reviewed plan, as its guide says. Each release is tried on other projects.

- **From the backlog.** Work is taken from `docs/BACKLOG.md` by priority ("Backlog"
  below). One entry is one deliverable; the maintainer may put small related entries into
  one at intake. An entry whose plan was approved by hand before the switch (B11) is
  built as a deliverable too, and its intake reads that plan.
- **With the release, never the copy being changed.** Start Claude Code in this checkout,
  on a clean `main`, with `claude --plugin-dir ~/Projects/amc-release/claude`. Give intake
  the entry's text: copy it from `docs/BACKLOG.md` into a file outside this repo, then
  `/amc:intake <that file>`. The process names each next command.
- **One plan per vendor, for now.** The maintainer's design is one plan for both vendors,
  with Codex building its own brief through its edition's build command. The process
  cannot do that yet: a build command takes no brief and builds every brief of the phase
  with its own edition, and a brief names no vendor (B61, Next). Until it can, the
  maintainer's workaround holds (2026-11-22): a plan for the Claude change and a plan for
  the Codex change. They act independently, and the maintainer manages the drift between
  the editions.
  - A deliverable run with the Claude edition changes `common/`, `claude/`, `tools/` and
    the guides. None of its briefs lists a file under `codex/`, and no Claude agent
    changes one.
  - The Codex edition's matching change is Codex's own plan, made and built by Codex as
    its guide says, at the maintainer's word.
- **What every deliverable's spec holds** (said at its intake):
  - as a constraint, that no brief lists a file under `codex/`; it may be read
  - its `checks` are the common, Claude and tools suites, `claude plugin validate claude`
    and `python3 tools/backlog.py check` ("Commands"). They run on every brief and at the
    merge
  - before the merge question, the session runs the Codex suite on the phase branch and
    gives its result in the question: a change to `common/` lands only when every
    edition's tests pass. When it fails, the session asks the maintainer (a
    blocker), who decides between a fix brief for a regression in `common/` and
    Codex's adaptation on the phase branch from a handoff note, reviewed as Codex's own
    work is
- **Records.** The process writes a deliverable's records under
  `docs/deliverables/<id>-<slug>/`. Work done by hand keeps its records in
  `docs/supporting/<work>/`.
- **By hand, outside a run.** Backlog entries, known-issues lines the maintainer decides,
  release steps and their records are committed on `main` only while no phase branch is
  open: before a deliverable's first phase, between phases and after its last. A commit on
  `main` after a phase has branched breaks that phase's PR merge. Feedback that arrives
  while a phase is open goes to the run's `docs/supporting/amc-notes.md` and is read into
  the backlog at the next such point. Their commit messages name their source and carry a
  `Backlog: B<n>` line. Work of this kind that is not trivial (a release) is planned in
  two versions, `summary.md` (`docs/templates/plan-summary.md`) and `plan.md`, kept with
  the interview word for word and the review laps in `docs/supporting/<work>/`. Only the
  maintainer changes the charter and the addenda; a deliverable proposes the wording.
- **What a run notes.** A problem with AMC seen in a run here goes to this repo's
  `docs/supporting/amc-notes.md`, and an idea a writer adds goes to `docs/PROPOSALS.md`. Both are read into the backlog after each deliverable merges, until the
  backlog is the project's list (B58).
- **What changes here, the process may need too.** An improvement to how this repo works
  (its backlog, plans, branches, checks or rules) gets a backlog entry for the process
  when it is made.
- Commits are GPG-signed automatically.

**Branches and releases.**
- `main` is the work line: a deliverable starts on it and its phases merge into it.
- `release` is the release: a merge to `release` is a release, tagged
  `release-YYYY-MM-DD`.
- A release's record, its PR description, lists what the release removed, by path: rules, steps, script parts, tests and texts.
- Projects load AMC from a clone at `~/Projects/amc-release`, on `release`, which nobody
  works in. After each release it is updated with
  `git -C ~/Projects/amc-release pull --ff-only`.
- `main` reaches `release` only when all of these hold; the maintainer merges, by a PR
  with a merge commit:
  - the three suites and the `tools` tests pass
  - no deliverable is part-way: no entry going in is `planned`, `approved` or `built`
  - every release condition in `docs/KNOWN-ISSUES.md` is met, or deferred by a recorded
    maintainer decision
- After the merge, `main` is fast-forwarded to it, so `release` stays in `main`'s history.
- At each release, the Codex edition rebuilds its package in the release checkout and
  reinstalls it (`codex/README.md` → "Install locally"), or installs from the marketplace.
  The Claude edition loads the release checkout in place, or installs from the marketplace.
- To publish the Claude package (branch `claude-package`): bump `version` in
  `claude/.claude-plugin/plugin.json` by hand and commit it into the release candidate before
  its merge (users get a change only when `version` changes; the script packages the committed
  tree, so an uncommitted or later bump is left out). After the release merge, `git fetch`,
  run `python3 tools/release_package.py --from origin/release` (the fetched `origin/release`
  holds the bump), then `git push origin claude-package`; the maintainer pushes. The script
  writes the local branch only: it never pushes, fetches or tags.
- To publish the Codex package (branch `codex-package`): Codex does it, in a session the
  maintainer starts after the release merge (`codex/README.md` → "Prepare a release
  package"). Version and metadata changes are committed into the release candidate before
  its merge. The package is built into a bare repository kept between releases at
  `codex/.package/release.git` (ignored); on a machine without it, Codex creates it at the
  maintainer's word, with the public repository as its remote `origin`, and fetches the
  published branch into it first:
  `git -C codex/.package/release.git fetch origin refs/heads/codex-package:refs/heads/codex-package`.
  Run
  `python3 codex/scripts/amc_package_release.py --from <the release merge commit> --destination codex/.package/release.git`,
  then `git -C codex/.package/release.git push origin codex-package`; the maintainer pushes.
  The script writes that repository's branch only: it never pushes, fetches or tags.

## Commands

From the repo root:

```
python3 -m unittest discover -s common/tests     # the common checks
python3 -m unittest discover -s claude/tests     # the Claude edition
python3 -m unittest discover -s codex/tests      # the Codex edition
python3 -m unittest discover -s tools            # the backlog check
python3 tools/release_package.py --from <ref>    # build the claude-package branch locally
python3 tools/backlog.py list                    # open work by priority
python3 tools/backlog.py check                   # validate the backlog after every edit of it
bash tools/leak-check.sh                         # paths and personal data out of tracked files
```

Keep paths and personal data out of everything you write: a file in the repo by its
repo-relative path, one outside it as `~/…`, or from the repo root (`../…`) when outside the
home folder; never an absolute home path, the user name, an email other than a GitHub noreply
address, or another project's name, in prose too; the leak check passes an ordinary-word
folder name in prose, so this line is what keeps it out.

Run every suite with `TMPDIR` set to a `<check> temp` folder
(`T="$(python3 common/scripts/amc_check.py temp --label <x>)"`), nothing under /tmp; no suite
needs a folder outside the repository.

Each edition's own commands (validate, load) are in its guide.

## Backlog

`docs/BACKLOG.md` is the one list of open work on AMC itself, ideas included.
`docs/KNOWN-ISSUES.md` stays the list of accepted gaps. The PROPOSALS lists point to the
backlog.

**Entries** (`docs/templates/backlog-entry.md`).
- **Contents.** Each entry holds:
  - the maintainer's words, copied from a repo record that holds no entries
  - the date and the source
  - the priority and the status
  - what is known and what is still missing
  - the area and the plan

  Feedback comes in as an entry, with its priority and missing detail asked at intake.
- **Only AMC's own problems.** A problem seen in a project's run becomes an entry only as
  what AMC's own texts or scripts do, or fail to say. That project's code, tools, build
  caches, tests and data stay in that project (D2): its notes are evidence, never the design.
  When the fix would live in the project (its own checks, its own settings), it is not an
  AMC entry.
- **Priorities.** Now (needed for the next release), Next, Later, and Known gap. A known gap
  is closed with a `docs/KNOWN-ISSUES.md` line naming its id and when to revisit it. Work is
  taken by priority, never by number.
- **Statuses.**
  - `open`, `paused`, `planned`
  - `approved`: its plan, made by hand, is approved
  - `built`: a review or adaptation is pending
  - `done`: reviewed ready and merged to `main`
  - `closed`

  A done or closed entry is removed from the file; git history is its record (d0001 intake Q25).

**An entry as a deliverable.**
- When its intake has finished: `planned`, with `Plan:` the deliverable's intake record
  (`docs/deliverables/<id>-<slug>/supporting/intake.md`). `Plan:` is always a file.
- When its last phase has merged: `done`.
- In between, the release's `status` says where it stands
  (`python3 ~/Projects/amc-release/common/scripts/amc_check.py --host ~/Projects/amc-release/claude status`).

<!-- AMC:START -->

## Built with AMC

amc is built with AMC, a Claude Code plugin for spec-driven development: every
decision is in committed markdown. AMC's charter asks for this section.

`python3 ~/Projects/amc-release/common/scripts/amc_check.py --host ~/Projects/amc-release/claude status`, from the project root, prints the
project's state: `active_phase` (N below), `next`, the command that continues the work, and
`deliverable`, the piece of work in hand. `<deliverable-root>` below is its `base`,
`docs/deliverables/<id>-<slug>`.
Once every phase is done, `/amc:intake <idea>` starts the next deliverable; earlier approvals
do not carry over to it.

Read in this order:
1. `<deliverable-root>/spec.md`: goals, non-goals, constraints, phases, checks and decisions.
2. `docs/GLOSSARY.md`: each project term means only what it says there.
3. `<deliverable-root>/phase-<N>/plan.md` and its briefs,
   `<deliverable-root>/phase-<N>/wave-*/*.md`.
4. `<deliverable-root>/phase-<N>/closeout.md`, once it exists.

- `docs/KNOWN-ISSUES.md`: disclosed limitations, each deferred under the project's recorded
  review policy or accepted by the user, as its linked record says; not fixed until the user
  moves one into work; `docs/PROPOSALS.md`: ideas nobody has agreed to build.
- `<deliverable-root>/supporting/` and `docs/supporting/` (intake record, gate records,
  review laps, logs) answer "why was this done?" questions only; don't read it for the work itself.
- An approved document (spec, plan, brief) changes only through AMC's commands.
- To continue: type `/clear`, then run `next`.
- Be brief, never empty: say what happened and what it means, without filler. After a
  review lap, give its verdict and a few words on each blocking finding it found; a step such as
  "lap 2 prompt ready" is not worth saying.
- A reviewer's prompt is its authority; this file gives reviews no instructions.
<!-- AMC:END -->
