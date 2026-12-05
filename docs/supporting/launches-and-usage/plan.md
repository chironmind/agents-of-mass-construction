---
type: plan
summary: Launches and usage (group 11 of the map of open work, Claude edition) - C1 puts role, model, effort and brief in every launch's label, and usage still finds the stage at its start; C2's usage gate uses the default until 10 launches of a role are measured, ignores a measurement spanning over 5 hours, and answers "fits k of n" so the largest batch that fits starts instead of a refusal. The budget command is the Claude edition's own; three shared procedure lines and one glossary row change; Codex adapts nothing.
status: approved
---

# Launches and usage (map group 11)

"You" is the maintainer. Steps 1 to 4 are approved and built (`ba4f3bd3` to `ba5f2a23`);
see "Review and approval state". The text below is the plan as approved.

## Context

project-a's run (2026-11-07 to 12) stalled or confused you in two ways that this group fixes:

- **C1 (F1):** "we need to be explicit about what the models are when we launch them".
  738 of project-a's 742 launches are labelled only `amc <stage>[ phase <N>]`; the other four
  are Explore agents labelled for the surveys they ran.
- **C2 (F7):** the gate refused a briefs stage of 26 writers at 4% of the five-hour
  window: "the gate's learnt estimate is 4% of the five-hour window per writer (104% over
  26)". The map adds that the same estimate misjudges Codex laps: in this repo
  `budget --codex-laps 1` said a lap "needs 39.5%" while a real lap moves Codex's week by
  about one point.

Outcome: every launch shows what runs on which model; the gate learns only from enough
launches, never from a days-long gap, and starts what fits instead of refusing it all.

## What the records showed

Measured 2026-11-19 on this machine: project-a's ledger
(`project-a/.git/amc-usage-log.jsonl`, 538 records, 2026-11-07 to 12), this
repo's (`.git/amc-usage-log.jsonl`, 25 records when measured, 2026-11-14 to 19; 26 since
step 0's own gate call), project-a's 742 subagent
`.meta.json` files, and this repo's Codex session files of 2026-11-18 and 19.

The gate today (`claude/scripts/amc_host.py:506`, `_estimate`) divides the moves of a
role's admitted batches (each from its record to the next record of any kind) by their
launches. One measured batch is enough for it, and a pair may span any time.

| What | Figure |
|---|---|
| The 26-writer refusal (record 34, 2026-11-07 14:39) | one writer pair before it: 1 launch, +4 points of the five-hour window → 4% each |
| A writer over project-a's whole ledger | five-hour 0.77% (222 launches); weekly 0.13% |
| Other roles, five-hour (weekly) | design writer 2.07 (0.27), checker 0.87 (0.10), builder 2.57 (0.38), scout 0.78 (0.0) |
| A Codex lap in project-a | 0.19% of the week (100 pairs; 81 moved 0: the readings are whole points) |
| A Codex lap here | admitted twice: 13→22 (3 h 28 min, +9) and 22→92 (59 h, +70): (9+70)/2 = 39.5%. All 22 Codex calls since were refused (one writer call was admitted). Their before/after pairs moved 0 or 1, and each lap's own Codex session moved 0 or 1 |
| Pair lengths in project-a | 537 consecutive pairs, 505 from an admitted record; median 1 to 7 minutes by role; longest 4 h 35 min; none over 5 h |
| Launch metadata | 738 of 742 `.meta.json` record `model` and `effort`; `description` is the label, verbatim |

**Replay of every record under this design.** project-a: record 34 becomes `ok` (26 writers);
record 528 (13 checkers at weekly 91%) becomes "fits 9 of 13" instead of a stop; every
other stop stays a stop. Here: the lap estimate goes from 39.5% to 1%, and every refusal
stays one. At 92% and above, 1% plus the 3% reserve reaches the 95% maximum; that is the
settings at work, not a misjudgement.

## Your answers, 2026-11-19

From the session's opening message, word for word:

> C2: the usage estimate (the default until about 10 launches, then the largest batch that fits). C2 refused a project-a stage of 26 writers. The map notes the same estimate misjudges Codex laps: `budget --codex-laps 1` says a lap "needs 39.5%" while a real lap moves Codex's week by about one point. Ground the design in measurements from this machine (the usage ledger, project-a's transcripts), not in what is usually true. Say whether C2 touches the shared `budget` command in common/; if it does, it can still be built now, with Codex's side as a handover note.

