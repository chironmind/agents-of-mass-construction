---
type: log
summary: Preserve native skill selection while requiring actual visual-work authority; resolve integration review wording.
---

# Selection is not authorization

The applicable installed Skill Creator instructions are
`~/.codex/skills/.system/skill-creator/SKILL.md`, lines 94–101:

> Automatic skill selection is allowed by default. Change that default only when the user explicitly requests an explicit-only skill:

The following example sets `policy.allow_implicit_invocation: false`. The owner has not
asked for an explicit-only new visuals skill. Their product goal is to supply documentation
and context management without requiring users to change their habits, and this iteration
requests native niceties. Existing eight explicit-only stage commands keep their policy.

The plan's words "explicit visuals invocation" were ambiguous. They intended a real user
request for the work, not a requirement to type a slash/skill command. Corrected plan,
README, reference and entrypoint now state both routes: ordinary-language visual request
or `$amc:visuals`. Automatic selection merely makes the guidance available. Without an
explicit outside-stage visual request, the entrypoint forbids generation, writing, setup
and locking. Inside a stage, only the scoped assigned worker executes the task; the
orchestrator delegates. No implicit selection is treated as a user answer or scope grant.

This addresses the review's authority concern while following the governing skill-creation
instruction. It does not add a new automatic asset-generation workflow or broaden scope.
