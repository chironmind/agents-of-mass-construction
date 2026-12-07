---
type: log
summary: Pre-review gate of phase-3/brief/tool-facts-recheck: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok; `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok (no `rm`). The checker was given this repo's `common/CHARTER.md` and `claude/CHARTER.md`, as at phase 2's briefs stage (the release's copies lag the merged phases; maintainer note of 2026-12-07).

Summary: no blocking notes. The brief matches its plan row 300 (wave 3, title, files). Its `depends_on` matches the plan's `## Waves`. It creates nothing the other wave-3 brief also creates (both `## New names`: none; files do not overlap). Decisions 2 and 6 and row 6's mark paragraphs are applied as the plan says: 12 older blocks marked, new block unmarked, ideas to `docs/PROPOSALS.md`. The version-mismatch stop is carried. Citations match the branch: the 12 older blocks, the 11-06 "not in v1" sentence, the test lines 473-481, the procedure steps 2 and 3. The existing test, extended by the builder, meets the plan's test (plan lines 207-210): the mark assertion fails before the build because the line after the first blank line is a bullet today. `## Tests that pin this behaviour` lists the right test and its file is in `files`. Two minor notes follow.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/tool-facts-recheck.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/risk-questions-ci-pin.md, common/CHARTER.md, claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/tool-facts-recheck.md:45 — The test names the marks, the new `Checked` line and the versions, but leaves three of the plan's items unproved:
- The plan has "2026-11-06's 'not in v1' goes" (plan line 206), but the test never asserts that `marketplace distribution is not in v1` is gone from the facts section. Today `claude/AGENTS.md:206` holds it, so the assertion would fail before the build.
- It does not assert that the new block holds the plan's lookups 1, 2, 4, 6 and 7. A block with the right heading line and empty or wrong bullets would pass.
- It asserts "`Checked 2026-12-07` still present". If the build date is 2026-12-07, which is today, the new block's own start line and the 12 mark lines satisfy that. The phase 2 block could then be deleted unnoticed.
- Evidence: code path, the test text as the brief describes it. The existing test checks only the phrase `Checked 2026-12-07`. Origin: new in this work.
- Change: add the not-in-v1 absence assertion. Add one assertion per lookup on a distinctive token of the new block (for example `ref`, `README_MISSING`, `commit-tree`, `installPath`, `README_TRIVIAL`). Assert phase 2's block by its full start `Checked 2026-12-07 with Claude Code 2.1.337 (transcript facts`.
G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/tool-facts-recheck.md:33 — The step says to remove the scratch folder before finishing, which is a step that removes files. The plan's lookups (plan lines 25-26) leave the folder in place, and the folder is git-ignored by its own `.gitignore`. The run-boundary check treats any removal by a step as a note. Origin: new in this work. Evidence: code path, the Context's "How to re-check" paragraph. Change: drop "remove it before you finish" and leave the git-ignored scratch folder, or state who removes it, given that no brief step or test may remove files.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1
- Commands before the checker: `frontmatter` ok; `caps` ok; the `test` value decoded with `json.loads` and parsed with `bash -n -c`: ok (no `rm`)
- Diff: `git diff 92f6be1 -- docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/tool-facts-recheck.md`; notes given: G1-1, G1-2

G1-1 [minor] resolved. The diff adds all three assertions to the Test paragraph. First, phase 2's block is asserted by its full start `Checked 2026-12-07 with Claude Code 2.1.337 (transcript facts`, which matches `claude/AGENTS.md:276`. Second, `marketplace distribution is not in v1` must be absent from the section, and the brief says it is still present today. Third, the new block must hold one token per lookup: `"ref": 5`, `README_MISSING`, `commit-tree`, `installPath`, `README_TRIVIAL`. Each token appears in the plan's lookups 1, 2, 4, 6 and 7.

G1-2 [minor] resolved. "Remove it before you finish" is gone. The brief now says "Leave the folder: it is git-ignored by its own `.gitignore`; no step here removes files."

No new notes.

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 2
- Commands before the checker: `frontmatter` ok; `caps` ok; the `test` value decoded with `json.loads` and parsed with `bash -n -c`: ok (no `rm`)
- Diff: `git diff 3f5904c -- docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/tool-facts-recheck.md`; notes given: L2-1 (review lap 2)

L2-1 resolved. The frontmatter `test` now names both `test_the_tool_facts_name_the_reviewer` and the new `test_the_tool_facts_are_rechecked_at_phase_3`, each by full dotted name. If the new method is missing, the command fails with an AttributeError.

Boundary evidence, all from the diff:
- The new method's name is in `## New names`, and in `test` by dotted name.
- The Test paragraph says the new method holds every phase-3 assertion round 2 settled. These are:
  - the new `Checked` line with its versions;
  - phase 2's block by its full start;
  - the "not in v1" absence;
  - the five lookup tokens (`"ref": 5`, `README_MISSING`, `commit-tree`, `installPath`, `README_TRIVIAL`);
  - the 12 older-block mark assertions on the unflattened text.
- It also says the existing method is left unchanged, and the Task and "Tests that pin this behaviour" sections agree with that.
- `files` is unchanged and still the row's.
- The diff does not touch `claude/tests/test_host_layer.py`, so that file's existing method is untouched.

New notes: none.

pass
