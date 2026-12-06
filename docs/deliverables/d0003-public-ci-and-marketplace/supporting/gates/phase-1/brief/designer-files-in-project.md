---
type: log
summary: Pre-review gate of phase-1/brief/designer-files-in-project: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/designer-files-in-project.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/issue-route-at-merge.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md

Optional reads, beyond Must read: claude/agents/amc-designer.md, claude/reference/host-claude-intake.md, claude/reference/host-claude.md and claude/tests/test_host_layer.py, to check line ranges and claims. I also ran `git grep` for pinning tests.

Checks 1 to 3 and 5 to 8 pass:
- Check 1: wave, title and files match the plan's `## Briefs` row.
- Check 2: `DesignerFilesInProject` is the only new name, and `issue-route-at-merge` creates nothing that overlaps it.
- Check 3: `depends_on` covers everything `## Waves` requires, plus wave-1/test-temp-folder-in-project for `temp --label`.
- Check 5: the pinning-tests list matches `git grep` (test_host_layer.py:125-130, :193-204, :271-294).
- Check 6 fails; see the note below.
- Check 7: the whitespace collapse is stated, and no added-line grep is used.
- Check 8: the test has no `rm`.
- Check 4: the new class fails before the change, because the `unavailable:` string and the two forbidden phrases are absent. The expected values come from the plan's row 10, and nothing calls the Artifact tool.

Line ranges in the designer file, the intake file and host-claude.md match the files as they stand today.

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/designer-files-in-project.md:56-68 — Check 6: the `test` does not assert every item the Task and Context tell the builder to write, so a minimal edit could pass it. This is new in this work and by code path (the new class's assert list).
  - Designer file: `out_dir` is already in `claude/agents/amc-designer.md` (save step 3, "default `out_dir`"), so that assert passes before the change. Nothing asserts that create, revise and save each give a project folder made with `<check> temp --label design`. Nothing asserts the "neither answer it nor route around it" wording. Nothing asserts that save step 3 now fetches into `out_dir` set to the given folder. The bullet at :61-65 even says "`<check> temp --label design`-style folder wording" and then asserts only `out_dir` and `unavailable:`.
  - Intake file: the count of `--label design)` ≥ 4 can be met by three of the four steps plus an intro mention. Nothing asserts steps 2, 3, 5 and 6 individually. Nothing asserts the intro addition that an `unavailable:` may be a refused call and is recorded as any other. The prose says "once each ... in the create, revise and save steps", but the assert is a bare count.
  - What to change: add collapsed-text asserts for these fragments. In the designer file: "`<check> temp --label design`", the folder in each of `## create`, `## revise` and `## save` (slice by heading), "neither answer it nor route around it", and "`out_dir` set to" the given folder. In the intake file: slice `## Design` by numbered step and assert `--label design)` in each of steps 2, 3, 5 and 6, plus the refused-call wording in the intro.

G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/designer-files-in-project.md:56-58 — Item 4 gives test_host_layer.py line numbers (:267, :271-274, :285-294, :125-130, :193-204) that are today's. The wave-3 brief agents-follow-conventions edits this same file first (new asserts), so they will shift. Unlike the sibling brief `issue-route-at-merge`, this brief does not say to find places by name. By code path: a builder following ":267" literally edits the wrong place. Origin: new in this work. What to change: say once in Context that wave-3 shifts the line numbers and each place is found by class or test name (`SmallItems`, `test_the_intake_host_file_hands_the_designer_repo_relative_paths`).

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: lap 1 fix
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the decoded `test` parses with `bash -n -c` and holds no `rm`; the writers' stray check passed

I settled both open notes against the diff and raised no new note.

G1-1 is resolved. The new class `DesignerFilesInProject` has three methods that assert each fragment I listed.
- Designer file: the exact folder sentence in each of `## create`, `## revise` and `## save`, sliced by heading. `## save` also asserts "into `out_dir` set to the given folder". `## All tasks` asserts the "Write only in the project folder…" opening, "neither answer it nor route around it" and `unavailable: <the call and its message>`. The whole file must lack "Write only in the scratchpad" and "default `out_dir`".
- Intake file: `## Design` steps 2, 3, 5 and 6 are each sliced by step number and must contain `"$(<check> temp --label design)"`. The section must also contain the refused-call sentence.
- Expected strings are quoted in the brief's items 1-3, so a minimal edit can no longer pass.

G1-2 is resolved. Context now says wave-3's `agents-follow-conventions` shifts the line numbers and each place is found by class or test name (`SmallItems`, `test_the_intake_host_file_hands_the_designer_repo_relative_paths`), never by number.

L1-3 as it applies to this brief is settled. The new `test` requires exit 0 and exactly 3 lines matching `test_host_layer.DesignerFilesInProject.test_.*[.][.][.] ok$`. A missing class gives 0 matches, so the `test` fails.

The orchestrator's points:
- **Count form:** for a method with no docstring, `unittest -v` prints `test_x (test_host_layer.DesignerFilesInProject.test_x) ... ok` on one line, so the pattern matches. This is from my knowledge of unittest's output, not a run. The brief's ban on docstrings on the three methods is what keeps `... ok` on that line.
- **Exactly 3:** the brief fixes exactly three methods, and the three together cover the plan's row 10 assertions. The count only bars a fourth method in that class and does not constrain anything else. I did not re-read the plan to confirm that row 10 needs no more.
- **Shell chain:** the `test` writes the output to a file, saves the exit status and `cat`s the file before the final check. That keeps the output visible while the count check still runs.

read: diff

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: lap 2 fix
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the decoded `test` parses with `bash -n -c` and holds no `rm`; the writers' stray check passed

Settled against the diff: L2-1 is resolved. I read only the diff and the plan's `### Lines that stay` sentence, and did not re-read item 4.

The brief's exemption stays within the plan as written, and the plan does not need to name row 10. The plan states the rule in general terms: "A row's own tests asserting a removed name is gone keep that name". Row 10's `DesignerFilesInProject` asserts are exactly that kind of test. The names after the colon (rows 1's and 2's cases) read as examples of the rule, not a closed list, and the plan has no wording saying the list is exhaustive.

Item 5 cites that rule and limits the exemption to the three `assertNotIn` literals item 4 requires, in the new class in `claude/tests/test_host_layer.py`. Any other hit, in that file or another, fails the check. The required tests and the leftover check no longer conflict.

The diff also drops the old sentence about rows 1 and 9, which was a separate statement about the plan's list. That removal creates no gap.

read: diff, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md

pass
