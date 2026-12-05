---
type: log
summary: Pre-review gate of phase-3/brief/remove-the-adoption-check-and-readiness-md: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): no note, and the `read:` line names every path under `Must read:`: the gate passes. Nothing is deferred and no known-issues line is written.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-2/remove-the-adoption-check-and-readiness-md.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-2/write-codex-handoff-1.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/common/reference/session.md

The full check found no contradiction, gap or glossary misuse in this brief.

- **Extra check 1:** wave 2, the title and `files` match the plan's `## Briefs` row. `depends_on` names the five wave-1 titles in kebab case. The `test` matches the spec's `checks`, and its `TMPDIR` folder is named after the title.
- **Extra check 2:** there is no overlap with `write-codex-handoff-1`. This brief's `## New names` is `none`. The other brief creates only `codex-handoff-1.md`, and the two share no file.
- **Line numbers and claims:** every edit in the brief's `session.md` list sits at the stated line at HEAD (`:30`, `:48`, `:65-71`, `:83-89`, `:134`, `:141-142`, `:181-214`, the loop's steps 4 and 7 at `:221-226` and `:241-244`). The "Fixed between rows" text and the plan's item 6 agree with it.
- **Model wording:** `f7e6c6cb^:common/reference/session.md` has step 4 as "Run lock" → take plus the carried-approval sentence, and no adoption text. So the adaptation is possible.
- **Citations of the loop:** `host-claude.md:243, 268` cite steps 4 and 5 of "The loop", and the brief keeps all eight steps and their numbers.
- **Leftover check:** every hit of the brief's first regex over `session.md` falls on a line the brief edits, so that search will come back empty after the edits. The other search (`readiness\.md|Adoption check`) shows only wave-1 and row-8 residue today:
  - `stage-common.md`, the stage files and the agents (wave 1 removes these);
  - `claude/AGENTS.md:82` (wave 1);
  - `common/tests/test_common_layer.py:67` (wave 1);
  - `amc_check.py:1395` (row 8).
- **Codex:** `amc_run.py:667` and `:675` tell Codex to read `session.md` and `readiness.md`, but they are prompt strings in Codex's own code. The brief leaves them to handoff 1. No Codex test names either file.

pass

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-24): pass. L1-2 is reported resolved for this brief and no new note is raised; no note of this subject is open, deferred or accepted.

I checked the diff and the evidence. The added checks cover the brief, so L1-2 is resolved for this brief. I read the checks and compared them with the file at HEAD. I did not run the full test command.

(a) The checks fail at HEAD, where the task is undone.
- `common/reference/readiness.md` still exists at HEAD, so the first check fails.
- The leftover grep over `session.md` still hits at lines 30, 48, 65-70, 83-85, 134, 141, 181-212 and 221-243.
- `## Adoption check` is still a heading at line 181.

(b) The checks pass after a correct build.
- Every current hit of the leftover grep sits in text the brief's edits 1-7 remove or reword. Brief edit 6 removes the policy clause at line 141. Step 4 (line 221) and step 7 (line 243) are reworded by edit 8.
- "The loop" keeps steps 1-8. The awk counts exactly 8 numbered lines and no step 9. Today the loop has steps 1-8 and no 9.
- The step 4 assertion, the "Ask the user as `stage-common.md` → "Asking the user" says." assertion and the Project setup paragraph assertion each match the brief's required wording. The step 4 wording also matches the model in `f7e6c6cb^`. The regex joins lines and squeezes spaces, so line wrapping does not matter.
- I checked that the YAML parses and the `\n` in `tr` survives as a literal newline, which `tr` accepts.

(c) The saved exit status covers both.
- `rc=$?` is saved right after the suites, `claude plugin validate` and the backlog check. The added checks run afterwards in a `{ ...; } || rc=1` group. `rc` ends non-zero if either part fails, and the probe directory is removed before `exit $rc`.

pass
