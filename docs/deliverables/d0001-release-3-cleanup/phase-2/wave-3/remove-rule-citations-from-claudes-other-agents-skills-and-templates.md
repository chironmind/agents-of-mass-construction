---
type: brief
summary: Remove every RULE-<n> citation from Claude's builder, designer, scout and writer agents, its eight skills, claude/PROPOSALS.md and three templates, rewording inline mentions into words; no test pins an id here.
phase: 2
wave: 3
model: sonnet
effort: medium
depends_on: [wave-2/write-the-lean-charter-and-its-claude-addendum]
files: [claude/agents/amc-builder.md, claude/agents/amc-designer.md, claude/agents/amc-scout.md, claude/agents/amc-writer.md, claude/PROPOSALS.md, claude/skills/briefs/SKILL.md, claude/skills/build/SKILL.md, claude/skills/intake/SKILL.md, claude/skills/merge/SKILL.md, claude/skills/pbbm/SKILL.md, claude/skills/plan/SKILL.md, claude/skills/settings/SKILL.md, claude/skills/spec/SKILL.md, claude/templates/progress.html, claude/templates/project-agents.md, claude/templates/project-claude.md]
test: "rc=0; mkdir -p ~/Projects/amc-probes/b9 && { TMPDIR=~/Projects/amc-probes/b9 python3 -m unittest discover -s claude/tests && TMPDIR=~/Projects/amc-probes/b9 python3 -m unittest discover -s common/tests && TMPDIR=~/Projects/amc-probes/b9 python3 -m unittest discover -s codex/tests; } || rc=1; rm -rf ~/Projects/amc-probes/b9; [ $rc -eq 0 ] && ! git grep -nE 'RULE-[0-9]+' -- claude/agents/amc-builder.md claude/agents/amc-designer.md claude/agents/amc-scout.md claude/agents/amc-writer.md claude/PROPOSALS.md 'claude/skills/*' claude/templates/progress.html claude/templates/project-agents.md claude/templates/project-claude.md"
status: merged
---

# Remove rule citations from Claude's other agents, skills and templates

## Task

In the 16 files of `files`, remove every `RULE-<n>` id: a heading or parenthesised list goes whole; an inline mention becomes words. No other change.

## Context

- Why: the charter is renumbered from 1 and ids are no longer cited (`docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions`, "Rule ids"). The plan's note for briefs 6 to 10 applies: "ids go, inline mentions into words, comments, docstrings and help included" (`docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md` → `### Notes for the brief writers`).
- Brief 8 edits `claude/agents/amc-checker.md`, `claude/reference/host-claude.md` and `claude/tests/test_host_layer.py`; brief 10 `claude/scripts` and its tests. Do not touch them. Your worktree lacks their edits.
- The old-to-new rule mapping: you need none to remove an id. Where a line means a rule, say what it requires in words; if you must check what a rule says, read the approved lean `common/CHARTER.md` and `claude/CHARTER.md` (brief 5's output), never the release 2 ids. Never write a lean id either.
- Ids now (`git grep -nE 'RULE-[0-9]+'`, count per file): `amc-builder.md` 16 (lines 7-69), `amc-designer.md` 4 (6, 13, 50, 51), `amc-scout.md` 6 (8-27), `amc-writer.md` 17 (7-59), `claude/PROPOSALS.md` 2 (3 in the `summary`, 10), `skills/briefs`, `build`, `merge`, `plan` 2 each (the `# /amc:<name> (RULE-n)` heading, and a `(RULE-1, RULE-13, RULE-27)` list), `intake` 3 (11, 14, 18), `pbbm` 2 (10, 13), `settings` 1 (10), `spec` 3 (11, 14, 16), `claude/templates/progress.html` 4 (3, 217, 235, 594), `project-agents.md` 6 (12, 30, 31, 33, 34, 38), `project-claude.md` 1 (11).
- Where an id sits in an HTML comment, JS comment or visible footer (`progress.html` 3, 217, 235, 594), drop the id and keep the sentence; the footer text shows to the user.
- `claude/PROPOSALS.md` line 10: "RULE-24's sentence naming this file changes at the …" names a charter sentence by id; reword to "the charter's sentence naming this file", keeping its meaning. Its frontmatter `summary` stays one line.
- Skill headings: `# /amc:briefs (RULE-8)` becomes `# /amc:briefs`, and likewise each. `skills/spec/SKILL.md` line 16 `Revision request (RULE-16): $ARGUMENTS` keeps `$ARGUMENTS`, loses the id.
- Where a sentence is only a citation after the id goes (e.g. "(RULE-1, RULE-13, RULE-27)" after "…stage of the active phase"), delete it; do not leave "(" or ", " debris, and keep every frontmatter field.
- Agent files keep their `` `/tmp` `` and "the scratchpad directory Claude Code names" text (pinned, below).
- Records (`docs/supporting/`, `docs/deliverables/`) are not in scope.

## Tests that pin this behaviour

No test reads a rule id in these files. Tests read these files for other strings, which must survive; run all three suites:
- `claude/tests/test_host_layer.py`: `amc-builder.md`'s fenced `commits:` block and `candidate issue: <issue> — <where> — <why not now> — <worth fixing when>` with its four parts and the origins list (`AgentReplies`); the same line and parts in `amc-writer.md`; `` `/tmp` `` and "the scratchpad directory Claude Code names" in every agent file (`SmallItems`); `project-agents.md` strings (`<deliverable-root>/spec.md`, "lap 2 prompt ready" is not worth saying, "A reviewer's prompt is its authority", `<!-- AMC:END -->` order); `progress.html` script strings; `skills/intake` "starts the next\ndeliverable" and "is never reopened"; `skills/spec` "while `stage` is `done`: …".
- `common/tests/test_deliverables.py` `_preserves_host_guidance` (140): reads `claude/templates/project-agents.md` whole and its `AMC:START`/`AMC:END` markers, which stay.
- `claude/tests/test_usage.py` names the four agents only as strings of agent labels; nothing in the files.

## New names

none
