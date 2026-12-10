# AMC for Codex

Codex plans and builds each deliverable from a spec. Claude reviews the work by default
(`claude-opus-5-5` at `xhigh`). Use Linux, Python 3.10 or later, Git and authenticated
Codex and Claude Code CLIs.

## Install from the public marketplace

Once the owner publishes the default-branch catalog and `codex-package` branch:

```sh
codex plugin marketplace add chironmind/agents-of-mass-construction
codex plugin add amc@amc-codex
codex plugin list --json
```

The catalog uses a Git URL source with `ref: codex-package`, no `path` and no pinned `sha`.
Source changes alone do not publish either the catalog or package.

## Install locally

From this repository's root, run:

```sh
python3 codex/scripts/amc_package.py
codex plugin marketplace add "$PWD/codex"
codex plugin add amc@amc-local
codex plugin list --json
```

The build copies the shared runtime into the package and hashes the host and common
files. After a source change, rebuild and refresh the cached plugin using the remove
and add commands in `codex plugin --help`.

Before the first stage, initialize the project and run the reviewer preflight with the
actual host and permission route. Qualify the review profile first if needed, as the host
guide directs. For example, from this source checkout:

```sh
python3 codex/scripts/amc_manage.py --root /path/to/project init
python3 codex/scripts/amc_preflight.py --root /path/to/project \
  --host "Codex guided chat" --route "actual profile and approved execution route"
```

