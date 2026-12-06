---
type: log
summary: Pre-review gate of phase-1/brief/plugin-glossary-terms: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/plugin-glossary-terms.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/claude-usage-windows-unknown.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/progress-page-codex-meter.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/run-boundary-procedures.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/plugin-glossary-terms.md:10 — Extra check 6 fails: the `test` asserts only a few tokens of each row, so a minimal row that skips most of the Context's required content still passes. Code path: the asserts are `'/tmp'`, `'TMPDIR'` and `'test temp folder'` for "run boundary"; `'TMPDIR'`, `'<check> temp'` and `'--root'` for "test temp folder"; `'merge'` and `'backlog'` for "issue route"; `'codex-brief.md'` and `'briefs table'` for "Codex brief"; `'issue route'` and `'merge stop'` for "maintainer notes". Context lines 24-29 also require the following, none of which is asserted: "usage gate" keeps "the part that fits may start" and "run stops with work saved"; "maintainer notes" keeps its existing text; "run boundary" says no write to the user's own settings, that Claude Code's and Codex's own files are outside it, and the reads limits (the plugin's own files, the user's own instruction files, a repo the spec says to resemble); "test temp folder" names `docs/supporting/temp/` and the folder's own `.gitignore`; "issue route" applies only with `merge` in `stops`, says a note becomes a GitHub issue in another project, shows the draft before it is filed, and leaves unpicked notes in place; "Codex brief" says it sits outside the briefs table, that a handover document goes beside it only when the brief alone is not enough, and that Codex builds it once that phase merges, not in step; the glossary stays free of host-only tokens such as `d0003`, `.claude/` and intake Q numbers. Origin: new in this work. What to change: add asserts for each item, with expected strings taken from the plan's rows 4, 8 and 11 and the spec (for example `'not in step'`, `'handover'`, `'docs/supporting/temp'`, `'.gitignore'`, `'settings'`, `'instruction files'`, `'GitHub issue'`, `'stops'`, `'unpicked'`, `'fits may start'`), and assert that none of `d0003`, `.claude/`, `intake Q` and `/amc:` appears in the five new or changed rows.

Other checks: 1, 2, 3, 5 and 8 pass; check 7 does not apply. Check 4: the test fails before (KeyError on 'run boundary') and its quoting works out by hand, but I did not run it.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: lap 1 fix
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the decoded `test` parses with `bash -n -c` and holds no `rm`; the writers' stray check passed

G1-1 [minor] resolved. The new test asserts every item the note lists, in the row each belongs to, with whitespace collapsed:
- "usage gate": `the part that fits may start` and `when nothing fits, the run stops with its work saved`.
- "maintainer notes": the existing sentence. I checked it against common/GLOSSARY.md line 36 and it matches.
- "run boundary": `/tmp`, `TMPDIR`, `test temp folder`, `own settings`, `own files`, `outside` and `reads`.
- "test temp folder": `docs/supporting/temp`, `.gitignore` and `builder`.
- "issue route": `stops`, `GitHub issue`, `before it is filed` and `unpicked`.
- "Codex brief": `handover`, `not in step` and `once that phase merges`.
- The host-token check covers all six rows (`d0003`, `.claude/`, `intake Q`, `/amc:`).

The one assert that differs from the note's suggestion is for "run boundary". The note proposed `'instruction files'`; the fix asserts that string and `resemble` are absent, and asserts `stage-common.md` and `Run boundary` are present. This follows L1-1 rather than contradicting the note. The note's goal was coverage of the row's content, and L1-1 moves the reads list to `stage-common.md` → "Run boundary". The row now only says that reads outside the project are those that section lists.

L1-1 (glossary half) [blocking] resolved. The "run boundary" row no longer names its own list of reads. That list had three sources and left out the host Usage settings read and the reviewer-session and leak-check reads. The row now defers to the authoritative section in `stage-common.md`. I did not re-read the plan or the run-boundary-procedures brief. The row's content comes from the brief's context text in the diff, which says to defer to that section.

No new notes. I did not run the test; the gate says it parses, and I checked its escaping by reading it.

read: diff, common/GLOSSARY.md
