---
type: log
summary: Pre-review gate of phase-3/spec-change: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

read: ./docs/deliverables/d0002-release-4-open-source/supporting/phase-3-spec-change.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md, ./docs/deliverables/d0002-release-4-open-source/spec.md, ./docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

Extra checks:
1. Each change's current text is word for word in its named section. Changes 3 and 4 match the committed `HEAD` glossary (lines 22 and 26). Change 2's bullet matches the committed spec's `## Checks` section (line 262). Change 1's `checks` line is spec line 6, which is unchanged.
2. No change touches the spec's goals, non-goals or phases.
3. The spec goes from 359 to 360 lines, within the 401 cap.
4. Each proposed text agrees with the plan: the command `bash tools/leak-check.sh`, the `~/…` form for a file outside the project, and the heading `### C18: the hand-in's path form`, which exists in the plan. The plan needs no other change to an approved document. The two new glossary terms are already in the working tree.
5. The proposal holds no absolute path, user name, non-noreply email or other project's name.

pass

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1

L1-2 [blocking] resolved

The diff changes only Change 3's proposed text. It now says a file outside the project under the home folder is given as `~/…`, and one outside the home folder too is given by its path from the project root (`../…`). That matches the plan's `### C18: the hand-in's path form` bullets, which have `~/…` for home and `../…` for outside both, never absolute.

Change 3's current text, "For a file outside the project, such as the plugin's charter and glossaries, that phase's plan settles the form;", is still word for word in the committed `./docs/GLOSSARY.md` `hand-in` row. The row's later clause, "under every form no subagent writes an absolute path … its `read:` line included", is not replaced and agrees with the new text.

No new note on the changed line.

pass
