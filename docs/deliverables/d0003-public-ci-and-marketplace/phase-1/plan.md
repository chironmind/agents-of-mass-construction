---
type: plan
summary: Phase 1 (agent-rules) — run boundary (test TMPDIR in the project, AMC's own status test fixed, the statusLine write and the status-line script removed so Claude's windows are unknown), written conventions over existing code, intake's resemble-a-repo question, the issue route at the merge stop; 9 briefs in 3 waves plus a Codex brief.
phase: 1
status: draft
ui: yes
---

# Phase 1 plan: agent-rules

## Approach

Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `## Phases` (agent-rules),
`## Constraints`, `## Decisions` → `### Run boundaries`, `### No carry-over`, `### Issue route`,
`### Phases and Codex's half`. Backlog B16, B85, B80 (`docs/BACKLOG.md`). Every row changes or
removes text and code first; each brief deletes what its change leaves without a caller.

### Lookups (2026-12-06, read-only unless named)

- Suites with `TMPDIR` in `docs/supporting/temp/` (a scratch folder, removed after): common 137
  tests, 1 failure, `StatusCommand.test_revision_tracks_head_independently_of_working_tree`
  (common/tests/test_amc_check.py:622-637: "No repository yet" finds the enclosing repo);
  claude 59 OK; tools 27 OK. Same run with `GIT_CEILING_DIRECTORIES` set to that folder: 137 OK.
  So tools/test_backlog.py:3's "TMPDIR outside this repo" and `AGENTS.md` → "Commands", its
  "Run every suite" paragraph, are stale.
- git 2.43.0: `git worktree remove` removes a worktree whose only extra files sit under a
  `docs/supporting/temp/` holding its own `.gitignore` of `*` (probe repo in scratch, removed).
- `python3 common/scripts/amc_check.py temp --label <x>` runs without `--host` and prints the
  new folder; `cmd_temp` writes the temp folder's `.gitignore` whenever it is missing
  (common/scripts/amc_check.py:530-551).
- This machine's `~/.claude/settings.json` `statusLine` runs the release checkout's
  `claude/scripts/amc_statusline.py`, and `~/.claude/amc-usage.json` exists (Python read of that
  one key; `ls`). Users of release 4 have the same key from setup's `--install`.
- The Codex edition installs no status-line hook (`git grep -n status-line -- '*.md'`:
  `codex/reference/host-codex.md` → "Usage" and "Project files"); its "Usage" still sets up its
  sidecar (`amc_manage.py … init`; `git grep -n -A24 '^## Usage$' -- '*host-*.md'`); nothing
  outside `claude/` imports `amc_statusline.py`.
- The designer's Artifact files: whether the Artifact tool reads into and publishes from a folder
  in the project without a prompt is not probed (this writer has no Artifact tool; `claude -p`
  offers none, `claude/AGENTS.md` → "Verified tool facts", "Headless runs");
  `claude/agents/amc-designer.md` → "save" step 3: saving elsewhere asks the user, whom it cannot
  ask; a project cannot move the scratchpad (`claude/AGENTS.md` → "Verified tool facts",
  "`CLAUDE_CODE_TMPDIR`'s scopes"). Claude Code's docs, page "Artifacts" → "When Claude Code asks
  before publishing" (read 2026-12-06 with `curl`, Claude Code 2.1.337 installed): a publish
  from a file Claude can read without approval, as a project file, raises no extra prompt
  outside plan mode, runtime capabilities, public shares and scheduled turns; the page says
  nothing of where `read` saves without asking. Documented, not probed.
- Public snapshot `chironmind/agents-of-mass-construction`: public, issues on, label `bug`
  exists (`gh repo view --json`, `gh label list`); `gh issue create` takes `-R`, `-t`, `-F`,
  `-l` (`gh issue create --help`, gh 2.45.0). Filing needs the user's own `gh` login.
- `common/CHARTER.md`'s first line is `# AMC charter` (`head -1`).
- common/tests/test_common_layer.py:17-23 forbids host-only tokens in `common/reference/`
  (`claude.ai`, `.claude/`, `CLAUDE.md`, `/amc:` …); claude/tests/test_host_layer.py:55-71
  resolves every `<file>` → "<heading>" in `claude/` and `common/reference/`; each edition's
  suite checks the `<host>` actions against its own host file (test_common_layer.py:5-6), so no
  row adds a `<host>` action.

