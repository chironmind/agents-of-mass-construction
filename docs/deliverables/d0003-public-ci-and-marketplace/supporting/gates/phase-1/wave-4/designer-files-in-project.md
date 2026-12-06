---
type: log
summary: "Pre-review gate of phase-1/wave-4/designer-files-in-project: each round's checker notes, word for word."
---

## Round 1 (full, incomplete)

- Checked: 8b437f3
- Send-backs: 0 of 2, revision: draft
- Missing: .git/amc-worktrees/d0003/phase-1-designer-files-in-project/claude/tests/test_host_layer.py (its `read:` line says the diff and its import lines only, not the whole file)
- Commands before the checker, in the worktree: the brief's `test`, the spec's six `checks` and `amc_check.py diff` against `amc/d0003/phase-1`, all ok; suites ran with `TMPDIR` set to a `temp` folder inside the worktree (git-ignored). The brief's leftover search (item 5), run by the session over the worktree's non-record files, returns only the three `assertNotIn` literals in `DesignerFilesInProject` that the brief keeps.

I found no new notes. The diff matches the brief's items 1-4 and plan row 10, and the quoted strings the new tests assert are present in the edited files.

I did not check item 5's leftover search or item 6's run boundary. Per the task, the gate already ran the brief's test and the spec's checks.

I also checked that `stray` and `snapshot` ignore git-ignored files. They use `git status --porcelain`, so the new `design` temp folder made in intake step 6 after the snapshot will not trip the stray check.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/designer-files-in-project.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md (### Rows, ### Open, ### Lines that stay), docs/deliverables/d0003-public-ci-and-marketplace/spec.md (## Decisions → ### Run boundaries), docs/GLOSSARY.md, diff, .git/amc-worktrees/d0003/phase-1-designer-files-in-project/claude/agents/amc-designer.md, .git/amc-worktrees/d0003/phase-1-designer-files-in-project/claude/reference/host-claude-intake.md, .git/amc-worktrees/d0003/phase-1-designer-files-in-project/claude/reference/host-claude.md, .git/amc-worktrees/d0003/phase-1-designer-files-in-project/claude/tests/test_host_layer.py (the diff and its import lines only, not the whole file)

pass

## Round 2 (full)

- Checked: 8b437f3
- Send-backs: 0 of 2, revision: draft
- Commands: round 1's, at the same commit, all ok. Round 1's incomplete reply raised no notes.

I found no new notes. The diff matches brief items 1-4 and plan row 10. I did not run any tests; the gate already passed them.

- **Designer file:** the three sentences, the `out_dir` wording, the "All tasks" rewrite and the new "neither answer it nor route around it" bullet are all present. "Write only in the scratchpad" and "default `out_dir`" are gone, and the `/tmp` and scratchpad-names line and the `pwd` line stay for the pinned tests.
- **Intake host file:** steps 2, 3, 5 and 6 each give the designer a folder. The "refused call" sentence follows the `**Unavailable:**` sentence. "The URL and the output folder `<deliverable-root>/design/`" stays verbatim.
- **Host file "Scratch":** the sentence is replaced as the brief words it. The "Usage" section is untouched.
- **Tests:**
  - **Count and form:** the new class has exactly three methods with no docstrings, so the `... ok` line count holds.
  - **Slicing and text:** sections and steps are sliced as the brief says and the text is whitespace-collapsed. The expected strings are the brief's literals, not read from the edited files.
  - **Docstring:** the `SmallItems` C6 docstring has the clause dropped.
  - **Leftover literals:** the only hits for the three removed literals are the `assertNotIn` lines in the new class, which the plan's `### Lines that stay` allows.
- **Citations:** none cite another document by line numbers.
- **Suppressions:** the diff adds none.

One thing I did not check, because I was not allowed to read the check script: whether `<check> stray` ignores the new designer folder that step 6 creates after the snapshot. It lies under the git-ignored temp folder, as `design-save` already does. This is `unverified` and I am not raising it as a note.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/designer-files-in-project.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md (lines 182-196 for row 10, 205-219 for `### Lines that stay`, 243-253 for `### Open`; the rest only grepped for headings and "designer"), docs/deliverables/d0003-public-ci-and-marketplace/spec.md (lines 198-212, `### Run boundaries` only; the rest only grepped for headings), docs/GLOSSARY.md, diff, .git/amc-worktrees/d0003/phase-1-designer-files-in-project/claude/agents/amc-designer.md, .git/amc-worktrees/d0003/phase-1-designer-files-in-project/claude/reference/host-claude-intake.md, .git/amc-worktrees/d0003/phase-1-designer-files-in-project/claude/reference/host-claude.md, .git/amc-worktrees/d0003/phase-1-designer-files-in-project/claude/tests/test_host_layer.py

pass
