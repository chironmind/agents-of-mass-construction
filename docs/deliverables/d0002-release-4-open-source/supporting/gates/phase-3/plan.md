---
type: log
summary: Pre-review gate of phase-3/plan: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

Check 7: the plan leaves C21 and C22 open and records no disposition for either. Neither gap stops the next stage, so I raise no note on either.
- C21: the plan's "Open:" paragraph says the form does not cover a file outside both the project and the home folder. No planned run has one. If it were settled, the plan would give such a file as the path the task gives it, noting that the leak check passes it because it holds no home path.
- C22: the plan records the GNU-versus-ugrep difference only as fact F2 and tells no brief to use `bash -c` or `/usr/bin/grep`. Settling it would mean one line in brief 1's hand-in.

The writer's own report (the classifier refusing the labels-file read) is in G1-1. The plan does not cover a file outside both folders, as the writer said, and I take that as C21.

Checks 1, 3, 4, 5, 6 and 8 produced no note. Check 2 produced no note beyond G1-1. The details:
- Check 1: no test file pins the "absolute path" text, `## Hand-in`, or `ci.yml`. `./claude/tests/test_host_layer.py` is in rows 4 and 5, in different waves. `./common/tests/test_common_layer.py` only keeps the reference files host-neutral.
- Check 3: no two briefs in the same wave share a file.
- Check 4: every file naming `leak_check.py`, the two test files, or the B117 mention is in a row's files, or is `./docs/GLOSSARY.md` or a record, which the plan says stay. No file under `codex/` names a removed thing.
- Check 5: the untracked-path exit answers C19, and the two-word and joined forms answer B117.
- Check 6: the plan covers phase 3 from the spec, including C19, B117's forms, the five known-issue lines, C4 and C18. It adds nothing outside phase 3. The known-issue counts are right: 10 entries now, 6 after brief 2, 5 after brief 6.
- Check 8: the plan and the glossary lines show no absolute path, user name, non-noreply email, or other project's name. The test's synthetic `Orchard`, `Lantern` and `toolbox` match no folder here or private-list word.