### Decisions the spec left to this plan

- AMC's own repo: the project root's `common/CHARTER.md` starts with `# AMC charter`. Host-neutral,
  offline; a clone or fork of AMC counts as its own repo.
- Reads outside the project, besides the plugin's own files, the user's own instruction files
  and a repo the spec names to resemble: the reviewer's session files, for the usage gate and a
  lap's metadata (claude/scripts/amc_host.py:533-560); this project's own session transcripts,
  only for the token report the user asks for (amc_host.py:109-110, 318-353); the user's Claude
  Code settings `~/.claude/settings.json`, its `statusLine` key only, for row 9's notice (in
  `common/` text: the settings `<host>` → "Usage" reads, `.claude/` being host-only,
  `### Lookups`). The host's memory
  for this project is loaded by the host itself and counts as the user's instruction files; no
  agent reads another project's files, memory or transcripts.
- Charter RULE-30's wording: changed (`### Wording for the maintainer`), since the addendum must
  not contradict it.
- The issue route runs only with `merge` in `stops`: the spec places it at the merge stop and
  adds no stop; without that stop the notes stay in the maintainer notes.
- The scout runs no command that writes temporary files (suites, builds): question 5 is answered
  from the briefs and records. B16 → "What is known", 2026-11-24: a scout ran suites with
  `TMPDIR` under `/tmp`.

### Rows

1. **claude-usage-windows-unknown.** Setup's `statusLine` write goes; Claude's windows are never
   read. Delete claude/scripts/amc_statusline.py and claude/tests/test_amc_statusline.py.
   amc_host.py: drop `SNAPSHOT_MAX_AGE` (:47), the `claude_usage` path and `AMC_CLAUDE_USAGE`
   (:57-64), the status-line module load (:76-81; `_epoch` moves into amc_host.py), the snapshot
   branch of `read_windows` (:398-428), the Claude maxima in `cmd_budget` (:482-485); docstring
   :18. `budget --role R --count N` prints `unknown: claude_five_hour (not read); claude_weekly
   (not read)`, exits 0 and appends its ledger record as now; `--codex-laps` unchanged; `status`'s
   usage block is `{"windows": {"codex_weekly": …}}`. claude/defaults.json:5-6 loses
   `claude_five_hour_max`, `claude_weekly_max` and `default_spawn_pct` once unread; common's
   closed key list (common/scripts/amc_check.py:202-203) stays: the Codex edition shares it.
   common/tests/test_amc_check.py:82 (dead env key). The text naming these is row 9's (split
   from this row by `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md` →
   `## 5. Size and time`).
   Tests that pin it: claude/tests/test_usage.py (:39, :74-85, :112, :385-390, :393-548),
   test_amc_statusline.py (deleted), test_amc_check.py:82. Proving test (fails before): with
   `AMC_CLAUDE_USAGE` and `HOME/.claude/amc-usage.json` at 99%, `budget --role writer --count 1`
   prints the unknown line; status has only `codex_weekly`; the script file is gone.
2. **progress-page-codex-meter.** claude/templates/progress.html:214 `WINDOWS` keeps
   `codex_weekly` only. Pins: claude/tests/test_host_layer.py:142; it asserts the two Claude
   labels are gone (fails before).
3. **run-boundary-procedures.** common/reference/stage-common.md gets `## Run boundary`: what
   AMC's agents, scripts and tests write stays in the project, setup included; nothing under
   `/tmp` but the designer's files for the host's design tool, as its agent file says
   (spec-change `## Change 2`, `## Change 3`); every test run and check, at the gate and the merge
   included, sets `TMPDIR` to the test temp folder (`<check> temp`; in a brief's worktree
   `<check> temp --root <worktree>`); the reads list above, a repo to resemble being the one the
   spec's `## Decisions` names on its `Resembles:` line; a project's test that fails because it
   needs a folder outside any repository gets a maintainer note naming it, then follows the usual
   failure path. "Hand-in" names everything outside the project the section does not allow as not
   to be read; "Pre-review gate" step 1's change commands run with that `TMPDIR`.
   common/reference/stages/build.md → "Waves" step 2 (**Build.**) gives the builder its test temp
   folder; merge.md → "Checks on the phase branch" sets it. Test: common/tests/test_common_layer.py asserts the heading, `/tmp`,
   `TMPDIR`, `<check> temp`, and a `stage-common.md` → "Run boundary" reference in build.md,
   merge.md and the gate (fails before). No existing test pins these lines.
