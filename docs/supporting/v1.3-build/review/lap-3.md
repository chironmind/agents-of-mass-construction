---
type: review
summary: Codex lap 3 on the v1.3 plan, scoped to the fix: ready, all 4 open findings resolved, nothing new.
lap: 3
verdict: ready
codex_session: 01a19fb1-48ba-7731-99e9-94ad94242da0
---

# Codex lap 3

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation plan for the AMC Claude Code plugin in this repository. The plan is <plan>. Change nothing.

What this plan must do: fix what demo run 2 showed, keeping v1.2's other behaviour (subagents per role, the usage gate, one command per phase, resume from committed records, the progress page): (1) the orchestrator session runs each stage itself instead of in background stage agents, and the user types /clear after intake, after the spec and at each stop; (2) the pre-review checker gate converges by mirroring RULE-12: blocking and minor notes, re-checks narrowed to the open notes plus the fix's diff, an "accept with the open notes recorded" option, and notes committed word for word; (3) the design step moves into intake; (4) project setup writes a project AGENTS.md and a CLAUDE.md pointing to it when missing; (5) the run 2 fixes in the plan's step 6.

A finding is BLOCKING only if it would change behaviour (break a run, lose a record, or leave a run 2 problem unfixed); anything else is MINOR (RULE-12). No prose style, formatting or line wrapping. Report at most 10 findings, most important first, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

This is lap 3. These findings were open after lap 2; `resolved` uses their numbers:
1. **L1-8** **BLOCKING** — `<plan>:128` — Attributing each session turn to the first following commit assigns a stage's post-commit progress update and `/clear` instruction to the next stage's first commit. Those turns initially appear as `session` and later change attribution merely because another stage runs. **Fix:** Attribute session turns using explicit stage boundaries tied to their session or command, with fixtures covering post-commit finishing turns across `/clear`. (Lap 2: NOT RESOLVED — the stage end was logged at lock release, before the final /clear message.)
2. **L2-1** **BLOCKING** — `<plan>:155` — The new gate passes based solely on open blocking notes and offers acceptance through Send-back, but the retained procedure also sends failed tests, checks and file-scope commands through that path (reference/stage-common.md:69-91). Without separating command failures from waivable checker notes, acceptance can advance failing or out-of-scope changes despite RULE-9. **Fix:** Require all deterministic gate commands to pass before review or merge, and restrict acceptance to checker notes.
3. **L2-2** **BLOCKING** — `<plan>:215` — Retaining a missing window until its reset while updating the snapshot's shared timestamp makes an old percentage appear freshly observed: scripts/amc_statusline.py:29-32 timestamps each save, and scripts/amc_check.py:1024-1044 checks only that shared timestamp. During the partial-window updates seen in run 2, this defeats the existing ten-minute freshness guard and can admit batches using an obsolete percentage. **Fix:** Preserve an observation timestamp per window and make read_windows enforce freshness against that timestamp without refreshing it when carrying a window forward.
4. **L2-3** **BLOCKING** — `<plan>:230` — The expanded closeout inputs include only the phase's gate records and main..phase commit bodies, excluding spec gate decisions and spec approval bodies already on main. The retained spec history supplies only subjects (reference/stages/merge.md:21-24), so phase 1 still loses those pre-phase decisions despite RULE-10. **Fix:** Include spec gate records and body-bearing spec commit history in phase 1's closeout writer and checker inputs.
Read only the files these findings name and the fix, which is the plan's lines 128-138, 163-169, 219-223, 237-242 and 272-275 (the plan is not in git, so these line ranges are the fix's diff); nothing else. In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence. Then report new problems in that fix, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — <plan>:131-138 replaces commit-based attribution with transcript stage markers, preserves attribution after lock release, and specifies finishing-turn fixtures across /clear.
2. **RESOLVED** — <plan>:167-169 restricts acceptance to checker notes and requires deterministic commands to pass before review or merge.
3. **RESOLVED** — <plan>:219-223 preserves each window's observation timestamp and requires read_windows to mark carried-forward readings unknown when stale.
4. **RESOLVED** — <plan>:237-242 includes spec gate records and body-bearing spec history on main in both phase 1 closeout roles' inputs.

### Findings

None.

**Verdict:** ready

## Open findings

None.