**A1**

- Question: "C2 for Codex laps. Now: a lap's learned cost is the move in Codex's week from
  its gate record to the next record, however far apart. Here one pair spanned 59 hours
  (22→92%), so a lap 'needs 39.5%'. With 'default until 10 laps' alone, a lap needs 1%
  until 10 are seen; after that this repo's figure would be about 8.7%, because the
  70-point pair stays in the average. Suggested: also ignore any pair longer than 5 hours,
  on every window. Pairs that long on the five-hour window already cross its reset and are
  ignored. In project-a, 0 of 529 pairs are that long (the longest is 4.6 h), so project-a's figures
  don't change. I recommend the 5-hour limit."
- Options: "10-launch default + 5h limit (Recommended)" — "Default until 10 launches of a
  role (or 10 laps), and a pair longer than 5 hours never counts. Fixes the 39.5% for
  good; no change to any project-a figure." | "10-launch default only" — "Your words as written.
  Fixes the 39.5% until 10 laps are seen; here it would then read about 8.7% per lap."
- Answer: "10-launch default + 5h limit (Recommended)".
- Correction, after the answer: the question's "0 of 529 pairs" was not a measured count.
  Measured: project-a's ledger has 537 consecutive pairs, 505 of them from an admitted record;
  none is over 5 hours and the longest is 4 h 35 min, as the question said.

## The design

### 1. C1: the label, `claude/reference/host-claude.md` → "Subagent"

Now (bullet 2):

> - It passes `description` exactly as the procedure gives it (`amc <stage>[ phase <N>]`, or
>   `amc intake`): token use is attributed by it (RULE-32). It passes `model` and `effort` as
>   the procedure gives them (RULE-31).

Proposed:

> - It passes `model` and `effort` as the procedure gives them (RULE-31), and `description`
>   as `<start>: <role> <model>/<effort>[ <brief>]`: `<start>` exactly as the procedure
>   gives it (`amc <stage>[ phase <N>]`, or `amc intake`); `<role>` the agent's (`writer`,
>   `checker`, `builder`, `scout`, `designer`); `<model>` and `<effort>` the values it
>   passes; `<brief>` the brief's `wave-<M>/<slug>` when the task is about one brief (its
>   writer, checker or builder, a fix's too), otherwise nothing. For example
>   `amc build phase 2: builder opus/high wave-3/parse-config`. Token use is attributed by
>   `<start>` (RULE-32).

Also: "Design" (line 287), "with the description `amc intake`" becomes "with the
description `amc intake: designer <model>/<effort>` ("Subagent")".

### 2. C1: one chat line per batch, the same "Subagent" section

A new bullet after the one above:

> - Before a batch of two or more, or one the usage gate cut to fewer (`fits`), say one
>   chat line: how many start, their role, model and effort, and what they work on (a
>   wave, or a document); after `fits`, also how many wait and which window held them.

### 3. C1: usage still finds the stage