4. **plugin-glossary-terms.** common/GLOSSARY.md: "usage gate" says the usage windows the
   edition's addendum names, any it cannot read reported unknown (not "both providers'"); new
   "run boundary", "test temp folder" and "issue route"; "maintainer notes" says the issue route
   offers them at each merge stop. Test: a `python3 -c` check of those rows (fails before).
5. **test-temp-folder-in-project.** common/tests/test_amc_check.py:622-637: the test sets
   `GIT_CEILING_DIRECTORIES` to its temp folder's parent, so it passes with `TMPDIR` inside a repo
   and in CI (`$RUNNER_TEMP`). TempCommand (:581-605) adds: a temp folder that exists without
   `.gitignore` gets one, and in a git worktree `temp --root <worktree>` gives a folder
   `git check-ignore` accepts. tools/test_backlog.py:3 and `AGENTS.md` → "Commands", its "Run
   every suite" paragraph: run each suite with `TMPDIR` set to a `<check> temp` folder. Proving test:
   `T="$(python3 common/scripts/amc_check.py temp --label brief-test)" && TMPDIR="$T" python3 -m unittest discover -s common/tests`
   (fails before: reproduced, `### Lookups`).
6. **agents-follow-conventions.** claude/agents/amc-builder.md: `TMPDIR` is the test temp folder
   its task gives (replaces step 1's hand-made folder, not ignored in a worktree); step 3 follows
   the spec, the project's guide files, linters, formatters and checks; existing code is to fit
   with, not a model to copy; a poor pattern goes on a new report line
   `proposal: <path:line> — <the pattern> — <what the conventions say instead>`, one per pattern,
   none otherwise. amc-writer.md: the same conventions rule; a poor pattern to
   `docs/PROPOSALS.md`. Builder, writer and scout: read nothing outside the project but the
   files the task gives and the user's own instruction files. amc-scout.md, its "Inspect" bullet:
   reads the machine's tools, never other projects' files; runs no suite or build. build.md →
   "Waves" step 3's **Report.** paragraph: each `proposal:` line goes to `docs/PROPOSALS.md`,
   committed with the candidates;
   written after "Without them", so it is not a required line (test_host_layer.py:170-179) and
   Codex's builder needs no new line in step. Pins: test_host_layer.py:170-179, :193-204,
   :285-294 (the `/tmp` line stays). New asserts there (fail before).
7. **intake-resemble-question.** common/reference/stages/intake.md → "The interview": always
   ask once whether the project should resemble an existing repo; only a repo named in the answer
   is read. common/templates/spec.md `## Decisions`: `- Resembles: <the repo by path, or none>
   (intake Q<n>)`. Test: test_common_layer.py (fails before). No existing test pins them.
8. **issue-route-at-merge.** common/reference/stages/merge.md, a new `## Issue route` between
   "Checks on the phase branch" and "Approval", with `merge` in `stops`:
   - New notes: lines `git diff main...<branch-root>/phase-<N> -- docs/supporting/amc-notes.md`
     adds; none: skip. Ask once (`<host>` → "Ask"), the notes numbered in the question: file
     none, all, or some (typed numbers); recorded as `stage-common.md` → "Commits" says.
   - AMC's own repo (`### Decisions …`): each picked note becomes a backlog entry written by a
     writer as the project's `AGENTS.md` → "Backlog" says, the answer as its words; the picked
     lines leave the notes; committed on the phase branch before the approval.
   - Another project: a writer drafts each picked note as an issue, title and body, with none of
     the project's names, paths, files or people (AMC's own file names allowed), into
     `<deliverable-root>/supporting/issues/phase-<N>.md`, committed on the phase branch. The merge
     question (`## Approval`) carries each draft word for word. After "Merge":
     `gh issue create -R chironmind/agents-of-mass-construction -t <title> -F <body file> -l bug`
     per draft; each URL goes in the drafts file, filed lines leave the notes, one commit on
     main. A failure: say what failed; that note stays.
   Test: test_common_layer.py asserts the heading, the repo, `# AMC charter`, the drafts in the
   approval question, the `gh issue create` line and the failure path (that note stays) as text
   (fails before); no test runs `gh` or needs network
   (`docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md` → `## 2. Live content
   and sandbox limits`); its host-only token check holds the text host-neutral.
