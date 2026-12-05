Release 2: everything on `main` since release 1 (`f3059783`, tag `release-2026-11-21`).
Merge with a merge commit, never a squash: the backlog (`docs/BACKLOG.md`) names these
commits.

## What is in it

**Both editions (`common/`)**
- **The plugin is built with its own process** (RULE-25, reworded at the maintainer's
  approval on 2026-11-22, `8fd4f786`). From release 1, a change to the plugin is a
  deliverable of this repository, run with the released plugin, never with the copy being
  changed. Each edition switches at the maintainer's word. Until it has switched, its
  vendor builds it with a reviewed plan, as before.
- **The size check reads the deliverable's own folder** (`dadefe7a`). A document round's
  gate runs `<check> caps <deliverable-root>` where it ran `<check> caps docs`. With
  numbered deliverables, the gate checks the deliverable in hand, and no longer an earlier
  one's documents or records made by hand. In a project begun before deliverables were
  numbered the folder is `docs`, so nothing changes there. The script is unchanged.

**The Claude edition (`claude/`)**
- No skill, agent, script or host file changes. The Claude edition switched on 2026-11-22,
  and its guide (`claude/AGENTS.md`) says how a change is made now: on a clean `main`, with
  the release loaded from `~/Projects/amc-release`, starting at `/amc:intake`.

**The Codex edition (`codex/`)**
- Nothing under `codex/` changes, and the Codex edition has not switched: Codex builds it
  with a reviewed plan until the first deliverable has merged (B59). Codex's note is
  `docs/supporting/amc-builds-amc/codex-handover.md`. Its package is rebuilt from this
  release, because the shared files changed.

**This repo**
- **The switch** (B8): `AGENTS.md` → "How changes are made" is rewritten, and `CLAUDE.md`
  follows it. Work is taken from the backlog by priority; one entry is one deliverable,
  run with the release; there is a plan per vendor for now; the guide says what every
  deliverable's spec holds, what stays by hand, and when that may be committed. "Backlog"
  gains how an entry runs as a deliverable. An improvement to how this repo works gets a
  backlog entry for the process when it is made.
- **The branch names are swapped:** `main` is the work line and `release` is the release,
  which `~/Projects/amc-release` follows. `dev` is deleted. The process works on a branch
  named `main`, so it runs here unchanged.
- **`tools/backlog.py show B<n>`** prints one entry as it stands in the file. It is how an
  entry's text reaches `/amc:intake`.
- **The backlog:** the switch is `done`. "AMC is not built with AMC" (B7) is closed, and its
  known-issues line is gone. Four entries are new, all Next:
  - the prioritised list and plan summaries (B58), the first deliverable AMC builds on
    itself
  - the Codex edition's switch (B59)
  - overlap tracking and a release line in the process (B60)
  - a brief built by the other vendor (B61)
- **Records only:** the switch's plan in both versions, with its interview and review laps
  (`amc-builds-amc/`), and release 1's closing records, steps 5 to 7 (`release-1/`).

## How it was reviewed

- **The plan:** four Codex laps (`gpt-6-astra`, effort `xhigh`) on 2026-11-22. Not ready
  three times, with 6 blocking findings, then 2, then 1, all true. Each was fixed in the
  plan, or fell away when the maintainer replaced a hand-built Codex brief with a plan per
  vendor. The fourth lap was ready. One minor finding stays deferred: where records go, in
  Codex's guide (named in its handover note) and in RULE-37 (the charter sitting, B17).
- **The build:** one Codex lap on 2026-11-22, on the seven commits of the change: ready,
  with no finding (`amc-builds-amc/review/implementation-lap-1.md`).
- **Suites at release:** common 151, Claude 104, Codex 297 and `tools` 33 tests, all
  passing. `claude plugin validate claude` passes.

## Known gaps shipped (`docs/KNOWN-ISSUES.md`)

- **B37:** RC3 settlement is deferred by the owner (2026-11-20). The Codex edition's
  reviewer continuation is not re-qualified on current code.
- **B38:** the user status line follows the last checkout that ran AMC.
- The earlier policy-deferred lines stay as listed.
- **Not proved yet:** the real test of the switch is the first run of AMC on itself (B58),
  which follows this release.

## After merging

Tag `release-YYYY-MM-DD`, pull `~/Projects/amc-release`, fast-forward `main` to the merge,
and have Codex rebuild and reinstall its package. The steps are in
`docs/supporting/amc-builds-amc/plan.md` (design 11).
