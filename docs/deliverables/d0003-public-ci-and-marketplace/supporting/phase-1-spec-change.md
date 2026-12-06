---
type: log
summary: Phase 1's proposed changes to approved documents, applied only on approval.
---

# Phase 1 spec changes

## Change 1

- Document: `docs/GLOSSARY.md`
- Section: `# amc glossary`, the table row **window meters**
- Why: phase 1 (`docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md` → `### Rows`, row 2) leaves the progress page one meter, Codex's weekly window; Claude's windows are not read (spec → `## Decisions` → `### Run boundaries`).
- Current text:

| **window meters** | The progress page's three usage meters: Claude's 5-hour and weekly windows, and Codex's weekly window (d0001 intake Q11). |

- Proposed text:

| **window meters** | The progress page's usage meters: Codex's weekly window only, from d0003's phase agent-rules (d0003 intake Q9); before it, also Claude's 5-hour and weekly windows (d0001 intake Q11). |

## Change 2

- Document: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md`
- Section: `## Constraints`, the bullet that starts "The run boundary, over what AMC's agents"
- Why: the designer writes the files it authors, reads and publishes with the Artifact tool in Claude Code's scratchpad under `/tmp` (`claude/agents/amc-designer.md` → "All tasks"; `claude/reference/host-claude.md` → "Scratch"). Saving elsewhere asks the user, whom the designer cannot ask (`claude/agents/amc-designer.md` → "save", step 3); a project cannot move the scratchpad (`claude/AGENTS.md` → "Verified tool facts", "`CLAUDE_CODE_TMPDIR`'s scopes"). Whether the tool reads into and publishes from a folder in the project without a prompt is not probed: the plan's writer has no Artifact tool. Claude Code's docs say a publish from a project file raises no extra prompt; they say nothing of where `read` saves without asking (plan → `### Lookups`). So no row of phase 1 can move these files (`docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md` → `### Open`). This narrows the owner's intake decision (Q8, Q9) that the scratchpad is inside the run boundary, so the plan's approval question names it as a reversal of part of that decision: the owner's later decision (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261205T223805Z-spec-candidate-c1-run-boundary-scope.md`) excludes only Claude Code's and Codex's own files, and the designer is an AMC agent. The spec's `## Goals` bullet ("stays inside its project and out of `/tmp`, test runs included (B16)") keeps its wording, since these changes touch no goal, and is read with this exception.
- Current text:

  - The run boundary, over what AMC's agents, scripts and tests write, not Claude Code's or
    Codex's own files (`## Decisions` → `### Run boundaries`): nothing written outside the
    project, setup included; nothing under `/tmp`, Claude Code's scratchpad included (intake Q8,
    Q9).

- Proposed text:

  - The run boundary, over what AMC's agents, scripts and tests write, not Claude Code's or
    Codex's own files (`## Decisions` → `### Run boundaries`): nothing written outside the
    project, setup included; nothing under `/tmp`, Claude Code's scratchpad included (intake Q8,
    Q9), but the designer's Artifact files in that scratchpad (`### Run boundaries`).

## Change 3

- Document: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md`
- Section: `## Decisions` → `### Run boundaries`, the bullet that starts "The run boundary covers only"
- Why: as Change 2.
- Current text:

  - The run boundary covers only what AMC's agents, scripts and tests write. Claude Code's and
    Codex's own files are outside it: Claude Code's transcripts, Codex's session files and
    Codex's `/tmp` use (owner's decision after intake:
    `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261205T223805Z-spec-candidate-c1-run-boundary-scope.md`).

- Proposed text:

  - The run boundary covers only what AMC's agents, scripts and tests write. Claude Code's and
    Codex's own files are outside it: Claude Code's transcripts, Codex's session files and
    Codex's `/tmp` use (owner's decision after intake:
    `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261205T223805Z-spec-candidate-c1-run-boundary-scope.md`).
    One exception inside it: the designer writes the files it authors, reads and publishes with
    the Artifact tool in Claude Code's scratchpad under `/tmp`, since that tool reads into and
    publishes from that folder without asking the user, and a project cannot move it (phase
    agent-rules' plan → `### Open`).
