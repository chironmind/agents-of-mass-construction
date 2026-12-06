---
type: brief
summary: Intake always asks once whether the project should resemble an existing repo and reads only a repo the answer names; the spec template records it as a `Resembles:` decision; a test in test_common_layer.py proves both.
phase: 1
wave: 3
model: sonnet
effort: medium
depends_on: [wave-1/test-temp-folder-in-project, wave-2/run-boundary-procedures]
files: [common/reference/stages/intake.md, common/templates/spec.md, common/tests/test_common_layer.py]
test: "T=\"$(python3 common/scripts/amc_check.py temp --label brief-test)\" && export TMPDIR=\"$T\" && python3 -m unittest common.tests.test_common_layer.IntakeResemblesQuestion && python3 -m unittest discover -s common/tests -p test_common_layer.py && python3 -c 'import re\ndef n(p): return re.sub(r\"\\s+\", \" \", open(p).read())\ni = n(\"common/reference/stages/intake.md\")\ns = i[i.index(\"## The interview\"):i.index(\"## Design\")]\nm = s[s.index(\"Always ask how each phase merges into main: a local `git merge` or a GitHub PR.\"):s.index(\"Right after each answer\")]\nfor x in [\"whether the project should resemble an existing repo\", \"by path, or none\", \"only a repo named in the answer is read\", \"no repo, file, memory or transcript of another project is read otherwise\", \"`stage-common.md` \u2192 \\x22Run boundary\\x22\", \"`## Q<n>`\", \"`Resembles:`\"]:\n    assert x in m, x\nt = n(\"common/templates/spec.md\")\nd = t[t.index(\"## Decisions\"):]\na = \"- <decision> (intake Q<n>)\"\nb = \"- Resembles: <the repo by path, or none> (intake Q<n>)\"\nassert a in d and b in d and d.index(a) < d.index(b)\nassert \"## Checks\" in t'"
status: approved
---

# intake-resemble-question

## Task

Make intake's interview always ask once whether the project should resemble an existing repo, and
say that only a repo named in the answer is read. Make the spec template record the answer as a
`Resembles:` line under `## Decisions`. Add a test in `common/tests/test_common_layer.py` that
fails before the change and passes after. Change nothing else.

## Context

- Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `## Decisions` → `### No carry-over`:
  "Intake asks once whether the project should resemble an existing repo. Only a repo named there is
  read, and the spec records it (intake Q11)." Plan row 7 (`phase-1/plan.md` → `### Rows`).
- `common/reference/stages/intake.md:41-75` is "The interview". Line 51 is the existing always-ask
  rule: "Always ask how each phase merges into main: a local `git merge` or a GitHub PR." Add the new
  rule beside it, same style, as a following sentence or bullet line:
  - always ask once whether the project should resemble an existing repo (the user names one by
    path, or none);
  - only a repo named in the answer is read; no repo, file, memory or transcript of another
    project is read otherwise (the reads list is `stage-common.md` → "Run boundary", added by
    wave-2/run-boundary-procedures: cite that heading by name, no line numbers);
  - the answer is recorded as the intake record's `## Q<n>` block (the lines after the new rule) and
    appears in the spec as the `Resembles:` decision.
- `common/templates/spec.md` `## Decisions` (line 27) has one line, `- <decision> (intake Q<n>)`
  (line 29). Keep that line and add under it exactly:
  `- Resembles: <the repo by path, or none> (intake Q<n>)`
  Keep every frontmatter field and heading. `## Checks` (line 23) and the rest stay.
- `common/tests/test_common_layer.py` (105 lines): helpers `COMMON` (:11), `shared_files` (:28);
  class pattern at `TemplatesFollowReviewRules` (:60-84), which reads a template with
  `(COMMON / "templates" / f"{name}.md").read_text()`. Add a new class before `References` (:87),
  e.g. `IntakeResemblesQuestion`, reading `COMMON / "reference" / "stages" / "intake.md"` with
  whitespace collapsed (`re.sub(r"\s+", " ", text)`, as `References` does, :92) so line wraps do not matter.
- Keep `common/reference/` host-neutral: `test_no_host_only_step` (:46-53) forbids `.claude/`,
  `CLAUDE.md`, `/amc:`, `claude.ai`, model aliases and the other tokens at :14-23. Do not add a
  `<host>` action (plan `### Lookups`, last bullet).
- Expected values come from the spec and plan row 7, not from running the code. The `test` (and
  the new class, which asserts the same) checks these strings after whitespace collapse, all in
  the intake.md text from the "Always ask how each phase merges" sentence to the line starting
  "Right after each answer" (inside `## The interview`, so beside that sentence):
  - `whether the project should resemble an existing repo`;
  - `by path, or none`;
  - `only a repo named in the answer is read`;
  - `no repo, file, memory or transcript of another project is read otherwise`;
  - `` `stage-common.md` → "Run boundary" `` (the existing `References` test then checks that it
    resolves, once wave 2's heading exists);
  - `` `## Q<n>` `` and `` `Resembles:` `` (the recording sentence).
  templates/spec.md, after the `## Decisions` heading, contains `- <decision> (intake Q<n>)` and,
  later, `- Resembles: <the repo by path, or none> (intake Q<n>)`; `## Checks` stays.
- The `test` requires the new class by name: it runs the named target
  `common.tests.test_common_layer.IntakeResemblesQuestion` first (it errors if the class is
  missing, and exits 5 if it has no tests), then the whole file, then the string checks above.
- Proof it fails before: run the test command on the unchanged intake.md and spec.md; the new
  class must fail on those asserts. State both results (before, after) in the report.
- Run the test with `TMPDIR` in the project: `<check> temp --label brief-test` prints the folder
  (`stage-common.md` → "Run boundary"); in the brief's worktree add `--root <worktree>`. The
  command above does this. Write nothing under `/tmp`.
- Leftover check (`docs/GLOSSARY.md` → "leftover check") over `common claude codex tools docs
  AGENTS.md CLAUDE.md`: this brief removes no name, so it should return nothing new. Lines that
  stay (`phase-1/plan.md` → `### Lines that stay`) concern rows 1 and 9 only; none apply here.
- Also run the spec's other `checks` before reporting (`spec.md` frontmatter `checks`), each with
  that `TMPDIR`. Codex's suite is not in `checks`; do not run it.
- Do not touch `codex/`. Do not edit the charter or any addendum.

## Tests that pin this behaviour

none. `git grep` of `Always ask how each phase`, `templates/spec`, `intake Q<n>` and `Resembles`
over `common/tests`, `claude/tests`, `codex/tests`, `tools` returns no test that reads
`intake.md`'s interview or `templates/spec.md`. Only `test_common_layer.py`'s generic tests
(`test_no_host_only_step`, `test_common_references_resolve_in_common`) read these files and must
keep passing.

## New names

- `IntakeResemblesQuestion` (class in `common/tests/test_common_layer.py`): asserts intake's
  resemble-a-repo question and read limit, and the template's `Resembles:` line.
- `Resembles:` line in `common/templates/spec.md` → `## Decisions`: records the repo to resemble by
  path, or none.
