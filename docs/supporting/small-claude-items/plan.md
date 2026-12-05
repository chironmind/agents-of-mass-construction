---
type: plan
summary: Small Claude-edition items (group 15 of the map of open work) - C5 shows each phase's plan summary on the progress page's phase lines; C6 tells the session and every agent to write nothing under /tmp, Claude Code's scratchpad included, with scratch in the project's docs/supporting/temp/; C7 adds one bullet on brevity to the project AGENTS.md template. claude/ and docs/ only; nothing in common/; Codex adapts nothing.
status: draft
---

# Small Claude-edition items (map group 15)

"You" is the maintainer. This is a plan: nothing under "The design" has been made. Step 0
saves it with the request for Codex's plan lap 1 and runs that lap; steps 1 to 3 wait for
your approval after the lap.

## Context

Three small items from your 2026-11-14 feedback on project-a's run (`claude-usage-feedback/`):

- **C5:** the progress page shows a title per phase, not what the phase does.
- **C6:** agents write under `/tmp`.
- **C7:** sessions pad their messages.

Outcome: each phase line on the page says what the phase is for; the session and every
AMC agent keep their own scratch out of `/tmp`, except the designer's Artifact files in
its scratchpad (design 3), while Claude Code's own files there stay where it puts them; a
new project's `AGENTS.md` asks for results, not filler. Everything stays in `claude/` and
`docs/`.

## Your words

From `docs/supporting/claude-usage-feedback/interview.md`, 2026-11-14, word for word:

- C7, line 26:
  > - when we create the agents.md we need to add a point about conciness and limiting word padding, because the agents write a lot, so we need to make sure we're not burning tokens on filler words. But it does still need to explain what's going on, for example when it does a codex review and codex comes back, a couple of words of what it came back with would be useful, whereas things like saying "lap 2 prompt ready" is arguably fluff
- C5, lines 34 and 36:
  > - it would be helpful for the artifact to have summaries or additional information for each phase rather than just a tittle, to give an idea of what is happening when. It's really just for curiosity more than anything else 

  > - post 1 wrote so many documents it f older up context, can you look at the docs and see what can be done to avoid such situations. Similar when there's different wave per phase, and build per wave, would be nice to see a one liner summary
- C6, line 39:
  > - /tmp is out of bounds for the AI agents, they always dump too much in there crashing my laptop

From this session's opening message, 2026-11-19, word for word:

> - Keep it to claude/ and docs/: nothing in common/, no charter or addendum edit, and nothing Codex must adapt. If any item needs more than that, stop and ask me.
> - C5 is "really just for curiosity": keep it small. C6: check what Claude Code offers agents as scratch before proposing anything, and say what is verified.

**A1**

- Question: "C5, the progress page's summaries. Now: each phase's line shows only its
  name; only the active phase's board shows its plan summary, and brief cards show
  titles, which in project-a are just slugs. Suggested (Recommended): page only, in claude/ —
  every phase's line shows its plan's one-line summary (already in the status data); no
  common/ change; brief one-liners are not shown. The alternative also shows each brief's
  one-line summary on its card, which needs one line in common/scripts/amc_check.py
  (_phase) plus a common test: Codex adapts nothing, but it breaks your 'nothing in
  common/' for this run. Which?"
- Options: "Phase summaries only (Recommended)" — "Page-only change in
  claude/templates/progress.html: every phase's line shows its plan summary. Keeps the run
  to claude/ and docs/. Brief cards keep their titles." | "Also brief summaries" — "Adds
  each brief's summary to the status data (one line in common/scripts/amc_check.py, one
  common test) and shows it on every brief card. A common/ change; Codex adapts nothing."
- Answer: "Phase summaries only (Recommended)".

## What was checked

Measured 2026-11-19 on this machine (Claude Code 2.1.328).

