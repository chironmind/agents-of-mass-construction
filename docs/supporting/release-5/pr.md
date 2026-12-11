Release 5: everything on `main` since release 4 (`9295d76`, 2026-12-05). It is the deliverable
"Public CI and the marketplace" (`docs/deliverables/d0003-public-ci-and-marketplace/`: three
phases, 22 Claude briefs and three Codex briefs), Codex's builds of its three briefs with two
rounds of follow-ups, and the records made by hand around them. Merge with a merge commit, never
a squash.

Release 5 makes both editions installable from a marketplace. This merge publishes neither
package: the branches `claude-package` and `codex-package` are pushed after it ("After
merging").

## What is in it

**Both editions (`common/`)**
- **The run boundary** (phase 1). `reference/stage-common.md` → "Run boundary": what AMC's
  agents, scripts and tests write in a run stays in the project and out of `/tmp`; every test run
  and check sets `TMPDIR` to the test temp folder (`<check> temp`); one list says what may be
  read outside the project, and installed tools are allowed. `stages/build.md` and
  `stages/merge.md` give the folder. AMC's own common suite now passes with `TMPDIR` inside a
  repository.
- **No carry-over** (phase 1). `stages/intake.md` asks once whether the project should resemble
  an existing repo and reads only a repo the answer names; the spec template records it as
  `Resembles:`. `stages/build.md` sends each builder's `proposal:` line to `docs/PROPOSALS.md`.
- **The issue route** (phase 1). `stages/merge.md` → "Issue route", only with `merge` in `stops`:
  the phase's new maintainer notes are offered once (file none, all or some). In AMC's own repo
  a picked note becomes a backlog entry. In another project a writer drafts it as a GitHub issue
  with none of the project's names, paths or people, the merge question shows it word for word,
  and `gh issue create` files it on this repository after the merge. The checks run again after
  a commit the route makes.
- **The Codex brief step** (phase 1). In AMC's own repo, `stages/briefs.md` drafts each phase's
  Codex brief beside the briefs, gates it and approves it with the set.
- **A second reviewer** (phase 2). `validate_settings` accepts `claude_reviewer` (`fallback` or
  `always`) and a `reviewer` role. `reference/session.md` → "Reviewer preflight" stops the run
  only when the host names no other reviewer, and `stage-common.md` → "Usage gate" asks the host
  first.
- **The charter**, in the maintainer's wording, applied at phase 1's merge (`c95f7b0`): the
  progress page shows "the meters of the usage windows the addendum names", and the usage gate
  checks the windows its edition's addendum names, "reporting any it cannot read as unknown".
- **The glossary** (phase 1): new rows "run boundary", "test temp folder", "issue route" and
  "Codex brief"; "usage gate" and "maintainer notes" reworded.
- **The risk questions** (phase 3): reviewed on 2026-12-07 for Claude Code 2.1.337 and Codex CLI
  0.174.0; none of the six changed.

**The Claude edition (`claude/`)**
- **Nothing is written to the user's Claude Code settings** (phase 1). Setup no longer adds a
  `statusLine`. Claude's 5-hour and weekly windows are unknown to the usage gate: `budget` prints
  `unknown: claude_five_hour (not read); claude_weekly (not read)` and goes on, and `status` and
  the progress page show Codex's weekly window only. Once per run the session says so when the
  user's `statusLine` still names the removed script.
- **The Claude reviewer** (phase 2). `agents/amc-reviewer.md` is a fresh read-only subagent (no
  `Edit`; its one write is the reply file), on Opus at `xhigh` by default. It takes a lap when
  Codex fails its preflight or the usage gate stops a Codex lap, and every lap with
  `claude_reviewer: always`; the run says so in chat and the lap file records it. The new host
  command `claude-meta` reads the lap's model and effort from the subagent's transcript, and
  `budget --role reviewer` gates it. When neither reviewer can run, the run saves its work and
  stops. The addendum's reviewer and model entries are the maintainer's wording (`20a1e6c`).
- **The marketplace package** (phase 3). The repo-root `.claude-plugin/marketplace.json` serves
  the plugin from the branch `claude-package`. `tools/release_package.py --from <ref>` builds
  that branch locally from a commit: `claude/` at its root, `common/` inside it, `LICENSE`, the
  `SKILL.md` lines repointed to `${CLAUDE_PLUGIN_ROOT}/common`, no tests. It never pushes,
  fetches or tags. The plugin has an `author`, its own `README.md` and an icon.
- **Both install routes in the texts** (phase 3). The host files, the project's `CLAUDE.md`
  template and the glossary give the marketplace install (plain `claude`) and the local copy
  (`claude --plugin-dir <plugin root>`). Setup never writes a versioned `plugins/cache/` folder
  into a project file, because Claude Code removes that folder after an update.
- **The agents** (phase 1). Builder, writer and scout use the test temp folder the task gives
  and follow the spec, the guide files, linters and checks; existing code is to fit with, never
  to copy, and a poor pattern goes on a `proposal:` line. The scout runs no suite. The designer
  writes in a project folder, never in the scratchpad, and ends with `unavailable:` when a call
  would ask the user.
- **The tool facts** (phase 3). `claude/AGENTS.md` → "Verified tool facts" was re-checked at
  Claude Code 2.1.337 and Codex CLI 0.174.0: each older block is marked re-checked or not, with
  the reason, seven facts are rewritten, and a block of 2026-12-07 holds the phase's lookups.

**The Codex edition (`codex/`)**, Codex's own work, reviewed and then checked by Claude ("How it
was reviewed"):
- **Phase 1's brief** (`cff3337`): the run boundary, the reads list and conventions over
  existing code in its agent files; its host's "Ask" carries the issue route's pick, and its
  builder hand-in the test temp folder.
- **Phase 2's brief** (`c17618e`): `codex_reviewer` (`fallback` or `always`) in `amc-codex.json`.
  With `always`, a fresh Codex reviewer takes every lap. Under the default, Claude's configured
  executable proven absent before dispatch joins a measured usage stop and a quota refusal as a
  reason to fall back to the Codex reviewer. The addendum's reviewer entry is the maintainer's
  wording (`eae26a7`).
- **Phase 3's brief** (`951b380`, `9b7ae59`): `scripts/amc_package_release.py` writes the branch
  `codex-package` into a local bare repository from a commit, and never pushes, fetches or tags.
  The repo-root `.agents/plugins/marketplace.json` (marketplace `amc-codex`) points at that
  branch. `plugin.json` carries the directory's metadata, the package has its own icon
  (`assets/amc.png`), and a project's guide finds the plugin and common roots again after an
  update. Its README gains "Install from the public marketplace" and "Prepare a release package".
- **Two rounds of follow-ups** from Claude's checks (`3849ac0` and `24c4fb6`, then `fcf3bdc`):
  an `always` lap records Codex as the preferred reviewer, and the lap checker refuses one that
  names Claude; preflight behaves as it did before the brief; the tests compare with literals;
  the dated Codex CLI observation sits in the host file, out of the text copied into projects.
- **The auto-GC test** (`a024b72`): its fixture selects the gc strategy, so it passes on git 2.54
  and later, which CI runs.
- **Release 5's own change** (`4357ef9`): the README and the offerings table give the
  marketplace install plainly; "once the owner publishes" is gone.

**This repo**
- **Public CI runs.** By hand, before phase 1: Actions had to be enabled on the repository's
  Actions tab, and the workflow gained a manual trigger (`b1c8641`). It now installs Claude Code
  2.1.337 and Codex CLI 0.174.0 (phase 3).
- `tools/`: `release_package.py` with `test_release_package.py` (9 offline tests), and
  `test_marketplace.py` (3 tests), which pins the marketplace file and the README's Claude
  install lines.
- The root `README.md`: the banner image (`docs/images/readme-banner.jpg`, `564652a`, by hand)
  and the marketplace install lines for the Claude edition. Its Codex install lines still give
  the clone route; they change after the release, once an install from the published package has
  worked.
- `AGENTS.md`: the Claude reviewer in the opening paragraph, the `tools/` row, how an edition
  reaches `common/`, the steps that publish the Claude package, and suites run with `TMPDIR` in a
  `<check> temp` folder.
- `docs/BACKLOG.md` holds 97 entries, against 88 at release 4. Seven left it ("What it
  removed"). Sixteen are new: B118, B120, B121, B123 to B132, B134, B136 and B137. Four more were
  opened and closed in between: B119, B122, B133 and B135.
- `docs/KNOWN-ISSUES.md` holds 7 lines, against 5: three added, each a maintainer decision, and
  one resolved.
- Records: the deliverable's in `docs/deliverables/d0003-public-ci-and-marketplace/`; Codex's in
  `docs/supporting/codex-d0003-phase-<N>/`, `codex-after-d0003/`, `codex-after-d0003-2/`,
  `public-ci/` and `codex-release-5-step-2/`; Claude's checks of Codex's work and the read-in of
  the run's notes in `docs/supporting/after-d0003/`; release 5's plan, laps and handback in
  `docs/supporting/release-5/`.

## What it removed, by path

### Whole files: 2

From `git diff --no-renames --diff-filter=D --name-only origin/release main`.

- `claude/scripts/amc_statusline.py`: the status line command and its `--install` (phase 1).
- `claude/tests/test_amc_statusline.py`: its tests, the classes `Statusline` and `Install`
  (phase 1).

### Parts of kept files

Each path was checked against `git diff origin/release main`.

**The charter and the addenda** (the maintainer's wording)
- `common/CHARTER.md`: "the three usage windows" on the progress page, and "the usage windows of
  both providers" in the usage gate (`c95f7b0`).
- `claude/CHARTER.md`: usage "read from the status line" and "the three usage windows' meters"
  (`c95f7b0`); "This edition has no fallback reviewer" (`20a1e6c`).
- `codex/CHARTER.md`: nothing removed; its reviewer entry is longer (`eae26a7`).

**`claude/`**
- `scripts/amc_host.py` (phase 1): the read of the status-line snapshot
  `~/.claude/amc-usage.json`, with its `AMC_CLAUDE_USAGE` override and `SNAPSHOT_MAX_AGE`; the
  load of the status-line script by path; Claude's two windows in `read_windows` and their
  maxima in `budget`.
- `defaults.json` (phase 1): `usage.claude_five_hour_max`, `usage.claude_weekly_max` and
  `usage.default_spawn_pct`.
- `tests/test_usage.py` (phase 1), eight tests of the snapshot and of Claude's windows:
  `test_epoch_is_the_status_lines`, `test_stop_over_the_max`,
  `test_the_largest_batch_that_fits_starts`,
  `test_the_window_that_admits_fewest_holds_the_batch`,
  `test_a_writer_pair_of_four_points_no_longer_refuses_26`, `test_expired_snapshot_is_unknown`,
  `test_stale_snapshot_is_unknown` and `test_each_window_ages_on_its_own_observed_time`.
- `reference/host-claude.md`: in "Usage", the `--install` step and its five outcomes (phase 1);
  in "Review lap", "No fallback reviewer" (phase 2); in "Scratch", the designer's use of the
  scratchpad (phase 1); in "Settings", "This host has no settings of its own to ask about"
  (phase 2).
- `templates/progress.html`: the meters "Claude 5-hour" and "Claude weekly" (phase 1); "Codex"
  in the reviews panel's two labels (phase 2).
- `GLOSSARY.md`: the row "status line" (phase 1); "no fallback reviewer" in the row "Codex"
  (phase 2).
- `agents/amc-designer.md` (phase 1): the scratchpad as the folder it writes in.
  `agents/amc-builder.md` (phase 1): the scratch folder the builder made for itself under
  `docs/supporting/temp/`.
- `AGENTS.md`: the Layout row for `amc_statusline.py` (phase 1); "Marketplace distribution is
  not in v1", twice (phase 3).

**`common/`**
- `reference/session.md`: "it repairs a setup whose script moved" (phase 1); the stop at every
  failed reviewer preflight (phase 2).
- `GLOSSARY.md` (phase 1): "both providers' usage windows" in the row "usage gate".
- `tests/test_amc_check.py` (phase 1): the `AMC_CLAUDE_USAGE` override in `TempDir`.
- `reference/risk-questions.md` (phase 3): the fields for Claude Code 2.1.317 and Codex 0.166.0,
  reviewed 2026-11-03.

**`codex/`** (Codex's own changes)
- `reference/offerings.md`: "No marketplace publication in this iteration".
- Nothing else is removed outright. Its other deleted lines (56 in all, with that one) are
  rewrites in place: the reviewer selection in `scripts/amc_codex_review_policy.py`,
  `amc_preflight.py`, `amc_review.py` and `amc_review_session.py`, the package inputs in
  `scripts/amc_package.py`, and the reviewer paragraphs of `reference/host-codex.md`.

**This repo**
- `AGENTS.md`: "no other reviewer" in the opening paragraph (phase 2); "Run every suite with
  `TMPDIR` outside `/tmp` and outside this repo" (phase 1).
- `CLAUDE.md` (phase 1): the line on a trial pointing the user's status line at this checkout.
- `tools/test_backlog.py` (phase 1): the same `TMPDIR` note.
- `.github/workflows/ci.yml` (phase 3): the pins 2.1.333 and 0.172.0.
- `docs/KNOWN-ISSUES.md` (phase 1): the line on the status line following the last checkout that
  ran AMC (B38), resolved with the script.
- `docs/BACKLOG.md`: seven finished entries. B72 (open source) was release 4's. B16 (run
  boundaries), B30 (the release re-check), B80 (the issue route), B85 (no carry-over), B86 (a
  same-vendor reviewer) and B116 (both plugins ready for the marketplace) are this
  deliverable's.
- `docs/ROADMAP.md`: their lines, with the items "Open source" and "Both plugins ready for the
  marketplace".
- `docs/PROPOSALS.md`: its one idea, now backlog entry B130.
- `docs/GLOSSARY.md`: "three usage meters" in the row "window meters".

## What breaks

Little. A project built with release 4 runs with release 5 as it stands. What changes for it:
- **The status line.** A `statusLine` in `~/.claude/settings.json` that names
  `amc_statusline.py` points at a script release 5 does not have. The session says so once per
  run and changes neither that key nor `~/.claude/amc-usage.json`; deleting both removes it.
- **Claude's usage no longer stops a run.** The usage gate does not read Claude's 5-hour and
  weekly windows. `usage.claude_five_hour_max`, `usage.claude_weekly_max` and
  `usage.default_spawn_pct` in a project's `amc.json` are still accepted and no longer read.
  Codex's weekly window is gated as before.
- **A lap may be the Claude reviewer's.** Where release 4 stopped the run when Codex could not
  review, release 5 has the Claude reviewer take that lap. `claude_reviewer` chooses between
  that (`fallback`) and every lap (`always`); no value turns it off.
- **The Codex edition.** `codex_reviewer` defaults to `fallback`. Under `review_fallback:
  usage-only`, a Claude executable proven absent now falls back to the Codex reviewer, where it
  stopped before.

## How it was reviewed

Every lap of the run was a fresh Codex session (`gpt-6-astra`, effort `xhigh`): 48 lap files, 3
on the spec and 45 in the phases, 11 of them not ready. The Claude reviewer took none. Every
finding, minor included, was fixed, and no subject went past the limit of 5 laps. Codex's build
of each Codex brief was reviewed by Claude (`claude-opus-5-5` at `xhigh`, a fresh session
without tools), in Codex's records.

| | Briefs | Codex laps: plan, brief set, changes | Laps not ready | Claude's laps on Codex's build: plan, implementation |
|---|---|---|---|---|
| Spec | | 3 | 1 | |
| Phase 1, agent rules | 11 | 4, 3, 17 | 6: plan (2), brief set (2), the Codex brief step (2) | 4, 2 |
| Phase 2, the Claude reviewer | 5 | 2, 2, 5 | 1: plan | 4, 2 |
| Phase 3, the marketplace | 6 | 2, 3, 7 | 3: plan (1), brief set (2) | 2, 2 |

Each phase's closeout (`docs/deliverables/d0003-public-ci-and-marketplace/phase-<N>/closeout.md`)
gives the laps, the gate rounds and every user decision. What they record as left by the
maintainer's word, or disclosed:
- Phase 1: the designer's Artifact calls are unprobed, accepted at the plan's approval. The
  issue route is untested in another project.
- Phase 2: a lap taken by the Claude reviewer can't be told apart on the progress page (a known
  issue). The brief set has no user approval, because `briefs` is not among this project's
  stops. The mutation check of the 11 fallback tests is the builder's report. Codex did not
  review the commit that applied the addendum's wording.
- Phase 3: the "Scratch" section's example path is out of date (a known issue). The tool facts
  only a screen shows are marked not re-checked. The briefs' approval commit carries no answer
  text.

After the run, Claude checked Codex's three builds against their briefs
(`docs/supporting/after-d0003/read-in.md`). Phase 1's matched. Phases 2 and 3 left nine gaps,
handed to Codex; its fix had three plan laps and two implementation laps by Claude, the first
implementation lap not ready. The check of that fix (`codex-check.md`) found all nine met, with
three leftovers and two choices beyond the ask. A second handover of five items followed, with
two plan laps and one implementation lap, and its check (`codex-check-2.md`) found all five met.
Three small things outside both handovers are backlog entry B136. The auto-GC fix had two plan
laps and two implementation laps by Claude.

Release 5's own steps (`docs/supporting/release-5/`): the plan by hand had one lap by a fresh
Claude reviewer (Opus 5.5; 12 minor findings) and four by Codex (4, 2, 1 and 0 findings), all
fixed. Codex's change to its README and offerings table had four plan laps and two
implementation laps by Claude; Claude then checked its four signed commits against the prompt
and ran its changed test on the texts from before the change, where it fails.

**Suites at release** (`main` at `e45317d`, before this text's own commit): common 154, Claude
96, Codex 373 and `tools` 39 tests, all passing, each with `TMPDIR` in a `<check> temp` folder.
`claude plugin validate claude` passes, and its plugin-directory checks report nothing. The
backlog check: 97 entries, 0 errors. The leak check: 0 hits on the tracked files. Over all the
history this PR publishes it gives one hit, chance bytes in the image data of the icon's first
copy, which phase 3 replaced with a lossless re-encode.

## Known gaps shipped

- `docs/KNOWN-ISSUES.md`, 7 lines, each a maintainer decision: approvals and prompts on the phone
  (Remote Control); a progress-page call waiting on a permission prompt; the Codex edition's
  reviewer continuation not re-qualified (B37); a tracked path holding a newline stops the leak
  check; nothing runs the leak check before a push (B118); a Claude reviewer's lap looks like a
  Codex lap on the progress page; the "Scratch" section's example path.
- Neither package branch exists yet. Both marketplace installs fail between this merge and the
  pushes of `claude-package` and `codex-package`.
- The root README's Codex install lines and the guide's step for publishing the Codex package
  are written after the release, once an install from the published package has worked (B134).
- The tool facts and the risk questions were checked at Claude Code 2.1.337 and Codex CLI
  0.174.0, which CI pins; this machine now runs 2.1.345 and 0.175.0. The re-check is backlog
  entry B137, beside the entry on CI's pins (B129).
- Neither plugin is submitted to a plugin directory; that is the maintainer's, by hand.
- Release 5 has not yet been tried on another project.

## After merging

Fast-forward `main` to the merge, tag `release-YYYY-MM-DD` and push the tag, and pull
`~/Projects/amc-release`. Then build and push `claude-package` and try an install; have Codex
build `codex-package` in its own session, push it and try an install; and commit the root
README's Codex install lines and the guide's release step. The steps are in
`docs/supporting/release-5/plan.md` → "Step 4" to "Step 7".

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01JF7jKW8vr3VUZYcJ5YhHtN
