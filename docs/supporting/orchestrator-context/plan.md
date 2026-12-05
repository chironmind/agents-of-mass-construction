---
type: supporting
summary: Orchestrator context, part 1 (map group 9a) - S1, S4 and C10. Every build wave that leaves another ends the run with the clear the user already gives at a stage's end, so the next wave starts in a fresh context (no compaction, no probe, at the owner's word); the session says a short line per review lap and per wave start and end and narrates nothing else, as a shared procedure under RULE-1; Fable as default orchestrator stays the addendum line the maintainer changes, with no plugin change. Measured on project-a, read-only. Written 2026-11-19 in plan mode; Codex's plan lap 1 queued, not run.
---

# Orchestrator context, part 1 (map group 9a): S1, S4, C10

## Context

Group 9 of the map of open work (`~/.claude/plans/amc-open-work-map.md`) is the
orchestrator's context: S1 (clear after every wave), S2 with S12 (hand-in files carrying
each subagent's slice of the plan and spec), S4 (what the session says) and C10 (the
orchestrator's model). You chose to split it into two plans (Q1): this one, **9a**, for the
session itself (S1, S4, C10), and **9b** for the hand-ins (S2 with S12), planned next.

S3 is not pursued (group 8, answer A5), so 9a waits on no other group. It does stack on work
Codex has not reviewed yet (see "What it stacks on").

Outcome: on a long build, the orchestrator's context is cleared at every wave end instead of
growing across waves; you read what each review lap found and how each wave went, and no
narration of bookkeeping; the Fable recommendation is the addendum's, changed by you.

## Your words

The feedback of 2026-11-14 (`docs/supporting/claude-usage-feedback/interview.md`):

> - the default orchestrator is going to be fable the reason we were using opus was because we ran out of tokens. I see these sessions running for a very long time hence the need for fable. So we need to be explicit about what the models are doing, it's unclear with what I did in project-a that it was launching sub agents on Fable or opus, we need to be explicit about what the models are when we launch them

> - when we create the agents.md we need to add a point about conciness and limiting word padding, because the agents write a lot, so we need to make sure we're not burning tokens on filler words. But it does still need to explain what's going on, for example when it does a codex review and codex comes back, a couple of words of what it came back with would be useful, whereas things like saying "lap 2 prompt ready" is arguably fluff

> - would be helpful to know what the reviewer found, for example:
> - "Lap 1 verdict: not ready, with four blocking findings. Writing the lap file, committing it, updating the status file, and preparing the fixer (usage gate and snapshot) in one go.
> The fixer is working on the four findings. The lap 2 prompt depends only on the lap 1 findings list, which is committed, so I'll prepare it now.
> Lap 2 prompt is ready. Everything else now waits on the fixer: the stray check, the gate recheck of its diff against the four findings (and the proposal's recheck if it changed), the outcome record, and then lap 2."
> While attempting to be informative, it doesn't contain much useful information. What I am interested in is what the blockers were and how they made it through

> - post 1 wrote so many documents it f older up context, can you look at the docs and see what can be done to avoid such situations. Similar when there's different wave per phase, and build per wave, would be nice to see a one liner summary

> - in cases where we have a lot of waves, like for project-a, the context will get bloated, does it make sense to clear between waves, and as Claude can't clear, can it autocompact after each wave? Although doing that eats nearly as many tokens as leaving them in context. It's a difficult choice

> - an interesting thread on reddit said that anthropic doesn't suggest using fable as ab orchestrator because it's too smart to just be moving things around. However I feel like you do more than that, am I mistaken?

This session's request (2026-11-19): "Plan group 9 of the AMC open-work map ("orchestrator
context": S1, S2 with S12, S4, C10), plan only, in plan mode. … S1 opens with a probe: there
is no documented way for a session to clear itself, and the auto-compact backstop is
unprobed. … Measure before putting any figure in a question to me. The group is large: ask
me early whether to plan it whole or split it. Write Codex's plan lap as a request and queue
it for after its reset (2026-11-21 10:22 UTC); do not run it. Give a cost estimate at list
price before spending. Never edit codex/. Commit only when asked."

## The interview, word for word

**Q1** Question: "Group 9 has four items: S1 (clear the orchestrator's context after every
wave; opens with the probe), S2 with S12 (hand-in files that carry each subagent's slice of
the plan and spec), S4 (what the session says to you: per lap, per wave, no narration) and
C10 (which model the orchestrator runs on; Fable as default is decided, the addendum's
RULE-31 still says Opus). Plan it whole, or split it? Each separate plan gets its own Codex
plan laps and approval."
Options:
- "Two plans (Recommended)" — "9a, the session itself: S1, S4 and C10, starting with S1's
  probe now. Then 9b, the hand-ins: S2 with S12, the largest change (check script in
  common/, Codex adapts). S4's wave lines sit at S1's wave boundary, and C10 rests on what S1
  shows."
