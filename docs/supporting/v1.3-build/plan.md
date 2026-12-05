---
type: plan
summary: v1.3 from demo run 2 - the session runs each stage itself with /clear at each stop, a checker gate that converges as Codex laps do, design moved into intake, a project AGENTS.md, and the run 2 fixes.
status: approved
---

# AMC v1.3 plan: lessons from demo run 2

## Context

Demo run 2 (project-t, AMC v1.2 at `9ab0129e`, 2026-11-02 20:40 to 11-03 03:43 UTC) went
through intake, spec and phase 1 up to the merge stop. The maintainer judged it
considerably worse than run 1. Measured with `amc_check.py usage`:
- **124.0M Claude tokens** for intake to phase 1's merge stop. Run 1's same span was about
  61M (intake 3.5M, spec 8.6M, phase 1 49M). Spec improved (5.9M); phase 1's stages took
  78.4M (plan 24.6, briefs 26.2, build 19.0, merge 8.6) plus the session's share.
- **Orchestration is 84%:** stage agents 64.1M, session 39.8M. Writers 6.9M, checkers 7.7M,
  builders 3.7M, designer 1.3M, scout 0.6M. Run 1 without stage agents: 86%.
- **25 stage-agent dispatches** (plan 9, briefs 9, merge 4, spec 2, build 1), most after the
  user chose "one more attempt" on a blocked checker gate. Each starts fresh (~80K per turn).
- **The session was never cleared:** context 53K at intake's start, 133K at its end, 135K
  when the spec started, 327K at the end.
- **The checker gate never converged** (plan 5, risk report 6, a 6-line RULE-16 proposal 4,
  closeout 4 rounds, each with new notes; checkers reversed each other). Codex converged on
  every subject (plan 4 laps, briefs 3, changes 1-2).
- The maintainer could not see the stages run: they ran in background stage agents.

Evidence: the maintainer report (session scratchpad, kept in step 0) and project-t's
`docs/supporting/amc-notes.md` on `amc/phase-1` (44 lines). RULE-25 applies: plan mode,
Codex review of this plan, then the maintainer's approval, which includes Charter Draft 6
(step 1). After v1.3, demo run 3 starts from a fresh project-t (step 8).

## Decisions (interview record, word for word, goes in `docs/supporting/v1.3-build/plan.md`)

