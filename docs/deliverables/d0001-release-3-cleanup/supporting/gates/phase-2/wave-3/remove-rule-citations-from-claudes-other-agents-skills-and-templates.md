---
type: log
summary: Pre-review gate of phase-2/wave-3/remove-rule-citations-from-claudes-other-agents-skills-and-templates: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-2/wave-3/remove-rule-citations-from-claudes-other-agents-skills-and-templates

## Round 1 (full, incomplete)

- Checked: `5d1b580d`
- Send-backs: 0 of 2, revision: draft
- Missing: W/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, W/docs/deliverables/d0001-release-3-cleanup/spec.md, W/docs/GLOSSARY.md, W/claude/PROPOSALS.md, W/claude/agents/amc-builder.md, W/claude/agents/amc-designer.md, W/claude/agents/amc-scout.md, W/claude/agents/amc-writer.md, W/claude/skills/briefs/SKILL.md, W/claude/skills/build/SKILL.md, W/claude/skills/intake/SKILL.md, W/claude/skills/merge/SKILL.md, W/claude/skills/pbbm/SKILL.md, W/claude/skills/plan/SKILL.md, W/claude/skills/settings/SKILL.md, W/claude/skills/spec/SKILL.md, W/claude/templates/progress.html, W/claude/templates/project-agents.md, W/claude/templates/project-claude.md
- Commands (orchestrator, in the worktree at `5d1b580d`, all pass): the brief's `test`, exactly as written (64, 156 and 299 tests, OK; the grep finds nothing); `python3 -m unittest discover -s common/tests` (156 tests, OK); `python3 -m unittest discover -s claude/tests` (64 tests, OK); `python3 -m unittest discover -s tools` (32 tests, OK); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-2` (ok).
- `W/` is the change's worktree, `.git/amc-worktrees/d0001/phase-2-remove-rule-citations-from-claudes-other-agents-skills-and-templates`, as the checker's task named it.
- Disposition (orchestrator, 2026-11-24): incomplete; it raises no note. Its reply speaks of `amc-checker.md`, which is not among this change's files (it is brief `remove-rule-citations-from-the-checker-the-host-file-and-their-test`'s). Round 2 runs as `full` with a fresh checker.

I found no notes. The diff removes every `RULE-<n>` id in the 16 files and touches nothing else. The leftover ids in `amc-checker.md` are out of scope (the brief assigns that file to brief 8).

- Meaning: the rewordings keep the original meaning. The `PROPOSALS.md` line now reads "The charter's sentence naming this file", and the `spec` skill still reads `Revision request: $ARGUMENTS`.
- Frontmatter, the `progress.html` footer and its comments, and the pinned strings are intact. The pinned strings are the `/tmp` and scratchpad text, `candidate issue:`, `commits:` and the `AMC:START`/`AMC:END` markers.
- Debris: no stray "(" or ", " is left where an id was removed.
- Not checked: I did not read the plan, the spec, the project glossary or the 15 touched files other than `amc-checker.md` whole. I judged them from the whole diff and the brief, so the `read:` line below is narrower than `Must read:` and the gate will probably flag it.

read: W/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-other-agents-skills-and-templates.md, W/common/CHARTER.md, W/claude/CHARTER.md, diff
pass

## Round 2 (full)

- Checked: `5d1b580d`
- Send-backs: 0 of 2, revision: draft
- Commands: as round 1, unchanged at `5d1b580d`.
- The reply's `.../` stands for the change's worktree, `~/Projects/amc/.git/amc-worktrees/d0001/phase-2-remove-rule-citations-from-claudes-other-agents-skills-and-templates`, as its first path spells out. Its `read:` line holds every path of the task's `Must read:`, each read whole, as the task required.
- Disposition (orchestrator, 2026-11-24): pass, no note. The gate passes.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-remove-rule-citations-from-claudes-other-agents-skills-and-templates/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-other-agents-skills-and-templates.md, .../docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, .../docs/deliverables/d0001-release-3-cleanup/spec.md, .../common/CHARTER.md, .../claude/CHARTER.md, .../docs/GLOSSARY.md, diff, .../claude/PROPOSALS.md, .../claude/agents/amc-builder.md, .../claude/agents/amc-designer.md, .../claude/agents/amc-scout.md, .../claude/agents/amc-writer.md, .../claude/skills/briefs/SKILL.md, .../claude/skills/build/SKILL.md, .../claude/skills/intake/SKILL.md, .../claude/skills/merge/SKILL.md, .../claude/skills/pbbm/SKILL.md, .../claude/skills/plan/SKILL.md, .../claude/skills/settings/SKILL.md, .../claude/skills/spec/SKILL.md, .../claude/templates/progress.html, .../claude/templates/project-agents.md, .../claude/templates/project-claude.md

I read all 22 required files whole and found no defect. The diff does what the brief asks and nothing more.

- Citations removed: every `RULE-<n>` id is gone. The `# /amc:<name>` headings, the `(RULE-…)` lists and the citation-only sentences were deleted without leaving "(" or ", " debris. Inline mentions became words, such as "the charter's sentence naming this file" in `claude/PROPOSALS.md`, and the `progress.html` footer sentence is kept without the id.
- Strings the tests pin: these survive intact.
  - the builder's `commits:` block
  - the `candidate issue:` line and its origins list
  - the `/tmp` and scratchpad text in every agent file
  - the `project-agents.md` strings and its `AMC:START`/`AMC:END` markers
  - the intake "is never reopened" text
  - `$ARGUMENTS` in the spec skill
  - the `progress.html` script
- Frontmatter: every field is unchanged, and the `claude/PROPOSALS.md` `summary` is still one line.
- Scope: `claude/agents/amc-checker.md` is untouched, as the brief requires.
- Meaning: no behaviour in these texts changed, and nothing contradicts the lean charters or the glossary.

pass