**C5.** `status` gives each phase `plan: {status, summary}` (`common/scripts/amc_check.py:1242`);
a brief gets slug, title, status, model, effort, laps, verdict and run, no summary
(`:1258`). The page puts the plan summary only in the board's header, for one phase
(`claude/templates/progress.html:394`); each phase line shows its name
(`:379`). In project-a, every brief's `# ` title is its slug (68 of 68), while its `summary`
runs 157 to 384 characters (median 234); the four plan summaries are 395 to 501. The only host hook into `status` is `usage_status`.

**C6, what Claude Code offers** (the binary's strings, and the docs `env-vars` and
`settings-reference`; not probed):

- Every session's prompt carries: "Scratchpad directory: <path> — always use it for
  temporary files (intermediate results, scripts, outputs that don't belong in the project)
  instead of `/tmp` or other system temp directories; … A reboot or routine cleanup can
  clear it … Only use `/tmp` if the user explicitly asks."
- The path is `<temp root>/claude-<uid>/<project>/<session>/scratchpad`; the temp root is
  `CLAUDE_CODE_TMPDIR`, else the OS temp directory: `/tmp` here. Background commands'
  output lands in `…/<session>/tasks/` under the same root.
- `CLAUDE_CODE_TMPDIR` is documented: "Set it in your shell, user settings, or managed
  settings. Ignored in project and local settings"; the settings reference lists it among
  "Variables that choose where Claude Code stores or writes its own files" that a project
  cannot set. So AMC cannot move the scratchpad per project. "Unsandboxed Bash commands
  inherit your shell's `$TMPDIR`."
- `/tmp` here is on the root volume (3.6 TB, 2.7 TB free) today, not in memory;
  `/tmp/claude-1000` holds 6 MB now. That says nothing about the conditions of the
  crashes, whose cause is still unknown.

**C6, what project-a did** (its 767 transcripts): 240 tool calls used the scratchpad (153 by
writers), 250 named other paths under `/tmp/claude-1000` (186 of them background
commands' output in `tasks/`), and a few wrote elsewhere under `/tmp` (phase 1's plan
writer ran `cargo` with `CARGO_TARGET_DIR=/tmp/amc-ws/target` on 2026-11-07). From
2026-11-08 project-a's own memory had its sessions tell subagents "write nothing under /tmp":
of 169 subagents told, 1 used the scratchpad; of 565 not told, 23 did. AMC's text already
sends all of the session's scratch to `<check> temp` (`docs/supporting/temp/`, which ignores
itself); its one pointer into the scratchpad is the designer's
(`claude/agents/amc-designer.md:47`), which needs it for its Artifact files: it authors,
reads and republishes them there, Artifact `read` saves there by default, and saving
elsewhere asks the user. `ArtifactData` reads return inline unless
given `out_dir`.

**C7.** `claude/templates/project-agents.md` is the project's `AGENTS.md` section. Project
setup writes it only when missing, and leaves an existing AMC section as it is
(`common/reference/session.md` step 5). In project-a, its `AGENTS.md` was read 17 times by
sessions and 21 by subagents (of 734).

## The design

### 1. C5: each phase line shows its plan's summary, `claude/templates/progress.html`

- `renderLines`: after a phase's row is built, when `p.plan && p.plan.summary`, append
  `el("p", "psum", p.plan.summary)` to that row.
- CSS beside `.line`: `.line .psum { grid-column: 1 / -1; color: var(--muted); font-size: 14px; max-width: 78ch; }`
  — the summary spans the row under the stations; the screenshots in "Verification"
  check it at desktop and phone widths.
- `renderBoard` (line 394): the header becomes `"Phase " + p.n + " · " + p.name`; the
  summary now sits on the phase line above it.

A phase without a plan yet shows its name only, as now. No data, script or `common/`
change.

### 2. C6: the session, `claude/reference/host-claude.md`

A new section after "Plugin root":

> ## Scratch (RULE-22)
>
> This session writes nothing under `/tmp`, the scratchpad directory Claude Code names
> included: by default it is `/tmp/claude-<uid>/<project>/<session>/scratchpad`. Its
> scratch is the folder `<check> temp` makes, as the procedures say; an `ArtifactData` read
> returns its document inline when given no `out_dir`. Each agent's file says what it may
> write; only the designer uses the scratchpad, for its Artifact files. Claude Code's own
> files there, such as a background command's output, stay where it puts them and are read
> there.

