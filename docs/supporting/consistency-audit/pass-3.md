---
type: supporting
summary: Consistency audit pass 3 (2026-11-20) - every group on the map of open work set against passes 1, 1b and 2 - what is left in each, what the audit adds to it, and where groups or findings collide. Main collisions - group 10 would build on the start journal that pass 2 finds has never run (S32); group 6 decides whether the fallback and continuation machinery stays shared or moves to Codex (T1, T16-T19, S16-S20); group 8's plan caches a symlink check that could simply be deleted (S33). Proposes folding findings into 8, 9a, 9b, 13 and 18, a Cleanup group for the rest, and one charter sitting for every charter edit. Written by the building session; read-only.
---

# Consistency audit, pass 3: the groups against the findings

Asked by the owner on 2026-11-20: "do a pass 3 that then looks at what is left to do in our
groups and if we're doing anything redundant". Written by the session that ran the audit,
from the map (`~/.claude/plans/amc-open-work-map.md`) and the three reports beside this
file: `pass-1.md` (decisions since 2026-11-14), `pass-1b.md` (decisions of 2026-11-01 to
13), `pass-2-texts.md` (T1-T31) and `pass-2-scripts.md` (S1-S36).

## How much there is

- **Contradictions with the owner's decisions:** M1 (minor findings) in 22 places, charter
  included; four older ones, all in the charter or glossary while the procedures follow
  the owner (stages "once per project", RULE-11's checker reading the charter for a code
  change, RULE-8's collision wording, RULE-11's never-to-review clause removed on
  2026-11-15). Of about 130 decisions found, 90 are said correctly, 16 superseded, 8 not
  yet in any text (all on the map), 5 planned.
- **Contradictions between texts:** T1-T8. The one a Claude user meets: `/amc:settings`
  offers a review fallback the Claude edition does not have (T1).
- **Weight:** about 26% of the 115k characters a fresh build wave reads is never used by
  it; the BLOCKING/MINOR definition is written ten times and "deferral is not acceptance"
  about sixteen. In the scripts about 650 of 3,423 lines (19%) could go: about 470
  deleted, about 178 moved to the Codex edition.
- **Leftovers of removed features:** none in the texts beyond small ones; in the scripts
  the settlements and split-review branches (S10-S12) and the Claude half of
  `deliverable-resolve` (S15).

## Collisions to settle before more is built

1. **Group 10 against S32.** Group 10 makes "running the start again finish or undo it".
   The start journal, recovery and abandonment it would build on (about 170 lines) has
   never run outside tests: no project on this machine has a deliverable index. If a
   start becomes one commit (S32), nothing can be half-done, and group 10 has nothing
   left to do. Decide S32 first.
2. **Group 6 against T1, T16-T19 and S16-S20.** The audit would move the review fallback
   and the continuation machinery behind the Codex host, because the Claude edition uses
   neither. Group 6 is the plan that may give the Claude edition a kept reviewer and a
   same-vendor reviewer, which would use them. Moving them first and bringing them back
   later is wasted work; group 6's direction decides where they live.
3. **Group 8 against S33.** Group 8's plan (not built, Codex lap queued) caches the
   symlink check that runs on every read at a ref. S33 finds the check guards against
   something that has never happened and could be deleted, which removes the calls
   instead of caching them. S36 (the full status payload carries every finding's text;
   the page reads four fields) and S7 (`scope` never set) also belong to `status`.
   Revisit group 8's design before its lap runs.
4. **Groups 13 and 18 both edit RULE-13's list of when the user is asked** (S9's
   interrogation; M1's "refers back to the human"), and session.md restates that list
   differently (T24). One wording, one sitting.

## Group by group

