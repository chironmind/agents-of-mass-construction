# AMC for Claude Code

AMC is spec-driven development with an audit trail: Claude Code orchestrates and builds through
subagents, Codex reviews, and every decision stays in committed markdown.

Install:

```
/plugin install amc --marketplace chironmind/agents-of-mass-construction
```

Or in two steps: `/plugin marketplace add chironmind/agents-of-mass-construction`, then `/plugin install amc@amc`.

Commands:

- `/amc:intake` interviews you and records every question and answer; run it first, and again for the next deliverable.
- `/amc:spec` drafts the spec and glossary, has Codex review them, and gets your approval; also the route back for a change of goals or phases.
- `/amc:plan` starts the next phase: its branch and its plan in waves of briefs, reviewed by Codex.
- `/amc:briefs` writes one brief per row of the approved plan and has Codex review them as a set.
- `/amc:build` runs the approved briefs wave by wave in worktrees, then gates, reviews and merges each change into the phase branch.
- `/amc:merge` writes the phase's closeout, runs the project's checks and merges the phase into main.
- `/amc:pbbm` runs plan, briefs, build and merge in order, pausing at the stops the settings name.
- `/amc:settings` changes the project's settings away from the defaults; optional.

Licence: MIT, file `LICENSE`.