- `claude/scripts/amc_host.py`: `STAGE_DESCRIPTION` becomes
  `amc (intake|spec|plan|briefs|build|merge)( phase \d+)?(?=:|\Z)`, applied with `match`,
  not `fullmatch`: a description counts for the stage it starts with when that start is
  followed by `:` or nothing. Old labels (all of project-a's) and new ones attribute, and so does
  a new label worded loosely after its colon, on purpose: a launch that fails to match
  loses its tokens to its parent's stage or "session". A description that does not start
  so falls back, as now, to its parent agent's stage, then "session". `stage_of` keeps
  `m.group(0)[len("amc "):]`.
- Shared, `common/reference/stage-common.md` → "Subagents", first bullet. Now: "with the
  description `amc <stage>[ phase <N>]` exactly (`amc intake` in intake): token use is
  attributed by it (RULE-32)". Proposed: "with a description that starts
  `amc <stage>[ phase <N>]` exactly (`amc intake` in intake), completed as that action
  says: token use is attributed by that start (RULE-32)". Codex's host already says only
  "The description includes stage and phase" (`codex/reference/host-codex.md:121`).
- `claude/demo/audit.py` reads stages through `claude_transcripts`, so it follows.

### 4. C2: what the gate learns, `_estimate`

Two constants beside `SNAPSHOT_MAX_AGE`, named for where they happened (RULE-20):

- `LEARN_AFTER = 10`: below 10 measured launches of the role (or 10 laps), summed over the
  pairs it counts, the default is used (`usage.default_spawn_pct` or `default_lap_pct`).
  Each window counts on its own, as its pairs do.
- `PAIR_MAX_SECONDS = 5 * 3600`: a pair whose next record comes more than 5 hours later
  is ignored, on every window. A record whose time cannot be read ends no pair.

Unchanged: the ratio of sums, the reset and fall rules, and per-role learning.

### 5. C2: the largest batch that fits, `cmd_budget`

- For each window read, the largest k ≤ n with `pct + est × k + reserve < max`; the batch
  gets the smallest k over the windows. Unknown windows are skipped, as now.
- k = n: `ok` or `unknown: …`, as now. k = 0: `stop: …`, exit 1, as now.
- 0 < k < n: `fits <k> of <n>: <window> <pct>% resets <time> (needs <est>% each +
  reserve <r>%, max <m>%)`, naming the window that held it, then `; unknown: …` if any
  window was unknown. Exit 0.
- The ledger record of a `fits` answer has `count: k` (what starts, so later estimates
  divide by the launches that ran), `asked: n`, `admitted: true`.
- `host-claude.md` → "Usage", the gate's bullet, lists the new answer and the two rules
  of design 4 in one sentence each.

### 6. C2: the shared procedures

- `common/reference/stage-common.md` → "Usage gate", a bullet after `ok`:
  "`fits <k> of <n>: …`: start k of them now; the other n − k are the next batch, gated
  again once these return. A `; unknown: …` part is told as `unknown` says."
- `common/reference/stages/briefs.md:16`: "Spawn them all in parallel, at once." becomes
  "Spawn them in parallel, as many at once as the usage gate admits (`stage-common.md` →
  "Usage gate")."
- `common/reference/stages/build.md:49`: "Spawn every ready brief's builder in parallel,
  at once." becomes "Spawn every ready brief's builder in parallel, as many at once as the
  usage gate admits (`stage-common.md` → "Usage gate")."

### 7. Glossary, *usage gate*: for your approval

As with groups 1, 4 and 5, the implementation applies exactly the approved text.

- Now: "The check before each batch of subagents or review laps that the batch fits
  within both providers' usage windows. A batch that would not fit is not started, and
  the run stops with its work saved. RULE-32."
- Proposed: "The check before each batch of subagents or review laps that the batch fits
  within both providers' usage windows. A batch that would not fit is not started: the
  part that fits may start, and the rest is checked as the next batch; when nothing fits,
  the run stops with its work saved. RULE-32."

### 8. Records

- `docs/supporting/claude-usage-feedback/changes.md`: C1 and C2 say what was built, and
  C2 the measurements above.
- `docs/supporting/launches-and-usage/codex-handover.md`: see "Codex's side".

## Rules and addenda

No charter rule or addendum changes. RULE-32's "a batch that would not fit is not
started" holds: what starts is the part that fits. RULE-31 and the addendum's RULE-32
sentence are untouched. One glossary row is yours to approve (design 7).

## Shared files, and Codex's side

- **The `budget` command is not shared.** The Claude edition's is in
  `claude/scripts/amc_host.py`, registered through the host hook; Codex's own is
  `codex/scripts/amc_usage.py budget`. C2's code is Claude-only.
- **Shared text:** `stage-common.md` (two bullets), `stages/briefs.md` and `stages/build.md`
  (one sentence each), and the glossary row. No common script or test changes.
- **Codex adapts nothing.** Its gate never answers `fits`, so the new bullet never
  applies to it; its host already dispatches "only up to the host's actual available
  concurrency, budgeting that batch's count", and its description "includes stage and
  phase". No Codex test names these texts (searched). The handover note says so, and
  offers the `fits` answer and the two learning rules for its own plan, if it wants them.
- **Landing:** as "Verification" says, the branch merges only when all three suites pass.

## Files

