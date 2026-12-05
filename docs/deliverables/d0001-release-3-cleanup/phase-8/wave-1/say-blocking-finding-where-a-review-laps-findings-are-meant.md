---
type: brief
summary: In the Claude edition's project AGENTS template, "Built with AMC" says "each blocking finding" where "each blocker it found" stood, one phrase on one line (KI 25).
phase: 8
wave: 1
model: sonnet
effort: low
depends_on: []
files: [claude/templates/project-agents.md]
test: "mkdir -p $HOME/Projects/amc-probes/say-blocking-finding-where-a-review-laps-findings-are-meant && export TMPDIR=$HOME/Projects/amc-probes/say-blocking-finding-where-a-review-laps-findings-are-meant && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s common/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s claude/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools && claude plugin validate claude && PYTHONDONTWRITEBYTECODE=1 python3 tools/backlog.py check && grep -q 'a few words on each blocking finding' claude/templates/project-agents.md && ! grep -n 'each blocker' claude/templates/project-agents.md"
status: merged
---

# Say "blocking finding" where a review lap's findings are meant

## Task

In `claude/templates/project-agents.md`, change only the words `each blocker it found` to `each blocking finding`. Edit nothing else in the file, and touch no other file.

## Context

- The words are on line 35, in "Built with AMC", inside the AMC block that ends `<!-- AMC:END -->` (line 38). Today the line reads `review lap, give its verdict and a few words on each blocker it found; a step such as`. After: `review lap, give its verdict and a few words on each blocking finding; a step such as`. The file has 38 lines. Line 36 (`"lap 2 prompt ready" is not worth saying.`) stays as it is.
- Why: known issue 25 (`docs/KNOWN-ISSUES.md`) says a builder reads "blocker" as a question for the user, one per blocking finding. "Blocker" keeps the glossary's sense: a problem the orchestrator cannot resolve and asks the user about (`common/CHARTER.md` RULE-12, glossary "lap"). A review lap's findings are "blocking findings". Do not change `common/CHARTER.md`, the glossaries or any other use of "blocker".
- The project's own `AGENTS.md` holds a copy of the phrase (`git grep -n 'each blocker' -- AGENTS.md`: 1 hit). It belongs to another brief of this wave ("Point the guides at the cut backlog tool"). Do not touch it. A hit there is not yours: judge only this file.
- Brief base for any comparison is the phase branch commit you start from (`git merge-base amc/d0001/phase-8 HEAD`), never `git diff HEAD`. The test compares nothing; it greps.
- `claude plugin validate claude` is the one given command for the plugin check. If your permissions refuse it or any other command of `test`, try no other form: report the refusal in `unsettled:`, a blocker for the owner.
- Probe folder: `test` sets `TMPDIR` to `$HOME/Projects/amc-probes/say-blocking-finding-where-a-review-laps-findings-are-meant/`, outside the worktree and outside `/tmp`. Write nothing else anywhere. Do not remove the folder.
- Leftover check, the last step of `test`: `grep -n 'each blocker' claude/templates/project-agents.md` finds nothing. It judges this file only. A hit in any other file goes in your `unsettled:` line. Do not change that file. Its one hit in `AGENTS.md` is expected until the other brief merges.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py:276-280` (`test_the_project_template_asks_for_brevity_before_the_reviewer_line`), rechecked at HEAD: pins `"lap 2 prompt ready" is not worth saying` (line 36) coming before `A reviewer's prompt is its authority` and before `<!-- AMC:END -->`. It does not read the changed words. It passes untouched, so it is not in `files`.
- `claude/tests/test_host_layer.py:120-123`: pins four strings in this template (`<deliverable-root>/spec.md`, `<deliverable-root>/phase-<N>/closeout.md`, `deliverable`, `/amc:intake <idea>` starts the next deliverable). None is the changed words. It passes untouched.
- No other test under `common/tests`, `claude/tests`, `codex/tests` or `tools` reads this file or the word "blocker" in it (`grep -rn 'project-agents' common/tests claude/tests codex/tests tools`: those two only).

## New names

none