- "Three plans" — "S1 with C10 first (probe now); then S2 with S12; then S4 alone. Smallest
  plans, most Codex laps."
- "One plan, whole" — "All four in one plan with a step per item and one approval. Fewest
  laps, but the plan waits on the probe and is the largest to review."
- "Hand-ins first" — "Two plans as in the first option, but S2 with S12 is planned first and
  S1's probe waits."
Answer: "Two plans (Recommended)"

**Q2** Question: "S1 probe. The docs settle that nothing lets a session clear or compact
itself (the user's /clear, plan mode's clear option or auto-compaction only). The probe
tests the automatic route instead: a folder ~/Projects/amc-probes/s1-compact/ with a project
.claude/settings.json setting autoCompactWindow to 100,000, and a tiny plugin whose
SessionStart hook on 'compact' injects a 'resume from the procedure file' line. One
headless claude -p session follows a step-by-step procedure file, reading real AMC docs
until it passes 100k tokens. Checks: compaction fires at the project's window; the hook's
line arrives; the session carries on at the right step; the compaction's cost (from -p's
JSON cost minus the transcript's requests). Estimate at list price: about $0.8 to $1.3 per
run on Sonnet 5.5, a second run only if the first fails on setup; about double on Opus.
Folder deleted after. Run it?"
Options:
- "Run on Sonnet (Recommended)" — "Headless, no input needed from you. Tests the mechanism;
  how well Fable or Opus carries on after a compaction stays unverified until project-a's next
  run."
- "Run on Opus" — "Same probe at about twice the cost, closer to the orchestrator's real
  model."
- "Skip the probe" — "Plan S1 on the docs alone: the existing clear dialog at every wave
  end, no automatic route."
Answer: "Just ask the human user to clear at the end of a wave. Compacting takes too maybe
tokens, so we'll wait in the use to clear"

So no probe was run and no probe folder was made.