read: ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md, ./docs/GLOSSARY.md, ./docs/deliverables/d0002-release-4-open-source/spec.md, ./docs/deliverables/d0002-release-4-open-source/phase-2/closeout.md, ./docs/deliverables/d0002-release-4-open-source/risks.md, ./docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051146Z-merge-phase-1-new-phase-3-for-phase-1-code-quality.md, ./docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051651Z-merge-phase-1-phase-3-takes-new-backlog-and-known-issues.md, ./docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051934Z-merge-phase-1-marketplace-stays-separate.md, ./docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T053645Z-merge-phase-1-candidate-c4-phase-3-adds-sandbox-probe.md, ./docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T054653Z-merge-phase-1-candidate-c18-phase-3-fixes-hand-in-paths.md, ./docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T080835Z-spec-c6-agents-line-covers-it.md, ./docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T081239Z-spec-grep-script-one-test-file.md, ./docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T122223Z-merge-phase-2-candidate-c19-phase-3-covers-untracked-paths.md, ./docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232058Z-spec-leak-check-private-list.md, ./docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T233339Z-spec-candidate-c1-path-form.md, ./docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T180652Z-build-phase-1-two-word-name-leftovers-scripted-fix-per-brief.md, ./docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T182911Z-build-phase-1-backlog-two-word-gap-priority.md, ./docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md (## C4, ## C6, ## C11 to ## C14, ## C18, ## C19, ## C21, ## C22), ./docs/BACKLOG.md (## B117), ./docs/KNOWN-ISSUES.md, ./docs/PROPOSALS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ./docs/deliverables/d0002-release-4-open-source/supporting/phase-3-spec-change.md

notes:
G1-1 [blocking] ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md:121-124 — Brief 1 depends on a read the writer says the auto-mode classifier refused (the labels file). The brief's test requires the whole repo to pass, which needs that one line rewritten. If the builder's read is refused too, the plan says only "stop and report in `unsettled:`". Brief 1 can then never pass its test, and waves 2 and 3 never start. Evidence: code path (the writer's refusal, as reported; whether the builder is refused is unverified). Origin: new in this work. The replacement text is also available by read-only commands. The record's line 66 quotes a test name that `claude/tests/test_usage.py:456` now holds without the short name (`test_a_writer_pair_of_four_points_no_longer_refuses_26`). Change: have the plan give the builder the rewrite from `git grep` of that test name, with no labels-file read. If the labels file stays the source, name what the builder does when the read is refused, so brief 1's test still passes.
G1-2 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md:88-90 — The "Text" bullet names only two mechanisms: rules 2 and 5 as one `git grep -P`, and rule 4's line break as one awk pass. It does not say how rule 1 (the committed patterns) and rule 3 (a never-flag word as a path segment) are applied to file text. It also does not say how rule 4's same-line form (spaces or tabs) is applied. A brief writer who follows it literally leaves out rules the acceptance examples and test cases 1, 2 and 4 need. Evidence: code path (the plan's own rule list against its Text bullet). Origin: new in this work. Change: say that every listed file's text gets rules 1 to 5, and name where rules 1 and 3 and rule 4's same-line form run.
G1-3 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md:121-124 and :244 — Brief 1 holds the script, an 8-case test file that builds a repo, folders and a private list in each case, the B117 removal, and the record rewrite. The 150-line cap on a brief document and "one short task" are at risk, since the brief must carry all five rules, the output formats and the eight cases. Evidence: unverified (no brief exists yet). Origin: new in this work. Change: if a brief writer finds it over the cap, split the B117 removal and the record rewrite into a later wave-1-dependent brief. Or say in the plan that the brief carries the rules by pointing to the plan's `### The grep script (brief 1)` section.
G1-4 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md:17-50 — `./docs/deliverables/d0002-release-4-open-source/risks.md` → `## 6. Tool facts` asks phase 3's plan to re-run `claude plugin validate claude` after phase 2's README lands and confirm fact (a). The plan re-probes fact (c) only (F5) and says nothing about (a), or why it is skipped. Evidence: code path (the risk report's mitigation against the Facts list). Origin: new in this work; the consequence is unknown, since phase 3 does not rest on (a). Change: add the result of that run to the Facts, or say why it is not needed.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft

read: diff, ./docs/deliverables/d0002-release-4-open-source/supporting/phase-3-spec-change.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md (grep only)

All four notes are resolved by the diff.

- G1-1: the plan now gives the builder the rewrite from `git grep -n test_a_writer_pair_of_four_points` (it returns `./claude/tests/test_usage.py:456`) and says the labels file is not read. F3 records the Python comparison showing the record's name matches line 456 at `8efa662d^`. The replacement text holds no short name.
- G1-2: the Text bullet now runs rules 1 to 5 on every listed file's text. It names where rule 1's three patterns, rule 3's never-flag words and rule 4's same-line form run. Rule 4's line-break form stays in the awk pass.
- G1-3: brief 1's `## Context` now cites the `### The grep script (brief 1)` section by heading instead of copying it, to stay within 150 lines.
- G1-4: F9 records the `claude plugin validate claude` run with phase 2's README.md committed. It exits 0 with warnings and takes README.md and LICENSE from the repo root.

Change 3 in the spec-change record (the glossary's `hand-in` entry) agrees with the plan's C21 settlement. Change 3 limits the `~/…` form to a file under the home folder and points to `### C18: the hand-in's path form`, which exists. The plan's new bullet for a file outside both the project and the home folder does not contradict it. Change 3 needs no change.

I raised no new note. The plan's new "(C22)" cite points at a candidate issue in `./docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md`.

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1

L1-1 [blocking] resolved
L1-2 [blocking] resolved

pass
