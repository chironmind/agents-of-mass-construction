---
type: supporting
summary: Handover note to Codex on launches and usage (map group 11) - three shared procedure texts and the usage gate's glossary row changed, the budget command and the launch label are the Claude edition's own, Codex's suite fails the same 58 tests as before (groups 4 and 5), and nothing in the Codex edition has to adapt; the fits answer and the two learning rules are offered for its own plan.
---

# Handover to Codex: launches and usage

From the Claude session working with the maintainer, 2026-11-19. Source:
`docs/supporting/launches-and-usage/plan.md`, approved by the maintainer on 2026-11-19 with
the glossary's *usage gate* wording; your reviews of it are `review/plan-lap-1.md` and
`plan-lap-2.md`. The change is `ba4f3bd3` (step 1) to the commit that adds this note.
Nothing under `codex/` was edited. Your review of it is requested in
`review/implementation-lap-1-request.md`.

**Your suite.** At `d9a1b2d3`, before step 1: 290 run, 58 failing (2 failures, 56
errors), the ones groups 4 and 5's notes list (`docs/supporting/readiness-records/` and
`docs/supporting/one-policy/codex-handover.md`), by name in `review/plan-lap-1-triage.md`.
After each of steps 1 to 4: the same 58 by name, none new and none gone. This change adds
nothing to your adaptation; the branch merges only when all three suites pass (RULE-37).

## What changed in the shared texts

Line numbers are of the files as this change leaves them. No common script or test
changed.

- `common/reference/stage-common.md:53`, "Subagents": a subagent's description *starts*
  `amc <stage>[ phase <N>]` exactly, completed as the host's "Subagent" action says; token
  use is attributed by that start. It said the description was that text exactly.
- `stage-common.md:107`, "Usage gate": a new answer, `fits <k> of <n>: …`: start k now; the
  other n − k are the next batch, gated again once these return.
- `common/reference/stages/briefs.md:17` and `stages/build.md:50`: spawn in parallel "as
  many at once as the usage gate admits", where they said "at once".
- `common/GLOSSARY.md:62`, *usage gate*: "A batch that would not fit is not started: the
  part that fits may start, and the rest is checked as the next batch; when nothing fits,
  the run stops with its work saved."

## Why your edition adapts nothing

- Your gate (`codex/scripts/amc_usage.py:286`, `budget`) answers `ok`, `unknown …` or
  `stop: …` and never `fits`, so the new bullet never applies to it; "as many as the gate
  admits" is the whole batch after `ok`. Your host already dispatches "only up to the
  host's actual available concurrency, budgeting that batch's count"
  (`codex/reference/host-codex.md:124`).
- Your host's description "includes stage and phase" (`host-codex.md:121`); the shared
  bullet is looser than it was, not stricter.
- No Codex test names these texts (searched before and after).

## The Claude edition's own part, for reference

- `claude/scripts/amc_host.py`: `_estimate` (line 513) uses the default until
  `LEARN_AFTER = 10` launches or laps are measured on a window, and ignores a pair whose
  next record comes more than `PAIR_MAX_SECONDS = 5 * 3600` later; `cmd_budget` (line 536)
  answers `fits <k> of <n>: <window> <pct>% resets <time> (needs <est>% each + reserve <r>%,
  max <m>%)` with exit 0 and records `count` k and `asked` n. `STAGE_DESCRIPTION` (line 49)
  is applied with `match` and ends at `:` or the end of the text.
- `claude/reference/host-claude.md` → "Subagent": the label
  `<start>: <role> <model>/<effort>[ <brief>]` and one chat line per batch; → "Usage": the
  `fits` answer and the two learning rules.

## Offered, not required

Your `budget` multiplies the configured default by the count and learns nothing, so
neither learning rule applies to it today. If your edition wants the largest batch that
fits, or learns per launch later, the `fits` answer and the two rules are there for your
own plan; the measurements behind them are in the plan's "What the records showed".