**Q3** Question: "C10, Fable as the default orchestrator (your decision D1). Today the
addendum's RULE-31 says 'the session runs on the model the user starts it with; Opus is
recommended', and the plugin sets nothing. Re-priced at list, project-a's orchestrator (32
sessions) would cost $607 on Fable 5.2 and $405 on Opus 5.5: re-reads $203 on both, cache
writes $225 against $112, output $180 against $90. How should 9a make Fable the default?"
Options:
- "Addendum line only (Recommended)" — "You change RULE-31's 'Opus is recommended' to Fable
  at your next charter sitting; the plugin changes nothing and you pick the model when you
  start a session, as now (e.g. Opus while Fable's week is used up)."
- "Project setting" — "Project setup also writes a model setting for Fable into the
  project's .claude/settings.json, so every Claude Code session in that project starts on
  Fable unless started with --model. Whether the alias works there is not verified yet; when
  Fable's week runs out, each start needs --model."
- "Session names its model" — "Addendum line, plus: at each run's start the session says in
  one line which model it runs on, and that Fable is recommended when it isn't Fable."
Answer: "Addendum line only (Recommended)"

**Q4** Question: "S4, what the session says (per review lap: verdict, one line per blocker
with what, where and whether the checker had flagged it, then what's next; one line at each
wave's start and end; no process narration such as 'lap 2 prompt ready'). No rule covers it
today. Where does the rule live?"
Options:
- "Procedures only (Recommended)" — "A short section in common/reference/stage-common.md
  citing RULE-1 (the session is the only part that talks to the user), with the lap line in
  'Review lap' and the wave lines in stages/build.md. No charter edit; both editions read
  it."
- "Procedures and charter" — "The same procedure text, plus a sentence you add to RULE-1 in
  common/CHARTER.md at your next sitting (wording proposed in the plan)."
Answer: "Procedures only (Recommended)"

## What was found, 2026-11-19

Read-only: inline scripts, no file written; project-a (`~/Projects/project-a`,
`amc/phase-4`) was only read. Costs are at list price per million tokens, as group 8's plan
gives them: Fable 5.2 re-read $0.20, 1-hour write $16, output $40; Opus 5.5 $0.20, $8, $20.

**What Claude Code 2.1.328 offers (its docs, read by one Sonnet agent; the binary's strings
agree on the names):**

- Nothing lets the session, a tool, a skill, a hook or a setting run `/compact` or `/clear`.
  The Skill tool's page: "Other built-in commands such as `/compact` are not."
- `autoCompactWindow` ("at least `100000`", "Scope: `Any file`") sets when auto-compaction
  fires; a project's `.claude/settings.json` can set it. `/autocompact` saves it per model
  in user settings.
- A `SessionStart` hook matching `compact` "adds their output to the compacted context";
  `PreCompact` can only add summary instructions or block, `PostCompact` cannot add context.
- After a compaction: CLAUDE.md, the plan file and skill bodies (up to 5,000 tokens each)
  come back; up to five recent files are re-read, a file over 5,000 tokens only by path.
- Idle compaction: on by default, when about an hour has passed since the last request and
  the context is at least 200,000 tokens; "Your next message then sends a summary".
- Not documented: whether auto-compaction runs in `claude -p`.

**project-a's compactions.** Four, all `trigger: auto` (which covers both the window and idle
compaction): at 967,959 tokens (build phase 1, Fable 5.1, 2.1.319), 2 minutes after the
last request; then 330,183 (same session and model), 854,114 (build phase 2, 2.1.321) and
251,599 (a per-wave phase 3 session, 2.1.322), each 55 to 56 minutes after the last
request, which fits idle compaction while the session waited on builders. The transcripts
record no token usage for the compaction calls, so their cost is not known; each took 48 s
to 2 min.

**project-a's builds by session** (orchestrator only, 32 run sessions, $653 at their own models'
prices; the owner's adoption session of 2026-11-19 left out):

| Build | Sessions | Waves | Briefs | Cost | Context reached |
|---|---|---|---|---|---|
| Phase 1 | 1 (plus a 14-request start) | 24 | 26 | $237 (Fable 5.1, some Opus) | 966k, compacted twice |
| Phase 2 | 1 (plus a 36-request session) | 3 | 15 | $71 | 853k, compacted once |
| Phase 3 | 7, cleared at each wave | 7 | 14 | $73 | 158k to 336k, one compacted at 252k |

**Carried context in the long builds**, re-priced at Fable 5.2:

- Phase 1 ($194): context at its 24 wave starts went 114k, 231k, 443k … 957k, then 184k
  after the first compaction, and so on. Re-reading the part of each wave's starting
  context above a fresh wave's (taken as 135k; the seven fresh waves below reached 120k to
  150k, median 131k) cost $52.2. Four large re-caches
  (the whole context written again after a compaction or a pause of over an hour) cost
  $33.2; at a fresh wave's size they would have cost about $12.4.
- Phase 2 ($66): $11.5 of such re-reads; re-caches $4.8, about $4.1 at a fresh wave's size.

