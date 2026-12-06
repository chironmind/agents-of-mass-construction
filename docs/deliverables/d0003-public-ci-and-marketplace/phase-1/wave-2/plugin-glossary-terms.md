---
type: brief
summary: Edit common/GLOSSARY.md - reword "usage gate" and "maintainer notes", add "run boundary", "test temp folder", "issue route" and "Codex brief"; proved by a python3 -c check of those rows.
phase: 1
wave: 2
model: sonnet
effort: low
depends_on: [wave-1/test-temp-folder-in-project]
files: [common/GLOSSARY.md]
test: "python3 -I -c \"import re,sys;t=open('common/GLOSSARY.md').read();r={m.group(1):m.group(2) for m in re.finditer(r'^\\| \\*\\*(.+?)\\*\\* \\| (.*) \\|$',t,re.M)};g=r['usage gate'];assert 'both providers' not in g and \\\"edition's addendum\\\" in g and 'unknown' in g;assert 'issue route' in r['maintainer notes'] and 'merge stop' in r['maintainer notes'];b=r['run boundary'];assert '/tmp' in b and 'TMPDIR' in b and 'test temp folder' in b;s=r['test temp folder'];assert 'TMPDIR' in s and '<check> temp' in s and '--root' in s;i=r['issue route'];assert 'merge' in i and 'backlog' in i;c=r['Codex brief'];assert 'codex-brief.md' in c and 'briefs table' in c;ks=[k for k in re.findall(r'^\\| \\*\\*(.+?)\\*\\*',t,re.M) if k!='Term'];assert len(ks)==len(set(ks))\""
status: draft
---

# plugin-glossary-terms

## Task

In `common/GLOSSARY.md` (the plugin glossary, both editions): reword "usage gate" and "maintainer notes", add four rows ("Codex brief", "issue route", "run boundary", "test temp folder"). Text and one test command only; no code.

## Context

- Table rows are `| **term** | meaning |`, roughly alphabetical. Current rows: "maintainer notes" line 36, "usage gate" line 59. Insert "Codex brief" after "closeout" (before "common root"), "issue route" after "intake record" (before "known issue"), "run boundary" after "run" (before "run lock"), "test temp folder" after "supporting folder" (before "usage gate").
- Source of meanings: the plan `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md` → `### Rows` rows 3, 4, 8, 11 and `### Decisions the spec left to this plan`; the spec → `## Decisions` → `### Issue route`, `### Run boundaries`. The project's `docs/GLOSSARY.md` already has these four terms (lines 14, 27, 49, 52); the plugin rows state the same meaning but are plugin-wide and host-neutral: no `d0003`, no intake Q numbers, no deliverable record paths, no project names, no `.claude/` or other host-only tokens (`common/tests/test_common_layer.py:17-23` forbids them under `common/reference/`; keep the glossary equally clean). Do not edit `docs/GLOSSARY.md`.
- "usage gate" (line 59): replace "within both providers' usage windows" by "within the usage windows the edition's addendum names, any window it cannot read reported unknown". Keep the rest (part that fits may start; run stops with work saved when nothing fits).
- "maintainer notes" (line 36): keep the text, add: the issue route offers them at each merge stop.
- "run boundary": what AMC's agents, scripts and tests write stays in the project; nothing under `/tmp` (the host's scratch folder included); test runs' `TMPDIR` is the test temp folder; no write to the user's own settings. Writes only: Claude Code's and Codex's own files are outside it; reads outside the project are limited to the plugin's own files, the user's own instruction files and a repo the spec says to resemble (stage-common.md `## Run boundary` is written by another brief; do not cite it by line).
- "test temp folder": the folder a run sets `TMPDIR` to for every test run and check, at the gate and the merge included; `<check> temp` makes it under the project's `docs/supporting/temp/`, git-ignored by its own `.gitignore` (`*`); in a brief's worktree `<check> temp --root <worktree>`; the build stage hands it to the builder.
- "issue route": the step at each merge stop (only when `merge` is in `stops`) that lists the phase's new maintainer notes for the user to pick from; in AMC's own repo a picked note becomes a backlog entry, in another project a GitHub issue on AMC's public repo, drafted without the project's names, paths, files or people and shown in the merge question before it is filed; unpicked notes stay.
- "Codex brief": a brief for a phase's matching change in Codex's area, drafted by a writer in AMC's own repo as `<deliverable-root>/phase-<N>/codex-brief.md` beside the phase's briefs and outside its briefs table, with a handover document beside it only when the brief alone is not enough; Codex builds it once that phase merges, not in step.
- Keep every row one line, no duplicate terms. Stay under the file's other style: terse, no prose for humans.
- Leftover check (plan `### Rows` closing paragraph): after the edit, run `git grep -n "both providers" -- common claude codex tools docs AGENTS.md CLAUDE.md`; it may return only lines under `### Lines that stay` (none expected from this brief) or docs records. Run the spec's `checks` (spec → `## Checks`) too, with `TMPDIR` set to a `<check> temp` folder.

## Tests that pin this behaviour

none (`git grep` of "usage gate", "maintainer notes", "both providers" over `common/tests claude/tests tools`: only claude/tests/test_usage.py and common/tests/test_amc_check.py name the usage gate as code, not the glossary row; none reads `common/GLOSSARY.md` text). The `test` command above fails before the change (no "run boundary" row: KeyError) and passes after.

## New names

- Glossary rows "Codex brief", "issue route", "run boundary", "test temp folder" in `common/GLOSSARY.md`: definitions only.