- Feedback: the maintainer's message of 2026-11-03 (7 points), quoted whole in the record.
- Checker gate: "Mirror RULE-12 (Recommended)".
- Design: "Move to intake (Recommended)".
- Visibility: "I want to go back to the way it was why have we changed it to this?"; then,
  asked how AMC should run its stages: "Session runs them (Recommended)" (the session runs
  each stage itself, keeping v1.2's other changes; `/clear` at each stop).
- AGENTS.md: "Both, if missing (Recommended)".
- Gap found: the v1.2 interview record shortens the stage-agent question with "…", so its
  wording and options were not kept word for word. Step 2 makes the record rule explicit.

## Facts (checked 2026-11-03, Claude Code 2.1.317, Codex CLI 0.166.0)

- Docs (code.claude.com, sub-agents, skills, hooks): only the user can type `/clear`; no
  hook or skill field clears context. `/tasks`, select, Enter opens a running subagent's
  transcript. Subagents have no AskUserQuestion.
- Subagent transcripts are `~/.claude/projects/<slug>/<session>/subagents/agent-*.jsonl`
  with `.meta.json` (`agentType`, `description`, `parentAgentId`); `usage` attributes a
  stage by `STAGE_DESCRIPTION` (`scripts/amc_check.py:717`), so a subagent the session
  spawns with description `amc <stage>[ phase <N>]` is attributed as before.
- `amc_statusline.py` `main()` saves `rate_limits` whole whenever it is a dict, so an input
  without `five_hour` overwrites the last good window: the likely cause of run 2's
  intermittent `unknown` (report section 5).
- `cmd_approve` (`amc_check.py:625`) fails on any path whose type has no status; its
  `git commit` takes already-staged files. `cmd_diff` (`:268`) matches with `fnmatch`, so a
  `dir/` entry matches nothing.
- Codex 0.166.0 has `codex plugin` (marketplaces); its plugins carry
  `.codex-plugin/plugin.json` with `"skills": "./skills/"`.
- project-t now has a GitHub remote (`origin`, `chironmind/project-t`, `origin/main` at
  `862a5c5 intake: record`); local `main` is 8 commits ahead; `amc/phase-1` is 118 ahead
  of `main`, not merged. `demo/restart.py` has no remote handling.

## Step 0: records and release re-check (RULE-18, RULE-30)

- Copy the report to `docs/supporting/v1.3-build/run2-report.md`, scratch paths replaced
  by `<scratchpad>`, with the usage table above.
- Re-check "Verified tool facts" in `AGENTS.md` on 2.1.317 / 0.166.0 with small probes
  (`plugin details`, `codex exec --output-schema` on a one-line prompt), and update the
  dates and `reference/risk-questions.md` fields (`claude_code`, `codex`, `reviewed`).
- New probe: a finished background subagent can be continued with SendMessage and returns
  a new final message (needed for step 6's builder report). If it fails, step 6 falls back
  to a blocker question.

## Step 1: Charter Draft 6 and glossary (maintainer change, its own commit)

Amended rules (final wording in the commit; the maintainer approves it with this plan):
- **RULE-1.** The orchestrator is one Claude Code session that runs each stage itself,
  following the stage's procedure. It gives every document, check and brief to a subagent,
  never reads a whole document, diff or source file, checks usage before each batch
  (RULE-32), and is the only part that talks to the user. Every answer is recorded word for
  word, with its question, in the commit or record that acts on it.
- **RULE-11.** Before a draft's or change's first review lap, a checker reads all of it
  against its inputs, this charter and the glossaries. Each note is blocking (it contradicts
  an input, the charter or a glossary, or leaves the next agent unable to act) or minor.
  Only an open blocking note sends the work back, to a fresh subagent with the open notes.
  A re-check reads only the open notes and the fix's diff, and so does the check after a fix
  for a review finding. Minor notes never send work back: the next subagent that revises the
  work fixes them, and any still open are named at approval. Each check's notes are
  committed word for word. After two send-backs by default with a blocking note still open,
  the work goes to the user as one plain question: one more attempt, accept it with the open
  notes recorded, or stop.
- **RULE-27.** Context is cleared at every stop. Each stage reads what it needs from the
  committed records, never from an earlier conversation. After intake, after the spec and at
  each stop, the session commits everything and asks the user to type `/clear` before the
  next command, because context cannot be cleared programmatically.
- **RULE-31.** Drop "Opus for stage agents". Add: the session runs on the model the user
  starts it with; AMC recommends Opus.
- **RULE-34.** Design is optional. When the project has a user interface and the settings
  allow it, intake offers a Claude Design artifact after the interview, before the spec.
  The user changes it there or asks the session for changes; the approved design is saved
  in `docs/design/`, and the spec records its choices as decisions.
- **RULE-22.** Layout: `docs/design/` at the top level; drop `phase-<N>/design/`; add
  `AGENTS.md` and `CLAUDE.md` at the project root.
- **New RULE-35. The project says how it is built.** Project setup writes a short
  `AGENTS.md`, and a `CLAUDE.md` that points to it, when they are missing, so any agent that
  opens the project knows it is built with AMC, where the records are, and which command
  continues the work. If either exists, the user is asked before a section is added.
- Glossary: drop *stage agent*; amend *orchestrator*, *checker*, *send-back*, *design
  artifact*, *stage*; add *checker note* (blocking or minor, mirror of *finding*) and
  *gate record*.

## Step 2: the session runs the stages (RULE-1, RULE-13, RULE-27, RULE-32)

- Delete `agents/amc-stage.md`. `reference/session.md` "The loop": after setup, preflight,
  page, lock, status and resume, the session reads `stage-common.md` and the stage's file
  and follows them itself. No dispatch, no report relay, no stage-level usage gate.
- `reference/stage-common.md`: "you" is the session. Setup runs `<check> settings` once.
  "Report" becomes "Asking the user": update the page with `--question`/`--awaiting`, then
  AskUserQuestion with the question and options, the approve option first; on approval run
  `<check> approve … --body <question and answer>`. Every `return needs-user|blocked` in
  `stage-common.md` and `stages/*.md` becomes "ask the user"; "your task" answers go away.
  "Stopping" stays for usage stops and the user's stop.
- "Finishing a stage" and each stop: commit, update the page, release the lock, then say
  "type `/clear`, then `<next>`". This also ends intake (`/amc:spec`) and the spec
  (`/amc:pbbm`). Between stops the run continues in the same context.
- Subagents the session spawns get `description: "amc <stage>[ phase <N>]"`;
  `STAGE_DESCRIPTION` (`amc_check.py:717`) adds `intake`, for the designer. Session turns:
  new `<check> stage <name> [--phase <N>]` validates its arguments and prints them; the
  session runs it in the same Bash call as each stage's first command (intake included).
  `usage` finds these calls in the session's own transcript (the Bash `tool_use` input)
  and attributes each later turn in that transcript to the latest one; a `lock take` call
  resets to `session`; `lock release` does not, so finishing turns (page update, the
  `/clear` line) stay with their stage. Attribution reads only the transcript, so it never
  changes later. Fixtures: finishing turns after release, a new run after `/clear` in the
  same and in a new transcript, two stages in one run, a session with no stage call.
- Intake state: the intake record's frontmatter gets `status: open`, set to `done` in the
  `intake: record` commit. `_stage` (`amc_check.py:507`) keeps `intake` until it is `done`,
  so a usage stop mid-design resumes intake, not the spec.
- Remove `roles.stage` (`defaults.json`, `validate_settings`, `BUDGET_ROLES`,
  `templates/progress.html` `ROLES`, settings docs), and "in a fresh stage agent" from the
  skills' descriptions. `usage`'s budget `unknown` is shown to the user once per stage.
- Interview records (intake and the plugin's own plans) keep every question with its
  options and the answer word for word, never shortened with "…".

## Step 3: a checker gate that converges (RULE-11)

- `agents/amc-checker.md`: two task kinds. `full`: as now, each note tagged
  `[blocking]` or `[minor]` with RULE-11's definitions. `recheck`: the task gives the open
  notes (or the review findings a fix addresses) and the fix's diff; it says for each note
  `resolved` or `open`, and raises a new note only on a line the diff changed. End line
  stays machine-readable: `pass`, or `notes:` with numbered, tagged notes.
- `stage-common.md` "Pre-review gate" and "Send-back": the first check of a draft is full;
  every later check is a recheck against `git diff <previous round's commit> -- <files>`
  (a change: `git -C <worktree> diff <before>..HEAD`). The gate passes when no blocking note
  is open. Each round is committed with its draft: notes word for word in the gate record
  `docs/supporting/gates/<subject>.md` (`type: log`; per round `## Round <r> (full|recheck)`
  with the checked commit, the send-back count and the notes), always in the main checkout,
  commit `<stage>[ phase <N>]: gate <r> on <subject>, pass|<b> blocking <m> minor`.
  Subjects: `spec`, `spec/risks`, `phase-<N>/plan`, `phase-<N>/risks`,
  `phase-<N>/brief/<slug>` (a brief document), `phase-<N>/wave-<M>/<slug>` (its change),
  `phase-<N>/closeout`, `phase-<N>/spec-change`. `send_backs` counts per revision (the
  draft, each fix). The blocked question: one more attempt (exactly one send-back and its
  recheck), accept with the open notes (recorded under `## User decision` in the gate
  record), or stop. Accepting covers checker notes only: the gate's commands (`frontmatter`,
  `caps`, `doc_checks`; for a change its `test`, `checks` and `diff`) must pass before any
  review or merge (RULE-9); a command failure offers only one more attempt or stop.
- Resume reads the gate record: `stage-common.md` Setup step 4 and `build.md` "Markers"
  (`gate`, `fixing`) continue from its last round's open notes, checked commit, send-back
  count and any user decision, instead of rerunning the gate.
- Milestone commits whose content a gate round already committed (`draft for risk check`,
  `risk report`, `apply risk mitigations`, `closeout`) are made with `--allow-empty`,
  keeping their subjects and bodies (amc-notes: the empty `risk report` and mitigation
  commits).
- Minor notes go to the next writer or builder that revises the work (a send-back, a Codex
  fix, the minor fix); any still open are listed in the approval question.
- Risk check: the report's checker also gets `<plugin-root>/AGENTS.md` (report section 3),
  and its extra check is only that each answer's evidence supports its claim.
- The checker's task holds only what the stage file names (report section 3).

## Step 4: design moves into intake (RULE-5, RULE-34)

- `skills/intake/SKILL.md`, after the interview: if the answers describe a user interface
  and `design` is `ask`, ask the design offer (recorded as an intake Q). On "make": usage
  gate (`design_writer`, 1), designer `create` from the intake record. The gaps it names
  that the spec needs are asked as intake questions; a designer `revise` applies them. Then
  ask: change it in the artifact or tell me what to change, Done, or Skip. A change request
  goes to a fresh designer `revise` with the user's words; ask again. Done: designer `save`
  to `docs/design/`, commit `intake: design saved`. Every exchange is an intake Q.
- `agents/amc-designer.md`: inputs are the intake record (by path, named as the hand-in,
  RULE-23); add `revise` (edit the same artifact in place, from the user's words); `save`
  keeps only the artifact's own files, not the Design type's editor files (run 2: 21 files,
  ~7 MB, `cf3278e`).
- Spec stage: `docs/design/` is a writer and Codex input when present; design choices are
  decisions citing their intake Q. Plan stage: `## User interface` names the screens of
  `docs/design/` this phase builds and the files that render them; a screen the design lacks
  is a gap the writer names. Briefs: drop the "Design" section; the Context rule points to
  `docs/design/`. Script: drop the plan's `design` field check (`amc_check.py:222`).
- `/amc:settings` question 4: "offer a design during intake".

## Step 5: project AGENTS.md and CLAUDE.md (RULE-35)

- New `templates/project-agents.md` (about 20 lines): built with AMC; read order
  `docs/spec.md`, `docs/GLOSSARY.md`, the phase's plan and briefs, its closeout;
  `docs/supporting/` only for why-questions (RULE-23); approved documents change only
  through AMC (RULE-16); the next command comes from `amc_check.py status`; a reviewer's
  prompt is its authority. Codex reads `AGENTS.md` on every lap, so it gives no review
  instructions. New `templates/project-claude.md`: points to `AGENTS.md` and says how to
  load AMC (`claude --plugin-dir <plugin-root>`).
- `session.md` "Project setup": write both when missing; if either exists, ask: add an AMC
  section, or leave it. Commit `intake: AGENTS.md and CLAUDE.md`.

## Step 6: run 2 fixes (RULE-20: each names where it happened)

- `approve` stages a path whose type has no status instead of failing (spec stage,
  `7307d15`/`cbb3b8c`), and takes `--body` (plan approval `118619e` had none).
- `amc_statusline.py`: merge per window; each window keeps its own `observed` time, set
  only when the input carries that window, and the last good window is kept until its
  `resets_at`. `read_windows` (`amc_check.py:1019`) applies the freshness limit
  (`SNAPSHOT_MAX_AGE`) to each window's `observed`, so a carried-forward window turns
  `unknown` once stale instead of looking fresh (report section 5). Tests.
- `diff`: a `files` entry ending in `/` matches every path under it (`f152d42`). Tests.
- `amc-builder.md`: end with exactly `commits:`, `test:`, `checks:`, `unsettled:`, plus
  each command its brief says needs the user's permission and how it ran. A report without
  them: SendMessage the same builder once for the report; still missing, ask the user (a
  blocker) before the gate (two "placeholder" reports; the `uv lock` permission was never
  established).
- A plan whose review needs an approved spec or glossary change: the fixing writer drafts
  it as `docs/supporting/phase-<N>-spec-change.md` (`type: log`; per change the document,
  its section, the current text and the proposed text), never in the approved documents.
  The gate (subject `phase-<N>/spec-change`) and Codex see it with the plan; the plan's
  approval question lists each change; on approval a fresh writer applies the exact text,
  and the session stages it into the approval commit. Without a plan stop, a RULE-16
  question (report sections 6, 8). A usage stop before approval commits only the proposal.
- Closeout inputs (`merge.md` "Closeout") add the phase's gate records and
  `git log --format='%h %s%n%b' main..amc/phase-<N>`; for phase 1 also the spec's gate
  records (`spec`, `spec/risks`) and `git log --format='%h %s%n%b' main -- docs/spec.md
  docs/GLOSSARY.md docs/risks.md`, replacing the subjects-only spec log. The writer and the
  checker get the same inputs; the writer reports every user decision they hold: accepted
  notes, extra attempts, approval terms (amc-notes, merge stage).
- Citations into another document name its section heading, not line numbers
  (`amc-writer.md`, checker note; spec's `plan.md:48-51`, report section 12).
- Plan stage: a writer may add a term to `docs/GLOSSARY.md`, committed with the plan as a
  RULE-16 small correction.
- Merge `pr`: the question gives `git rev-list --count origin/main..main` unpushed main
  commits and the phase's count, taken after the last commit (amc-notes, last two lines).
- Brief set: the Codex lap waits until every brief's gate passes or is accepted.

## Step 7: housekeeping

- `AGENTS.md` (layout, facts, the session-runs-stages fact), `GLOSSARY.md`, every cited
  RULE id still exists (the existing test). `PROPOSALS.md`: add
  `- 2026-11-03 — a Codex plugin in this repo: one root, two manifests, shared core, host
  actions in one file per host, Claude reviews under Codex — "Not in v1" in the charter;
  after run 3 is stable.`
- Handoff note `docs/supporting/v1.3-build/handoff.md`.

## Step 8: restart project-t for run 3 (RULE-26)

- First ask the maintainer how to treat `origin` (the new main diverges from
  `origin/main`); `restart.py` changes nothing on the remote. Then
  `python3 demo/restart.py --repo ~/Projects/project-t --run 2 --amc v1.2 …` dry run, show
  it, `--apply`, then `--clean` only after the maintainer confirms (no backups).

## Verification

- `python3 -m unittest discover -s tests`, `claude plugin validate .`,
  `claude --plugin-dir . plugin details amc` (no `amc-stage`).
- `git grep -n -E 'amc-stage|stage agent|needs-user|roles\.stage'` outside
  `docs/supporting/` returns nothing.
- New tests: approve staging and `--body`; diff directory entries; statusline merge;
  `stage` calls and session-turn attribution (fixtures above); `amc intake` descriptions;
  `_stage` staying on intake while `status: open`; gate record frontmatter.
- End to end: demo run 3 on project-t (never invented data). Compare with run 2 per stage;
  watch the session's context at each stop, the gate rounds per subject, and that the user
  sees each step.

## Codex review of this plan (RULE-12, RULE-25)

- Lap 1 (`01a19fa3-0071-76e2-afca-4db167084f24`): not ready, 9 blocking, all accepted and
  fixed (gate resume, spec-change record, empty milestone commits, closeout decisions, gate
  subjects, intake status, builder evidence, session attribution, intake designer).
- Lap 2 (`01a19faa-a9f0-70c2-a8c9-b5c3700a418f`): not ready; 8 resolved, L1-8 not; 3 new
  blocking (command failures not waivable, per-window freshness, spec decisions in phase 1's
  closeout), all accepted and fixed.
- Lap 3 (`01a19fb1-48ba-7731-99e9-94ad94242da0`, scoped to the fix): ready, all 4 resolved,
  nothing new.

## After approval

- Branch `v1.3-build`; signed commits `v1.3 step <n>: …`. Save this plan, with the
  interview word for word, to `docs/supporting/v1.3-build/plan.md`, and the three laps as
  prompt plus reply under `review/` (from the Codex session files; the plan path as
  `<plan>`).
- One subagent per step with a focused brief, as `v1.2-build/handoff.md` "How to work"
  says; each diff checked, then the tests and `plugin validate`, before each commit.
- Step 1's charter text is shown to the maintainer before its commit. Push and the PR only
  when the maintainer asks. Claude's weekly window read 67% at 04:20 UTC (resets Sat
  2026-11-07); the build is mostly text, but run 3 will need the room.

## Known risks

- Context grows between stops: with the default stops, briefs, build and merge share one
  context. Run 1's 500K came partly from the session reading everything; checkers now do.
  Measured in run 3; if it grows too far, the maintainer decides whether to add stops.
- A recheck that sees only the diff can miss a contradiction the fix creates elsewhere;
  Codex's laps still read the whole document.

## Interview record (2026-11-03, word for word)

**Feedback after run 2:** "Our second run went really badly, considerably worse than the first run, here are some points:
- still no clear between intake and spec
- should the design step be done during intake, it is technically part of intake, how a user wants their screen to look but otherwise it worked on
- does AMC create an agents.md when it starts? It probably should so that Claude or whatever runs this knows what process to follow
- I'm not sure I like the different pjases running in the back, I like to look at the output logs every now and again to see what is going on l, this feels a little too disconnected 
- Hit an issue with the glossary "The approval command refused the glossary file, since only spec, plan or brief types can be approved, "
- we got stuck in a infinite loop Read /tmp/claude-1000/-home-user-Projects-project-t/52fe4f49-a406-4159-a97d-88ba7f518cab/scratchpad/amc-report-demo-run-2.md — problems found in AMC demo run 2 (project-t), with evidence and suggested fixes.
- once this is stable, hopefully the next run, I'm going to have codex create a codex plugin from this, any thoughts or suggestions on how we can make both plugins coexist in this repo?"

The report it names is `run2-report.md` in this folder.

**Q1**
- Asked: "Checker gate (RULE-11): in run 2 the pre-review checker never converged (plan 5-6 rounds, a 6-line spec change 4, closeout 4, each with new notes), while Codex converged every time. How should RULE-11 change?"
- Options: "Mirror RULE-12 (Recommended)" — "First check reads the whole draft. Notes are blocking or minor; only blocking ones send work back. A re-check reads only the open notes plus the fix's diff. The blocked question adds 'accept with these notes open, recorded'. Failed-gate notes are committed word for word." | "Facts-only checker" — "The checker flags only contradictions, misused terms, wrong citations and table mismatches. Finding gaps is left to Codex. The closeout and risk reports, which have no Codex lap, get only that check." | "Both" — "Facts-only scope, plus RULE-12's severity, narrowed re-checks and the accept option."
- Answer: "Mirror RULE-12 (Recommended)"

**Q2**
- Asked: "Design step (RULE-34): it runs in the briefs stage now. The designer saw only the plan's UI section, and each reply like 'I'd like this in dark mode' cost a full stage-agent dispatch and clashed with the plan's style defaults. Where should it run?"
- Options: "Move to intake (Recommended)" — "After the interview, the session (which talks to you live) makes the design. You edit it or ask for changes in chat. It's saved to docs/design/ and the spec records the choices. A later phase with new screens gets offered an update." | "Keep at briefs, fix it" — "The designer also gets the plan's Approach section, a revise task is added, and the design wins over the plan's style defaults."
- Answer: "Move to intake (Recommended)"

**Q3**
- Asked: "Visibility: stage agents run in the background, so you see only their final report. How do you want to watch them?"
- Options: "Try /tasks first (Recommended)" — "No change to AMC. In run 3, type /tasks, select the running stage agent and press Enter to see its transcript live (documented, untested here). Decide after." | "Foreground stages" — "The session waits on each stage agent and you watch it run (CLAUDE_CODE_FORK_SUBAGENT=0 in the project's settings, per the docs; needs a probe). Same token cost." | "Log on progress page" — "Each stage agent adds one line per step (gate result, notes, lap verdict, send-back) to the progress page, readable on your phone. Adds a small cost per step."
- Answer: "I want to go back to the way it was why have we changed it to this?"

**Q4**
- Asked: "AGENTS.md: AMC creates no AGENTS.md or CLAUDE.md in the project (project-t has neither), so a session opened without the plugin doesn't know the process. Codex also reads AGENTS.md on every review lap, so it must stay short. What should project setup do?"
- Options: "Both, if missing (Recommended)" — "Setup writes a short AGENTS.md (built with AMC, where the records live, what to read first, docs/supporting only for why-questions, continue with /amc:pbbm) and a CLAUDE.md that points to it. If either file exists, it asks before adding a section." | "AGENTS.md only" — "Write only AGENTS.md, with no CLAUDE.md pointer." | "Neither" — "Leave the project's agent files to the user."
- Answer: "Both, if missing (Recommended)"

Reply to Q3's answer (summary of what was said): stage agents came from run 1's feedback, asking for a clear after every stage and for one command for plan to merge; since only the user can type `/clear`, both together meant a fresh agent per stage, which the maintainer chose on 2026-11-02 ("Fresh agent per stage (Recommended)"); run 2's numbers show it did not cut the orchestration share (84% against 86%) and hid the work.

**Q5**
- Asked: "How should AMC run its stages? Now: each stage runs in a background stage agent, you see only its report, and each of your answers starts a new one (25 in run 2). Stage agents plus the session used 84% of run 2's tokens (run 1 without them: 86%)."
- Options: "Session runs them (Recommended)" — "Back to the v1.1 way, keeping v1.2's other changes (subagents per role, usage gate, /amc:pbbm). You see every step, and an answer doesn't restart anything. You type /clear at each stop (after intake, spec, plan approval, merge); context grows between stops." | "Stage agents, foreground" — "Keep today's structure, but the session waits on each stage agent and you watch it run (docs: CLAUDE_CODE_FORK_SUBAGENT=0; needs a probe). Each answer still starts a new stage agent." | "Full v1.1" — "Also drop /amc:pbbm: one command per stage again (/amc:plan, /amc:briefs, /amc:build, /amc:merge), with /clear between them."
- Answer: "Session runs them (Recommended)"

**Plan approval:** the maintainer approved this plan in plan mode on 2026-11-03, after Codex lap 3 said ready.