**What a fresh wave costs.** Phase 3's seven per-wave sessions spent $1.97 to $2.63 (median
$2.30) from their start to their first builder, reaching 120k to 150k of context. Before that
builder each read about 150,000 characters: `stage-common.md` 41,400, `host-claude.md`
21,225, the project's glossary 18,391, the plugin glossary 11,647, `session.md` 11,267, the
phase plan 8,560 to 10,878, `build.md` 6,225, the project's `AGENTS.md` 5,032, and about
20,000 of command output. In the long phase 1 session the step from one wave's last merge
to the next wave's builders cost almost nothing, so a fresh wave's whole $2.30 is overhead.

**What S1 would have changed on project-a, estimated** (the inputs above; the compactions' own
cost, unknown, left out):

| Build | Carried re-reads | Re-cache excess | Extra fresh starts | Net |
|---|---|---|---|---|
| Phase 1 | $52.2 | $20.8 | 23 × $2.30 = $52.9 | about $20 saved (10% of $194) |
| Phase 2 | $11.5 | $0.7 | 2 × $2.30 = $4.6 | about $7.6 saved (11% of $66) |

and 25 more clears for you to give. With one-brief waves, as in phase 1, most of what a
clear saves is spent re-reading the procedures.

**The orchestrator's model.** Re-priced, project-a's 32 sessions would cost $607 on Fable 5.2 and
$405 on Opus 5.5 (re-reads $203 on both; cache writes $225 against $112; output $180
against $90): Fable is 1.5 times Opus there. On F22: the Reddit claim is not verified;
measured on 2026-11-17, about 46% of project-a's orchestrator output was reasoning (an estimate:
what is left after the visible parts; `changes.md`, "What output and document reading
consisted of"), so it did more than move things around.

## The design

### 1. S1: every build wave that leaves another ends the run

The clear stays the user's, as a stage's end already is (`host-claude.md` → "Clear", clear
form, `/amc:pbbm`). Today only a wave stop (`wave` in `stops`) ends the run; otherwise the
next wave goes on in the same context. After this change every wave that leaves another
ends it.

- `common/reference/stages/build.md` → "Waves", last paragraph. Now:
  > The next wave starts only when every brief in the current wave has merged (RULE-9). With
  > `wave` in `stops`, after the merge that completes a wave, ask the user: continue, or stop
  > (RULE-13). On continue, commit `build phase <N>: wave <M> approved by user` with
  > `--allow-empty`, the question and the answer in its body and its decision record; then the
  > next wave gets its context as `<host>` → "Clear" says for a wave (RULE-27). On stop:
  > `stage-common.md` → "Stopping". When all briefs have merged, go to "Finishing".

  Proposed:
  > The next wave starts only when every brief in the current wave has merged (RULE-9), and in
  > a fresh context (RULE-27). After the merge that completes a wave, say its end line
  > (`stage-common.md` → "Telling the user"). When all briefs have merged, go to "Finishing".
  > Otherwise, with `wave` in `stops`, ask the user: continue, or stop (RULE-13). On continue,
  > commit `build phase <N>: wave <M> approved by user` with `--allow-empty`, the question and
  > the answer in its body and its decision record; on stop: `stage-common.md` → "Stopping".
  > Then, with or without the stop, go to `stage-common.md` → "Finishing": the run ends, and
  > the next wave gets its fresh context as `<host>` → "Clear" says for a wave.
- `common/reference/session.md`:
  - "The loop" step 8: "every stage ends the run, so the next one starts in a fresh context
    (RULE-27)" becomes "every stage ends the run, and so does every build wave that leaves
    another (`stages/build.md` → "Waves"), so the next one starts in a fresh context
    (RULE-27)".
  - "Finishing a stage", first sentence: "…, and after any other stage once its work is
    done." becomes "…, after any other stage once its work is done, and at the end of every
    build wave that leaves another." Its steps stay: commit, next command (`amc:pbbm`, since
    `stage` is still build), page, lock released, clear form.
- `common/reference/stage-common.md`:
  - "Finishing": "When the stage's work is done, commit everything it produced" becomes
    "When the stage's work is done, or a build wave that leaves another has ended
    (`stages/build.md` → "Waves"), commit everything it produced".
  - "Asking the user" step 5: "At a wave stop: once the answer is acted on and the stage has
    finished, the run ends (`session.md` → "Finishing a stage", RULE-27)." becomes "At a wave
    stop: once the answer is acted on, the run ends, as at every wave's end (`stages/build.md`
    → "Waves", RULE-27)."
