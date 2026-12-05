---
type: supporting
summary: The changes tracked from the owner's 2026-11-14 feedback on the first live runs - each with what was found in project-a's records, the change proposed, who owns it and its state. Nothing here is planned or approved yet.
---

# Changes tracked from the 2026-11-14 feedback

**Open items moved to `docs/BACKLOG.md` on 2026-11-20.** The old numbers map to B-numbers in
`docs/supporting/backlog/plan.md`, Appendix C. This file keeps the measurements and the
history.

The owner's words are in `interview.md`; F-numbers below count that message's bullets in
order (F1 to F23). Nothing here is a plan. When the work starts it gets its own plan,
independent review and maintainer approval (RULE-25), and this file is its input.

**When:** after Codex's current work settles (owner, 2026-11-14 19:06 UTC: "we'll let codex
do it's thing then we'll implement my feedback and our other changes once it is done").
RC2 (`docs/supporting/claude-reviewer-continuity/`) limits changes to its own file list, so
none of this lands on that branch before RC2-code settles. Confirm the exact starting point
with the owner then: after RC2, after RC3, or after P3-P7.

**State of every item:** tracked, not planned, unless its line says otherwise.

## Decisions the owner has already made

- **D1 Fable is the default orchestrator** (F1). Opus was used on project-a only because tokens
  ran out. `claude/CHARTER.md` RULE-31 still says "Opus is recommended"; the maintainer
  changes the addendum.
- **D2 A run changes nothing outside its project** (F3, answer 1). If it thinks another
  repository should change, it adds a note to that repository's roadmap or a similar file.
  Open detail, proposed: leave that note uncommitted and ask when no such file exists.
- **D3 Fable for the spec first** (answer 3). Already possible per project: `amc:settings`
  → roles → `design_writer`. One setting covers the spec writer, every plan writer and the
  designer; a separate spec role would be a shared change (C11).
- **D4 The phone does not have to support everything** (F19, answer 2; owner,
  2026-11-15). A chat message that sends the owner to the computer is enough, and the
  known issues list names what needs a desk. The owner still notes each kind of question
  that fails to show.
  - First example, 2026-11-15: a plan shown in plan mode's approval dialog could not be
    seen in the phone app. The session waited 2 h 7 min (18:06 to 20:13 UTC) until the
    owner approved on the laptop, and a message the owner sent meanwhile was delivered
    only with the approval.
  - The owner recalls approving plans from the phone before, and the transcripts fit that:
    of 27 plan approvals in the AMC, project-a and demo sessions, 22 were answered within 30
    minutes (median 6.5). Five waited 33 to 127 minutes, four of them on Claude Code
    2.1.322. The transcripts do not record which device answered.
- **D5 One vendor's session does not launch the other's as an author** (2026-11-15).
  Codex launched 86 Claude sessions on this repo from 2026-11-13: 285M tokens, all Opus
  5.5, nine long authoring sessions being most of it (the largest 78M and 62M). The owner
  stopped it; work for the other vendor now goes in a handover file and the owner starts
  that session. Whether AMC's own procedures need a rule for this is open.

## What the project-a records showed

Measured 2026-11-14 from `~/Projects/project-a` (branch `amc/phase-4`), its
`.git/amc-usage-log.jsonl` and its Claude Code transcripts (32 sessions, 734 subagents).

- **Tokens:** orchestrator 1,033M, subagents 526M. The orchestrator's tokens are 98% cache
  reads by count.
- **Cost at API list prices** (the closest proxy for a subscription): orchestrator about
  two-thirds of the run. Its own cost splits output 29%, cache writes 36%, cache reads 35%.
  It ran on Fable; the subagents ran on Opus 5.5 and Sonnet 5.5, none on Fable.
- **Phase 1 build:** one session over 24 waves, 828 requests, context to 966k, compacted
  3 times, 410M tokens. Bookkeeping-only turns were 29% of its context use, idle turns 22%.
