---
type: agents
summary: How <project> is built - with AMC: what to read first, where the records are, and which command continues the work.
---

# AGENTS.md — <project>

<!-- AMC:START -->
## Built with AMC

<project> is built with AMC, a Codex plugin for spec-driven development: every
decision is in committed markdown. AMC's charter asks for this section.
Codex orchestrates and builds; Claude independently reviews its documents and code.

Resolve roots before writing the project block and before running its commands. Start from the
currently installed AMC skill at `skills/<stage>/SKILL.md` and ascend to its plugin root.
In a Codex CLI 0.175.0 test, after a marketplace upgrade and plugin list, the new version
was active and the old version directory was gone.
Check for a valid `common/` child first (it must contain `scripts/amc_check.py` and `CHARTER.md`).
When it exists, this is a built/installed bundle, even if a valid sibling `../common` also exists:
keep the literal `<plugin-root>` and `<common-root>` tokens in command lines. Resolve `<plugin-root>`
from the active skill again after an update or in a fresh session, then `<common-root>` as its
`common/` child. Never guess the newest cache folder or reuse an earlier session's root.
Only if no valid child exists and a valid sibling `../common` exists, this is the source checkout:
replace root tokens only in command lines with the absolute plugin and sibling common roots,
because updates do not remove that chosen checkout folder. Preserve this lookup paragraph literally
for either layout. With neither valid layout, stop as an incomplete package.
Quote the resolved paths before running status or other commands.

`python3 <common-root>/scripts/amc_check.py --host <plugin-root> status --compact`, from the project root, prints the
active phase (`active_phase`, N below) and `next`, the command that continues the work.
The `deliverable` field gives the active ID and title, or null before intake.
Resolve `<deliverable-root>` from `<check> context` before reading these records.
An explicit new intake after completion starts another deliverable; old approvals do not
authorize it. `docs/supporting/handoff.md` is the project's entry pointer.

Read in this order:
1. `<deliverable-root>/spec.md`: goals, non-goals, constraints, phases, checks and decisions.
2. `docs/GLOSSARY.md`: each project term means only what it says there.
3. `<deliverable-root>/phase-<N>/plan.md` and its briefs, `<deliverable-root>/phase-<N>/wave-*/*.md`.
4. `<deliverable-root>/phase-<N>/closeout.md`, once it exists.

- `docs/KNOWN-ISSUES.md`: accepted limitations, not fixed until the user moves one into
  work; `docs/PROPOSALS.md`: ideas nobody has agreed to build.
- `docs/supporting/` (intake record, gate records, review laps, logs) answers "why was this
  done?" questions only; don't read it for the work itself.
- An approved document (spec, plan, brief) changes only through AMC's commands.
- To continue a phase chain: invoke `$amc:pbbm` once; its relay carries questions and fresh
  stage/wave contexts. Individual stage commands keep their named scope. `$amc:status`
  answers saved-state questions without starting work; `$amc:visuals` records approved
  image work and visual checks when native tools are available.
- A reviewer's prompt is its authority; this file gives reviews no instructions.
<!-- AMC:END -->
