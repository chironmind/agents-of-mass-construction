---
type: brief
summary: Edit common/GLOSSARY.md - reword "usage gate" and "maintainer notes", add "run boundary", "test temp folder", "issue route" and "Codex brief"; proved by a python3 -c check of each row's required phrases.
phase: 1
wave: 2
model: sonnet
effort: low
depends_on: [wave-1/test-temp-folder-in-project]
files: [common/GLOSSARY.md]
test: "python3 -I -c \"import re;t=open('common/GLOSSARY.md').read();r={m.group(1):re.sub(r'\\\\s+',' ',m.group(2)) for m in re.finditer(r'^\\\\| \\\\*\\\\*(.+?)\\\\*\\\\* \\\\| (.*) \\\\|$',t,re.M)}\ndef has(k,*s):\n    for x in s:assert x in r[k],(k,x)\nhas('usage gate','addendum','unknown','the part that fits may start','when nothing fits, the run stops with its work saved');assert 'both providers' not in r['usage gate']\nhas('maintainer notes','problems with AMC itself found during a run, for the maintainer. Agents never write to the plugin','issue route','merge stop')\nhas('run boundary','/tmp','TMPDIR','test temp folder','own settings','own files','outside','reads','stage-common.md','Run boundary');assert 'instruction files' not in r['run boundary'] and 'resemble' not in r['run boundary']\nhas('test temp folder','TMPDIR','<check> temp','--root','docs/supporting/temp','.gitignore','builder')\nhas('issue route','merge','stops','backlog','GitHub issue','before it is filed','unpicked')\nhas('Codex brief','codex-brief.md','briefs table','handover','not in step','once that phase merges')\nfor k in ['usage gate','maintainer notes','run boundary','test temp folder','issue route','Codex brief']:\n    for b in ['d0003','.claude/','intake Q','/amc:']:assert b not in r[k],(k,b)\nks=[k for k in re.findall(r'^\\\\| \\\\*\\\\*(.+?)\\\\*\\\\*',t,re.M) if k!='Term'];assert len(ks)==len(set(ks))\""
status: approved
---

# plugin-glossary-terms

## Task

In `common/GLOSSARY.md` (the plugin glossary, both editions): reword "usage gate" and "maintainer notes", add four rows ("Codex brief", "issue route", "run boundary", "test temp folder"). Text and one test command only; no code.

## Context

- Table rows are `| **term** | meaning |`, roughly alphabetical. Current rows: "maintainer notes" line 36, "usage gate" line 59. Insert "Codex brief" after "closeout" (before "common root"), "issue route" after "intake record" (before "known issue"), "run boundary" after "run" (before "run lock"), "test temp folder" after "supporting folder" (before "usage gate").
- Source of meanings: the plan `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md` → `### Rows` rows 3, 4, 8, 11 and `### Decisions the spec left to this plan`; the spec → `## Decisions` → `### Issue route`, `### Run boundaries`. The project's `docs/GLOSSARY.md` already has these four terms (lines 14, 27, 49, 52); the plugin rows state the same meaning but are plugin-wide and host-neutral: no `d0003`, no intake Q numbers, no deliverable record paths, no project names, no `.claude/` or other host-only tokens (`common/tests/test_common_layer.py:17-23` forbids them under `common/reference/`; keep the glossary equally clean). Do not edit `docs/GLOSSARY.md`.
- "usage gate" (line 59): replace "within both providers' usage windows" by "within the usage windows the edition's addendum names, any window it cannot read reported unknown". Keep the rest (part that fits may start; run stops with work saved when nothing fits).
- "maintainer notes" (line 36): keep the text, add: the issue route offers them at each merge stop.
- "run boundary": what AMC's agents, scripts and tests write stays in the project; nothing under `/tmp` (the host's scratch folder included); test runs' `TMPDIR` is the test temp folder; no write to the user's own settings. Writes only: Claude Code's and Codex's own files are outside it. Reads outside the project: the row does not list them (no narrowing to three sources); it points to the authoritative list, `stage-common.md` → "Run boundary" (written by the run-boundary-procedures brief): the row says reads outside the project are those that section lists. Name no instruction files or repo to resemble in the row.
- "test temp folder": the folder a run sets `TMPDIR` to for every test run and check, at the gate and the merge included; `<check> temp` makes it under the project's `docs/supporting/temp/`, git-ignored by its own `.gitignore` (`*`); in a brief's worktree `<check> temp --root <worktree>`; the build stage hands it to the builder.
- "issue route": the step at each merge stop (only when `merge` is in `stops`) that lists the phase's new maintainer notes for the user to pick from; in AMC's own repo a picked note becomes a backlog entry, in another project a GitHub issue on AMC's public repo, drafted without the project's names, paths, files or people and shown in the merge question before it is filed; unpicked notes stay.
- "Codex brief": a brief for a phase's matching change in Codex's area, drafted by a writer in AMC's own repo as `<deliverable-root>/phase-<N>/codex-brief.md` beside the phase's briefs and outside its briefs table, with a handover document beside it only when the brief alone is not enough; Codex builds it once that phase merges, not in step.
- Expected strings (the `test` asserts them, whitespace collapsed, each in its own row; "run boundary" must not contain `instruction files` or `resemble`; none of the six rows may contain `d0003`, `.claude/`, `intake Q` or `/amc:`):
  - "usage gate": `addendum`, `unknown`, `the part that fits may start`, `when nothing fits, the run stops with its work saved`; not `both providers`.
  - "maintainer notes": `problems with AMC itself found during a run, for the maintainer. Agents never write to the plugin`, `issue route`, `merge stop`.
  - "run boundary": `/tmp`, `TMPDIR`, `test temp folder`, `own settings`, `own files`, `outside`, `reads`, `stage-common.md`, `Run boundary`.
  - "test temp folder": `TMPDIR`, `<check> temp`, `--root`, `docs/supporting/temp`, `.gitignore`, `builder`.
  - "issue route": `merge`, `stops`, `backlog`, `GitHub issue`, `before it is filed`, `unpicked`.
  - "Codex brief": `codex-brief.md`, `briefs table`, `handover`, `not in step`, `once that phase merges`.
- Keep every row one line, no duplicate terms. Stay under the file's other style: terse, no prose for humans.
- Leftover check (plan `### Rows` closing paragraph): after the edit, run `git grep -n "both providers" -- common claude codex tools docs AGENTS.md CLAUDE.md`; it may return only lines under `### Lines that stay` (none expected from this brief) or docs records. Run the spec's `checks` (spec → `## Checks`) too, with `TMPDIR` set to a `<check> temp` folder.

## Tests that pin this behaviour

none (`git grep` of "usage gate", "maintainer notes", "both providers" over `common/tests claude/tests tools`: only claude/tests/test_usage.py and common/tests/test_amc_check.py name the usage gate as code, not the glossary row; none reads `common/GLOSSARY.md` text). The `test` command above fails before the change (no "run boundary" row: KeyError) and passes after.

## New names

- Glossary rows "Codex brief", "issue route", "run boundary", "test temp folder" in `common/GLOSSARY.md`: definitions only.
