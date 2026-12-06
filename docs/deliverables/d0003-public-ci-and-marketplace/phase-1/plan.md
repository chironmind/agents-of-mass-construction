---
type: plan
summary: Phase 1 (agent-rules) — run boundary (test TMPDIR in the project, AMC's own status test fixed, the statusLine write and the status-line script removed so Claude's windows are unknown), written conventions over existing code, intake's resemble-a-repo question, the issue route at the merge stop, the designer's Artifact files in the project, the briefs stage's Codex brief step; 11 briefs in 4 waves plus a Codex brief.
phase: 1
status: approved
ui: yes
---

# Phase 1 plan: agent-rules

## Approach

Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `## Phases` (agent-rules),
`## Constraints`, `## Decisions` → `### Run boundaries`, `### No carry-over`, `### Issue route`,
`### Phases and Codex's half`. Backlog B16, B85, B80 (`docs/BACKLOG.md`). Every row changes or
removes text and code first; each brief deletes what its change leaves without a caller.

### Lookups (2026-12-06, read-only unless named)

- Suites with `TMPDIR` in `docs/supporting/temp/` (scratch, removed after): common 137 tests, 1
  failure, `StatusCommand.test_revision_tracks_head_independently_of_working_tree`
  (common/tests/test_amc_check.py:622-637: "No repository yet" finds the enclosing repo); claude 59
  OK; tools 27 OK. With `GIT_CEILING_DIRECTORIES` set to that folder: 137 OK. So stale:
  tools/test_backlog.py:3's "TMPDIR outside this repo", `AGENTS.md` → "Commands", "Run every suite".
- git 2.43.0: `git worktree remove` removes a worktree whose only extra files sit under a
  `docs/supporting/temp/` holding its own `.gitignore` of `*` (probe repo in scratch, removed).
- `python3 common/scripts/amc_check.py temp --label <x>` runs without `--host` and prints the new
  folder; `cmd_temp` writes the temp folder's `.gitignore` whenever missing (amc_check.py:530-551).
- This machine's `~/.claude/settings.json` `statusLine` runs the release checkout's
  `claude/scripts/amc_statusline.py`, and `~/.claude/amc-usage.json` exists (Python read of that
  one key; `ls`). Users of release 4 have the same key from setup's `--install`.
