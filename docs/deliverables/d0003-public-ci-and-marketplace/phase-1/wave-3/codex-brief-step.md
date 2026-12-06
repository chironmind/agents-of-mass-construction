---
type: brief
summary: Add to the briefs stage's "Draft" a Codex brief step: in AMC's own repo a writer also drafts the phase's codex-brief.md beside the briefs, outside the table; the step also names the Codex brief's frontmatter format.
phase: 1
wave: 3
model: sonnet
effort: low
depends_on: [wave-1/test-temp-folder-in-project, wave-2/plugin-glossary-terms]
files: [common/reference/stages/briefs.md]
test: "python3 -c \"import re,pathlib;t=pathlib.Path('common/reference/stages/briefs.md').read_text();d=t.split('## Draft')[1].split('## Plan corrections')[0];assert 'codex-brief.md' in d;assert '# AMC charter' in d;assert 'outside the table' in d;assert '<deliverable-root>/phase-<N>/codex-brief.md' in d;assert '### Codex brief' in d;assert 'handover document' in d;assert 'type: brief' in d;assert 'wave: 1' in d;assert 'depends_on: []' in d;assert 'status: draft' in d;assert 'codex/tests' in d;assert 'Codex edition' in d and 'model list' in d;assert 'frontmatter' in d;assert 'Inputs' in t.split('## Inputs')[1].split('## Draft')[0] and 'codex-brief.md' in t.split('## Inputs')[1].split('## Draft')[0]\""
status: draft
---

# codex-brief-step

## Task

Edit `common/reference/stages/briefs.md` so the stage also writes the phase's Codex brief, in AMC's
own repo only. Delete nothing the change leaves without a caller; keep every other line.

## Context

Plan: `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md` → `### Rows` entry 11
(codex-brief-step), `### Codex brief`, `### Decisions the spec left to this plan` (first bullet).
Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `### Phases and Codex's half`.
Glossary: "Codex brief" in `docs/GLOSSARY.md` and, once wave 2 merged, `common/GLOSSARY.md`.

Current `common/reference/stages/briefs.md`:
- `## Inputs` (:6-11): step 2 (:10-11) reads "If every brief in the plan's table exists and is
  approved or merged, go to "Finishing". If some drafts exist, keep them and write only the missing ones."
- `## Draft` (:13-37): spawns one writer per table row (:15-19); a bullet list of what to tell each writer (:20-37).

Changes:
1. `## Draft`: add a paragraph after the writers' bullet list (after :37, before `## Plan corrections`):
   when the project root's `common/CHARTER.md` starts with `# AMC charter` (AMC's own repo; a clone
   or fork counts; host-neutral, offline), a writer on `roles.writer` also drafts the phase's Codex
   brief, beside the briefs and outside the table (use those words), as `<deliverable-root>/phase-<N>/codex-brief.md`.
   Its content comes from the plan's `### Codex brief` (write that heading name) when present. Format (user's decision, `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T144315Z-briefs-phase-1-codex-brief-format.md`; write it into the step): the brief template, frontmatter `type: brief`, `phase: <N>`, `wave: 1`, `depends_on: []`, a Codex `model` and `effort` taken from the Codex edition's model list (not the Claude edition's), `files` under `codex/` only, a `test` command over `codex/tests`, `status: draft`. The gate checks its frontmatter against the Codex edition's model list, because the Claude list has no Codex model. It is approved with the brief set. A handover document goes beside
   it only when the brief alone is not enough. It is not a row: not in the plan's table, no pre-review
   gate of its own beyond the frontmatter check above and what the stage already runs on the set, and nothing in the brief files'
   `files` check. Other projects: no Codex brief.
2. `## Inputs` step 2: the Codex brief counts as missing when `codex-brief.md` does not exist in an
   AMC repo; write it then, as "Draft" says. It is not required for the "every brief exists" test of the
   table's rows beyond that.
3. Host-neutral wording: `common/tests/test_common_layer.py:17-23` forbids host-only tokens
   (`claude.ai`, `.claude/`, `CLAUDE.md`, `/amc:` and the rest of `HOST_ONLY`) in `common/reference/`.
   Section references use the form `` `file.md` → "Heading" `` (`REFERENCE`, :26-27 of that test).

Format: the plan gave none; the user's decision (Context, change 1) sets it. Write exactly that
format and nothing more about sections. Do not name a model: say only "from the Codex edition's model list".

Leftover check (`docs/GLOSSARY.md` → "leftover check") over `common claude codex tools docs AGENTS.md
CLAUDE.md`: this change removes no name, so nothing is expected beyond `### Lines that stay`
(plan) lines. Run `checks` from the spec (`## Checks`) with `TMPDIR` set to a test temp folder
(`python3 common/scripts/amc_check.py temp --label brief-test`, `--root <worktree>` in a worktree).

## Tests that pin this behaviour

none (`git grep -n "briefs.md\|stages/briefs" -- common/tests claude/tests tools codex/tests`: no hit).
Proving test: the `test` command above (fails before: `codex-brief.md` is absent from `briefs.md`).

## New names

none (the file `<deliverable-root>/phase-<N>/codex-brief.md` is written by a run of the stage, not by this task)