| Step | File | Change |
|---|---|---|
| 1 | `claude/scripts/amc_host.py` | designs 4 and 5 |
| 1 | `claude/tests/test_usage.py` | tests below |
| 2 | `common/reference/stage-common.md`, `stages/briefs.md`, `stages/build.md` | design 6 |
| 2 | `claude/reference/host-claude.md` | "Usage" (design 5) |
| 3 | `claude/scripts/amc_host.py`, `claude/tests/test_usage.py` | design 3, the pattern |
| 3 | `common/reference/stage-common.md`, `claude/reference/host-claude.md` | designs 1 to 3 |
| 4 | `common/GLOSSARY.md` | design 7, as approved |
| 4 | `changes.md`, `codex-handover.md`, `review/implementation-lap-1-request.md` | design 8 |

Tests, in `claude/tests/test_usage.py`:

- `test_stop_when_the_batch_does_not_fit` becomes the `fits` test: at five-hour 85%, 3
  writers → exit 0, `fits 2 of 3: claude_five_hour 85% …`, record `count` 2, `asked` 3;
  at 88%, 3 writers → `stop:`, exit 1.
- `test_estimate_is_a_ratio_of_sums_and_ignores_resets` gets 10 or more launches and
  distinct times, a pair over 5 hours (ignored), and a role under 10 (the default).
- project-a's case: one writer pair of +4, then 26 writers at 4% → `ok`.
- This repo's case: the two lap pairs above, then `--codex-laps 1` at 50% → `ok`, and at
  92% the stop says "needs 1%".
- Attribution: `amc build phase 1: builder opus/high wave-1/x` counts as `build phase 1`;
  `amc build phase 1` still does; `amc build: anything` counts as `build`; `amc buildx`
  and `amc build phase 1` with a trailing newline do not, and take their parent's stage,
  or "session" without one.

## Verification

- Suites, each run with `TMPDIR` under `~/Projects/amc-probes/` (deleted after). Measured
  at `060c59e2` on 2026-11-19: common 148 and Claude 97 pass; Codex's runs 290 with 58
  failing (2 failures, 56 errors), listed by name in `review/plan-lap-1-triage.md`, until
  Codex adapts to groups 4 and 5. After each step: common and Claude pass with the new
  tests, and Codex's fails those same 58 by name and no other.
- **Landing.** A `common/` change lands only when every suite passes (RULE-37). This
  branch therefore merges only when all three pass, which waits on Codex's adaptation to
  groups 4 and 5 from their handover notes; this group adds nothing to that wait, and any
  new Codex failure would go to Codex in this group's handover note. Nothing is merged or
  pushed by this plan. `common/tests/test_common_layer.py` holds the shared text
  to its rules: no host-only step or model alias (the `opus` example is in the host file
  only), and every `→ "Usage gate"` resolves to that heading. No test pins the wording
  this plan changes (searched in all three suites).
- The replay above, re-run against the new `_estimate` by import (read-only): project-a's
  records 34 and 528 as stated, nothing else changed; this repo's lap estimate 1%.
- `budget --codex-laps 1` in this repo prints a stop with "needs 1%" (the call adds a
  ledger record, as every call does).
- One probe launch from the implementation session, on Haiku, with the label
  `amc build phase 1: builder haiku/low wave-1/probe`: its `.meta.json` records it
  verbatim, and `usage --root .` (this repo) attributes it to `build phase 1`. About $0.05.
- First real use: project-a's next briefs or build stage.

## Steps, one commit each, made only when you ask

0. Save this plan as `docs/supporting/launches-and-usage/plan.md` and the request as
   `review/plan-lap-1-request.md`. Run Codex's plan lap 1 (see "Cost"), with outputs in
   `~/Projects/amc-probes/launches-lap/` (deleted after), the reply saved as
   `review/plan-lap-1.md`. Triage it; fix minor findings or record them; bring you any
   blocker. Stop.
1. C2's code: designs 4 and 5 in `amc_host.py`, with tests.
2. C2's text: design 6 and `host-claude.md` → "Usage".
3. C1: designs 1 to 3, with the attribution test and the probe launch.
4. The glossary row as you approve it, `changes.md`, the handover note, and the request
   for Codex's implementation lap. That lap runs at your word.

## Cost

- **This planning session, step 0 included:** estimated at $5 to $8 by the end of step 0
  (after a first reading of $2.55 at its 30th call). Measured through its 107th call:
  23,283,769 tokens, $8.92 at list price (Opus 5.5 per million: cache read $0.20, 1-hour
  cache write $8, output $20; from the `claude-api` reference of Claude Code 2.1.327, the
  write rate by the multiplier it gives for Fable 5.2). Re-reads 22,903,045 (98.4%), $4.58
  (51%); newly cached 272,478 (1.2%), $2.18 (24%); output 108,032 (0.5%), $2.16 (24%);
  uncached input 214. Above the estimate: lap 1's triage (the stale cache and the suites)
  and lap 2 added about 45 calls on a context near 220,000 tokens. No subagent ran. The
  last few calls (records, clean-up) are not in the figure.
