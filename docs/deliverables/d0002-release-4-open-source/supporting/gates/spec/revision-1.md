---
type: log
summary: "Pre-review gate of spec/revision-1: each round's checker notes, word for word."
---

# Gate: spec/revision-1

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Recorded through the leak check's rewrite, run on this record alone: the reply's `read:` line quoted absolute paths under the home folder; each is written from `~`.

Full check, gate round 1, of the d0002 spec draft (revision 1, adds phase 3) and docs/GLOSSARY.md. All five merge-stage decisions plus the revision request are covered. The figures check out: 562, 271 and 312 lines for the Python check and its two test files (1,145, which the spec gives as 562 + 583), and 17 lines for the grep prototype. The draft has no line-number citations into other documents.

Phase 2's approved text kept its meaning. Only three places touch it, and each is additive or explained:
- The Non-goals bullet gained "Phase 3 does not take it" (the marketplace entry).
- A new non-goal says phase open-source-files stays as approved.
- The Decisions line "Two phases: ..." gained "A third ... follows".
- The Checks bullet's "and after" is now qualified by the next bullet, which keeps the old leak-check command through phase 2's merge. Phase 2's own phase text is unchanged.

read: ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/supporting/intake.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051146Z-merge-phase-1-new-phase-3-for-phase-1-code-quality.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051651Z-merge-phase-1-phase-3-takes-new-backlog-and-known-issues.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051934Z-merge-phase-1-marketplace-stays-separate.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T053645Z-merge-phase-1-candidate-c4-phase-3-adds-sandbox-probe.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T054653Z-merge-phase-1-candidate-c18-phase-3-fixes-hand-in-paths.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T062850Z-merge-phase-1-spec-change-first-after-merge.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md, ~/Projects/amc/docs/KNOWN-ISSUES.md, ~/Projects/amc/docs/BACKLOG.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/closeout.md, ~/Projects/amc/claude/AGENTS.md, ~/Projects/amc/common/reference/stage-common.md, ~/Projects/amc/AGENTS.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-probes/grep-leakcheck/leak.sh, diff

notes:
G1-1 [blocking] docs/deliverables/d0002-release-4-open-source/spec.md:143-146 — The spec lists C6 among the issues "each fixed and its line removed". C6 is the never-flag word passing the check in plain prose. The same spec (`## Constraints`, run-time names bullet, lines 87-89) and the Decisions section say the check "never flags it in prose". Fixing C6 means flagging prose, which contradicts that rule. The spec admits "the records leave open how the two fit", so the plan writer has no defined end state for C6 (evidence: code path, the spec text itself). Origin: new in this work. Change: either say what "fixed" means for C6 (for example keep the prose rule and state that C6's line is removed because the user's decision now treats it as intended), or add a question for the user at plan time and state who answers it. Do not leave a contradicting requirement.

G1-2 [minor] docs/deliverables/d0002-release-4-open-source/spec.md:94-101, 132-139 — The acceptance examples are still described as "each a case in the leak check's tests", and the private-list rule still says the plan settles it "with a test". Phase 3 removes both test files and `python3 -m unittest discover -s tools` then runs only `tools/backlog.py`'s tests (lines 139, 201-202). The spec names no test for the grep script, so nothing proves the examples, the run-time names rule, the absent-private-list case or B117's two-word and compound forms (evidence: code path, no test file remains). The briefs' tests must fail before the build, so the plan writer needs a stated home for them. Origin: new in this work. Change: say where the grep script's cases live, for example one test file under `tools/` with synthetic folders, and that the acceptance examples and B117's forms are cases there.

G1-3 [minor] docs/deliverables/d0002-release-4-open-source/spec.md:150-153 — C18's scope is only `common/reference/stage-common.md` → `## Hand-in`, but other texts also tell subagents to take absolute paths:
- `common/reference/stage-common.md` line 51, the Documents bullet.
- `common/reference/stages/build.md` line 45, the builder's brief and worktree.
- `claude/agents/amc-checker.md`, `amc-writer.md`, `amc-scout.md`, `amc-designer.md` and `amc-builder.md`.
- `claude/reference/host-claude-intake.md`.
If only `## Hand-in` changes, those texts contradict it, and the checker's own task format (the draft's own `read:` rule) still has records quoting absolute paths. Files outside the project, namely the plugin's charter and glossaries, cannot be repo-relative at all, and the spec does not say how the hand-in gives them, or whether `~/…` or absolute is allowed in the task but kept out of records. So the stated aim (gate, review and closeout records quote no home path) may not be reached. Evidence: code path, git grep of "absolute" in those files. Origin: existing limitation that this work only partly addresses. Change: widen the C18 bullet to every text that tells a subagent to take absolute paths, or list the ones that stay and why. Say how plugin-root files are given, and that agents must not quote any absolute path in what they write, the `read:` line included. Also say how the `read:` line check in `Must read:` still holds with repo-relative paths.

