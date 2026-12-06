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
