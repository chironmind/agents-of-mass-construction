---
type: log
summary: Pre-review gate of phase-7/brief/add-the-barrier-backlog-entries: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): no blocking note. G1-1 to G1-3 are minor, as the checker tagged them, and are fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. They go to a fresh writer as send-back 1. No severity is changed. Orchestrator evidence, from the draft's `test` line (`:10`): `show B63 | grep -q -F 'reports a deleted path still named elsewhere'` greps a phrase that is in B63's title, which the `list` check already requires (G1-1); the per-entry loop's `( … ) || exit 1` sits directly in the outer subshell, ahead of `s=$?; rm -rf $P` (G1-2); the last check is `git diff HEAD -- docs/BACKLOG.md` (G1-3). The orchestrator did not run `tools/backlog.py`. The gate's commands passed (`frontmatter`, `caps`; the spec's `doc_checks` is empty). The `read:` line holds every path under the task's `Must read:`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-1/add-the-barrier-backlog-entries.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-1/split-the-shared-stage-procedures-by-when-they-are-read.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-1/trim-the-risk-questions.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/docs/BACKLOG.md (tail, B62), ~/Projects/amc/docs/templates/backlog-entry.md, ~/Projects/amc/tools/backlog.py (parts), ~/Projects/amc/tools/test_backlog.py (:80-86), ~/Projects/amc/common/scripts/amc_check.py (:355), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (gaps section, Q20)

Checks:
- Check 1: wave 1, title and `files` match row 3.
- Check 2: no collision. The brief says `## New names` is `none`, and the other two wave-1 briefs create `stage-documents.md` and nothing else.
- Check 3, the facts and fields:
  - The fields match the plan and pass `check`'s rules: Area `common` is valid, and the Source path exists. The quote is in the intake record word for word, and that file holds no `## B<n> · ` headings.
  - B62 is at `docs/BACKLOG.md:1965-1991`, the last line. `def cmd_diff` is at `amc_check.py:355`. The file has 62 `## B` headings now, so 64 after the edit.
  - The `test` calls only `check`, `list` and `show`, and all three exist. The strings it greps for match what they print.
  - No test pins the behaviour; I found no `BACKLOG` in `common/tests`, `claude/tests` or `codex/tests`.
- Check 4a: the intake gives Q20 no date. The quote is word for word at `intake.md` Q20 (`**Answer:** Sentences now, scripts later (Recommended)`). Date 2026-11-22 is the plan's, so the reading holds. The "dated later" remark is the writer's own and is not in the brief.
- Check 4b: the plan fixes no sentence wording for "What is known". It says only "the gap's 'Proposed' text and its sentence's row". The bullets are consistent with G3 and G5, so the reading is supported.

notes:
G1-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/wave-1/add-the-barrier-backlog-entries.md:10 — Problem: the `test`'s `show B63 | grep -q -F 'reports a deleted path still named elsewhere'` is also the B63 title, and `show` prints the heading line. The check therefore passes with the title alone. The test requires no "What is known" content for B63 beyond `check`'s non-empty rule, and none of the fixed `cmd_diff` or "Proposed" content for B64. Neither is required, though the task says to write it. Evidence: code path (`cmd_show` prints from the `## B63 · <title>` line; `cmd_list` and `check` do not read the bullets). Origin: new in this work. Change: grep a phrase that is in B63's bullet and not in its title. Example: `'reports a deleted path still named elsewhere'` taken from a "Proposed:" line, e.g. `grep -F 'Proposed:'`. Add a similar check for B64's bullets, and require `cmd_diff` in "What is known" if the brief wants it.
G1-2 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/wave-1/add-the-barrier-backlog-entries.md:10 — Problem: `for b in B63 B64; do ( ... ) || exit 1; done` sits inside the outer `( ...; s=$?; rm -rf $P; exit $s )`. A failed entry check runs `exit 1` in the outer subshell. That skips `s=$?; rm -rf $P`, so the probe folder stays. This breaks the plan's rule "removes it last keeping the exit status" on a failing run. Evidence: code path (bash `exit` in a subshell ends that subshell; the `||` is not wrapped). Origin: new in this work. Change: wrap the loop in its own parentheses, `( for b ...; done )`, or use a form that does not exit the outer subshell, e.g. `|| false` in a function.
G1-3 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/wave-1/add-the-barrier-backlog-entries.md:10 — Problem: `! git diff HEAD -- docs/BACKLOG.md | grep -E '^-[^-]'` checks nothing once the builder has committed. `git diff HEAD` is then empty, so the "no line removed" check passes whatever the edit did. It does not fail on a correct build, but it is vacuous for the remove-nothing requirement. `AGENTS.md` and RULE-15 have the builder commit before the gate. Evidence: code path. Origin: new in this work. Change: diff against the phase branch, e.g. `git diff amc/d0001/phase-7...HEAD -- docs/BACKLOG.md` (or `git diff <base> -- docs/BACKLOG.md`), which still reports removed lines after a commit.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): pass; G1-1 to G1-3 are resolved and no new note is raised. The fix writer's own report, kept here: for G1-3 it used `git diff $(git merge-base main HEAD) -- docs/BACKLOG.md`, not the note's `amc/d0001/phase-7...HEAD` form, which the checker finds sound (the base is `39f7a348`, and nothing else on the phase branch changes the file); the brief's "Leftover check" line states the same command; the brief is 56 lines. The checker's caveat, kept: B63's `- Proposed:` line is long and must stay one bullet line for the `test`'s anchored grep, which the brief tells the builder. The gate's commands passed (`frontmatter`, `caps`), and the orchestrator decoded the `test` value with Python's `json.loads` and ran `bash -n -c` on the result: both pass. The writers' stray check for this batch passed.