- `claude/reference/host-claude.md` → "Clear":
  - First paragraph: "So each stage ends this way" becomes "So each stage, and each build
    wave that leaves another, ends this way".
  - Clear form, second line: "<one line: the stage just finished, and the stage that comes
    next>" becomes "<one line: the stage or wave just finished, and what comes next>".
  - Last paragraph, now: "The next stage never starts in this context. A wave stop's continue
    (`stages/build.md`): go to `stage-common.md` → "Finishing", and the run ends, so the next
    wave starts in a fresh context after the user's clear (clear form, with `/amc:pbbm`);
    without a wave stop, the next wave goes on in this context." Proposed: "Neither the next
    stage nor the next build wave starts in this context. At a wave's end, with or without a
    wave stop (`stages/build.md` → "Waves"), go to `stage-common.md` → "Finishing": the run
    ends with the clear form and `/amc:pbbm`."
- `common/GLOSSARY.md`, **wave**: "The next wave starts once the whole wave has merged.
  RULE-9." becomes "The next wave starts once the whole wave has merged, in a fresh context.
  RULE-9, RULE-27."

Nothing else changes: a fresh context already resumes a build at the lowest wave with an
unmerged brief, from the markers (`stages/build.md` → "Markers"), as phase 3 did seven
times. No compaction setting, hook or script is added (Q2). Auto-compaction keeps Claude
Code's default window, as a backstop the per-wave clear should keep out of reach.

### 2. S4: what the session says

A new section in `common/reference/stage-common.md`, after "Asking the user":

> ## Telling the user (RULE-1)
>
> Besides its questions ("Asking the user") and the message that ends a run, the session
> says only these, in chat, each as short as it can be:
> - **After each review lap**, once its file is committed: `Lap <k> of <subject>: <verdict>,
>   <b> blocking, <m> minor.` Then one line per open blocking finding: its id, what is
>   wrong, where (file and line, or section), and whether the subject's gate record has a
>   checker note on it (that note's id) or not. Then one line: what happens next (the fix,
>   the next lap, the question at the limit, the approval).
> - **At a build wave's start**, before its first builders: `Wave <M> (<merged> of <total>
>   briefs merged):` then each ready brief's slug with its builder's model and effort. **At
>   its end**, after the merge that completes it: `Wave <M> merged:` each brief's slug, then
>   the laps used, the blockers fixed and the findings deferred.
> - Otherwise only what changes what the user would do or expect: a stop, a blocker, a
>   usage window read as unknown, a failed page update, each said once. Never narrate the
>   steps in between: commits, records, status, the page, prompts prepared, or what waits on
>   what.

Wiring:
- `stage-common.md` → "Review lap" step 3, after the commit: "Then say the lap's lines
  ("Telling the user")."
- `stages/build.md` → "Waves": before step 1, "Say the wave's start line before its first
  builders start (`stage-common.md` → "Telling the user")."; the end line is in design 1's
  paragraph.
- `claude/reference/host-claude.md` → "Subagent", the batch-line bullet gets: "For a build
  wave's builders, the wave's start line (`stage-common.md` → "Telling the user") is this
  line, said for one builder too."

`<merged>` and `<total>` are compact status's `briefs_merged` and `briefs_total`, and the
wave and its briefs its `current_wave`. The models and efforts come from the briefs'
frontmatter, which the session already reads. The finding lines come from the lap file's
`## Open findings`, which triage reads anyway. For the checker note, the session greps the
subject's gate record for note lines (`grep -n`), not the whole record (RULE-2). No script
changes. The text names no host step and no model alias (`common/tests/test_common_layer.py`).
The brevity bullet in `claude/templates/project-agents.md` (C7, group 15) stays as it is;
this section is the procedure the session follows.

### 3. C10: the orchestrator's model