9. **claude-usage-windows-text.** After row 1, whose script, keys and status-line test it stops
   naming. host-claude.md → "Usage" (run by `common/reference/session.md` → "Setup" step 3):
   Claude's windows are unknown, nothing is written; `<check> budget` reads its ledger and
   Codex's session files, no status-line snapshot; a cost per launch or lap is
   `default_lap_pct` only (row 1 drops `default_spawn_pct`); once per run, when
   `~/.claude/settings.json`'s `statusLine` names `amc_statusline.py`, a notice: AMC no longer
   uses it, and deleting that key and `~/.claude/amc-usage.json` removes it; AMC changes neither
   (incident: this machine, `### Lookups`). session.md → "Setup" step 3: drop the moved-script
   clause, the status-line install's, naming no `.claude/` path (test_common_layer.py:17-23);
   its "Project setup" step 2 stays: Codex's "Usage" still sets up its sidecar (`### Lookups`).
   Also: claude/AGENTS.md → "Layout", the `amc_statusline.py` row; claude/GLOSSARY.md, the
   "status line" entry removed; CLAUDE.md, its "A trial points the user's status line" bullet;
   docs/KNOWN-ISSUES.md, the B38 entry (fixed by row 1's removal). No existing test pins these
   lines (`git grep` of the names over `claude/tests common/tests tools` finds only row 1's
   files). Test: a `python3 -c` check (fails before): host-claude.md → "Usage" has no `--install`
   and says Claude's windows are unknown; it carries the notice;
   claude/AGENTS.md → "Layout" and claude/GLOSSARY.md name no `amc_statusline.py`.

Every brief: `checks` from the spec; a `git grep` of each name it removes, over
`common claude tools docs AGENTS.md CLAUDE.md` (no Codex file names them, `### Lookups`).

### Lines that stay

Row 1's `git grep` of `amc_statusline`, `amc-usage.json`, `AMC_CLAUDE_USAGE`,
`SNAPSHOT_MAX_AGE`, `statusLine` also returns the files row 9 changes. Row 9's returns only:
the host-claude.md "Usage" notice; claude/AGENTS.md
"Verified tool facts" → "The status line" (a Claude Code fact); docs/BACKLOG.md B16 → "What is
known" (its open-questions line), B84 → "What is known" and "What is still missing" (dated
facts); `docs/deliverables/` records; claude/CHARTER.md RULE-30 until the maintainer's edit.

### Codex brief

`docs/deliverables/d0003-public-ci-and-marketplace/phase-1/codex-brief.md`, written in the briefs
stage beside the briefs, outside the table; Codex builds it once phase 1 merges. It covers: the
run boundary, the reads list and conventions over existing code in Codex's agent files (its
builder's `proposal:` line, its scout running no suite), and checking that its host's "Ask" and
builder hand-in carry the pick question and the test temp folder. A handover document goes
beside it only if the brief alone is not enough. Breakage is not deferred: the Codex suite runs
on the phase branch before the merge question; if a `common/` change fails it, Codex adapts in
step from a Codex handoff.

### Wording for the maintainer

Only the maintainer edits the charter and addenda, before the merge; no brief does.
- claude/CHARTER.md RULE-28, now "…with its source revision and update time, and the three usage
  windows' meters." → "…with its source revision and update time, and Codex's weekly window's
  meter."
- claude/CHARTER.md RULE-30, now "It is read from the status line (Claude's 5-hour and weekly
  windows) and from Codex's session files (its weekly window)." → "Codex's weekly window is read
  from Codex's session files. Claude's 5-hour and weekly windows are not read, since AMC writes
  nothing to the user's Claude Code settings: the usage gate reports them as unknown."