- **Codex's plan laps:** estimated 0.5M to 1.3M tokens for one lap. Lap 1: 845,474
  (834,497 input, 742,272 of it cached; 10,977 output), 4 min 33 s, its week at 97%
  before and after. Lap 2: 479,967 (474,711 input, 386,944 cached; 5,256 output), 2 min
  34 s, its week 97% to 98% (resets 2026-11-21 10:22 UTC).
- **Steps 1 to 4:** one fresh session on Opus: code, tests, text, three suite runs and the
  probe; estimated 3M to 5M tokens, $4 to $8.
- **Codex's implementation lap:** about 1M to 1.3M tokens.

## Choices of this session inside the plan

1. "About 10 launches" is exactly 10, counted as launches (the `count` of each measured
   pair), per role and per window, and is a constant, not a setting.
2. The one default per kind stays as it is. Measured, it fits a writer or checker on the
   five-hour window, is a third of a builder's, and is about six times a writer's weekly
   cost; but in the replay it changed no decision, so nothing is changed (RULE-20).
3. The label's role is the agent's (`writer`), not the setting's (`design_writer`): the
   model shows which one runs. `<brief>` only where the task is about one brief.
4. The batch line is said for batches of two or more and after any `fits`, not for each
   single launch, whose label already says it all.
5. `fits` exits 0: work goes on. `stop:`'s text is unchanged.
6. No subagent was used for the design: Codex's lap is the independent check.

## Not verified, and open

- Whether the orchestrator passes the longer label as given: the Agent tool asks for "a
  short (3-5 word) description". The probe shows only that the label is recorded; project-a's
  next stage shows whether it is passed.
- How the phone and a narrow terminal show the longer label.
- The default's fit on the weekly windows (choice 2): watched, not changed.
- Codex laps in this repo still stop at 92% and above under your settings (95% maximum,
  3% reserve): the plugin's own laps run at your word, as before.

## Review and approval state

- 2026-11-19: written in plan mode with answer A1, on Opus 5.5. Step 0 approved with the
  plan.
- 2026-11-19: Codex's plan lap 1 (`review/plan-lap-1.md`): **ready with edits**, one
  blocking finding (the plan did not say the branch lands only when all three suites
  pass) and two minor ones (the label pattern's reach; three counts). All three fixed in
  this text, L1-2's remedy only in part (`review/plan-lap-1-triage.md`). 845,474 Codex
  tokens, 4 min 33 s; its week stayed at 97%. Lap 2 reviews the fix (RULE-12).
- 2026-11-19: Codex's plan lap 2 (`review/plan-lap-2.md`): **ready**. Lap 1's three
  findings resolved; no new finding. 479,967 Codex tokens, 2 min 34 s; its week went from
  97% to 98%.
- Step 0 done. Saved, not committed: this plan, two requests, two lap records and lap 1's
  triage. The probe folder `~/Projects/amc-probes/launches-lap/` is deleted. Steps 1 to 4
  and the glossary wording (design 7) wait for your approval.
- 2026-11-19: asked "1. Approve steps 1 to 4, and this glossary wording for the *usage
  gate* row" (design 7's proposed text, quoted in full) and "2. Commit step 0's records?",
  you answered: "1. Approved 2. Commit, and yes, let's build in a new session". Steps 1 to
  4 and design 7's wording are approved; the wording is applied exactly. Step 0's records
  committed at that word. Steps 1 to 4 are built in a fresh session.
- 2026-11-19: steps 1 to 4 built on Opus 5.5, one commit each (`ba4f3bd3`, `b6a99ff4`,
  `9f37c777`, then the commit adding the handover note), committed at your word. After each
  step common and Claude passed and Codex's suite failed the same 58 by name. The replay,
  the `budget` check and the probe gave what "Verification" expects (`changes.md`, C1 and
  C2). Codex's implementation lap 1 (`review/implementation-lap-1-request.md`) runs at your
  word.