### 3. C6: the agents, `claude/agents/`

- `amc-writer.md`, a bullet after "Change only the files your task names …":
  > - Write nothing under `/tmp`, the scratchpad directory Claude Code names included: by
  >   default it is under `/tmp`. For scratch, make a folder under the project's
  >   `docs/supporting/temp/`, set `TMPDIR` to it for a command that writes temporary
  >   files, and remove it before you return (RULE-22).
- `amc-builder.md`, step 1, appended:
  > Write nothing under `/tmp`, the scratchpad directory Claude Code names included: by
  > default it is under `/tmp`. For scratch, make a folder under `docs/supporting/temp/` in
  > your worktree, set `TMPDIR` to it for a command that writes temporary files (a
  > compiler, a test run), and remove it before you commit (RULE-22).

  "Before you commit": step 7 commits everything, and the temp folder's own ignore file
  is not in a fresh worktree.
- `amc-checker.md`: "Inspect only: never edit, write or commit." becomes "Inspect only:
  never edit, write or commit, and nothing under `/tmp`, the scratchpad directory Claude
  Code names included (RULE-22)."
- `amc-scout.md`, appended to its first bullet: "Write nothing under `/tmp`, the
  scratchpad directory Claude Code names included (RULE-22)."
- `amc-designer.md:47` becomes:
  > - Write only in the scratchpad directory Claude Code names, for the files you author,
  >   read and publish with the Artifact tool (it saves reads there and publishes from
  >   there without asking the user), and in the output folder; nothing else under `/tmp`,
  >   nothing elsewhere in the project, and never in the plugin's folder (RULE-22, RULE-24).

  The designer's use stays as it works now: in project-a, `create` wrote its files in the
  scratchpad and published them, and `revise` edited and republished the files Artifact
  `read` saved there (`agent-a4611ee9b1c50693e`, `agent-a8c746b8171694588`). The added
  clause stops what else it did: `create` first wrote to `/tmp/claude/project-a-design/`.

### 4. C6: the verified facts, `claude/AGENTS.md`