The preflight checks Git, signing, account readings and native thread identity, and sends
a synthetic request to the reviewer. Follow the host guide for profile qualification,
reviewer continuity and interruption recovery. [Review lap](reference/host-codex.md#review-lap)

## Run a deliverable

Start a fresh Codex session in your project's Git repository. Invoke `$amc:intake` with an
idea or a file path. On clean main, intake commits the idea, deliverable index and both
handoffs together. A later deliverable starts after the current one finishes. For new input
during unfinished work, choose Resume, Revise current scope or Stop. If a start is refused
after an idea question, its diagnostic names the saved decision. Resolve the refusal and
supply that idea explicitly to retry.

Invoke `$amc:spec`, `$amc:plan`, `$amc:briefs`, `$amc:build` or `$amc:merge` to run a
single stage. Each saves a handoff and gives the next command for a fresh session.
Use `$amc:settings` for project settings.

After spec approval, `$amc:pbbm` resumes the saved phase and runs plan, briefs, build and
merge in fresh stage threads. Each build wave gets a fresh thread. Questions and progress
stay in the invoking chat. `$amc:pbbm <spec change>` first reviews the revision and asks
for your approval. Choose guided execution for one phase with the configured stops, or a
one-shot grant for the named phases and local merges against the approved spec. Blockers,
host permissions and scope changes still need a decision. After interruption, resume in
the saved checkout to recover workers, locks and pending questions.

For the terminal controller, run this in a user-connected terminal. Guided mode returns
after one stage. Use `--intake` for an explicit next-deliverable request.

```sh
python3 /path/to/amc/codex/scripts/amc_run.py --root /path/to/project --argument /path/to/idea.md
```

For a one-shot terminal run, authorize after the spec is approved and committed:

```sh
python3 /path/to/amc/codex/scripts/amc_manage.py --root /path/to/project authorize
python3 /path/to/amc/codex/scripts/amc_run.py --root /path/to/project
```

Use `authorize --phases 1,2` for a subset starting at the first unfinished phase.
`grant-check --phase <N>` checks the recorded grant (exit 0 when valid).
`guided` clears it and restores normal stops. Run `authorize` from your own terminal.
One-shot grants and stage decisions apply only to the deliverable that received them.
The stop override leaves `amc.json.stops` as configured and expires on a spec, host
or mode change or on completion. A copied checkout needs its own consent receipt.
The receipt alone cannot establish who answered. Check authority against the user's
instructions and host permissions.

## Records and checks

Each deliverable's spec, phases, designs and reviews live under `docs/deliverables/<id>-<slug>/`.
Use the shared checker's `context` command for paths. Compact status gives the next stage,
the active ID and title (null before intake), and completion by deliverable.
`$amc:status` answers progress and decision questions from those records.

```sh
python3 common/scripts/amc_check.py --host codex status --root /path/to/project --compact
python3 codex/scripts/amc_usage.py --root /path/to/project report
python3 codex/scripts/amc_audit.py --root /path/to/project
```

Full status shows cached account readings in `usage.windows`. Use the usage report for
session counters and the read-only audit for totals by provider, stage and role. Its
`--from <UTC> --to <UTC>` window adds discovery of unregistered sessions. Registered
totals cover the whole ledger. Missing counters remain unknown.

Commit sanitized decisions, handoffs and execution records. Project-wide execution records
in `docs/supporting/executions/` link to private attempts under `docs/supporting/temp/amc/`
in the main checkout. Keep native transcripts private. Archive and verify attempts before
authorized cleanup, and keep the archive reference. Host settings live in `amc-codex.json`.
Keep failed review attempts with their diagnostics. Only a validated reviewer reply supplies a verdict.
The Git common directory holds working state, including locks and local grant receipts.
Run the Codex suite from the repository root as described in [the development guide](AGENTS.md).

## Visuals, archives and known issues

For a project image, an edit or a UI inspection, give the visual task explicitly or invoke
`$amc:visuals`. During a stage the assigned worker performs the approved task. Check native
tool availability on the executing surface and record the inspected output. Missing tools
do not trigger an automatic API-key fallback. The project can
also export a local progress page or save a selected portable design. Hosted Sites require
separate qualification. [Visual workflow](reference/visuals.md) · [Sites and local export](reference/sites.md) · [Availability by surface](reference/offerings.md)

If a historical `archive/` restricts Git refreshes, commit `exclude_archives: true` in
`amc-codex.json` while the directory is readable. Use `scripts/amc_git.py --root <checkout> --`
for merge, switch, commit and worktree removal. Use `-- recover` after interruption and
`-- check` before closeout. Recovery restores index flags and preserves working changes.
Resolve merge conflicts separately. Direct Git commands run outside this guard.
Include the common Git directory's `amc-archive-history/` in the
private run archive before cleanup. [Archive operations](reference/host-codex.md#archive-operations)

Report worker limitations as candidates. Enter a known issue only with its linked owner
deferral. Resolve outstanding candidates before closeout.

## Prepare a release package

Commit all version and metadata changes in the release tree first. The owner initializes
and configures an isolated bare destination under the ignored `codex/.package/` directory,
with normal identity, signing and the intended remote. Run from this source checkout:

```sh
python3 codex/scripts/amc_package_release.py --from <released-commit> --destination codex/.package/release.git
```

The destination must already exist and be bare. Keep it between releases: changed trees
append to its `codex-package` history, and identical trees keep the existing tip. If that
branch has already been published, the owner's release preparation must make its current
history available in this destination first. The builder never fetches, pushes or tags;
it prints the later owner push command. Publish from the destination only through the
owner's authorized release route, without a forced push.

The builder reads the selected commit, never working-tree edits. It copies the runtime,
shared files under `common/`, MIT notice and owner icon, preserving file modes and generating
the same format-1 hash manifest as the local bundle. Tests, caches, symlinks and submodules
are excluded or refused. It writes objects and one branch only in the dedicated destination;
source, origin and other destination refs stay unchanged.

OpenAI's public plugin directory exists (read-only lookup, 2026-12-10). The portable manifest
includes supported presentation metadata and a package-relative icon for submission.
Directory verification, dashboard steps, review and publication remain owner actions;
metadata and offline tests do not certify directory acceptance. See the
[submission requirements](https://developers.openai.com/plugins/deploy/submission#manifest-fields).

Installed bundles keep symbolic roots in project guidance and resolve the currently active
skill again after updates. Source checkouts retain absolute roots. See
[Project files](reference/host-codex.md#project-files).