G1-4 [minor] docs/GLOSSARY.md:22 — The new `hand-in` row says that until phase leak-check-rework merges the hand-in "gives absolute paths", and afterwards "each file in the project by repo-relative path". Files outside the project (plugin charter and glossaries) are neither. The row leaves the term undefined for them, which matters for G1-3. Origin: new in this work. Change: after the spec decides G1-3, add the rule for files outside the project to the row.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft

G1-1 [blocking] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved

Summary: the diff settles all four notes and I found no new note on a changed line.
- G1-1: the spec now defines C6's end state. The check keeps the path-form rule and still passes the word in prose, the `AGENTS.md` line covers it, and its known-issues line is removed. This matches the user's decision, and the Constraints bullet and Decisions entry agree with it.
- G1-2: the spec now names one test file under `tools/`, run by `python3 -m unittest discover -s tools`. Its cases are the acceptance examples, B117's two-word and compound forms, and the absent private list. The Checks and gate text match.
- G1-3: the C18 bullet now lists every text my grep found that tells a subagent to take absolute paths. These are the `common/reference/stage-common.md` Documents bullet and `## Hand-in`, `common/reference/stages/build.md` step 2, the five agents, and `claude/reference/host-claude-intake.md`.
  - It states that no subagent writes an absolute path into anything it writes, the `read:` line included, and that the `read:` check against `Must read:` still matches because both use the same form.
  - It lists what stays and why: `<plugin-root>`, `<common-root>`, and the `Plugin root:`, `Common root:` and `Host file:` lines of the plan-mode file.
  - It leaves the form for files outside the project to the plan, with `~/…` passing the leak check.
- G1-4: the glossary `hand-in` row now says the plan settles the form for files outside the project, and that no form lets a subagent write an absolute path. This matches the spec.

read: diff, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T080835Z-spec-c6-agents-line-covers-it.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T081239Z-spec-grep-script-one-test-file.md, git grep output for "absolute"

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations

I found nothing to note on the changed lines, and there were no open notes to settle.

- Script design (`risks.md` → `## 2. Live content and sandbox limits`): the added bullets cover every point of that mitigation. The script begins with `#!/bin/bash`. The run-time name list stays in memory, with no file written. The folders root and the private list's path are optional arguments or variables. The folders root being unreadable skips the run-time names and says so in the output. The tracked path check is part of the script's brief.
- Test file: it adds the unreadable-root case and calls the script with `bash`. It is still one file under `tools/`, so the one-test-file decision (`20261203T081239Z-spec-grep-script-one-test-file.md`) still holds.
- Phase records and brief order (`risks.md` → `## 5. Size and time`): these mitigations are applied.
  - The phase's own records are cleaned before the merge, by a step of a brief that the plan names.
  - The script and its test file come first.
  - The C18 edits are split by file group.
  - Each brief's test runs the script on the files that brief changes.
- Consistency: the `checks` edit now says the script and its test file are in the first brief. That agrees with the phase text and with the earlier decisions on the new phase and on the C6 `AGENTS.md` line.

I did not check the new "3402 tracked files, 0 hits" claim or the claim about earlier phases' merge-stage records against the repo. The diff gives them as facts at spec time, and no check was in scope.

read: diff, docs/deliverables/d0002-release-4-open-source/risks.md

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1

read: diff

L1-1 [blocking] resolved. The fix makes whoever commits any record in phase leak-check-rework's runs leak-check it before the commit. It names gate, review, decision, closeout and handoff-note records, and includes those written after the last brief. A home path is rewritten to `~/…`, and the cleanup is no longer a brief step.

L1-2 [minor] resolved. The spec now says the plan defines the compound boundary as an exception to the whole-word rule. It also requires a synthetic compound holding `EXF`, flagged, with `EXFIL` still not flagged, and the line 87 rule now points to B117's forms.

pass
