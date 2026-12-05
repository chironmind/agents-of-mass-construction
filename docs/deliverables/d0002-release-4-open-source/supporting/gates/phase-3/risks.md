---
type: log
summary: Pre-review gate of phase-3/risks: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

read: ./docs/deliverables/d0002-release-4-open-source/phase-3/risks.md, ~/Projects/amc-release/common/reference/risk-questions.md, ~/Projects/amc-release/common/templates/risks.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md, ./docs/deliverables/d0002-release-4-open-source/spec.md, ~/Projects/amc-release/claude/AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ./docs/GLOSSARY.md

Evidence re-run: `git config --get commit.gpgsign` (true), `git --version` (2.43.0), `ldd /usr/bin/git` (libpcre2-8), `awk -W version` (mawk 1.3.4), `claude --version` (2.1.334), `codex --version` (0.172.0), `command -v` for bash, git, python3, awk and ldd, the `ci.yml` pins and `runs-on` and `permissions`, the TMPDIR docstrings in `tools/test_*.py`, and `python3 -B tools/leak_check.py` on the plan (0 hits). All match the report, except the points in the notes below.

notes:
G1-1 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/risks.md:9 — The frontmatter says `low: 3`, but the sections carry four low answers (§2, §4, §5, §6; §1 and §3 are none). The `summary:` line also leaves out the missing-tools drift in §4. Trigger: a reader or script takes the counts from the frontmatter. Consequence: the report's totals disagree with its own sections. Evidence: code path, counting the "Risk level" lines. Origin: new in this work. — Set `low: 4` and add the §4 risk (CI's one-patch-older Claude Code pin) to the summary.
G1-2 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/risks.md:38 — The mitigation says to run the test file as "the two files it replaces do", citing a TMPDIR docstring. The only two files with that docstring are `tools/test_leak_check.py` and `tools/test_backlog.py`; I re-ran the grep. `test_backlog.py` is not replaced, and `tools/test_leak_rewrite.py` has no such line. The same mismatch is in the §2 evidence, which names `test_backlog.py` among the files that "document" this. Trigger: a brief writer copies the instruction as written. Consequence: it points at a file the plan does not replace. Evidence: `grep -n TMPDIR tools/test_*.py`. Origin: new in this work. — Say "as `tools/test_leak_check.py` and `tools/test_backlog.py` do", and drop "it replaces".
G1-3 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/risks.md:68 — The report says the 36-pattern grep ran "over 3455 tracked files (plan F4)", but plan F4 says 3451, and `git ls-files | wc -l` now gives 3456. Trigger: the figure is read as a citation of F4. Consequence: the quoted number matches neither the plan nor the tree. Evidence: reproduced (`git ls-files | wc -l` → 3456; plan line 34). Origin: new in this work. — Quote F4's 3451, or say the count is the tree's current one and re-time it.
G1-4 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/risks.md:85 — The mitigation cites "Brief 4's check that the agent text lets a file tool receive an absolute path joined in that call only". The plan's "Each brief's test" for briefs 3, 4 and 5 lists no such check; it asks only that the removed "absolute" phrases are gone, the new form's words are present, and the suite passes. Trigger: a reader relies on a check that the briefs do not have. Consequence: the F6 mitigation rests on a test that does not exist. Evidence: code path, plan `### Each brief's test`. Origin: new in this work. — Say that no brief's test covers the F6 fallback, or recommend adding one to brief 4's test line.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of gate round 1

G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1

The changed line now agrees with the plan. The plan's list now has cases 1 to 9, and `risks.md` says "9 cases". I found nothing else the plan's diff made stale. I checked the report lines that mention cases, output form and path form.

- **Case numbers:** the "case 6" cite in section 3 (the private list absent) matches the plan.
- **Output form:** no report line quotes the output form. The `git ls-files` mention in section 2 is about staging in the throwaway test repos, which the plan's diff left unchanged.
- **Path form:** the report's remaining path lines are the F6 / C18 relative-path form in section 6. They do not depend on the plan's change to the `../…` form for a file outside both the project and the home folder.

read: diff

pass