- common/CHARTER.md RULE-28, now "the meters of the three usage windows the addendum names" →
  "the meters of the usage windows the addendum names".
- common/CHARTER.md RULE-30, now "checks the usage windows of both providers against the
  settings;" → "checks the usage windows its edition's addendum names against the settings,
  reporting any it cannot read as unknown;". Recommended; keeping it leaves the addendum
  contradicting it.

### Open

The designer writes its Artifact files in Claude Code's scratchpad under `/tmp`
(`claude/agents/amc-designer.md` → "All tasks"; `claude/reference/host-claude.md` → "Scratch";
pinned by claude/tests/test_host_layer.py:271-294), against the spec's `## Constraints` and
`### Run boundaries`. No row can move them: whether the Artifact tool works from a project folder
without a prompt is not probed (`### Lookups`). The docs (`### Lookups`) say publishing from a
project file raises no extra prompt, but `read` saves into the scratchpad unless the user is
asked (amc-designer.md → "save" step 3), so the exception stands on the reads until a session
with the Artifact tool probes both. So the plan records the exception as spec-change
`## Change 2` and `## Change 3`
(`docs/deliverables/d0003-public-ci-and-marketplace/supporting/phase-1-spec-change.md`), and row
3 names it. The user decides at the plan's approval; if refused, the designer needs a row of its
own, after a probe of the Artifact tool, before the plan is approved.

## User interface

- Progress page, "Usage windows" panel (claude/templates/progress.html:200-203, :214): one meter,
  "Codex weekly", same layout and look; the two Claude meters are gone. No new interaction.
  Rendered by claude/templates/progress.html from `status`'s usage block
  (claude/scripts/amc_host.py `usage_status`). Brief 2.

## Waves

### Wave 1

claude-usage-windows-unknown, progress-page-codex-meter, run-boundary-procedures,
plugin-glossary-terms: no shared file.

### Wave 2

- claude-usage-windows-text: after claude-usage-windows-unknown (the text names what that brief
  removes).
- test-temp-folder-in-project: after claude-usage-windows-unknown (test_amc_check.py).
- agents-follow-conventions: after run-boundary-procedures (build.md, the test temp folder it
  hands the builder) and progress-page-codex-meter (test_host_layer.py).
- intake-resemble-question: after run-boundary-procedures (test_common_layer.py, `Resembles:`).
No shared file within the wave.

### Wave 3

issue-route-at-merge: after run-boundary-procedures (merge.md), plugin-glossary-terms ("issue
route") and intake-resemble-question (test_common_layer.py).

## Briefs

| Wave | Title | Files |
|---|---|---|
| 1 | claude-usage-windows-unknown | claude/scripts/amc_host.py, claude/scripts/amc_statusline.py, claude/tests/test_amc_statusline.py, claude/tests/test_usage.py, claude/defaults.json, common/tests/test_amc_check.py |
| 1 | progress-page-codex-meter | claude/templates/progress.html, claude/tests/test_host_layer.py |
| 1 | run-boundary-procedures | common/reference/stage-common.md, common/reference/stages/build.md, common/reference/stages/merge.md, common/tests/test_common_layer.py |
| 1 | plugin-glossary-terms | common/GLOSSARY.md |
| 2 | claude-usage-windows-text | claude/reference/host-claude.md, claude/AGENTS.md, claude/GLOSSARY.md, common/reference/session.md, CLAUDE.md, docs/KNOWN-ISSUES.md |
| 2 | test-temp-folder-in-project | common/tests/test_amc_check.py, tools/test_backlog.py, AGENTS.md |
| 2 | agents-follow-conventions | claude/agents/amc-builder.md, claude/agents/amc-writer.md, claude/agents/amc-scout.md, common/reference/stages/build.md, claude/tests/test_host_layer.py |
| 2 | intake-resemble-question | common/reference/stages/intake.md, common/templates/spec.md, common/tests/test_common_layer.py |
| 3 | issue-route-at-merge | common/reference/stages/merge.md, common/tests/test_common_layer.py |
