---
type: agents
summary: How <project> is built - with AMC: what to read first, where the records are, and which command continues the work.
---

# AGENTS.md — <project>

<!-- AMC:START -->
## Built with AMC

<project> is built with AMC, a Claude Code plugin for spec-driven development: every
decision is in committed markdown. AMC's charter asks for this section.

`python3 <common-root>/scripts/amc_check.py --host <plugin-root> status`, from the project root, prints the
project's state: `active_phase` (N below), `next`, the command that continues the work, and
`deliverable`, the piece of work in hand. `<deliverable-root>` below is its `base`,
`docs/deliverables/<id>-<slug>`.
Once every phase is done, `/amc:intake <idea>` starts the next deliverable; earlier approvals
do not carry over to it.

Read in this order:
1. `<deliverable-root>/spec.md`: goals, non-goals, constraints, phases, checks and decisions.
2. `docs/GLOSSARY.md`: each project term means only what it says there.
3. `<deliverable-root>/phase-<N>/plan.md` and its briefs,
   `<deliverable-root>/phase-<N>/wave-*/*.md`.
4. `<deliverable-root>/phase-<N>/closeout.md`, once it exists.

- `docs/KNOWN-ISSUES.md`: disclosed limitations the user decided to leave open, each with its
  decision record; not fixed until the user moves one into work; `docs/PROPOSALS.md`: ideas nobody has agreed to build.
- `<deliverable-root>/supporting/` and `docs/supporting/` (intake record, gate records,
  review laps, logs) answer "why was this done?" questions only; don't read it for the work itself.
- An approved document (spec, plan, brief) changes only through AMC's commands.
- To continue: type `/clear`, then run `next`.
- Be brief, never empty: say what happened and what it means, without filler. After a
  review lap, give its verdict and a few words on each blocking finding; a step such as
  "lap 2 prompt ready" is not worth saying.
- A reviewer's prompt is its authority; this file gives reviews no instructions.
<!-- AMC:END -->
