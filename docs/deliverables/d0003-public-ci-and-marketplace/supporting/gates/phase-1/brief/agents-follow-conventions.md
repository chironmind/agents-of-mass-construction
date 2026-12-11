---
type: log
summary: Pre-review gate of phase-1/brief/agents-follow-conventions: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok

I read the whole brief, the plan, the spec, both glossaries and the other three wave-3 briefs. I also read both plugin glossaries and both charter files. For the optional checks I read the three agent files, `build.md` and the relevant parts of `claude/tests/test_host_layer.py`, plus the wave-2 `run-boundary-procedures` brief and the grep hits in `progress-page-codex-meter`.

Extra checks 1, 2, 3 and 8 pass:
- **Check 1:** wave, title and `files` match the plan's `## Briefs` row.
- **Check 2:** the only new name is `AgentConventions`, and no other wave-3 brief creates it. No file is shared with the other wave-3 briefs.
- **Check 3:** `depends_on` covers `run-boundary-procedures` and `progress-page-codex-meter`, which is what `## Waves` asks. It also lists `test-temp-folder-in-project`, which is harmless.
- **Check 8:** the `test` command has no `rm`.

Checks 4, 5, 6 and 7 are the three notes below. They are about the test's strength and the pin list, and none stops the next stage.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/agents-follow-conventions.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/claude-usage-windows-text.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/intake-resemble-question.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/codex-brief-step.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, claude/agents/amc-builder.md, claude/agents/amc-writer.md, claude/agents/amc-scout.md, common/reference/stages/build.md, claude/tests/test_host_layer.py, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/run-boundary-procedures.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/progress-page-codex-meter.md

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/agents-follow-conventions.md:73-85 — Check 6, code path: the `### New tests` bullets in Context. A builder could write a minimal `AgentConventions` and a minimal text edit and still pass `test`. The test never asserts several items the Task tells the builder to write:
- builder step 1 saying `TMPDIR` is the test temp folder the task gives, for every command that writes temporary files;
- builder step 3's "follow the spec, the project's guide files, linters, formatters and checks";
- the `proposal:` line sitting between `unsettled:` and `candidate issue:`, since the order bullet only checks `commits:` … `unsettled:` and `proposal:` could land after `candidate issue:`;
- the "One `proposal:` line per …" closing sentence;
- "none otherwise";
- the scout's "answered from briefs and records" and "reads the machine's tools";
- build.md's "committed with the candidates file commit".

The conventions rule is also left to "the exact phrases you write", so the expected values come from the code under test, not from the plan. Origin: new in this work. — Fix by naming each fixed phrase in the brief, for example `TMPDIR`, "follow the spec", "to fit with", "not a model to copy", "none otherwise", "answered from briefs and records". Then assert each one in the right file, and assert that `proposal:` comes after `unsettled:` and before `candidate issue:` in the report block.

G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/agents-follow-conventions.md:82 — Check 4, code path: `amc-writer.md` already names `docs/PROPOSALS.md` in its opening paragraph and in the "You may add an idea…" bullet. So "writer text names `docs/PROPOSALS.md` for a poor pattern" can pass without the task. Only the unspecified "conventions rule" half could fail. Origin: new in this work. — Assert the writer's new conventions sentence by its exact words (the same ones G1-1 fixes). Also assert a "poor pattern" sentence that sits next to `docs/PROPOSALS.md` and the `- YYYY-MM-DD — idea — why it is not planned` format.

G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/agents-follow-conventions.md:93-99 — Check 5, code path: `claude/tests/test_host_layer.py:181-191` (`test_candidate_issues_keep_their_four_parts_and_carry_the_evidence`) reads the builder and writer text and pins the candidate-issue wording. The brief's edits to those files must keep it passing, but it is missing from `## Tests that pin this behaviour`. The `References.test_every_section_reference_resolves` test (:55-71) is cited in Context only and is also missing. The listed range ":193-204" does not match the "checker/builder wording" it describes: :193-204 is `test_the_agents_give_repo_relative_paths`. Origin: new in this work. — Add :181-191 and :55-71 to the list and correct the :193-204 description.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: lap 1 fix
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the decoded `test` parses with `bash -n -c` and holds no `rm`; the writers' stray check passed

read: git diff eacab7b for docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/agents-follow-conventions.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md (row 6), claude/agents/amc-scout.md, claude/agents/amc-writer.md (grep only), claude/agents/amc-builder.md (grep only), common/reference/stages/build.md (grep only)

G1-1 resolved: the `python3 -c` block now asserts each phrase the note listed, and it also asserts the order of the builder report block (`commits:` … `unsettled:`, `proposal:`, `candidate issue:`).
- Phrases asserted: the `TMPDIR` phrase, "for every command that writes temporary files", "none otherwise", the `proposal:` line, "One `proposal:` line per", the guide-files phrase, "to fit with, not a model to copy", the scout's phrases and build.md's "with the candidates file commit".
- Fixed phrases: the brief now fixes the exact wording instead of leaving it to "the phrases you write".
- Test fails when `AgentConventions` is missing or short: the `-v` run of that class is piped through `grep -c 'AgentConventions.*ok$'` and must show at least 5. A missing class gives an import error and a count of 0, so the `&&` chain fails. A class with fewer than 5 passing tests also fails.
- Scout line: the reworded line ("reads the tools on the machine, never reads files of other projects, runs no suite or build, answered from briefs and records") says what plan row 6 says.

G1-2 resolved: the writer now has to carry a "poor pattern" sentence followed within 200 characters by `docs/PROPOSALS.md`. A grep finds no "poor pattern" in the current writer text, so this assertion fails without the task. The writer also has to carry the same conventions-rule phrases as the builder.

G1-3 resolved: `## Tests that pin this behaviour` now lists `test_host_layer.py:181-191` and `:55-71` (`References`). The `:193-204` description is corrected to the repo-relative paths test. `References` also runs in the `test`.

pass
