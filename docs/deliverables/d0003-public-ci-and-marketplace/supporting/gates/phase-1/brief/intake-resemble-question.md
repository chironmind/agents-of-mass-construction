---
type: log
summary: Pre-review gate of phase-1/brief/intake-resemble-question: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/intake-resemble-question.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/claude-usage-windows-text.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/agents-follow-conventions.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/codex-brief-step.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md

Extra checks 1, 2, 3, 5 and 8 pass. The `wave`, title and `files` match the plan's table row. No other wave-3 brief creates `IntakeResemblesQuestion` or the `Resembles:` line, and none touches intake.md, templates/spec.md or test_common_layer.py. `depends_on` has run-boundary-procedures, which the plan's `## Waves` requires, plus wave-1. No existing test pins the interview or `templates/spec.md`, and the test command contains no `rm`. I did not run the new test.

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/intake-resemble-question.md:50-59 — The test asserts only some of what the Task and Context tell the builder to write (extra check 6). It does not assert that the rule says the user names a repo by path or none. It does not assert "no repo, file, memory or transcript of another project is read otherwise". It does not assert that the answer is recorded as `## Q<n>` and appears in the spec as the `Resembles:` decision. It does not assert that the new rule sits beside the "Always ask how each phase merges" sentence. It does not assert that the `Resembles:` line comes after the `- <decision> (intake Q<n>)` line; it only checks "after `## Decisions`". Code path: a builder who writes only the two asserted phrases and the reference passes the test. Origin: new in this work. Change: add asserts, on collapsed text and inside the interview section, for the path-or-none wording, the no-other-project-reads sentence, the recording sentence, and the order. Assert the order as the `- <decision>` line index being less than the `- Resembles:` line index, both after `## Decisions`.

G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/intake-resemble-question.md:38-46 — Context line numbers into files do not match the files (code path: `grep -n`, `cat -n`). In `common/templates/spec.md`, `## Decisions` is line 27 and its bullet line 29, not :30-32, and `## Checks` is line 23, not 25. In `common/tests/test_common_layer.py`, the `re.sub(r"\s+", " ", …)` call is on line 92, not :95; line 95 is a comment. Origin: new in this work. Change: correct the numbers, or cite headings and phrases instead.

G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/intake-resemble-question.md:36 — The brief says "the interview record already says". The project glossary and the plugin glossary define "intake record" (`supporting/intake.md`), not "interview record". The term is used other than as defined. Origin: new in this work. Change: say "the intake record" or "the record `## Q<n>` block" in line with intake.md's own wording.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: lap 1 fix
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the decoded `test` parses with `bash -n -c` and holds no `rm`; the writers' stray check passed

All three given notes are resolved and I found no new note.

- **G1-1**: The `test` now carries the missing asserts. I checked each against the files.
  - It asserts the path-or-none wording `by path, or none`, the no-other-project-reads sentence, `` `## Q<n>` `` and `` `Resembles:` ``.
  - The slice runs from the "Always ask how each phase merges into main" sentence to "Right after each answer". Both anchors exist in `common/reference/stages/intake.md`, at lines 51 and 52, inside `## The interview` and before `## Design`.
  - It asserts the order in `common/templates/spec.md` by `d.index(a) < d.index(b)` after `## Decisions`. The `- <decision> (intake Q<n>)` text matches the template's line 29.
  - The Context also says the new class asserts the same strings.
- **G1-2**: The line numbers now match the files: `## Decisions` is line 27 and its bullet line 29, and `## Checks` is line 23. The `re.sub` call is cited as `References`, :92.
- **G1-3**: The brief now says "the intake record's `## Q<n>` block".
- **Your points on the `test`**:
  - **Missing class:** the named target `common.tests.test_common_layer.IntakeResemblesQuestion` fails when the class is missing, because an unresolvable named target errors with an AttributeError. It does not rely on exit 5. Exit 5 only covers the case where the class exists with no tests.
  - **Dotted path:** it resolves from the project root. There is no `common/__init__.py` or `common/tests/__init__.py`, but Python 3 namespace packages work when `-m` puts the current folder on `sys.path`.
  - **`TMPDIR`:** it is now `export`ed, so all three runs in the command get it.
  - **Inline check:** the quoting is sound. The YAML escapes decode to valid Python inside the single-quoted shell string. The `\x22` becomes a literal `"` and `→` becomes `→`.

read: diff, common/reference/stages/intake.md, common/templates/spec.md, common/tests/test_common_layer.py

pass
