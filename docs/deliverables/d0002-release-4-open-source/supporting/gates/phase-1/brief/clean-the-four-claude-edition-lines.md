---
type: log
summary: Pre-review gate of phase-1/brief/clean-the-four-claude-edition-lines: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c` (both ok).

read: ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-four-claude-edition-lines.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-plugin-records.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-d0001-records.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-review-and-feedback-records.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc/AGENTS.md (lines 125-143), claude/AGENTS.md (lines 240-248), claude/scripts/amc_host.py (lines 44-52), claude/tests/test_host_layer.py (lines 252-262), claude/tests/test_usage.py (lines 452-462)

Judgement on the writer's readings:
- Reading 1 (scan before rewrite): accepted. The scan fails on the pre-build files, so the check proves the task. A rewrite first would pass before the build.
- Reading 2 (Claude suite only): not accepted, see G1-1.
- Reading 3 (rename check): accepted. The leftover search and the new-name presence check are independent of the code under test. The old-name pattern does not match the new name.
- Reading 4 (depends_on): accepted. It lists all three tool briefs.
- Reading 5 (TMPDIR): accepted. The folder is outside /tmp and outside the repo, and the removal is not inside `test`.

Extra checks:
- 1: pass. The wave, title and `files` match the row.
- 2: pass. The brief creates no new names, and its four files are disjoint from the other wave-4 briefs' folders.
- 3: pass. The first `test` check fails before the build, because the scan finds the short-name hits and pipefail is set. The expected values come from the plan and spec, and there is no `git diff` or `git status` comparison.
- 4: the brief adds no test the plan does not name. See G1-1 for the missing checks.
- 5: pass. The plan's four checks for this brief are in the text and in `test`.
- 6: pass.
- 7: pass. Brief 9's paths hold no claude/ file, and the labels file is lock-protected.
- 8: no personal data. The only grep hits in the draft are $HOME, ~/… and amc-probes.
- 9: pass. `--rewrite PATH...`, the `links: … 0 broken` line and `leak check: <n> files, <m> hits; run-time names: read` match the tool briefs. Exit 2 for a missing private list matches the plan.

Fact for the private list: ~/.config/amc/ does not exist on 2026-12-02. The brief's stop-and-report text covers the case where it is still absent at build.

notes:
G1-1 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-four-claude-edition-lines.md:10 — Trigger: the plan's `### Cleanup briefs (waves 4 and 5)` says "Each runs … Its test: … 3. the spec's `checks` pass", and the four sibling wave-4 briefs all run the spec's `checks`. This brief's `test` and line 63 run only the Claude suite. The brief 8 paragraph says "Its test: the claude suite passes, renamed test included", but it does not say "only". The plan's brief 7 and 9 paragraphs say "Its test adds …", which suggests the specific paragraphs extend item 3 rather than replace it. Consequence: the brief departs from general item 3 without the plan saying so, and the checks that guard the edit are weaker than the siblings'. Evidence: code path, plan `### Cleanup briefs` item 3 against the brief 8 paragraph. Origin: new in this work. — Change `test` and the line 54-62 check list to run all five spec `checks` (the three unittest suites with TMPDIR, `python3 tools/backlog.py check`, `claude plugin validate claude`), keeping the renamed-test check. Alternatively, keep the Claude suite only, but then drop the line 63 wording that says the plan names it for this brief, and report the reading as an open point for the plan's author.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator decoded the `test` value with `json.loads`, parsed it with `bash -n -c`, found no `rm`, parsed its inline Python, and ran its link comparison on throwaway git repos (results given to the checker in the task).
- Disposition (orchestrator, 2026-12-02): the reply ends with each given note resolved and no new note, without its `pass` line; no note is open and the gate passes. Its remark that the codex-plugin brief still needs its own L1-1 fix is out of date: that brief was fixed and passed in its rounds 3 and 4.

C8 is settled in this brief: the row's `.md` paths must equal those at the base, the check runs per file for every file, and the row expects no rename.

The diff settles both open items for this brief. G1-1 is resolved: the `test` and the check list now run all five spec checks, and the line that said the plan names only the Claude suite is gone. L1-1 is resolved for this brief's own test only: the new link comparison checks against the base tree, and the orchestrator's reproduction fails a link changed to `~/…`. The diff does not touch `clean-the-codex-plugin-records.md:10`, so that file's test still needs its own fix.

I found no new note on the changed lines.

read: diff

notes:
G1-1 [minor] resolved
L1-1 [minor] resolved

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`. The diff given is `git diff HEAD` (this revision, uncommitted), with the decision record `supporting/decisions/20261202T092856Z-briefs-phase-1-name-matching-ignores-case.md`.

read: diff, source-line grep output (claude/AGENTS.md, claude/scripts/amc_host.py, claude/tests/test_host_layer.py, claude/tests/test_usage.py lines matched by the named grep)

The diff changes only the summary, the "Do" paragraph and the Context bullet about the rewrite. The `test` value is untouched. No personal data or other project's short name was added.

- Reason for the rename: it is right. At claude/tests/test_usage.py:456 the name is `test_a_writer_pair_of_four_points_no_longer_refuses_26` (then with an other project's short name after `test_a_`), so `_` joins the short name to the rest of the name and it is not a whole word.
- Other lines: the claim holds. These are all whole-word upper-case forms the rewrite catches: claude/AGENTS.md:244, claude/scripts/amc_host.py:48, claude/tests/test_host_layer.py:257, and the docstring at claude/tests/test_usage.py:457.

pass
