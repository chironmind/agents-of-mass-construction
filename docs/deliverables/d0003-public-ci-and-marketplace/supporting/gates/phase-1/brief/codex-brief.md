---
type: log
summary: Pre-review gate of phase-1/brief/codex-brief: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` with the Codex edition's host (`--host ~/Projects/amc-release/codex`, by the user's decision `supporting/decisions/20261206T144315Z-briefs-phase-1-codex-brief-format.md`): ok; with this edition's host it fails only on `model` (not on Claude's list), as that decision expects; `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/codex-brief.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T144315Z-briefs-phase-1-codex-brief-format.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/run-boundary-procedures.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/agents-follow-conventions.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/issue-route-at-merge.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, codex/agents/amc-builder.md, codex/agents/amc-writer.md, codex/agents/amc-scout.md, codex/reference/host-codex.md, codex/tests/test_host_layer.py, codex/defaults.json, codex/AGENTS.md

Extra checks 1, 2, 3 and 5 hold. The frontmatter matches the decision, `gpt-6.1-sol` and `medium` are on the Codex list, and `files` are all under codex/. The brief covers everything the plan's `### Codex brief` lists and only the new features. Its edits match the three Claude briefs and plan rows 3, 6 and 8. The "Ask" pick-question reading holds against row 8: free text stays in the raw answer in `codex/scripts/amc_questions.py`. A `git grep` found no other codex/tests file pinning the agent files' or host-codex.md's text. Extra check 8 holds for the `test` command, but not for the Context line in note G1-2.

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/codex-brief.md:46 — Task item 3 cites `codex/agents/amc-scout.md` "(:82-84, the "Inspect" bullet)", but that file has 32 lines. The "Inspect" bullet is at :10-12, so the range is wrong (code path: `cat -n codex/agents/amc-scout.md`). Item 2 of the same brief cites a writer range that does hold; the item 4 ranges in note G1-3 are also off. New in this work. — Change the range to :10-12 and find the other places by phrase.
G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/codex-brief.md:98 — Context says to run the whole Codex suite once and "remove the temp folder after". Extra check 8 says a `test` removes nothing, and the project's convention is that a brief's test ending in `rm` is refused. The temp folder is git-ignored by its own `.gitignore` and needs no clean-up; the Claude briefs say nothing about removing it. Evidence: code path (`git check-ignore -v docs/supporting/temp/x` shows `docs/supporting/temp/.gitignore:1:*`). New in this work. — Delete "remove the temp folder after".
G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/codex-brief.md:56 — The "Subagent" claim "the paragraph at :97-98 about worktree paths" is off. `codex/reference/host-codex.md` :97-98 is the "Hand in the matching agents/amc-writer.md…" sentence. The sentence "Give the role's absolute worktree path…" is at :101-102. The "Ask" range :19-72 also runs into "## Approval" (:72), and "Ask" really ends at :70. The test slices by heading, so only the cited lines mislead. New in this work. — Cite :101-102, and add the new sentence in that paragraph.
G1-4 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/codex-brief.md:81 — Extra check 6: the Context's expected-strings list leaves out several items the Task tells the builder to write, so a minimal edit would pass `AgentRules`. Evidence: code path, comparing Task items 1 and 4 with the Context list. The missing assertions are:
- the builder's `<check> temp --root <worktree> --label brief-test` wording;
- "set it for every command that writes temporary files" and "Nothing under `/tmp`";
- the closing-prose sentence "One `proposal:` line per …";
- the writer's line format `- YYYY-MM-DD — idea — why it is not planned`;
- that the typed numbers are "not an authorization answer" and are recorded verbatim;
- that the "Subagent" sentence cites `<common-root>/reference/stage-common.md` → "Run boundary", and that the builder is told its path in the task.
New in this work. — Add each of these as an expected string, taken from the brief or the plan and not from the new text.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: lap 1 fix
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the decoded `test` parses with `bash -n -c` and holds no `rm`; the writers' stray check passed

I settled all four open notes from the diff. Running the dotted target read-only from the project root shows it resolves and fails only because the class is missing.

- **Dotted target:** `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest codex.tests.test_host_layer.AgentRules` imports the module, which is a namespace package with no `__init__`. It then errors with `module 'codex.tests.test_host_layer' has no attribute 'AgentRules'`, so it fails for the right reason.
- **`TMPDIR` and frontmatter:** `TMPDIR` is set to the `amc_check.py temp --label brief-test` folder for the unittest command. The frontmatter keeps the same shape as the decision's format. The heredoc anchors (`1. Work only inside`, `2. Read the brief`, `3. Do only the brief`, `4. A fake`, `End with exactly these lines`, `Deliverable scope`, `## Ask`, `## Approval`, `## Subagent`, `## Continue a subagent`, and the scout's two bullets) all exist in the current files, so a correct build reaches the check.

L1-3 [blocking] resolved
G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved

pass
