---
type: log
summary: Pre-review gate of spec/risks: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

read: ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/risks.md, ~/Projects/amc-release/common/reference/risk-questions.md, ~/Projects/amc-release/common/templates/risks.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md, ~/Projects/amc-release/claude/AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/docs/GLOSSARY.md. For the extra check I also ran `git ls-files`, `git grep` and `ls -d .github` on the project.

Evidence I checked and found sound:
- 67 tracked files under `claude common tools`.
- No `.github/` exists.
- `project-o` at `AGENTS.md:146`, `common/CHARTER.md:154` and `claude/PROPOSALS.md`; `project-o` at `claude/templates/progress.html:462`.
- `fixture@example.invalid` at `common/tests/test_deliverables.py:35`.
- `claude/AGENTS.md:53` is the directory-submission line.

One claim I could not check: my attempt to list `~/Projects` was denied, so I could not confirm that `project-o` and `project-q` are folder names there.

notes:
G1-1 [blocking] docs/deliverables/d0002-release-4-open-source/risks.md:3 — The report names another project in a file that goes into the public snapshot. The `summary:` on line 3 says `("project-o", "project-q")`, and section 4 (lines 59-61) repeats that "project-q" is a folder in `~/Projects`. The spec's Constraints say no committed file lists the other projects' names, and that this deliverable's own documents hold no personal data (spec.md, "Constraints", the "No committed file lists…" and "This deliverable's own documents…" bullets). The leak check's run-time pass would flag this file. Evidence: code path, from the spec text. Origin: new in this work. — Remove "project-q" from the summary and from section 4. Describe the problem without a name, for example "some project folder names are ordinary English words". Name the words only if the owner has approved them as exempt. Check that "project-o" is not another project's name before keeping it.
G1-2 [minor] docs/deliverables/d0002-release-4-open-source/risks.md:8 — The frontmatter says `low: 2`, but sections 2, 3 and 6 are each "Risk level: low", so the count is 3. Sections 4 and 5 give `medium: 2`, and section 1 is "none". The count contradicts the body, and the progress view reads these counts. Evidence: code path, counting the section levels. Origin: new in this work. — Set `low: 3`.
G1-3 [minor] docs/deliverables/d0002-release-4-open-source/risks.md:89 — Section 6 says "Verified tool facts" "was last checked with Claude Code 2.1.316 and Codex 0.165.0". That is only the heading's first date. `claude/AGENTS.md` has later checks: 2026-11-17 on Codex 0.167.2 (line 218) and 2026-11-19 on Claude Code 2.1.328 (line 251). The gap to `checked_with`, and so the case for low risk, is therefore smaller than stated. Evidence: `claude/AGENTS.md:86`, `218` and `251`. Origin: new in this work. — Give the latest recorded check, Claude Code 2.1.328 and Codex 0.167.2, and restate which facts the spec relies on.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft

G1-1 [blocking] resolved. The diff removes "project-q" from the summary and from section 4. It also removes the quoted "project-o" and "project-o" and replaces them with "Some project folder names are ordinary English words, and the words are not named here." A grep of the whole report for the removed project name finds nothing. No other project is named anywhere in the file.
G1-2 [minor] resolved. The frontmatter now says `low: 3`. That matches sections 2, 3 and 6, which are each "low". Sections 4 and 5 are medium (2) and section 1 is none.
G1-3 [minor] resolved. Section 6 now cites the first check (line 86, Claude Code 2.1.316 and Codex 0.165.0). It also cites the latest checks: Codex 0.167.2 on 2026-11-17 (line 218) and Claude Code 2.1.328 on 2026-11-19 (line 251). I confirmed all three lines in ~/Projects/amc-release/claude/AGENTS.md. The gaps to `checked_with` are stated correctly: 2.1.328 to 2.1.333 and 0.167.2 to 0.172.0. The spec's reliance is restated.
No new notes.

pass

## Round 3 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft (the report written anew for spec/revision-1)

read: ./docs/deliverables/d0002-release-4-open-source/risks.md, ~/Projects/amc-release/common/reference/risk-questions.md, ./docs/deliverables/d0002-release-4-open-source/spec.md, ~/Projects/amc-release/claude/AGENTS.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ./docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md

I also read ~/Projects/amc-probes/grep-leakcheck/leak.sh, ./docs/KNOWN-ISSUES.md, and lines in ~/Projects/amc-release/common/reference/stage-common.md, ~/Projects/amc-release/common/reference/stages/build.md and ~/Projects/amc-release/claude/agents/amc-builder.md.

The other evidence checks out against the files and commands I could run:
- Prototype script: it writes names.txt into the probe folder, hard-codes the private list path and ~/Projects, ends with cut -d: -f1,2, uses find -printf and <(...), and has no path check.
- Hand-in wording: stage-common.md lines 51 and 84 and the builder's step 1 still give absolute paths.
- Sizes: tools/leak_check.py is 562 lines, and the two test files are 271 + 312 = 583.
- Known issues: ./docs/KNOWN-ISSUES.md is 24 lines with 9 entries, and entries 5 to 9 are the five new ones.
- Setup: .github/ is absent, and the tools named are present on this machine.
- Not re-run: the suite timings and the validator output are the gate's; I did not re-run them.
- Frontmatter and cap: the counts match (medium 2, low 3, high 0). The report is 118 lines, under the 150 cap.

notes:
G3-1 [minor] ./docs/deliverables/d0002-release-4-open-source/risks.md:109 — Section 6 (b) says the worktree fact is "at line 85". In ~/Projects/amc-release/claude/AGENTS.md line 85 is blank. The fact is the first bullet of `## Verified tool facts`, lines 89 to 91, under the heading at line 84. A reader checking the evidence lands on the wrong line (evidence: code path, reading that file). Origin: new in this report. — Cite the fact by its section and first words (`## Verified tool facts`, first bullet, `isolation: worktree`) rather than by line number. Also drop (d), "subagents barred from writing under /tmp and the scratchpad", from the list of facts the spec relies on, or say where the spec uses it. The spec never mentions it, and it is not a bullet in `## Verified tool facts` on that point.

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of gate round 3

The diff settles G3-1, so I'm passing it. Section 6 (b) now cites the worktree fact by `## Verified tool facts`, first bullet, `isolation: worktree`, with no line number. Item (d), the /tmp and scratchpad fact, is gone and the count now reads "All three". I found no new problem on the changed lines.

G3-1 [minor] resolved

pass