- **Per brief built:** about 16M tokens in phase 1, 10M in phase 2, 7M in phase 3 (cleared
  after each wave from 2026-11-10). A fresh context starts at 38-51k.
- **Fable against Opus as orchestrator:** cache reads cost the same on Fable 5.2 and Opus
  5.5; output and cache writes cost twice as much. The same project-a work is about 1.5 times
  the cost on Fable.
- **Reviews:** 66 subjects, 123 laps, 57 of them follow-ups. First-lap verdicts: plans 4 of
  4 not ready, brief sets 4 of 4, specs 2 of 3; changes 41 of 55 ready. The checker passed
  115 of 150 first rounds.
- **Launches:** 740 of 744 passed model and effort; every one is labelled only
  `amc <stage>[ phase <N>]`.

## What the meter experiment showed

Measured 2026-11-17 on the owner's plan with Fable 5.2 only: `/usage` read before and after
controlled runs, and every request counted from the Claude Code transcripts. The measured
runs re-read 97.3M tokens, newly cached 2.9M and wrote 0.56M: $72.81 at list price.

- **The meter follows list price, not token count.** Points per million tokens, re-read :
  newly cached (5-minute) : output, are 1 : 44 : 219 on the session line, 1 : 46 : 220 on
  the Fable week line and 1 : 34 : 196 on the all-models week line. List price is
  1 : 50 : 200; a plain count would be 1 : 1 : 1.
- **How firm:** `/usage` shows whole points. That leaves the session ratios within about
  7%, the Fable week line within about 25% and the all-models line within about 50%. Newly
  cached text looks about a tenth cheaper than list price on the session line; the week
  lines cannot confirm that.
- **What one point costs in Fable use at list price:** session about $0.70, Fable week
  about $2.60, all-models week about $5.60.
- **project-a's orchestrator re-weighted:** re-reads are 35 to 40% of its meter cost (35% at
  list price, 98% by count). Each re-read token is cheap; their volume is not.
- **Subagents:** cache for 5 minutes (the main session for 1 hour), start with about 33k
  tokens of their own and can take about 117k tokens of large reads.
- **Not measured:** other models; uncached input; the 1-hour cache write on its own (taken
  as 1.6 times the 5-minute one, as at list price).
- **Cost of the experiment:** the all-models week line went from 42% to 55%, the Fable
  week line from 44% to 72%, and one session window was used up. The output run came out
  four times the size chosen (416k output tokens for 100k).

## What output and document reading consisted of

Measured 2026-11-17 from the transcripts, by counting the characters of each response's
visible parts. Reasoning is not recorded, so its share is what is left: an estimate.

- **project-a's output ($294 at list price):** reasoning 46%, shell commands 24%, instructions
  to subagents 17%, other tool calls 5%, writing documents 3%, chat text 2%, writing code
  2%. In the AMC repo's own week ($97): reasoning 65%, shell commands 12%, code 11%,
  documents 6%.
- **Shell commands:** two thirds of that text is in commands that embed text with a
  here-document; `amc_check.py` calls are 28% of it. What the text is has not been looked
  at.
- **Documents read in project-a:** 30.3M characters in 2,295 reads, 90% of it by subagents, 44%
  of all tool-result text entering contexts. The phase plan (339 reads) and the spec (178)
  are half of it. Documents were read about 27 times over for each time written.

## Claude edition only (`claude/`)

