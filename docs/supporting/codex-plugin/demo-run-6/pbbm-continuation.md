---
type: log
summary: Codex pbbm incorrectly stops after one guided stage and requires manual reinvocation; maintainer expects one continuous phase chain.
phase: 1
status: source fix reviewed ready; installed run-6 package unchanged
---

# PBBM continuation defect

Maintainer feedback, verbatim:

> why do I need to rerun amc:pbbm after the plan has run, the point of pbbm is to one shot, rerunning things makes no sense

## Verified cause

The Codex port incorrectly exposed its single-stage guided execution behavior through
the multi-stage `pbbm` entry point. This is an implementation mismatch with the intended
command, not a request for the maintainer to change habits or run setup commands manually.

Verified against both source and installed Codex 0.1.1:

- `skills/pbbm/SKILL.md` expressly says to run exactly one stage in guided chat, stop
  for a new session, and give the user a separate `amc_run.py` terminal command for
  automatic transitions.
- `codex-defaults.json` defaults to `mode: guided`; project-t's sidecar only overrides
  `exclude_archives`, so it inherits guided mode.
- `reference/session.md` tells ordinary chat to hand back `$amc:pbbm` after a phase
  stage instead of arranging the next fresh stage itself.
- `scripts/amc_run.py` already creates a fresh native thread per stage, but returns
  after a successful stage when no valid one-shot grant is active.
- The current one-shot route requires a separate terminal `amc_manage.py authorize`
  followed by the controller. The pbbm skill does not integrate that route; authorize
  also deliberately rejects an active agent/stage session. Do not bypass that guard
  by removing environment variables or feeding an invented approval into a terminal.

Live evidence, read without modifying project-t: plan approval is `11406d3`, followed
by handoff `92a2776`. `docs/supporting/handoff.md` says planning is complete, mode
guided, and instructs the user to open a new session and invoke `$amc:pbbm` for briefs.
The approved plan is preserved; the unnecessary manual stage handoff is the defect.

The original Claude pbbm skill describes a single invocation whose approval/clear
flow carries on. The Codex port must preserve that user-facing chain while using its
own actual fresh-context mechanism.

## Required correction

1. A single pbbm invocation must drive plan, briefs, build and merge within the user's
   authorized phase scope, resuming existing committed work rather than repeating it.
2. Keep chain continuation separate from approval stops. In a guided chain, answer a
   configured approval and continue the same invocation. In the agreed one-shot mode,
   obtain spec approval first, then proceed within the recorded authority without
   routine stage stops. Real scope decisions, blockers and host permissions remain.
3. Route pbbm into the fresh-thread controller from the normal user entry point, with
   supported question/permission delivery. Do not make the user invoke another stage
   command, operate a separate terminal, or manage internal context handoffs. Do not
   claim the same growing chat was cleared or start nested controllers in stage workers.
4. Preserve the spec/phase/merge bounds of actual recorded authority. Design an explicit
   supported path to record the real invocation/answer; do not infer consent or weaken
   permission controls merely to make the existing terminal command run.
5. Keep explicitly requested single-stage commands single-stage. On an actual stop,
   preserve committed checkpoints and decisions; resume without repeating unchanged
   gates, reviews, or approved work.

This needs an entry-point/controller/authorization integration fix and review of the
Codex RULE-27 continuation wording. It is separate from the already-reviewed minor-fix
review policy and approval presentation; those changes do not solve this defect.

## Validation required before claiming fixed

Demonstrate one pbbm invocation advancing through multiple fresh stage threads with no
manual reinvocation; a guided approval resuming the same chain; one-shot respecting its
recorded scope; and interruption/resume reusing the approved plan and saved review work.
Retain failures and verify real question/permission delivery. Review the implementation
with Claude Opus 5.5 / xhigh before delivery. Use isolated fixtures, not the running demo.

The initial investigation only recorded the defect. The maintainer then asked why it
was not being fixed, authorizing the implementation completed in
[PBBM continuation result](../pbbm-continuation/result.md). The source now routes PBBM
through its chat adapter and continuous fresh-thread controller. All 162 tests pass;
Claude Opus 5.5/xhigh returned READY. Installed cache, project-t settings, approval grants
and live stages remain unchanged. A refreshed-package demo and the pending actual
user-reply probe remain separate qualification work.
