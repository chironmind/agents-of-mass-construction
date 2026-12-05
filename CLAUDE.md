---
type: claude
summary: Claude Code pointer for the AMC repo - read AGENTS.md, claude/AGENTS.md and common/CHARTER.md; Claude-specific notes only.
---

# CLAUDE.md — AMC

Read `AGENTS.md` first, then `claude/AGENTS.md` (the Claude edition), `common/CHARTER.md`
(the authority) and `common/GLOSSARY.md`. This file adds only what is specific to Claude Code.

- Never edit `codex/`: it is the Codex edition's area. `.claude/settings.json` denies Edit and
  Write there; Bash is not covered, so never write there through it either.
- Open work is `docs/BACKLOG.md` (`python3 tools/backlog.py list`). Take it by priority.
  Run `check` after any backlog edit (`AGENTS.md` → "Backlog").
- A change to the plugin is a deliverable (`AGENTS.md` → "How changes are made"); work done by hand that is not trivial is planned in plan mode.
- Ask the maintainer with AskUserQuestion when something is ambiguous; never guess. When a
  choice involves a reviewer's finding, state briefly what happens now, what is suggested,
  and what you recommend.
- During
  a run, agents never write to the plugin's folder, which for a run here is
  `~/Projects/amc-release`; AMC problems go to the project's
  `docs/supporting/amc-notes.md`, which becomes backlog entries when read.
- A trial points the user's status line at this checkout until the next run from the release.
- The progress page uses the Artifact and ArtifactData tools. Load
  `ArtifactData` with ToolSearch when it is deferred.

## Built with AMC

- Read `AGENTS.md` first: it says how amc is built, and is written for every agent
  (AMC's own rule that the repo says how it is built).
- Load AMC from the project root with `claude --plugin-dir ~/Projects/amc-release/claude`; its commands are
  `/amc:<command>`.
