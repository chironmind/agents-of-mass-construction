---
type: brief
summary: Add to the briefs stage's "Draft" a Codex brief step: in AMC's own repo a writer also drafts the phase's codex-brief.md beside the briefs, outside the table; the step also names the Codex brief's frontmatter format.
phase: 1
wave: 3
model: sonnet
effort: low
depends_on: [wave-1/test-temp-folder-in-project, wave-2/plugin-glossary-terms]
files: [common/reference/stages/briefs.md]
test: "python3 -c \"import pathlib;c=lambda s:' '.join(s.replace(chr(96),'').split());t=c(pathlib.Path('common/reference/stages/briefs.md').read_text());d=t.split('## Draft')[1].split('## Plan corrections')[0];assert '# AMC charter' in d;p=d[d.index('# AMC charter'):];assert all(s in p for s in ['# AMC charter','a clone or fork counts','offline','roles.writer','beside the briefs','outside the table','phase-<N>/codex-brief.md','### Codex brief','type: brief','phase: <N>','wave: 1','depends_on: []','effort','Codex edition','model list','files under codex/ only','codex/tests','status: draft','approved with the brief set','handover document','Other projects: no Codex brief']);assert 'gate of its own' not in p;assert not any(k in p for k in ['claude.ai','.claude/','CLAUDE.md','/amc:']);i=t.split('## Inputs')[1].split('## Draft')[0];assert 'codex-brief.md' in i and 'counts as missing' in i;r=t.split('## Review and approval')[1];r1=r.split('2. A duplicate')[0];assert all(k in r1 for k in ['every brief except the Codex brief','Codex brief','Codex edition','model list','in place of the row check','by the same gate','### Codex brief']);r4=r.split('4. Approve')[1].split('5. ')[0];assert 'its Codex brief' in r4\""
status: approved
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
   or fork counts; host-neutral, offline: write the word offline), a writer on `roles.writer` also drafts the phase's Codex
   brief, beside the briefs and outside the table (use those words), as `<deliverable-root>/phase-<N>/codex-brief.md`.
   Its content comes from the plan's `### Codex brief` (write that heading name) when present. Format (user's decision, `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T144315Z-briefs-phase-1-codex-brief-format.md`; write it into the step): the brief template, frontmatter `type: brief`, `phase: <N>`, `wave: 1`, `depends_on: []`, a Codex `model` and `effort` taken from the Codex edition's model list (not the Claude edition's), `files` under `codex/` only, a `test` command over `codex/tests`, `status: draft`. It is approved with the brief set. A handover document goes beside
   it only when the brief alone is not enough. It is not a row: not in the plan's table and nothing in the brief files'
   `files` check. Other projects: no Codex brief. Write no sentence about a gate in this paragraph.
2. `## Inputs` step 2: the Codex brief counts as missing when `codex-brief.md` does not exist in an
   AMC repo; write it then, as "Draft" says. It is not required for the "every brief exists" test of the
   table's rows beyond that.
3. `## Review and approval`, step 1's extra checks: scope the row check, "its `wave`, title and `files` match
   its row", to "every brief except the Codex brief" (write those words), since the Codex brief is not a row; its
   gate subject is `phase-<N>/brief/codex-brief`. Add one bullet: in AMC's own repo, the Codex brief's frontmatter is checked
   against the Codex edition's model list in place of the row check, by the same gate, with the plan's
   `### Codex brief` as its input, because the Claude edition's list has no Codex model (write "Codex brief",
   "Codex edition", "model list", "in place of the row check", "by the same gate" and "### Codex brief"). In step 4,
   "Awaiting: every brief of the phase" becomes "Awaiting: every brief of the phase and its Codex brief" (write
   "its Codex brief"). Together with "approved with the brief set" in "Draft" this is the decision's option, no more.
4. Host-neutral wording: `common/tests/test_common_layer.py:17-23` forbids host-only tokens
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
Proving test: the `test` command above (fails before: `codex-brief.md` is absent from `briefs.md`). It collapses
whitespace and drops backticks, so each expected string below is written without backticks: in "Draft" from `# AMC charter` on:
`# AMC charter`, `a clone or fork counts`, `offline`, `roles.writer`, `beside the briefs`, `outside the table`,
`phase-<N>/codex-brief.md`, `### Codex brief`, `type: brief`, `phase: <N>`, `wave: 1`, `depends_on: []`, `effort`, `Codex edition`,
`model list`, `files under codex/ only`, `codex/tests`, `status: draft`, `approved with the brief set`, `handover document`,
`Other projects: no Codex brief`; no `gate of its own` and no `HOST_ONLY` token there; in "Inputs" `codex-brief.md` and
`counts as missing`; in "Review and approval" step 1 `every brief except the Codex brief`, `Codex brief`, `Codex edition`, `model list`,
`in place of the row check`, `by the same gate`, `### Codex brief`, in step 4 `its Codex brief`.

## New names

none (the file `<deliverable-root>/phase-<N>/codex-brief.md` is written by a run of the stage, not by this task)