All three notes are resolved. I read the diff, `cmd_show`, B62, and the intake gap text, and ran the read-only git checks. I did not run the `test` itself.

- **G1-1 [minor] resolved.** The title-only grep is gone.
  - New checks: both entries need `^- Today.*cmd_diff`. B63 needs `^- Proposed:.*reports a deleted path still named elsewhere`, and B64 needs `^- Proposed:.*lists every added suppression for the checker` and `^- Proposed:.*never fails`.
  - Why they can pass: `cmd_show` prints the whole entry text, and B62 writes its "What is known" bullets at top level as `- ...`. So an entry's `- Today` and `- Proposed:` bullets are lines of its `show` output. The brief's two bullet lines tell the builder to start them with `- Today` and `- Proposed:`.
  - Where the phrases come from: intake gaps G3 and G5 ("Proposed", about lines 6 and 24-25 of the 374-400 range). "never fails" is the brief's own rendering of intake's "lists, never fails" (the "lists, never fails" sentence is from intake G5), and the brief tells the builder to write it.
  - Each new check sits in the `&&` chain, so a failure fails the `test`.
  - One caveat that does not change the verdict: the `show` line for B63's `- Proposed:` is long in the plan and might wrap in the builder's text. The builder is told to keep it as one bullet line.
- **G1-2 [minor] resolved.** The entry-field loop is now wrapped as `( for b ...; done )`, and the new `cmd_diff` loop is wrapped too. An `exit 1` therefore ends only that inner subshell. The chain then fails, and control reaches `s=$?; rm -rf $P; exit $s`, so the probe folder is removed on failure.
- **G1-3 [minor] resolved.** The check is now `git diff $(git merge-base main HEAD) -- docs/BACKLOG.md`. `git merge-base main HEAD` is `39f7a348`, the point where the phase branch left `main`. The diff compares that base to the working tree, so it reports a removed line both before and after the builder commits.
  - Nothing else on the phase branch changes the file: `git log 39f7a348..HEAD -- docs/BACKLOG.md` is empty. That matches the plan's "`docs/BACKLOG.md` changes by row 3 only".
  - The writer's choice of `merge-base main` over my `amc/d0001/phase-7...HEAD` form is sound for this brief. That form would also be empty if the builder committed on the phase branch itself.

read: diff, ~/Projects/amc/tools/backlog.py, ~/Projects/amc/docs/BACKLOG.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/intake.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md

pass

## Round 3 (recheck)

- Checked: 1b7f37f1
- Send-backs: 0 of 2, revision: RULE-16 correction (G1-1 and G1-2 of the change's gate, build stage)
- Commands (orchestrator, main checkout): `amc_check.py frontmatter` on the brief and `caps` on the deliverable pass; the spec names no `doc_checks`. The diff from `b64bf527` changes two lines, the "Today" sub-bullets of the B63 and B64 points; the `test` line is untouched and still decodes with `json.loads` and parses with `bash -n`. The writer's stray check passed (only the brief changed).
- The notes are those of gate round 1 of the change built from this brief (`supporting/gates/phase-7/wave-1/add-the-barrier-backlog-entries.md` → `## Round 1 (full)`), not this record's own round 1 notes, which round 2 resolved. The correction is committed as `1b7f37f1` (`build phase 7: RULE-16 correction: …`).
- Disposition (orchestrator, 2026-11-29): pass. Both notes are resolved for the brief and no new note is raised. The change's fix builder now writes the two bullets as the brief gives them (send-back 1 of 2 on the change), and the change's round 2 rechecks that.

Both corrected bullets now say something that stays true once wave 3 merges, so I found nothing to raise on the changed lines. I read the diff and plan.md rows 6 and 7, and did not open `amc_check.py`.

- B63 bullet: it now says `cmd_diff` checks paths against `files` only, so nothing checks that the plan put the files that name what a row deletes or renames into `files`. It also says `stages/plan.md` → "Draft" asks for those files from phase `procedures`, as a sentence. Row 6 adds exactly that sentence ("for each name, file or section a row deletes or renames, it searches the project (`git grep`) and puts every file that names it in that row's files"), and no row adds a script check. The bullet starts `- Today` and holds `cmd_diff`, as the `test` requires.
- B64 bullet: it now says the checker notes an added suppression whose reason neither the brief nor the builder's `suppression:` lines give (from phase `procedures`). It adds that nothing lists the added suppressions for the checker, and that `cmd_diff` checks paths only. Row 7 adds that checker note to `amc-checker.md` → "full", and no wave 3 row adds a gate listing. The bullet starts `- Today` and holds `cmd_diff`.
- Test lines: the `test` line is unchanged, and the gate confirmed the frontmatter is byte for byte as before.

read: diff, plan.md (Waves rows 3, 6, 7)

notes:
G1-1 [minor] resolved
G1-2 [minor] resolved
