---
type: log
summary: Pre-review gate of phase-1/brief/issue-route-at-merge: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/issue-route-at-merge.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/designer-files-in-project.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md

Beyond the must-read list I also read common/reference/stages/merge.md, common/tests/test_common_layer.py, common/reference/stage-common.md, claude/reference/host-claude.md and AGENTS.md. I checked them for line ranges, headings and references only.

Checks 1 to 3 and 5 pass. The wave, title and `files` match the plan's table row. The brief and designer-files-in-project share no created name. `depends_on` covers the three briefs the plan's `## Waves` names and adds test-temp-folder-in-project. Check 8 passes: the test command has no `rm`, and nothing in it runs `gh` or needs the network. The line ranges in Context match today's merge.md and test file, give or take a line or two.

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/issue-route-at-merge.md:50-53 — The Context's item 3 tells the builder to write "as the project's `AGENTS.md` → "Backlog" says". The References test, `common/tests/test_common_layer.py` lines 87-101, applies the `` `file.md` → "Heading" `` regex to every file in `common/reference/`. `resolve()` looks only under `common/` and `common/reference/`, so `AGENTS.md` gives "no such file" and the full-suite half of `test` fails. Evidence: code path (`REFERENCE` and `resolve`, `test_common_references_resolve_in_common`). Origin: new in this work. The brief's line "each one you write must name an existing heading" does not warn that this particular form cannot resolve. — Tell the builder to write the pointer without the `` `file.md` → "…" `` form, for example "the backlog rules in the project's AGENTS.md" with no backticked `.md` and no arrow. Also have the test assert that no unresolvable reference was added.

G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/issue-route-at-merge.md:65-74 — The `test` does not assert every item the Task and Context tell the builder to write, which is check 6. It asserts only the key fragments listed in lines 67-72. A minimal section that skips these items would pass: (a) "ask once" with the notes numbered in the question, and "file none, all, or some (typed numbers)"; (b) the `git diff main...<branch-root>/phase-<N> -- docs/supporting/amc-notes.md` source and "none: skip"; (c) the backlog entry written by a writer, with the user's answer as its words, and the picked lines leaving the notes; (d) the commit on the phase branch before "Approval"; (e) the order of the steps in the other-project path (draft, commit, approval question, then after "Merge" the `gh issue create` call, the URL in the drafts file, the filed lines leaving the notes, one commit on main, the `checks` rerun and "one fails: ask the user, a blocker"); (f) `-R`, `-t` and `-F` on the `gh issue create` line. Evidence: code path (the lines of the Test section). Origin: new in this work. — Add collapsed-text asserts for each item, anchored to the "## Issue route" slice, and an order assert for the other-project path.

G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/issue-route-at-merge.md:16-23 — The Task names only the new `## Issue route` section and the rerun rule in "Checks on the phase branch". Context item 4 (line 57) alone adds a third edit, to "Approval": the question carries each draft word for word. The test asserts that edit (`word for word` in the "## Approval" slice), and the plan's row 8 has it. A builder who follows the Task and the `files` scope reads the Task as complete and fails the test. The Task contradicts the Context and the test here. Evidence: the brief's own text, compared against the test. Origin: new in this work. — Add "and in 'Approval' carry each draft word for word in the question" to the Task.

G1-4 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/issue-route-at-merge.md:62-63 — Content item 5 says the rerun rule covers a phase-branch commit "the issue route's included". The section sits before "Checks on the phase branch" (line 18), and the route's commit lands before the checks first run. That commit therefore never follows a passing check, except on a rerun of the merge stage. The wording cannot be applied as written. Evidence: code path (merge.md's section order, plus the plan's row 8 order). Origin: new in this work. — Drop "the issue route's included", or say it applies to the commit made on a rerun of the merge stage. Align the test's rerun-line assertion with the choice.

G1-5 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/issue-route-at-merge.md:56-61 — The other-project path does not say what happens when the merge stage reruns (a check failure leads to a fix brief, then the merge stage runs again), or when a stop is acted on in the next stage's fresh context (`<host>` → "Approval"). The notes' lines stay in `amc-notes.md` until the filing after "Merge", so the user would be asked again about the same notes. Nothing says whether a drafts file already committed for them is reused. The brief leaves the next agent to decide this. Evidence: code path (merge.md "Checks on the phase branch" fix-brief loop). Origin: new in this work. — Add one sentence to the content list: on a rerun, notes already in `supporting/issues/phase-<N>.md` are not asked again and not redrafted. Assert that sentence in the test.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: lap 1 fix
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the decoded `test` parses with `bash -n -c` and holds no `rm`; the writers' stray check passed

All five open notes are settled by the diff. I raised no new notes, and I did not rerun anything.

- **G1-1 [minor] resolved.** Context item 3 now says "the Backlog section of the project's AGENTS.md" and forbids a backticked `AGENTS.md` and the arrow form, giving the reason. The `test` asserts `AGENTS.md` and `Backlog` are in the slice and that the backticked form is not. The `IssueRoute` methods also check that merge.md adds no unresolvable reference.
- **G1-2 [minor] resolved.** The `test` now asserts each item you listed in the Issue route slice:
  - the "ask once" and numbered fragments;
  - the `git diff main...<branch-root>/phase-<N> -- docs/supporting/amc-notes.md` source and "skip";
  - the backlog-entry fragments (`roles.writer`, "answer as its words", "leave the notes", `before "Approval"`);
  - the whole `gh issue create -R chironmind/agents-of-mass-construction -t <title> -F <body file> -l bug` line, which covers `-R`, `-t` and `-F`.
  It also asserts the order of the other-project steps with `functools.reduce` over `r.index`.
- **G1-3 [minor] resolved.** The Task now includes "In 'Approval' the question carries each drafted issue word for word".
- **G1-4 [minor] resolved.** "the issue route's included" is gone, and item 5 says to say nothing of the route's commit. The `test` asserts only `phase-branch commit` and `reruns them all before "Approval"` in the Checks slice.
- **G1-5 [minor] resolved.** Item 4 adds the rerun sentence, and the `test` asserts `a rerun` and `not asked again and not redrafted`.

**Orchestrator's points**
- **Class run and temp folder:** The `test` runs `TMPDIR="$T" PYTHONPATH=common/tests python3 -m unittest test_common_layer.IssueRoute -v`. A missing class makes the command exit non-zero, so the `&&` chain stops. It then requires at least three lines matching `IssueRoute.*ok$`. This holds because the Task now requires "no docstrings"; a docstring would split the `... ok` line.
- **Full suite:** The full suite still runs at the end, also with `TMPDIR="$T"`.
- **Repo name in `-R`:** It matches plan.md line 156, `-R chironmind/agents-of-mass-construction -t <title> -F <body file> -l bug`.
- **Exact strings:** The Context and Test sections give the exact strings the `test` expects: `a rerun`, `not asked again and not redrafted`, `leave the notes`, `After "Merge"`, `on main again` and the others. Each one appears verbatim in the Context text. `<host>` → "Ask" and the "Merge" heading are both in the Context.

read: diff, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/issue-route-at-merge.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, common/reference/stages/merge.md

pass
