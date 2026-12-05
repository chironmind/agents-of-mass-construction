---
type: log
summary: Pre-review gate of phase-2/brief/remove-rule-citations-from-the-checker-the-host-file-and-their-test: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): one minor note, G1-1. It goes to a fresh writer and is fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. Checked first: the draft's `test` (line 10) ends in a bare `git grep -nE 'RULE-[0-9]+' -- <3 files>` after `;`. No known-issues line is written.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-scripts-templates-and-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-other-agents-skills-and-templates.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-scripts-and-their-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/fix-the-plugin-glossaries-to-match-the-lean-charter.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

Extra checks: (1) wave 3, title and `files` match the plan's row. (2) No `## New names` entry or task overlaps another wave-3 brief. All seven wave-3 briefs have disjoint files and create no names. I also checked the draft's facts against the source: the id lines in `claude/agents/amc-checker.md` and `claude/tests/test_host_layer.py`, the pinned strings at 183, 256 and 199-202, and `host-claude.md`'s 32 id lines. They match.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md:10 — The `test` command ends with a bare `git grep -nE 'RULE-[0-9]+' -- <3 files>`, so its exit status is the grep's, not the suites'. Trigger: run `test` at any build state. Consequence: the grep always finds the `ADDENDUM` and `assertNotIn` hits, so it exits 0. A failing suite (a pin like `## Scratch` or `ReviewLap.section` left unchanged) is masked, and the command passes with the task undone. Evidence: code path, the command's last `;`-joined item. The briefs for 9 and 10 and the glossary brief capture `rc=$?`/`test $rc -eq 0`, and brief 9 negates the grep with `!`. Origin: new in this work. — Change `test` to capture the suites' status and check the grep's output against the two allowed hits, for example: `rc=$?; rm -rf ...; [ $rc -eq 0 ] && [ "$(git grep -nE 'RULE-[0-9]+' -- <3 files> | grep -vc -e ADDENDUM-line -e 'assertNotIn')" = 0 ]`. At minimum, make the suites' status decide the result.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed the open notes. The checker finds each resolved and raises no new note: the gate passes. Nothing is deferred and no known-issues line is written.

read: docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md (diff), claude/tests/test_host_layer.py (lines 180-231)

The fix settles G1-1. The `test` command now chains the two suites with `&&` and saves their status in `rc=$?`. It runs `rm -rf` after that, then ends with `[ $rc -eq 0 ] && [ "$(…)" = 0 ]`. A failing suite therefore fails the command, and a failure in the first suite skips the second.

The grep is also checked now. `grep -vc -e 'ADDENDUM = ' -e 'assertNotIn'` counts the hits that are neither the `ADDENDUM` line nor an `assertNotIn` line, and the command passes only when that count is 0. The tree still has exactly those two lines allowed through: line 187 starts `ADDENDUM = """- **RULE-3…` and line 227 is the `assertNotIn("**RULE-3 The reviewer**…")`. The other hits (97, 150-151, 183, 196, 243-244, 256, 295, 300) are the ones this brief's task removes, so the command still fails while the task is undone.

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 3
- Disposition (orchestrator, 2026-11-23): the orchestrator found review finding L3-2's defect (an escaped quote in `test`, which AMC's parser does not unescape; `docs/BACKLOG.md` → B57) in this brief too (`supporting/reviews/phase-2/briefs/triage.md`, "Lap 3"). A fresh writer removed it and proved the command as `parse_frontmatter_text` returns it. The checker finds it settled and raises no new note: the gate passes. Review coverage: not re-reviewed until lap 4. No known-issues line is written.

The fix works. The parsed `test` holds no double quote or backslash, and its exit status behaves as the check requires against the current tree.

- **Parsed `test`:** I read the output of the parse command. It has no `"` and no `\`, and the `$(…)` is now unquoted: `[ $(… | grep -vc …) -eq 0 ]`.
- **Both suites required:** the `rc=$?` capture and the `[ $rc -eq 0 ] &&` guard are unchanged, so both suites are still required.
- **Two allowed hits:** the `git grep … | grep -vc -e 'ADDENDUM = ' -e 'assertNotIn'` part is unchanged apart from the quoting. It prints a single integer, so the unquoted `-eq 0` is safe. It exits non-zero while leftovers exist, and at the current tree it prints 55 because the cleanup is not yet done. It accepts only the two allowed hits.
- **No new problem on the changed line.**

pass
