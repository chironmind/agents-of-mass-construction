---
type: brief
summary: Delete the 3 record-code files under docs/supporting/v1.2-build/ with one git rm, add one removal line to run1-usage/README.md, commit; Codex's five record folders stay untouched.
phase: 8
wave: 1
model: sonnet
effort: low
depends_on: []
files: [docs/supporting/v1.2-build/*.py, docs/supporting/v1.2-build/run1-usage/README.md]
test: "P=$HOME/Projects/amc-probes/delete-the-record-code-outside-codexs-folders && mkdir -p $P && export TMPDIR=$P && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s common/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s claude/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools && claude plugin validate claude && PYTHONDONTWRITEBYTECODE=1 python3 tools/backlog.py check && B=$(git merge-base amc/d0001/phase-8 HEAD) && [ \"$(git diff --name-only $B..HEAD | wc -l)\" = 4 ] && [ \"$(git diff --diff-filter=D --name-only $B..HEAD)\" = \"$(git ls-tree -r --name-only $B docs/supporting/v1.2-build | grep '[.]py$')\" ] && [ \"$(git diff --diff-filter=M --name-only $B..HEAD)\" = docs/supporting/v1.2-build/run1-usage/README.md ] && [ -z \"$(git diff --diff-filter=A --name-only $B..HEAD)\" ] && grep -qxF 'The three scripts were removed in release 3; git history holds them.' docs/supporting/v1.2-build/run1-usage/README.md && [ \"$(git diff --numstat $B..HEAD -- docs/supporting/v1.2-build/run1-usage/README.md | cut -f1,2 | tr '\\t' ' ')\" = \"2 0\" ] && [ \"$(git ls-files 'docs/supporting/*.py' | wc -l)\" = 222 ] && [ -z \"$(git ls-files 'docs/supporting/*.py' | grep -v -E '^docs/supporting/(codex-usage-feedback|codex-plugin|vendor-split-codex|claude-reviewer-continuity|review-readiness)/')\" ]"
status: merged
---

# Delete the record code outside Codex's folders

## Task

Remove the three `.py` files under `docs/supporting/v1.2-build/` from the repo, add one line to a README, and commit.
1. First run `git ls-files 'docs/supporting/v1.2-build/*.py'`. If it prints nothing, the deletion is already committed in this worktree: skip the command and do step 2 only. Otherwise run this one command, as written:

`git ls-files -z -- 'docs/supporting/v1.2-build/*.py' | xargs -0 git rm -q --`

If your permissions refuse it, try no other form: report the refusal in `unsettled:`; it is a blocker for the owner.
2. Add to `docs/supporting/v1.2-build/run1-usage/README.md`, as its last line after one blank line, exactly this sentence:
   `The three scripts were removed in release 3; git history holds them.`
   Change nothing else in the README. Then commit.

Change nothing else. Change nothing in Codex's five record folders under `docs/supporting/`:
`codex-usage-feedback/`, `codex-plugin/`, `vendor-split-codex/`, `claude-reviewer-continuity/`,
`review-readiness/`. Codex removes the 222 files there in step (plan row 6).

## Context

- Why: spec → `## Goals` ("`docs/supporting/` holds no record code"); decision `20261130T102616Z-plan-phase-8-record-code-split-by-who-wrote-it.md`
  in `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/`: every commit to `v1.2-build/` carries Claude's
  co-author line, so Claude removes these 3; Codex removes the 79 in `claude-reviewer-continuity/` and `review-readiness/`.
- At the base (before step 1) `git ls-files 'docs/supporting/*.py'` lists 225 files; `git ls-files 'docs/supporting/v1.2-build/*.py'` lists
  3: `docs/supporting/v1.2-build/run1-usage/claude_usage.py`, `.../codex_usage.py`, `.../orch_tools.py`. Do not open them.
  The other 222 are in Codex's five folders (115, 24, 4, 77, 2).
- No live file names one: `git grep -nE 'supporting/[^ )`]*\.py' -- common claude tools codex AGENTS.md CLAUDE.md`
  finds nothing; `git grep -n 'v1.2-build' -- common claude tools codex AGENTS.md CLAUDE.md` finds nothing.
- Compare against this brief's own base on the phase branch: `git merge-base amc/d0001/phase-8 HEAD`, never `git diff HEAD`.
- `test` writes only under `$HOME/Projects/amc-probes/delete-the-record-code-outside-codexs-folders/` (outside the
  worktree, outside `/tmp`) and does not remove it. It runs the spec's five `checks`, then the diff against the base
  (exactly 4 paths changed: the 3 deleted, equal to the base's `.py` files under `v1.2-build/`, and the README modified, +2 -0 lines, no path added, the sentence a whole line), then the leftover check
  S3 last: `git ls-files 'docs/supporting/*.py'` gives 222, every one under Codex's five folders. Any other
  hit outside `files` goes in `unsettled:`.
- README: `docs/supporting/v1.2-build/run1-usage/README.md` lists the three scripts with how to run each and says they are "Kept". Owner's answer of 2026-11-30 on
  checker note G1-1: add the removal line (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261130T124126Z-build-phase-8-readme-line-for-the-deleted-scripts.md`).
  The README stays a written record (spec → `## Decisions` → "Records"), with this one line added.
- A change to the record code of Codex's five folders is out of this brief; Codex's S3 after its own step is 0.

## Tests that pin this behaviour

none (`grep -rn 'supporting/.*[.]py\|v1.2-build' common/tests claude/tests codex/tests tools` finds no test reading record code).

## New names

none