A dated entry under "Verified tool facts": "Checked 2026-11-19 with Claude Code 2.1.328
(the binary's strings and the docs; not probed)", with the scratchpad's prompt line and
path, the `tasks/` output, and `CLAUDE_CODE_TMPDIR`'s scopes, as under "What was checked".

### 5. C7: one bullet, `claude/templates/project-agents.md`

Before the last bullet ("A reviewer's prompt is its authority …"), so that bullet still
keeps reviewers out of it (RULE-35):

> - Be brief, never empty: say what happened and what it means, without filler. After a
>   review lap, give its verdict and a few words on each blocker it found; a step such as
>   "lap 2 prompt ready" is not worth saying (RULE-1, RULE-19).

### 6. Records

- `docs/supporting/claude-usage-feedback/changes.md`: C5, C6 and C7 say what was built,
  and C6 the figures above.
- `docs/supporting/small-claude-items/`: this plan, the lap requests and replies.

## Rules, addenda and Codex's side

No charter rule, addendum, glossary row or `common/` file changes. Every changed file is
Claude-only: the page, the host file, the five agents, the edition's guide and the
project template. Codex adapts nothing and gets no handover note; its own agents and
template could take the same lines in its own plan.

## Files

| Step | File | Change |
|---|---|---|
| 1 | `claude/templates/progress.html` | design 1 |
| 1 | `claude/tests/test_host_layer.py` | the page test below |
| 2 | `claude/reference/host-claude.md`, `claude/agents/*.md` (5) | designs 2 and 3 |
| 2 | `claude/AGENTS.md`, `claude/tests/test_host_layer.py` | design 4, the scratch test |
| 3 | `claude/templates/project-agents.md`, `claude/tests/test_host_layer.py` | design 5, the template test |
| 3 | `changes.md`, `review/implementation-lap-1-request.md` | design 6 |

Tests, in `claude/tests/test_host_layer.py` (static, as the page's existing test):

- The page: `renderLines` uses `p.plan.summary` and the `psum` class; `renderBoard` no
  longer does.
- Scratch: each of the five agent files and `host-claude.md` names `/tmp` and "the
  scratchpad directory Claude Code names"; `host-claude.md` has `## Scratch (RULE-22)`.
- The template: it holds "lap 2 prompt ready" before "A reviewer's prompt is its
  authority".

## Verification

- Suites, each run with `TMPDIR` under `~/Projects/amc-probes/` (deleted after). At
  `ba5f2a23`: common 148 and Claude 100 pass; Codex's fails 58, listed by name in
  `docs/supporting/launches-and-usage/review/plan-lap-1-triage.md`. After each step:
  common 148 pass, Claude passes with the new tests, and Codex's fails those same 58 and
  no other. This group touches no `common/` file; the branch still merges only when all
  three suites pass (RULE-37), which waits on Codex's adaptation to groups 4 and 5.
- The page, under Node v24 against project-a's real status: `status --out` into
  `~/Projects/amc-probes/` (project-a's `git status` the same before and after); the page's
  script run with a stub DOM and a stub `window.claude` db serving that status; each
  phase line prints its name, stations and plan summary, and the board header its phase
  and name. No artifact is published.
- The layout: the same page and stub, as a local file, screenshotted with
  `firefox --headless --screenshot` at 1080 and 360 pixels wide, with project-a's summaries and
  one phase without a plan; the screenshots are looked at for wrapping, the stations and
  the board, and deleted with the probe folder.
- `claude plugin validate claude` passes; `plugin details` still lists 8 skills and 5
  agents.

## Steps, one commit each, made only when you ask

0. Save this plan as `docs/supporting/small-claude-items/plan.md` and the request as
   `review/plan-lap-1-request.md`. Run Codex's plan lap 1 (see "Cost") with the host
   file's "Review lap" line, outputs in `~/Projects/amc-probes/small-items-lap/` (deleted
   after), the reply saved as `review/plan-lap-1.md`. Triage it: fix minor findings or
   list them as known issues, and say which; bring you any blocker. Stop.
1. C5: design 1, its test, the Node run.
2. C6: designs 2 to 4, the scratch test.
3. C7: design 5, its test; design 6; the request for Codex's implementation lap, which
   runs at your word.

## Cost

- **This planning session:** estimated $3 to $5 at the start; a first reading at its 47th
  call was $3.94 (Opus 5.5 per million: re-read $0.20, 1-hour cache write $8, output $20).
  Re-estimated to $6 to $9 by the end of step 0. Measured through its 84th call, step 0
  included: 17,096,353 tokens, $7.43 at list price. Re-reads 16,728,886 (97.9%), $3.35
  (45%); newly cached 271,525 (1.6%), $2.17 (29%); output 95,774 (0.6%), $1.92 (26%);
  uncached input 168. No subagent ran. The last few calls (records, memory) are not in the
  figure.
- **Codex's plan lap 1:** estimated 0.5M to 1.0M tokens (group 11's laps: 845,474 and
  479,967), 3 to 5 minutes; a lap moved Codex's weekly reading by 0 or 1 point. Its week is
  at 98%, resetting 2026-11-21 10:22 UTC. It runs past the usage gate at your word of
  2026-11-19 ("Yes the plan lap is fine"). Measured: lap 1 881,173 tokens (871,175 input,
  764,672 of it cached; 9,998 output), 4 min 38 s; lap 2 410,604 (406,417 input, 323,072
  cached; 4,187 output), 1 min 51 s; the gate read 98% before and after both.
- **Steps 1 to 3:** one fresh session: text, a few lines of page code, three static tests,
  three suite runs and the Node run; estimated 1.5M to 3M tokens, $2 to $4.
- **Codex's implementation lap:** about 0.5M to 1M tokens.

## Choices of this session inside the plan

1. C5 shows the plan's summary in full, muted, under each phase's stations, and drops it
   from the board header so it is not shown twice.
2. C6 is text only. Moving the scratchpad needs `CLAUDE_CODE_TMPDIR` in your shell or
   user settings, outside any project: your machine's choice, not AMC's.
3. The designer keeps the scratchpad for its Artifact files, as it uses it now: Artifact
   `read` saves there by default and any other folder makes the tool ask the user, which a
   subagent cannot answer.
4. The read-only roles (checker, scout) get a clause on their existing rule, not a scratch
   folder; the writer and builder get the folder, `TMPDIR`, and its removal.
5. C7's bullet is worded from your example and placed before the reviewer bullet.
6. No subagent was used for the design: Codex's lap is the independent check.

## Not verified, and open

- Whether the agents' new lines cut scratchpad use as much as project-a's prompts did (1 of 169
  told); project-a's next run shows it.
- Claude Code's own `tasks/` output stays under `/tmp`; only `CLAUDE_CODE_TMPDIR` at
  machine level moves it (documented, not probed here).
- A project's existing page and `AGENTS.md` keep their old text: setup publishes the page
  once and never replaces an AMC section. project-a gets C5 and C7 only if its page is
  republished and its `AGENTS.md` line added, at your word, in a project-a session.
- What crashed the laptop: unknown; C6 does not depend on it.
- S4 (a shared group) will word what the session says per lap; C7's bullet is the
  general rule meanwhile.

## Review and approval state

- 2026-11-19: written in plan mode with answer A1, on Opus 5.5. Step 0 approved with the
  plan.
- 2026-11-19: Codex's plan lap 1 (`review/plan-lap-1.md`): **ready with edits**. One
  blocking finding (the designer's new line left `create` and `revise` nowhere to author
  and publish their files, a regression) and three minor (the host section overclaimed;
  phone layout unverified; the crash cause overclaimed). All four fixed in this text,
  L1-1 by keeping the designer's scratchpad for its Artifact files rather than Codex's
  remedy, with the reason (`review/plan-lap-1-triage.md`). 881,173 Codex tokens, 4 min
  38 s; its week stayed at 98%.
- 2026-11-19: Codex's plan lap 2 (`review/plan-lap-2.md`): **ready**. Lap 1's four
  findings resolved; no new finding. 410,604 Codex tokens, 1 min 51 s; its week stayed at
  98%.
- Step 0 done. Saved, not committed: this plan, two requests, two lap records and lap 1's
  triage. The probe folder `~/Projects/amc-probes/` is deleted. Steps 1 to 3 wait for
  your approval.
- 2026-11-19, after step 0: you asked why nothing goes into `common/`, and said "nothing
  under /tmp one could argue it's a good rule for everyone". Offered: a shared line in
  `stage-common.md` → "Subagents" in group 14 (run boundaries, shared, Codex adapting by
  handover; recommended), or added to this group with another plan lap. You answered:
  "Ok, group 14 makes sense". This plan's Claude-only lines stand as reviewed; the shared
  rule is on the map under group 14.
- 2026-11-19: asked "1. Approve steps 1 to 3?" (C5, C6's Claude part and C7, each with a
  test, in a fresh session) and "2. Commit step 0's records?", you answered: "1. Approved.
  2. Yes commit". Steps 1 to 3 are approved; step 0's records are committed at that word.
  Steps 1 to 3 are built in a fresh session.
- 2026-11-19: steps 1 to 3 built on Opus 5.5, one commit each (`f6a39536`, `71c55597`, then
  the commit adding the lap request), committed at your word. After each step common and
  Claude passed and Codex's suite failed the same 58 by name. The Node run, the screenshots
  at 1080 and 360 px, `plugin validate` and `plugin details` gave what "Verification"
  expects (`changes.md`, C5 to C7). The screenshots showed one older cosmetic problem: a
  station's name sits a few pixels off its neighbours' where the text under them differs in
  height. It is outside the approved text, so it is listed in `docs/KNOWN-ISSUES.md`, not
  fixed (the build's choice, minor). Codex's implementation lap 1
  (`review/implementation-lap-1-request.md`) runs at your word.