| # | Group | Left to do | What the audit adds or changes |
|---|---|---|---|
| 4 | Readiness records | Codex's adaptation; lap 4 | Its code holds S10 (settlements branch), S12 (old triage fields), S22 and S35 (duplicated readers, the callback split). Clean up after lap 4, not before, so Codex reviews once. S11 waits on Codex's adaptation (it still calls `review_limit`, deleted by `1ccce183`). |
| 5 | One policy | Codex's adaptation | T28 (two edge rules it added, no incident named; check its plan's choices). The policy question's wording is M1's (group 18). |
| 6 | Reviewer kept, same-vendor, S5 | Everything; not planned | Decides collision 2. Pass 1's missing F16, F21/D1 and I3/F20 are its scope. |
| 7 | Lap rules S6, S7, S11 | Everything; not planned | F14 (S7) and the "no automatic reset" texts it would touch (pass 1, ambiguous). Easier after the consolidation in group 18. |
| 8 | `status` | Codex's plan lap; build | Collision 3: S33, S36, S7, S29. |
| 9a | Orchestrator context | Codex's plan lap; build | Add T4 (the wave-stop sentence and the dead "At a wave stop" bullet in "Approval"); settings.md's stops question says a phase "runs through", which is already untrue in this edition and more so after S1 (pass 1b); the C10 charter edit must also reword "Fable is used only when the settings say so" (pass 1). |
| 9b | Hand-ins | Plan | Add T30 (the scout gets the whole maintainer guide), T11 (the do-not-read rule misses the deliverable's own `supporting/`), and, if you want it here, the reading weight (splitting `stage-common.md` and `host-claude.md` by when they are used: about 20k characters off each build wave). |
| 10 | Interrupted start | Not planned | Collision 1: probably moot if S32 goes. |
| 11 | Launches and usage | Codex's implementation lap | S34 (usage by deliverable, about 55 lines in `amc_host.py`) sits in code it touched; clean up after its lap. |
| 12 | Away from the desk | Done | Nothing. |
| 13 | Plan stage S8, S9 | Not planned | Pass 1's missing F23 (S9). Collision 4. |
| 14 | Run boundaries | Not planned | Pass 1's missing D2 and the shared `/tmp` rule; decide whether the status line's write to `~/.claude/settings.json` counts as "outside the repo" (pass 1, ambiguous). |
| 15 | Small Claude items | Codex's implementation lap | Nothing. |
| 16 | Tidy | Not planned | Natural home for the Cleanup list below, with D5's "Accept all three", which is not recorded (pass 1). |
| 17 | Shell text | Not planned | Nothing. |
| 18 | Minor findings | Plan (owner starting it) | Consolidate first or as its first step: T22, T23, T25, T26 (the definition and the deferral text in one home each), T8 (whether a "scheduled" state exists), and pass 1's ambiguous places ("only the owner schedules", "never ask per minor finding", the templates' "recorded for later"). That cuts its 22 edits to a handful. Collision 4. |

## Cleanup list (no other group's work, low risk)

**Moved to `docs/BACKLOG.md` on 2026-11-20** as B20 to B29, and the charter sitting below
as B17. Kept here as the audit's record.

- Texts: T5 (glossary "reviewer"), T6 (schema's "one or two sentences"), T7 (writers and new
  glossary terms; uncertain), T10 (settings.md reads the legacy spec path), T12 (an agent
  line no agent emits), T13 (a feature described as missing that exists), T15 (a stale
  folder list), T20 (Codex-only terms the Claude session reads), T21, T27 (script
  tolerances in readiness.md), T29 (a rule the read-only reviewer cannot break), T31.
- Scripts: S1-S3, S6-S9, S13, S15, S23-S28, S30-S31; after group 4's lap: S10, S12, S22,
  S35; after Codex adapts: S11. S4 closes a bypass in `review` and needs fixture work.
- Records: D5's acceptance of the three overruled blockers (pass 1, missing).
- Larger, each needing your word: S32 (collision 1), S33 (collision 3), S34, S16-S21 and
  T1/T16-T19 (collision 2).

## One charter sitting

Every charter, addendum and glossary edit the audit and the plans have found, to be
worded together, in one sitting:

- RULE-31 (C10, 9a) with its next sentence.
- RULE-12, RULE-11 and RULE-13 (M1, group 18), RULE-13 again for S9 (group 13).
- RULE-11: the change checker does not read the charter (T3; pass 1b, v1.5 Q2/D4); the
  never-to-review clause after the send-back limit (pass 1b, removed 2026-11-15).
- RULE-8: the collision guard's wording (pass 1b).
- RULE-32's fallback sentence (T1) and RULE-3/RULE-12's continuation text (T19), after
  group 6.
- The addendum's RULE-28 "updated after every step" (T2), and its RULE-13/RULE-27
  sentence on waves (9a, suggested).
- Glossary rows: stage, intake, spec "once per project" (CU-4, T9), reviewer (T5), the
  minor-finding rows (M1), the legacy paths (T9).
- Version labels (T14).

## Cost of the audit

Four Opus agents: pass 1 $4.29, pass 1b $5.12, pass 2 texts $3.71, pass 2 scripts $5.07,
$18.19 in all at list. The session that ran it: $3.09 from the owner's question to the
start of pass 3, about $1 more for this file. About $22 in all, against $10 to $20
estimated before pass 3 was added.