No plugin change (Q3). For your next charter sitting: in `claude/CHARTER.md` → RULE-31,
"The session runs on the model the user starts it with; Opus is recommended." becomes "…;
Fable is recommended." (D1). The figures above go in `changes.md` → C10.

## Charter and addendum: for you, not made by this plan

- RULE-31 (above), at your next sitting.
- Suggested, same sitting: in `claude/CHARTER.md` → RULE-13, RULE-27, "so at the end of each
  stage the session commits everything and has the user clear it" could read "so at the end
  of each stage, and of each build wave that leaves another, …". The common RULE-27 already
  speaks of a wave's own context ("Each stage or wave pins the active deliverable"), so the
  procedures do not wait on it.

## What it stacks on, not yet reviewed by Codex

- **Group 4** (readiness records, `03e1d119` to `80bc8c1d`): its implementation lap 4 is
  queued. It rewrote `stage-common.md` → "Review lap", where design 2's pointer goes.
- **Group 11** (launches and usage, `ba4f3bd3` to `ba5f2a23`): implementation lap 1 queued.
  It wrote the batch line in `host-claude.md` → "Subagent", which design 2 extends.
- **Group 15** (small Claude items, `f6a39536` to `a7441a1b`): implementation lap 1 queued.
  It wrote C7's brevity bullet, which design 2 leaves as it is.
- **Group 8** (`status`, step 7 only): planned, not built; its plan lap 1 is queued. Its
  compact form keeps `current_wave`, `briefs_merged` and `briefs_total`, which design 2
  reads. If its review changes those, design 2's wave line follows.

A finding in any of those laps that touches these texts is carried into this plan before
steps 1 and 2 are built.

## Codex's side

- **S1:** the Codex edition's host file already has its controller's build threads finish
  one wave each (`codex/reference/host-codex.md` lines 410 to 412: "finish exactly one wave,
  save the clean handoff and return `renew` if another wave remains"). The shared text still
  says "as `<host>` → "Clear" says for a wave", so nothing is expected to adapt. Whether its
  chat relay path for `pbbm` (line 415) does the same is for its lap to say.
- **S4:** shared procedure text, host-neutral; Codex's orchestrator reads it too. Nothing is
  expected to adapt.
- No Codex test asserts on these texts (`grep` of `codex/tests`). Its plan lap checks both
  claims; any adaptation found goes to a handover note, never an edit of `codex/`.

## Tests

- **T1** (`common/tests/test_common_layer.py`): `stages/build.md` → "Waves" sends a wave's
  end to `stage-common.md` → "Finishing" with or without a wave stop, and names "Telling the
  user" for the start and end lines; `stage-common.md` has a "Telling the user" heading.
- **T2** (`claude/tests/test_host_layer.py`): `host-claude.md` → "Clear" says neither the
  next stage nor the next build wave starts in this context and no longer holds "goes on in
  this context".
- Existing guards that cover the rest: every section reference resolves (both layers), no
  host-only step or model alias in `common/reference/`, every file cites a RULE.

## Verification

- Before any edit, the three suites' counts are recorded (group 8 saw common 148 pass,
  Claude 103, Codex 290 run with 2 failures and 56 errors waiting on its adaptation).
  Tests run with `TMPDIR` set to a folder under `docs/supporting/temp/`, never `/tmp`.
- After each step: the three suites, the same Codex failing set, and `claude plugin validate
  claude`.
- First real use: project-a's next build wave end shows the clear and the wave lines, and its next
  lap shows the lap lines (at your word, in a project-a session). No demo run.

## Steps, one commit each, made only when you ask

0. Save this plan as `docs/supporting/orchestrator-context/plan.md` and the appendix as
   `docs/supporting/orchestrator-context/review/plan-lap-1-request.md`. Update group 9 in
   the map (9a planned, 9b next). Queue Codex's plan lap 1 behind the laps already queued, to
   run at your word after Codex's reset (2026-11-21 10:22 UTC). Stop.
