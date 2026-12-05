---
type: log
summary: Pre-review gate of phase-1/spec-change: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

read: docs/deliverables/d0002-release-4-open-source/supporting/phase-1-spec-change.md, docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, docs/deliverables/d0002-release-4-open-source/spec.md, docs/GLOSSARY.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232058Z-spec-leak-check-private-list.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T233339Z-spec-candidate-c1-path-form.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

Checks:
1. Current text: each change's current text matches its section word for word. Changes 1 and 2 match docs/deliverables/d0002-release-4-open-source/spec.md, `## Constraints`. Change 3 matches the **leak check** row of docs/GLOSSARY.md. That row is existing, not one of the two new terms in the diff.
2. Line counts: Change 1 stays at 6 lines and Change 2 at 3. The spec is 199 lines now, so it stays under the 401 cap.
3. Facts: the cited lines are in the files. These are the placeholder home path at codex/tests/test_sites.py:51-52, and the reserved-domain emails at codex/tests/test_runtime.py:36 and codex/tests/test_review_migration.py:54,315. The dot-folder counts also match at 24b996a7: `.claude` in 305 files (4 under codex/), `.codex` in 285 (1 under codex/), `.agents` in 50. The projects folder holds 4 dot-folders; a fifth dot entry there is a file. Each change is needed by the plan's `### Spec-change proposal`.
4. Decisions: the private-list and path-form decision records are kept. The projects folders, the private list, never-flag words and path-form flagging are unchanged. The proposal does not touch goals, non-goals or phases.
5. Personal data: the proposal holds none as the project glossary defines it. It names only placeholders, tool-folder names and repo paths.

pass

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1

I read the full diff and ran the checks you listed.

- **L1-2:** The first-label exemption is gone. Change 1 now exempts only these domains, written as exact matches: `example.com`, `example.net`, `example.org`, `example.invalid` and `example.inval`. Change 3's proposed glossary text points to "the exact example domains the spec lists".
- **Plan agreement:** Change 1's list matches the plan's email rule in `git diff 232aad1c -- docs/deliverables/d0002-release-4-open-source/phase-1/plan.md`. That rule exempts a domain exactly equal to `users.noreply.github.com`, `example.com`, `example.net`, `example.org`, `example.invalid` or `example.inval`. The plan also adds a test that flags a domain which holds a listed one but is not it.
- **Counts:** `git grep -o` over tracked files, in the working tree and at `ca185cf0`, gives 90 at `example.invalid`, 6 at `example.inval` and 1 at `users.noreply.github.com`, and no other email domain. That matches what Change 1 states.
- **Current texts:** Each current text is still word for word where its change names it. Changes 1 and 2 match `docs/deliverables/d0002-release-4-open-source/spec.md` under `## Constraints`. Change 3 matches the **leak check** entry at `docs/GLOSSARY.md:25`.
- **Line cap:** The Change 1 bullet grows from 6 lines to 8, and the spec goes from 199 to 201 lines. That is well under the 401-line cap, and the stated "2 more (spec: 199 to 201)" is correct.

read: diff, docs/deliverables/d0002-release-4-open-source/supporting/phase-1-spec-change.md, docs/deliverables/d0002-release-4-open-source/spec.md, docs/GLOSSARY.md

pass