- **C1 Say what is launched** (F1). Put role, model, effort and brief in each launch's
  label, plus one line per batch. The label is also the usage-attribution key
  (`STAGE_DESCRIPTION` in `claude/scripts/amc_host.py`), so its pattern changes too.
  - Built 2026-11-19 (group 11, `docs/supporting/launches-and-usage/plan.md`, step 3,
    `9f37c777`): the label is `<start>: <role> <model>/<effort>[ <brief>]`
    (`host-claude.md` → "Subagent"), with one chat line before a batch of two or more or
    after `fits`; `STAGE_DESCRIPTION` counts a label for the stage it starts with when `:`
    or nothing follows. A Haiku probe labelled
    `amc build phase 1: builder haiku/low wave-1/probe` had its label, `haiku` and `low`
    recorded verbatim in its `.meta.json`, and `usage` attributed it to `build phase 1`.
    Not verified: whether the orchestrator passes the longer label as given (the Agent tool
    asks for a 3 to 5 word description); project-a's next briefs or build stage shows it.
- **C2 Usage estimate** (F7). It refused 26 writers at 4% of the five-hour window because
  it had learnt 3.5% per writer from two single-writer samples; the long-run figure is
  0.55-0.83%. Use the default until about 10 launches are seen, and run the largest batch
  that fits instead of refusing the whole stage (`stages/briefs.md` says all at once).
  - Built 2026-11-19 (group 11, plan steps 1 and 2, `ba4f3bd3` and `b6a99ff4`): the
    default until 10 launches of a role, or 10 laps, are measured on a window; a pair whose
    next record comes more than 5 hours later is not measured; `budget` answers
    `fits <k> of <n>` (exit 0, recorded with `count` k and `asked` n), and the briefs and
    build stages start as many as the gate admits.
  - Measured for the plan: project-a's ledger (538 records, 2026-11-07 to 12) holds one writer
    pair before the refusal, +4 points over 1 launch (record 34, counted from 0), not two
    samples; a writer over the whole ledger is 0.77% of the five-hour window (222
    launches); no pair is over 5 hours (the longest 4 h 35 min). This repo's lap estimate
    of 39.5% came from two pairs, 13→22 (3 h 28 min) and 22→92 (59 h).
  - Replay by import of the built code over every record: project-a's record 34 (26 writers)
    becomes `ok` and record 528 (13 checkers at weekly 91%) "fits 9 of 13"; no other
    decision changes, and the old code's replay matches all 538 recorded decisions. Here
    nothing changes and a lap needs 1%; `budget --codex-laps 1` stops at Codex's 98%.
  - The build's two choices, both minor: a pair is ignored when either record's time cannot
    be read (the plan names the next record's); and a `stop:` names the window that holds
    the batch to none, where the old code named the first window the whole batch failed.
    The text is unchanged and they differ only when two windows both fail.
- **C3 Remote Control** (F4, F19, D4). No workaround for the phone. Before a step that
  may need the computer, the session says so in one chat line, and the known issues list
  names what needs a desk.
  - Steps concerned: plan mode's dialog, which ends every stage and asks every approval
    stop (`host-claude.md` → "Clear"), and tool permission prompts.
  - Known so far: the clear-context option is not offered on the phone (v1.5); a plan
    approval (2026-11-15) and an `ArtifactData` permission prompt (2026-11-07) each failed
    to show once.
  - Claude Code's Remote Control documentation, read 2026-11-15: permission prompts and
    option questions are forwarded and stay open until answered; plan approval is not
    mentioned; any other forwarded dialog closes on the remote device after five minutes
    by default (`dialogExpiry`). Whether that explains D4's example is not verified.
  - `CLAUDE_CODE_BRIDGE_SESSION_ID` was set in the session of D4's example when probed
    afterwards, so the chat line can be limited to Remote Control sessions. Its absence
    otherwise has not been observed.
  - `/config` → "Push when actions required" sends a phone notification for permission
    prompts and questions. The owner believes it is on (2026-11-15); the settings files
    do not show the choice either way.
  - The known-issues line is in `docs/KNOWN-ISSUES.md` (2026-11-15, rewritten 2026-11-19).
    The chat line is built (2026-11-19, group 12,
    `docs/supporting/away-from-desk/plan.md`): one sentence in `host-claude.md` → "Clear"
    step 1, said always, with no check of the variable.
  - Probed 2026-11-18 on Claude Code 2.1.325, one session
    (`docs/supporting/away-from-desk/probe-results.md`): an option question and a plan
    approval showed on the phone, the approval for over 6 minutes; a permission prompt was
    not seen; the variable was set while connected and absent after a disconnect. D4's
    example did not reproduce, and why it failed is still not known.
- **C4 Progress-page permission** (F10). On 2026-11-07 16:14 UTC the first `ArtifactData`
  write of a build session waited 109 minutes on a permission prompt (Claude Code 2.1.319;
  the transcript records no permission mode). Closed 2026-11-19 with no pre-approval
  (owner, group 12): in the one probe session (2.1.325, auto mode) the page's calls raised
  no prompt, and auto mode refused that session's write of an allow rule. Whether a rule
  stops the prompt is not tested; the limitation is a line in `docs/KNOWN-ISSUES.md`.
- **C5 Progress-page summaries** (F6). The status data already carries each plan's
  summary; `claude/templates/progress.html` shows it only for the active phase. Show it for
  every phase, with each brief's one-line summary.
  - Built 2026-11-19 (group 15, `docs/supporting/small-claude-items/plan.md`, step 1,
    `f6a39536`): every phase line shows its plan's summary, muted, under its stations; the
    board header no longer repeats it. Brief summaries are not shown: they need a `common/`
    change, and the owner chose phase summaries only (the plan's A1). Run under Node against
    project-a's status, and screenshotted in headless Firefox at 1080 and 360 px. project-a's page keeps
    the old text until it is republished, at the owner's word.
- **C6 /tmp** (F11). AMC's own scratch is `docs/supporting/temp/`. About 410 commands in project-a
  still touched /tmp, nearly all in the scratch folder Claude Code offers agents. Tell
  agents not to use it. Whether that folder can be relocated is not verified.
  - Built 2026-11-19 (group 15, step 2, `71c55597`): `host-claude.md` → "Scratch" and each
    of the five agents say to write nothing under `/tmp`, the scratchpad included. The writer
    and builder make a folder under `docs/supporting/temp/`, set `TMPDIR` to it and remove
    it; the checker and scout get a clause on their read-only rule; the designer keeps the
    scratchpad for its Artifact files only (Artifact `read` saves there, and any other folder
    makes the tool ask the user). Claude Code's own files there stay where it puts them.
  - What Claude Code offers (2026-11-19, 2.1.328, the binary's strings and the docs; not
    probed; recorded in `claude/AGENTS.md` → "Verified tool facts"): the scratchpad is
    `<temp root>/claude-<uid>/<project>/<session>/scratchpad`, the temp root
    `CLAUDE_CODE_TMPDIR`, else the OS temp directory (`/tmp` here); background commands'
    output goes to `…/<session>/tasks/`. `CLAUDE_CODE_TMPDIR` is read from the shell, user
    or managed settings and ignored in project settings, so AMC cannot move the scratchpad
    per project: that is the machine's choice.
  - What project-a did (its 767 transcripts): 240 tool calls used the scratchpad (153 by writers),
    250 named other paths under `/tmp/claude-1000` (186 of them background commands' output
    in `tasks/`), and a few wrote elsewhere under `/tmp` (phase 1's plan writer ran `cargo`
    with `CARGO_TARGET_DIR=/tmp/amc-ws/target` on 2026-11-07). From 2026-11-08 project-a's sessions
    told subagents "write nothing under /tmp": 1 of 169 told used the scratchpad, 23 of 565
    not told.
  - `/tmp` here is on the root volume (3.6 TB, 2.7 TB free) and `/tmp/claude-1000` held 6 MB
    on 2026-11-19; that says nothing about the crashes, whose cause is unknown. Not verified:
    whether the agents' lines cut scratchpad use as much as project-a's prompts did; project-a's next run
    shows it. A shared line for both editions is on the map under group 14 (owner,
    2026-11-19).
- **C7 Project instructions** (F2). One bullet in `claude/templates/project-agents.md`:
  results over filler.
  - Built 2026-11-19 (group 15, step 3): one bullet, before the reviewer bullet so that one
    still keeps reviewers out of it (RULE-35): "Be brief, never empty: say what happened and
    what it means, without filler. After a review lap, give its verdict and a few words on
    each blocker it found; a step such as "lap 2 prompt ready" is not worth saying". Project
    setup writes the section only when it is missing, so project-a's `AGENTS.md` gets the line
    only at the owner's word, in a project-a session. S4 will word what the session says per lap.
- **C8 Reviewer when Codex is out of usage** (F20). The charter and shared policy allow an
  independent same-vendor reviewer; this edition has no such route, and RC2 adds none. project-a's
  stop was Claude's own weekly window (92%) with Codex at 43%, so it would not have helped
  there.
- **C9 Reviewer stays alive** (F21). Not available in this edition: Codex's resume cannot
  prove three required controls (RC2 plan §1). Closed until a Codex release changes that.
- **C10 Orchestrator model** (F1, F22, D1). The Reddit claim is not verified. By volume the
  orchestrator mostly re-reads, so Fable there depends on S1-S4 keeping its context small.
- **C11 A separate spec role** (D3). Only if the owner wants Fable on the spec permanently
  without the plans; touches the shared settings check and RULE-31's wording.

## Shared (`common/`; every suite; Codex adapts its edition)

- **S1 Clear after every wave by default** (F8, F13). No documented way for a session to
  clear or compact itself. An auto-compact window is a backstop only, and unprobed.
- **S2 Hand-in files** (F8). The check script writes each subagent's instructions to a
  file; the orchestrator's prompt says only to read it.
- **S3 One bookkeeping command** (F8). Status, commit, progress page and usage log in one
  call instead of one turn each.
  - Measured 2026-11-19 and not pursued (owner, answers A4 and A5 in
    `docs/supporting/status-and-bookkeeping/plan.md`: "Step 7 only"). On project-a, turns that
    did only bookkeeping cost $85.6 of the orchestrator's $653. S3 could remove about $19
    of that:
    - merging consecutive bookkeeping turns, $8.2;
    - turns that wrote the progress page alone, which the existing rule already says to
      send with the next calls, $7.4 ($1.7 of it in the 30 sessions after the first two);
    - retyped gate-record text, about $3.
- **S4 What the session says** (F2, F5, F8). No rule covers it today. Per review lap: the
  verdict, one line per blocker (what, where, whether the checker had flagged it), then
  what is next. One line at each wave's start and end. No process narration.
- **S5 Review inputs** (F16). The plan reviewer reads the plan, spec, glossary, design,
  risks and last closeout, and is told to look nowhere else. Add that phase's decision
  records and a criterion: contradicts or drops a user decision. Under RC2 every input must
  be named for the reviewer.
- **S6 Repeated findings** (F15). `phase-1/wave-24/check-parity-coverage` took 7 laps, each
  finding a new dodge of the same text heuristic. From lap 3, detect a repeated class of
  finding and ask once: change approach, accept the class, or continue.
- **S7 Lap budget on additions** (F14). The owner asked for a reset on 2026-11-09 and the
  session improvised one for phase 2's plan; no rule covers it. Touches RULE-12 and RULE-16.
- **S8 Refused file names** (F18). Claude Code refuses a subagent writing any `.md` whose
  name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS. The plan check should reject such
  brief names.
- **S9 Interrogation** (F23). An optional step before approval (ask, always, never): the
  approval summary's writer also returns a few questions on decisions the plan made that
  the user never made. RULE-13 would list it.
- **S10 Outside the project** (D2). Write the rule into the shared procedures.
- **S11 The pre-review checker** (F5). It checks consistency with its inputs on Sonnet at
  medium effort and is not adversarial, yet 10 of 11 documents failed Codex's first lap.
  Open: strengthen it, or accept that the review is where blockers are found.
- **S12 What subagents read** (measured 2026-11-17). project-a's subagents read the phase plan
  and the spec whole, 517 times. Each subagent gets the slice of the plan and spec it
  needs, carried by its hand-in file (S2). Added by the owner 2026-11-17; designed with S2.
  - Measured 2026-11-19 by role, in group 9's planning: each subagent's `.meta.json`
    (`agentType`, and the stage in its description) and its Read calls on
    `phase-<N>/plan.md` and `spec.md`. 507 reads, 14.9M characters; the 2026-11-17 figure
    of 517 used a slightly different filter.
    - Builders: 118 agents, one partial read of the plan, none of the spec. The brief
      already is the builder's slice.
    - The briefs stage, 9.7M characters (65%): brief checkers, 168 agents, 78 plan reads
      and 77 spec reads, nearly all whole (5.8M); brief writers, 166 agents, 107 and 25
      (3.9M). Why: `stages/briefs.md` → "Draft" gives each writer the plan and the spec as
      inputs, and a full gate round's `Must read:` has the checker read the draft's inputs.
    - Plan writers, checkers and scouts, reading the plan they make or check: 85 and 26
      (2.5M). Change checkers in the build, 127 agents: 29 and 19 (1.2M). The rest (spec,
      merge and build-stage writers and checkers, spec scouts): 25 and 35 (1.4M).
  - So S12 is about the agents that write and check the briefs, and the change checkers,
    not the builders: each needs its row of the plan's table and the plan and spec lines
    that row touches.
- **S13 Text embedded in shell commands** (measured 2026-11-17). A quarter of project-a's output
  cost, most of it text passed with a here-document, much of it to `amc_check.py`. Not yet
  looked at: the `status` and bookkeeping plan opens by finding out what the text is.
  - Measured 2026-11-19 (`docs/supporting/status-and-bookkeeping/s13-shell-text.md`): of
    the $71.3, command text is $27.1, files written with cat $14.7 (gate records $5.1),
    Python scripts $12.6 (code edits $6.0) and `amc_check.py`'s own text $3.7 (decision
    bodies $2.1, `status` $1.1); 17% of the embedded text was already in the context.
  - Owner, 2026-11-19 (answer A3 in `status-and-bookkeeping/plan.md`): group 8 takes only
    what S3 touches. Since S3 is not pursued, that part is not pursued either. The rest
    (builders' Python edits, files written with cat, command text) goes on the map of
    open work as an item of its own, not planned.

## For the maintainer (charter and addenda)

- RULE-31: the Fable recommendation (D1).
- RULE-12 and RULE-16: the lap budget when the user adds to a plan or spec (S7).
- RULE-13: interrogation as a point where the user is asked (S9).
- Whether D2 needs a charter line.
- The RC2 addendum bullet says correction turns "may resume that exact session", which
  the Claude edition cannot do; tidy it at the next charter edit.

## No change proposed

- **F9 Extra-high effort:** 1 of project-a's 68 briefs chose it; no role default uses it.
- **F17 Small waves:** not an AMC rule. It is project-a's spec, from the owner's 2026-11-10 answers.
- **F12 The agent-memory article:** AMC's committed records already play that role. Its
  two usable points are covered by C7 (short always-loaded instructions) and by keeping
  one file per fact.

## Not verified

- The auto-compact backstop (S1); relocating Claude Code's scratch folder (C6).
- What group 12's probe of 2026-11-18 left of C3 and C4: whether an allow rule stops the
  prompt in a mode that prompts; whether the phone shows a tool permission prompt;
  `ArtifactData` `get` and a fresh session's first calls; the Remote Control variable in a
  session started with it off, or off then on; why the approval of 2026-11-15 did not
  show; whether "Push when actions required" is on.
- What made /tmp use crash the laptop.
- `docs/supporting/amc-notes.md` in both projects has not been read.