1. S1 (design 1), with T1's S1 half and T2.
2. S4 (design 2), with T1's S4 half.
3. Records: `claude/AGENTS.md` → "Verified tool facts" gets a 2026-11-19 block with the
   docs' compaction facts and project-a's four compactions (not probed: Q2); `changes.md` → S1, S4
   and C10 say what was decided and built, and "Not verified" says the auto-compact route was
   set aside (Q2).

Steps 1 to 3 wait for Codex's lap and your approval (RULE-25).

## Cost

- **This planning session**, measured through its 44th request: 7.2M tokens, $4.36 at Opus
  5.5 list (re-reads $1.39, cache writes $1.68, output $1.29). The docs agent: 1.1M tokens
  on Sonnet 5.5, $0.59. Writing this plan adds about $1 to $2.
- **Step 0:** two files and the map: about $0.5 on Opus.
- **Steps 1 to 3:** text edits in about nine files, two tests and three suite runs per step:
  estimated 1.5M to 2.5M tokens, $3 to $5 on Opus 5.5 at list, about $6 to $9 on Fable
  (its week is used up until 2026-11-21 06:59 UTC).
- **Codex's plan lap 1:** estimated 0.5M to 1M tokens, about one point of Codex's week
  (group 12's plan lap: 497,799; group 3's two laps: 921,799).
- **On a project:** design 1 is estimated to have saved about $28 of project-a's $260 in build
  phases 1 and 2 at Fable 5.2 list, for 25 more clears (see "What was found"). Design 2
  adds a few lines per lap and per wave: chat text was 2% of project-a's output cost.

## Choices of this session inside the plan

1. A wave stop keeps its continue-or-stop question, followed by the clear: two answers
   where `wave` is in `stops`. Folding the question into the clear dialog would change the
   wave stop's recorded answer, which no one asked for.
2. The last wave does not get a second ending: it goes to "Finishing" as today.
3. The wave lines read only compact status and the briefs' frontmatter, so no script
   changes and group 8's plan is untouched.
4. The checker-note part of the lap line is a grep of the gate record's note lines, not a
   reading of the record (RULE-2).
5. The idle-compaction and auto-compact window settings are left at Claude Code's defaults:
   Q2 chose the clear over any compaction, and nothing asked for compaction to be turned off.
6. 9b's folder will be its own (`docs/supporting/hand-in-files/`), as each piece of work
   keeps its records.

## Not verified, and open

- Whether the session says the lines as written: project-a's next build shows it.
- The S1 estimate: the fresh-wave context (135k) and fresh-start cost ($2.30) are phase 3's
  medians; within-wave growth is taken as unchanged; the compactions' cost is not recorded.
- Idle compaction (200k of context and about an hour without a request) seems to have fired
  three times in project-a while the session waited on builders, once in a per-wave session at
  252k. Per-wave clears make it rarer, not impossible; its cost against re-caching the whole
  context after the hour is not measured. Whether it fires while a wave end waits for your
  clear is not known; "Yes, clear context" drops the context either way.
- The auto-compact route (project `autoCompactWindow` with a `SessionStart` hook) is
  documented, not probed, and set aside (Q2).
- Open for you, not in 9a: a fresh wave spends its $2.30 mostly re-reading the procedures
  (about 150,000 characters). Reading less at a wave start would cut the cost of every
  clear. 9b (hand-ins) or a later item could take it; say which, or leave it.

## Codex's plan lap 1

The request is `review/plan-lap-1-request.md`, beside this plan. It runs at your word after
Codex's reset (2026-11-21 10:22 UTC), behind the laps already queued, with the host file's
"Review lap" line.

## Review and approval state

- 2026-11-19: written in plan mode with answers Q1 to Q4. Approved by you for step 0.
- 2026-11-19: step 0 done. This plan and `review/plan-lap-1-request.md` are saved, not
  committed; the map's group 9 entry is updated. Codex's plan lap 1 is queued, not run.
  The planning session through step 0, measured: 57 requests on Opus 5.5, 10,671,259
  tokens, $6.22 at list (re-reads 10,303,829, $2.06; newly cached 266,037, $2.13; output
  101,393, $2.03), plus the docs agent's $0.59 on Sonnet 5.5.
