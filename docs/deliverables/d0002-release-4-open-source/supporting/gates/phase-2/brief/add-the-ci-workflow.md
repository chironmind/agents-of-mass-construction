---
type: log
summary: Pre-review gate of phase-2/brief/add-the-ci-workflow: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the draft found 0 hits (all ok).

The brief matches its plan row and the plan's brief 3 section, and its `test` holds up against all six extra checks. I found one minor note: it cites the plan by line numbers.

Checks 1 to 6, in order:
1. The `wave`, title and `files` match the plan's row. `depends_on: []`, `model: sonnet`, `effort: medium` and `status: draft` are fine, and the file is 77 lines.
2. No overlap with the other two wave-1 briefs. Brief 2 explicitly does not create `.github/workflows/ci.yml` and only names it. Brief 1 touches root files only. `.github/` is shared as a folder, but no file is.
3. The `test` fails today because the file does not exist. The seven commands and the npm line with both pins match the plan and `AGENTS.md` → `## Commands` character for character. The test reads the key as `d[True]` and accepts `None` or `{}` for `pull_request`. A workflow written as the Context says would pass every assertion: the push branches, permissions, sole job `checks`, `ubuntu-24.04`, and no `secrets.` text. Its `run` lines are single-line and stripped, so they match exactly. The leak check line `leak check: 1 files, 0 hits; run-time names: read` demands the right count, so an untracked file fails. There is no `rm`, no `git diff HEAD` or `git status`, and the probe folder rule is correct.
4. Every pinned value matches the plan:
   - the runner image, Node `"24"` and the two CLI versions;
   - checkout@v7 and setup-node@v7, and the triggers;
   - permissions, the `TMPDIR` step from `$RUNNER_TEMP`, and `if: ${{ !cancelled() }}`;
   - the step order, with seven check steps numbered 5 to 11.
5. The wave-1 briefs and the plan's later briefs only name `.github/workflows/ci.yml` and `AGENTS.md` → `## Commands`. Nothing the builder writes will contradict them once the phase merges.
6. All four of the writer's readings agree with the plan. The plan's test list has no `if:` or `TMPDIR` assertion, so leaving them out of `test` is correct. The unverified-runner-facts instruction matches plan lines 227-229.

read: ./docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-ci-workflow.md, ./docs/deliverables/d0002-release-4-open-source/phase-2/plan.md, ./docs/deliverables/d0002-release-4-open-source/spec.md, ./docs/GLOSSARY.md, ./docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-licence-code-owners-security-policy-and-code-of-conduct.md, ./docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-issue-forms-and-pr-checklist.md, ~/Projects/amc-release/common/templates/brief.md, ./AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-ci-workflow.md:23-69 — The Context and the pinning-tests section cite the plan by line numbers, several with no section heading: "plan lines 162-163", "plan line 164", "plan lines 165, 222-229", "plan lines 44-46, 219", "plan lines 49-52", "plan lines 34-40", "plan lines 227-229", "plan lines 86-91", and the ranges 157-177, 24-83 and 95-110. If the plan is edited, these lines drift and point at the wrong text. Evidence: code path, reading the draft against the plan, whose `### Brief 3: the CI workflow`, `### Facts looked up`, `### Every brief`, `### Readings where the spec and intake are open`, `### For the release's by-hand plan` and `### What the tests pin, what is renamed` headings exist. Origin: new in this work. — Replace each line-number citation with the plan's section heading, and a bullet name such as "Facts looked up, TMPDIR on the runner" where one is needed. The pinned values already restated in the brief stay.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the brief found 0 hits (all ok).

L1-1 [blocking] resolved — the test now asserts 11 steps in order (checkout@v7, setup-node@v7 with Node 24, the TMPDIR echo line, the npm line with both pins, then the seven commands exactly, each with `if: ${{ !cancelled() }}`). The fix writer's sample workflow passes, the reviewer's counterexample fails, and with no file the test fails before the build.
G1-1 [minor] resolved — no line-number citation of the plan remains in the brief, and every plan citation now carries a section heading, with the bullet's name where needed.

New-note checks on the changed lines: every expected value (step order, action versions, Node 24, the TMPDIR line, the npm line with both pins, the seven commands, each `if:`) matches the plan's `### Brief 3: the CI workflow` section. The exact count of 11 equals the plan's 4 setup steps plus 7 checks, and the brief itself says to add nothing else, so it forbids nothing the plan allows. No new notes.

pass