- The Codex edition installs no status-line hook (`git grep -n status-line -- '*.md'`:
  `codex/reference/host-codex.md` → "Usage" and "Project files"); its "Usage" still sets up its
  sidecar (`amc_manage.py … init`; `git grep -n -A24 '^## Usage$' -- '*host-*.md'`); nothing outside
  `claude/` imports `amc_statusline.py`. The designer's Artifact files: no probe can run before the
  plan's approval, as no session or agent of this run has the Artifact tool (this session has none,
  so neither do its subagents; `claude -p` offers none, `claude/AGENTS.md` → "Verified tool facts",
  "Headless runs"). `claude/agents/amc-designer.md` → "save" step 3: saving outside `read`'s default
  `out_dir` asks the user; a project cannot move the scratchpad (`claude/AGENTS.md` → "Verified tool
  facts", "`CLAUDE_CODE_TMPDIR`'s scopes"). Claude Code's docs, page "Artifacts" → "When Claude Code
  asks before publishing" (read 2026-12-06 with `curl`, Claude Code 2.1.337 installed): a publish
  from a file Claude can read without approval, as a project file, raises no extra prompt outside
  plan mode, runtime capabilities, public shares and scheduled turns; nothing on where `read` saves
  without asking. Setup already publishes the progress page from a `<check> temp` folder
  (`claude/reference/host-claude-intake.md` → "Create the progress page"); intake's stray check
  skips that git-ignored folder (`_dirty`'s `git status`, common/scripts/amc_check.py:374-389).
- Public snapshot `chironmind/agents-of-mass-construction`: public, issues on, label `bug`
  exists (`gh repo view --json`, `gh label list`); `gh issue create` takes `-R`, `-t`, `-F`,
  `-l` (`gh issue create --help`, gh 2.45.0). Filing needs the user's own `gh` login.
- `common/CHARTER.md`'s first line is `# AMC charter` (`head -1`).
- common/tests/test_common_layer.py:17-23 forbids host-only tokens in `common/reference/`
  (`claude.ai`, `.claude/`, `CLAUDE.md`, `/amc:` …); claude/tests/test_host_layer.py:55-71 resolves
  every `<file>` → "<heading>" in `claude/` and `common/reference/`; each edition's suite checks
  `<host>` actions against its own host file (test_common_layer.py:5-6): no row adds a `<host>` one.

### Decisions the spec left to this plan

- AMC's own repo: the project root's `common/CHARTER.md` starts with `# AMC charter`. Host-neutral,
  offline; a clone or fork of AMC counts as its own repo.
- Reads outside the project, besides the plugin's own files, the user's own instruction files and a
  repo the spec names to resemble: the reviewer's session files, for the usage gate and a lap's
  metadata (claude/scripts/amc_host.py:533-560); this project's own session transcripts, only for the
  token report the user asks for (amc_host.py:109-110, 318-353); the leak check's run-time inputs on
  the owner's machine, the private list and the project folder names, read only by it
  (`docs/GLOSSARY.md` → "leak check", "private list"); Claude Code's `~/.claude/settings.json`, its
  `statusLine` key only, for row 9's notice (in `common/` text: the settings `<host>` → "Usage" reads,
  `.claude/` being host-only, `### Lookups`). Runs: installed tools as usual; a tool build the plan
  names for a proving test, only by that test's brief from the path it gives, writing only in the test
  temp folder (row 5's git 2.56.1). The host loads its memory for this project itself, which counts as
  the user's instruction files; no agent reads another project's files, memory or transcripts.
- Charter RULE-30 reworded (`### Wording for the maintainer`): the addendum must not contradict it.
- The issue route runs only with `merge` in `stops`: the spec places it at the merge stop and
  adds no stop; without that stop the notes stay in the maintainer notes.
- The scout runs nothing that writes temporary files (suites, builds), answering question 5 from
  briefs and records (B16 → "What is known", 2026-11-24: a scout ran suites with `TMPDIR` in `/tmp`).

### Rows

1. **claude-usage-windows-unknown.** Setup's `statusLine` write goes; Claude's windows are never
   read. Delete claude/scripts/amc_statusline.py and claude/tests/test_amc_statusline.py.
   amc_host.py: drop `SNAPSHOT_MAX_AGE` (:47), the `claude_usage` path and `AMC_CLAUDE_USAGE`
   (:57-64), the status-line module load (:76-81; `_epoch` moves into amc_host.py), the snapshot
   branch of `read_windows` (:398-428), the Claude maxima in `cmd_budget` (:482-485); docstring :18.
   `budget --role R --count N` prints `unknown: claude_five_hour (not read); claude_weekly (not
   read)`, exits 0 and appends its ledger record as now; `--codex-laps` unchanged; `status`'s usage
   block is `{"windows": {"codex_weekly": …}}`. claude/defaults.json:5-6 loses
   `claude_five_hour_max`, `claude_weekly_max` and `default_spawn_pct` once unread; common's closed
   key list (common/scripts/amc_check.py:202-203) stays: the Codex edition shares it.
   common/tests/test_amc_check.py:82 (dead env key). The text naming these is row 9's (split from
   this row by `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md` →
   `## 5. Size and time`). Pins: claude/tests/test_usage.py (:39, :74-85, :112, :385-390, :393-548),
   test_amc_statusline.py (deleted), test_amc_check.py:82. Proving test (fails before): with
   `AMC_CLAUDE_USAGE` and `HOME/.claude/amc-usage.json` at 99%, `budget --role writer --count 1`
   prints the unknown line; status has only `codex_weekly`; the script file is gone.
2. **progress-page-codex-meter.** claude/templates/progress.html:214 `WINDOWS` keeps `codex_weekly`
   only. Pins: claude/tests/test_host_layer.py:142; asserts both Claude labels gone (fails before).
3. **run-boundary-procedures.** common/reference/stage-common.md gets `## Run boundary`: what AMC's
   agents, scripts and tests write stays in the project, setup included; nothing under `/tmp`, the
   host's scratch folder included; every test run and check, at the gate and the merge included, sets
   `TMPDIR` to the test temp folder (`<check> temp`; in a brief's worktree, with `--root <worktree>`);
   the reads list and what runs above, a repo to resemble being the one on the spec's `Resembles:`
   line, the tool build as "a tool build the plan names for a proving test", no machine path; a
   project's test failing for want of a folder outside any repository gets a maintainer note naming
   it, then the usual failure path. "Hand-in": outside the project only installed tools and what the
   section allows are read or run; "Pre-review gate" step 1's change commands run with that `TMPDIR`.
   common/reference/stages/build.md → "Waves" step 2 (**Build.**) gives the builder its test temp
   folder; merge.md → "Checks on the phase branch" sets it. Test: common/tests/test_common_layer.py
   asserts the heading, `/tmp`, `TMPDIR`, `<check> temp`, a `stage-common.md` → "Run boundary"
   reference in build.md, merge.md and the gate (fails before). No existing test pins them.
4. **plugin-glossary-terms.** common/GLOSSARY.md: "usage gate" says the usage windows the edition's
   addendum names, any it cannot read reported unknown (not "both providers'"); new "run boundary",
   "test temp folder", "issue route" and "Codex brief"; "maintainer notes" says the issue route
   offers them at each merge stop. Test: a `python3 -c` check of those rows (fails before).
5. **test-temp-folder-in-project.** common/tests/test_amc_check.py:622-637: the test sets
   `GIT_CEILING_DIRECTORIES` to its temp folder's parent, so it passes with `TMPDIR` inside a repo
   and in CI (`$RUNNER_TEMP`). TempCommand (:581-605) adds: an existing temp folder without
   `.gitignore` gets one, and in a git worktree of a fresh repo `temp --root <worktree>` gives a
   folder `git check-ignore` accepts. New asserts use only `GIT_CEILING_DIRECTORIES` and
   `git check-ignore`, none on message text or defaults that differ between the two gits.
   tools/test_backlog.py:3 and `AGENTS.md` → "Commands", its "Run every suite" paragraph: run each
   suite with `TMPDIR` set to a `<check> temp` folder. Proving test, each git version and result in
   the builder's report: on this machine's git 2.43.0, then with `PATH` led by the reads list's tool
   build, its path given by the brief, `~/Projects/amc-probes/git-2.56.1-build/install/bin`:
   `T="$(python3 common/scripts/amc_check.py temp --label brief-test)" && TMPDIR="$T" python3 -m unittest discover -s common/tests`
   (fails before: reproduced, `### Lookups`); passes on both; writes only in `$T`.
6. **agents-follow-conventions.** claude/agents/amc-builder.md: `TMPDIR` is the test temp folder its
   task gives (replaces step 1's hand-made folder, not ignored in a worktree); step 3 follows the
   spec, the project's guide files, linters, formatters and checks; existing code is to fit with, not
   a model to copy; a poor pattern goes on a new report line
   `proposal: <path:line> — <the pattern> — <what the conventions say instead>`, one per pattern,
   none otherwise. amc-writer.md: the same conventions rule; a poor pattern to `docs/PROPOSALS.md`.
   Builder, writer and scout: read or run nothing outside the project but installed tools, the files
   and tool build the task gives and the user's own instruction files. amc-scout.md "Inspect" bullet:
   reads the machine's tools, never other projects' files; runs no suite or build. build.md → "Waves"
   step 3's **Report.** paragraph: each `proposal:` line goes to `docs/PROPOSALS.md`, committed with
   the candidates; written after "Without them", so not a required line (test_host_layer.py:170-179)
   and Codex's builder needs no new line in step. Pins: test_host_layer.py:170-179, :193-204,
   :285-294 (the `/tmp` line stays). New asserts there (fail before).
7. **intake-resemble-question.** common/reference/stages/intake.md → "The interview": always ask once
   whether the project should resemble an existing repo; only a repo named in the answer is read.
   common/templates/spec.md `## Decisions`: `- Resembles: <the repo by path, or none> (intake Q<n>)`.
   Test: test_common_layer.py (fails before). No existing test pins them.
8. **issue-route-at-merge.** common/reference/stages/merge.md: new `## Issue route` (only with
   `merge` in `stops`) after "Closeout", before "Checks on the phase branch", which adds: a
   phase-branch commit after every check passed reruns them all before "Approval".
   - New notes: lines `git diff main...<branch-root>/phase-<N> -- docs/supporting/amc-notes.md` adds;
     none: skip. Ask once (`<host>` → "Ask"), the notes numbered in the question: file none, all, or
     some (typed numbers); recorded as `stage-common.md` → "Commits" says.
   - AMC's own repo (`### Decisions …`): each picked note becomes a backlog entry written by a writer
     as the project's `AGENTS.md` → "Backlog" says, the answer as its words; the picked lines leave
     the notes; committed on the phase branch before the approval.
   - Another project: a writer drafts each picked note as an issue, title and body, with none of the
     project's names, paths, files or people (AMC's own file names allowed), into
     `<deliverable-root>/supporting/issues/phase-<N>.md`, committed on the phase branch. The merge
     question (`## Approval`) carries each draft word for word. After "Merge":
     `gh issue create -R chironmind/agents-of-mass-construction -t <title> -F <body file> -l bug` per
     draft; each URL goes in the drafts file, filed lines leave the notes, one commit on main, then
     every `checks` command runs on main again (one fails: ask the user, a blocker). A filing
     failure: say what failed; that note stays.
   Test (fails before): test_common_layer.py asserts as text the heading before "Checks on the phase
   branch", both rerun lines (phase branch; `checks` on main after that commit), the repo,
   `# AMC charter`, the drafts in the approval question, the `gh issue create` line and the failure
   path (that note stays); no test runs `gh` or needs network
   (`docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md` →
   `## 2. Live content and sandbox limits`); its host-only token check holds the text host-neutral.
9. **claude-usage-windows-text.** After row 1, whose script, keys and status-line test it stops
   naming. host-claude.md → "Usage" (run by `common/reference/session.md` → "Setup" step 3): Claude's
   windows are unknown, nothing is written; `<check> budget` reads its ledger and Codex's session
   files, no status-line snapshot; a cost per launch or lap is `default_lap_pct` only (row 1 drops
   `default_spawn_pct`); once per run, when `~/.claude/settings.json`'s `statusLine` names
   `amc_statusline.py`, a notice: AMC no longer uses it, and deleting that key and
   `~/.claude/amc-usage.json` removes it; AMC changes neither (incident: this machine,
   `### Lookups`). session.md → "Setup" step 3: drop the moved-script clause, the status-line
   install's, naming no `.claude/` path (test_common_layer.py:17-23); its "Project setup" step 2
   stays: Codex's "Usage" still sets up its sidecar (`### Lookups`). Also: claude/AGENTS.md →
   "Layout", the `amc_statusline.py` row; claude/GLOSSARY.md, the "status line" entry removed;
   CLAUDE.md, its "A trial points the user's status line" bullet; docs/KNOWN-ISSUES.md, the B38 entry
   (fixed by row 1's removal). No existing test pins them (`git grep` of the names over
   `claude/tests common/tests tools`: only row 1's files). Test: a `python3 -c` check (fails before):
   host-claude.md → "Usage" has no `--install` and says Claude's windows are unknown; it carries the
   notice; claude/AGENTS.md → "Layout" and claude/GLOSSARY.md name no `amc_statusline.py`.
10. **designer-files-in-project.** claude/agents/amc-designer.md: each task gives a project folder
   (`<check> temp --label design`) that the designer authors in, `read`s into (`out_dir`) and
   publishes from; "All tasks": write only there and in the output folder, nothing under `/tmp`, the
   scratchpad directory Claude Code names included. A call that asks the user: the designer neither
   answers nor routes around it; refused or failed, ends in `unavailable: <the call and its message>`,
   which intake records before going on (`claude/reference/host-claude-intake.md` → "Design"). That
   file's "Design" steps 2, 3, 5, 6 give each designer that folder (step 6's "the URL and the output
   folder `<deliverable-root>/design/`" stays); host-claude.md → "Scratch": no agent uses the
   scratchpad. Unprobed: `### Open`. Pins: claude/tests/test_host_layer.py:125-130, :193-204,
   :271-294 (C6's docstring loses "except the designer's Artifact files"). Test (fails before): the
   designer file names that folder as `out_dir` and `unavailable:` for a refused call, not "Write
   only in the scratchpad" or "default `out_dir`"; the intake host file names
   `<check> temp --label design`; "Scratch" lacks "only the designer uses the scratchpad".
11. **codex-brief-step.** common/reference/stages/briefs.md → "Draft": in AMC's own repo
   (`### Decisions …`), a writer also drafts the phase's Codex brief beside its briefs, outside the
   table, as `<deliverable-root>/phase-<N>/codex-brief.md`, from the plan's `### Codex brief` when
   present; a handover document only when the brief alone is not enough; "Inputs" step 2 writes it
   when missing. No test pins briefs.md (`git grep`). Test: a `python3 -c` check (fails before):
   "Draft" names `codex-brief.md`, `# AMC charter` and the table it stays outside.

Every brief: `checks` from the spec, then the leftover check (`docs/GLOSSARY.md` → "leftover check")
over `common claude codex tools docs AGENTS.md CLAUDE.md`, returning only `### Lines that stay`.

### Lines that stay

Row 1's `git grep` of `amc_statusline`, `amc-usage.json`, `AMC_CLAUDE_USAGE`, `SNAPSHOT_MAX_AGE`,
`statusLine` also returns the files row 9 changes; of `claude_five_hour_max`, `claude_weekly_max`,
`default_spawn_pct`, also host-claude.md:123 (row 9's) and, staying, the shared key list
(common/scripts/amc_check.py:202-203, common/tests/fixture_host/defaults.json:5-6,
common/tests/test_amc_check.py:1387, :1401) and Codex's usage gate (codex/defaults.json:22-25,
codex/scripts/amc_usage.py:334-340). No other row 1 or row 9 name in `codex/` (`git grep -n`,
2026-12-06). A row's own tests asserting a removed name is gone keep that name: `AMC_CLAUDE_USAGE`,
`amc-usage.json`, `amc_statusline.py` in row 1's claude/tests/test_usage.py, the Claude meter labels
in row 2's claude/tests/test_host_layer.py. Row 9's returns only: the host-claude.md "Usage" notice;
claude/AGENTS.md "Verified tool facts" → "The status line" (a Claude Code fact); docs/BACKLOG.md B16
→ "What is known" (its open-questions line), B84 → "What is known" and "What is still missing"
(dated facts); `docs/deliverables/` records; claude/CHARTER.md RULE-30 until the maintainer's edit.

### Codex brief

`docs/deliverables/d0003-public-ci-and-marketplace/phase-1/codex-brief.md`, written in the briefs
stage beside the briefs, outside the table; Codex builds it once phase 1 merges. It covers: the run
boundary, the reads list and conventions over existing code in Codex's agent files (its builder's
`proposal:` line, its scout running no suite), and checking that its host's "Ask" and builder hand-in
carry the pick question and the test temp folder. A handover document goes beside it only if the
brief alone is not enough. Breakage is not deferred: the Codex suite runs on the phase branch before
the merge question; if a `common/` change fails it, Codex adapts in step from a Codex handoff.

### Wording for the maintainer

Only the maintainer edits the charter and addenda, before the merge; no brief does.
- claude/CHARTER.md RULE-28, now "…the three usage windows' meters." → "…Codex's weekly window's meter."
- claude/CHARTER.md RULE-30, now "It is read from the status line (Claude's 5-hour and weekly
  windows) and from Codex's session files (its weekly window)." → "Codex's weekly window is read
  from Codex's session files. Claude's 5-hour and weekly windows are not read, since AMC writes
  nothing to the user's Claude Code settings: the usage gate reports them as unknown."
- common/CHARTER.md RULE-28: "the meters of the three usage windows the addendum names" loses "three".
- common/CHARTER.md RULE-30, now "checks the usage windows of both providers against the settings;" →
  "checks the usage windows its edition's addendum names against the settings, reporting any it
  cannot read as unknown;". Recommended; keeping it leaves the addendum contradicting it.

### Open

Row 10's Artifact behaviour stays documented and unprobed, for the user to accept at the plan's
approval: nobody in this run can probe it first (`### Lookups`). Unprobed: whether a `read` into a
project folder asks the user (amc-designer.md → "save" step 3 says so), whether that prompt reaches
the user from the designer, and whether quickstart's instructions author in a given folder. Only
documented: a publish from a project file raises no extra prompt. Refused: unsaved, at its URL. CI's
Claude Code 2.1.333 against this machine's 2.1.337 stays unproved until the first CI run, once the
owner pushes main after the merge (`merge: local`); for git 2.56.1 it confirms row 5's run
(`docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md` → `## 4. Missing tools`).

## User interface

- Progress page, "Usage windows" panel, rendered by claude/templates/progress.html (:200-203, :214)
  from `status`'s usage block (claude/scripts/amc_host.py `usage_status`): one meter, "Codex weekly",
  same layout and look; both Claude meters gone. No new interaction. Brief progress-page-codex-meter.

## Waves

### Wave 1

test-temp-folder-in-project alone: every other brief's common suite needs it (row 5).

### Wave 2

claude-usage-windows-unknown (after test-temp-folder-in-project: test_amc_check.py),
progress-page-codex-meter, run-boundary-procedures, plugin-glossary-terms: no shared file.

### Wave 3

claude-usage-windows-text, after claude-usage-windows-unknown (its text names what that removes);
agents-follow-conventions, after run-boundary-procedures (build.md, the test temp folder it hands
the builder) and progress-page-codex-meter (test_host_layer.py); intake-resemble-question, after
run-boundary-procedures (test_common_layer.py, `Resembles:`); codex-brief-step, after
plugin-glossary-terms ("Codex brief"): no shared file.

### Wave 4

issue-route-at-merge, after run-boundary-procedures (merge.md), plugin-glossary-terms ("issue
route") and intake-resemble-question (test_common_layer.py); designer-files-in-project, after
agents-follow-conventions (test_host_layer.py) and claude-usage-windows-text (host-claude.md): no
shared file.

## Briefs

| Wave | Title | Files |
|---|---|---|
| 1 | test-temp-folder-in-project | common/tests/test_amc_check.py, tools/test_backlog.py, AGENTS.md |
| 2 | claude-usage-windows-unknown | claude/scripts/amc_host.py, claude/scripts/amc_statusline.py, claude/tests/test_amc_statusline.py, claude/tests/test_usage.py, claude/defaults.json, common/tests/test_amc_check.py |
| 2 | progress-page-codex-meter | claude/templates/progress.html, claude/tests/test_host_layer.py |
| 2 | run-boundary-procedures | common/reference/stage-common.md, common/reference/stages/build.md, common/reference/stages/merge.md, common/tests/test_common_layer.py |
| 2 | plugin-glossary-terms | common/GLOSSARY.md |
| 3 | claude-usage-windows-text | claude/reference/host-claude.md, claude/AGENTS.md, claude/GLOSSARY.md, common/reference/session.md, CLAUDE.md, docs/KNOWN-ISSUES.md |
| 3 | agents-follow-conventions | claude/agents/amc-builder.md, claude/agents/amc-writer.md, claude/agents/amc-scout.md, common/reference/stages/build.md, claude/tests/test_host_layer.py |
| 3 | intake-resemble-question | common/reference/stages/intake.md, common/templates/spec.md, common/tests/test_common_layer.py |
| 3 | codex-brief-step | common/reference/stages/briefs.md |
| 4 | issue-route-at-merge | common/reference/stages/merge.md, common/tests/test_common_layer.py |
| 4 | designer-files-in-project | claude/agents/amc-designer.md, claude/reference/host-claude-intake.md, claude/reference/host-claude.md, claude/tests/test_host_layer.py |
