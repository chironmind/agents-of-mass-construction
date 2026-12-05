---
type: log
summary: Pre-review gate of phase-1/plan: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

Round 1 (full) on the phase 1 plan of d0002. Notes first, then answers to the four extra checks.

read: docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, docs/GLOSSARY.md, docs/deliverables/d0002-release-4-open-source/spec.md, docs/deliverables/d0002-release-4-open-source/risks.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232058Z-spec-leak-check-private-list.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232219Z-spec-leak-check-start.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232241Z-spec-codeql-dropped.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232717Z-spec-codex-constraint-scoped.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T233339Z-spec-candidate-c1-path-form.md, docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md, docs/deliverables/d0002-release-4-open-source/supporting/phase-1-spec-change.md, AGENTS.md, ~/Projects/amc-release/common/templates/plan.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, docs/PROPOSALS.md; also git grep and git ls-files over tracked files, and tools/backlog.py and claude/tests/test_usage.py for the extra checks.

## Extra-check answers

1. Tests pinning each row's behaviour. Rows 3-6 and 8 are records and the backlog. I found no test in `common/tests`, `claude/tests` or `tools` that reads the real records, `docs/BACKLOG.md`, the `amc_host.py` comment or the `claude/AGENTS.md` bullet.
   - Row 7's two test files are in its files. The old test name appears only in `claude/tests/test_usage.py`.
   - Row 2 does not list `tools/test_leak_check.py`, which pins the scan it changes (note G1-1).
   - `tools/test_backlog.py` uses synthetic repos only. But `tools/backlog.py` checks that each quote is word for word in its cited file, which couples brief 6 to briefs 3-5 (note G1-7).
2. Session work and what is left to the user.
   - The plan assigns no stage work to the session beyond the closeout's addition to `checks`, which the spec gives it.
   - After brief 8, "the orchestrator decides the fix" is an unplanned decision (note G1-2).
   - The user-name placeholder `user` is a decision, so leaving it to the user is correct.
   - The private list needs the user: the never-flag words and the always-flag short names are the user's knowledge or decision.
   - The labels file is more than the rule allows (note G1-3). The labels follow a form the plan already suggests, and the other-project folder names can be listed by an agent. Only the choice of form, and which project each short name belongs to, is the user's. The plan also has no step that checks both files exist before wave 3 (note G1-3).
3. Candidate C2. As written, the plan does not let the phase merge with the leak check in `checks`. See note G1-2.
4. Personal data in the plan and the two glossary lines: none found.
   - Checked by `grep -c` on the plan and on `git diff docs/GLOSSARY.md`, against the user name and the project names known to me.
   - The only `/home/` text in the plan is the placeholders `<user name>` and `private`.
   - `git grep` finds no tracked file outside `docs/supporting` and `docs/deliverables` holding the user name or a home path.

## Notes

notes:
G1-1 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/plan.md:246 — Brief 2 changes `tools/leak_check.py`'s main entry and options, so the scan behaviour that `tools/test_leak_check.py` pins is behaviour it changes. That test file is in no part of row 2's files. Plan line 212-213 argues it "passes unedited", but RULE-7 and the stage rule put every existing test that pins the behaviour a brief changes into its files. Evidence: code path (plan lines 139 and 212-213 against the row). Origin: new in this work. — Add `tools/test_leak_check.py` to row 2's files (wave 2, so no shared-file conflict with wave 1) and keep the "passes unedited" test line.
G1-2 [blocking] docs/deliverables/d0002-release-4-open-source/phase-1/plan.md:203-208 — Candidate C2, not settled. As written the plan does not let phase 1 merge with the leak check in `checks`.
  - **What fails.** The closeout adds the check to `checks`, so the merge-time run scans every tracked file. Records written after brief 8 stay in no brief: brief 8's own gate record, the wave 4 review laps, the closeout, and the raw review exchanges.
  - **The paths.** Gate records name read files by absolute path (evidence: reproduced, 149 of d0001's records). The Codex reviewer's raw replies, kept word for word, may also hold absolute paths (unverified).
  - **Gaps in the plan.** The plan answers only "the merge's checks may flag them; the orchestrator decides the fix". That decision is left unplanned, and the closeout's rule is that a failure is fixed by a new brief (RULE-10).
  - **A second hole.** Brief 8's files (plan line 252) omit `docs/deliverables/d0002-release-4-open-source/phase-1/` (the plan, briefs and closeout). A hit there makes brief 8 "stop and report" with no brief that may fix it.
  - **Origin.** Existing limitation, first noticed in this plan. The lap prompts and the writers' tasks are not yet checked for repo-relative paths.
  — Replace the "After brief 8" bullets with a defined step, for example:
    - Add `docs/deliverables/d0002-release-4-open-source/phase-1/` to brief 8's files.
    - Name the session's order after the last record: run `python3 tools/leak_check.py` on `docs/deliverables/d0002-release-4-open-source/`, and on a hit run `--rewrite` on that folder in a bookkeeping commit before the closeout adds the command to `checks`.
    - Say that every gate-record, writer and Codex lap prompt asks for paths repo-relative or from `~/`.
    - Or name a fifth-wave fix brief for it.
G1-3 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/plan.md:142-152 — The labels file is left to the user, though the rule leaves the user only what needs their account, a secret or a decision. Its content is the folder names (`ls ~/Projects`, which an agent can read) mapped to a form the plan already proposes. Only approving that form, and saying which project each short name belongs to, is the user's decision. Separately, nothing says who checks that both files exist before wave 3, and no stop falls there by default (stops: each plan and each merge). Builders then get exit 2 (plan line 152), and the plan does not say what the session does next. Evidence: code path (plan lines 149-152 and RULE-4). Origin: new in this work. — Ask at the plan stop only for the form of the labels and the short names with their projects. Have an agent write the labels file after the answer. Add a step before wave 3 where the session confirms both files exist and raises a blocker if not.
G1-4 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/plan.md:88-89 — The plan makes an unlistable projects folder exit 2, "never a fallback". The spec's risk report (`docs/deliverables/d0002-release-4-open-source/risks.md` → `## 2. Live content and sandbox limits`) recommends the opposite: treat an unreadable `~/Projects` as "run-time names not checked" and say so, so that a sandboxed lap does not fail. The plan does not mention the report or say why it differs. Whether builder and reviewer sandboxes can list `~/Projects` and read `~/.config/amc/` is not looked up, though wave 3 depends on it. Evidence: unverified (the sandbox behaviour); the contradiction is code path (the plan against the risk report). Origin: new in this work. — Say in the plan why the exit-2 choice overrides that mitigation (the cleanup tests must not pass without the names). Add a note on the sandbox facts, checked by a read-only command or named as unchecked.
G1-5 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/plan.md:41 and 215-216 — The plan says the renamed file `run1-<project>-proposals.md` is named by one file, `docs/supporting/demo-restart/plan.md`, at line 35. `git grep -n -F` of its basename finds that file at lines 35 and 156. The row 6 files hold the file, so the rename is covered, but the stated fact is incomplete. Evidence: reproduced (`git grep -n -F` of the basename). Origin: new in this work. — State both lines, or drop the line number (see G1-6).
G1-6 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/plan.md:41, 44-46 and 50-52 — Documents are cited by line numbers instead of a section heading: `docs/supporting/demo-restart/plan.md:35`, the decision record "lines 6 and 8", and `claude/tests/test_host_layer.py:244-249` and `:223-229`. For the records, the line cites also go stale once brief 3-6 and brief 8 rewrite them. Evidence: code path (the quoted lines). Origin: new in this work. — Cite by the heading or the quoted wording. The decision record has no heading, so quote its text. For code files keep the `<file>::<test name>` form.
G1-7 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/plan.md:186-188 — Brief 6 adds `python3 tools/backlog.py check` to its test, and brief 6 rewrites `docs/BACKLOG.md`. That check requires each cited quote word for word in the repo file it cites (`tools/backlog.py:171-190`). If a BACKLOG quote that holds a hit cites a record in the folders of briefs 3, 4 or 5, those run in parallel in separate worktrees. Brief 6's worktree then holds the rewritten quote and the unrewritten source, and the check fails until the others have merged. The plan did not look up whether any BACKLOG quote with a hit cites such a file. Evidence: code path (`tools/backlog.py` quote check). The actual quotes are not verified. Origin: new in this work. — Look up the cited sources of the BACKLOG quotes that hold a hit (`git grep`, repo-relative). Either confirm they sit in brief 6's folders, or move `backlog.py check` to brief 8's test.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft

Recheck of the send-back 1 fix for phase-1/plan, d0002. Diff read: `git diff 291b3a80 -- docs/deliverables/d0002-release-4-open-source/phase-1/plan.md docs/GLOSSARY.md`.

Departure (a), no names asked at the plan stop and an optional `always <name> <folder>` form instead. It holds against the decision record and the spec's `## Constraints`. The record says "Nothing private is committed", and an answer at a stop is committed word for word. The form keeps the mapping inside the private file, which is outside the repo. I raise no note.

Departure (b), the rewrite mode writes the labels file at `~/.config/amc/leak-check-labels.txt` itself. It conflicts with the builder's rules, so I raise G2-1.

C2 and C3 are both settled inside this plan by the new section "Records written after brief 8 (candidate C2)", checked as follows.
- The fix loop it relies on matches the merge stage's `## Checks on the phase branch` in the plugin's `common/reference/stages/merge.md`: one question, "add", a new last wave, then the closeout redrafted and the checks rerun.
- The fix brief's files cover `supporting/`, `phase-1/` and `docs/supporting/amc-notes.md`.
- Brief 8's files now include `phase-1/`.
- The new facts hold: `git grep` finds no home path or user name under the d0002 folder except placeholders, and B78 and B87 cite `docs/supporting/claude-usage-feedback/interview.md` and `docs/supporting/release-3-feedback/feedback.md`, both in row 6's files.

read: diff, ~/Projects/amc-release/claude/agents/amc-builder.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232058Z-spec-leak-check-private-list.md, docs/deliverables/d0002-release-4-open-source/spec.md, docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md, ~/Projects/amc-release/common/reference/stages/merge.md

notes:
G1-1 [minor] resolved
G1-2 [blocking] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved
G1-5 [minor] resolved
G1-6 [minor] resolved
G1-7 [minor] resolved
G2-1 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/plan.md:157-160 and 268-269 — Wave 3's briefs 3 to 7 run the rewrite, which writes `~/.config/amc/leak-check-labels.txt`, a file outside the builder's worktree and outside each brief's files. `amc-builder.md` rule 1 says "Work only inside your worktree", and rule 3 says "change only the paths in its `files`". The plan says only "No brief lists a file outside the repo; the labels file is the rewrite's own write". Neither the builder rules nor the plan tells a wave 3 builder this write is expected. Evidence: code path (builder rules 1 and 3 against plan lines 157-160 and 268-269). A builder may stop and report, or flag it as out of scope. Origin: new in this work. — Say in the plan that each of briefs 3 to 7 must state in its text that the rewrite's one write to the labels file outside the worktree is expected and allowed. Or have the session create the labels file once after wave 2, so no wave 3 builder writes outside its worktree.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations

read: diff, docs/deliverables/d0002-release-4-open-source/phase-1/risks.md (at 6a9a6081, sections 2 and 5), docs/deliverables/d0002-release-4-open-source/risks.md (sections 2 and 5 headings, section 2 body), ~/Projects/amc-release/claude/agents/amc-builder.md, docs/deliverables/d0002-release-4-open-source/phase-1/plan.md (git grep lines)

Checked and fine:
- G2-1 is settled. The plan now says that each cleanup brief states in its text that the rewrite's one write to the labels file outside the worktree is expected and allowed. It cites builder rules 1 and 3. The records-after-brief-9 brief gets the same sentence.
- Section 2 mitigation: the user writes the private list at the plan stop, with its approval. The plan assigns no work to the session. The user keeps only the private list, which holds names that may not be committed.
- Section 5 mitigation: brief 2 is split in two, and cleanup builders read only the summary lines and `| head`. Both are applied as written.
- Brief, wave and row numbers are consistent: 9 briefs in 5 waves, and the closing table matches the rows. The briefs in wave 4 (4 to 8) share no file. Test files shared across briefs 1, 2 and 3 fall in waves 1, 2 and 3, so they are in different waves.

notes:
G2-1 [minor] resolved
G3-1 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/plan.md:129 and :178 — The plan cites a bare `risks.md` → `## 5. Size and time` and `## 2. Live content and sandbox limits`. The spec-level report (`docs/deliverables/d0002-release-4-open-source/risks.md`) has the same two section headings as the phase report (`docs/deliverables/d0002-release-4-open-source/phase-1/risks.md`). Nowhere else does the plan name or define `risks.md`: `git grep` finds only these two citations. A reader cannot tell which report is meant. The spec-level section 2 is rated low and proposes "run-time names not checked". The phase section 2 is rated medium and asks for the private list at the plan stop. The plan's wording follows the phase report. Evidence: code path (the two headings, and `git grep` of the plan). Origin: new in this work, since the revision added both citations. — Cite `phase-1/risks.md` in both places.
G3-2 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/plan.md:101-104 — The revision removed the citation that G1-4 asked for. G1-4 asked the plan to mention the spec-level report's proposal ("run-time names not checked" when the projects folder cannot be listed) and say why exit 2 differs. The reasoning stays: the pass would be weaker, and the Codex sandbox blocks neither read. But the plan no longer says a proposal exists, or where. The citation did point at the spec-level report: its section 2 is the one that holds that proposal, and the phase report's section 2 does not. So the removal was a mistake, and the plan no longer meets G1-4. Evidence: code path (the spec-level report's section 2 against the plan's lines). Origin: an incomplete earlier fix (G1-4 was resolved in round 2 and the revision undid it). — Restore one clause: "The spec-level risk report (`risks.md` → `## 2. Live content and sandbox limits`) proposes 'run-time names not checked' here; not taken, because …". Do not move the clause below the 300-line cap: fit it by shortening the same sentence.

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1

All four given notes are resolved, and I found no new note. The plan is 300 lines.

**L1-1 [blocking] resolved.**
- Brief 9 now has a never-flag step that reads the never-flag words from the private list and their labels from the labels file. Under `docs/deliverables/d0002-release-4-open-source/supporting/` it replaces each whole word, case ignored, and prints counts only. A word with no label stops it with nothing written.
- The scan's never-flag rule stays, and rule 5 keeps the word in prose, so the approved exemption is preserved.
- The step's test is a read-only count of 0 over the deliverable's folder. The records-after-brief-9 rule covers new records: writers' prompts get the ban, and the closeout's cleanup brief repeats the step.
- Ordinary English: the word whole-word matches only in the three `supporting/` files (the two decision records and `supporting/gates/spec/risks.md`), on 8 lines. I read all 8, and every one names the word as a folder or project. There are 19 occurrences ignoring case: 15 capitalised (6, 6, 3) and 4 lower-case, all in the gate record. So there is no ordinary-English use to wrongly replace, and the plan's "15 times" counts the capitalised form only, with the lower-case form named separately.
- Nothing else under the deliverable's folder matches, so the count-0 test is attainable.
- A word with no label stops the step with nothing written, which is a safe failure.

**L1-2 [blocking] resolved.**
- The email exception is now an exact list: `users.noreply.github.com`, `example.com`, `example.net`, `example.org`, `example.invalid` and `example.inval`.
- The plan's facts match `git grep` over tracked files: 90 at `example.invalid`, 6 at `example.inval` and 1 noreply, and no other domain.
- The test list now flags an address at a domain that only contains a listed one.
- Change 1 in `docs/deliverables/d0002-release-4-open-source/supporting/phase-1-spec-change.md` and the proposed glossary line use the same list, so the plan and the proposal do not contradict.

**G3-1 [minor] resolved.** Both citations now read `docs/deliverables/d0002-release-4-open-source/phase-1/risks.md` and the sections `## 5. Size and time` and `## 2. Live content and sandbox limits`.

**G3-2 [minor] resolved.** The plan cites `docs/deliverables/d0002-release-4-open-source/risks.md` → `## 2. Live content and sandbox limits`, says it proposes "run-time names not checked", and gives the reason for not taking it. The plan stays at 300 lines.

**Candidate C6, as you asked.** Candidate C1's decision record (`supporting/decisions/20261201T233339Z-spec-candidate-c1-path-form.md`) covers C6's issue. Its question was that the leak check never flags the word, so a real reference to the folder would go unflagged. The answer was "Catch it in path form (Recommended)", with the plain word in prose left unflagged. That is the same disposition C6 describes: a new prose mention is still not flagged. One difference is that C6 also proposes listing it as a known issue to revisit. C1's chosen option did not do that, because the "leave it open" option was not taken. The owner's private-list decision (`supporting/decisions/20261201T232058Z-spec-leak-check-private-list.md`) also keeps that word out of the committed patterns.

read: diff, docs/deliverables/d0002-release-4-open-source/supporting/phase-1-spec-change.md (diff), docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232058Z-spec-leak-check-private-list.md, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T233339Z-spec-candidate-c1-path-form.md, docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md (C6), docs/deliverables/d0002-release-4-open-source/phase-1/plan.md (lines 131-148, grep)

pass

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`. The diff given is `git diff HEAD` (this revision, uncommitted), with the decision record `supporting/decisions/20261202T092856Z-briefs-phase-1-name-matching-ignores-case.md`.
- Disposition (orchestrator, 2026-12-02): the reply puts `pass` first and its `read:` line last; it raises no note, so the gate passes.

pass

Checked the diff, with these results:
- The plan diff is exactly three edits. Line 96 now says names match "ignoring case, as a whole word". Line 117 adds "a project name in lower case flagged" to brief 1's tests. Brief 8's bullet (line 229) gets the new reason: the rewrite misses the short name in the `def` line because `_` joins it to the rest of the name, which is the whole-word rule.
- The plan is 300 lines, within its cap.
- The plan agrees with the spec and the two briefs. The spec and briefs 1 and 8 carry the same change. A grep of the plan, the briefs and the spec finds no leftover "case-sensitive" wording.
- Brief 8's reason is right. `[A-Za-z0-9_]` boundaries mean the short name inside `test_..._<short>_...` is not a whole word, so the rewrite misses it. Matching ignoring case would otherwise have caught it.
- No personal data was added.

read: diff, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T092856Z-briefs-phase-1-name-matching-ignores-case.md

## Round 6 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`. The diff given is `git diff e0cc8c25 -- <the plan>` (this revision, uncommitted), with the decision record `supporting/decisions/20261202T113423Z-build-phase-1-c10-explicit-private-list-must-exist.md` and brief 1's parallel change as boundary evidence.

read: diff, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T113423Z-build-phase-1-c10-explicit-private-list-must-exist.md, docs/deliverables/d0002-release-4-open-source/spec.md (lines 41-114), brief-1 diff

I checked each point in your list. One wording note on the plan remains.

- Decision's change: the diff makes it and nothing else. An explicit `--private-list FILE` that is missing or unreadable gives exit 2, prints `cannot read the private list`, names no path and scans nothing. The default path absent, a hidden `~/.config` included, stays committed patterns only with the summary saying so, which is CI's mode. The tests list gains the explicit-file case and keeps the default case, renamed "default private list absent".
- Line 121: the reflow only joins the two lines of the "dot-folder ... `ChironMind` never flagged; a file beside the folders not read" bullet. Its text is unchanged.
- Spec constraints: nothing new is output, and no committed pattern or path changes.
- Brief 1: the two agree on behaviour. The brief says "does not exist or cannot be read" and its test line says "stdout or stderr". The plan's test line names no stream, so the two do not conflict. The plan's rule that output is asserted on stdout applies to the no-leak assertion only.

notes:
G6-1 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/plan.md:102 — The plan says "`--private-list FILE` absent or unreadable: a setup error". "Absent" can be read as the option not being given, which is the default case and is meant to stay committed-patterns-only. A builder reading it that way would make a missing default exit 2, and CI would fail. The next sentence, "The default absent ...", reduces the risk but does not remove it. Evidence: code path, reading of the text. New in this work. — Change the plan to the brief's wording: "`--private-list FILE` given and FILE does not exist or cannot be read: a setup error". The brief needs no change. Reflowing the line stays within the cap if the text is kept the same length.

## Round 7 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits (minor fix of round 6's G6-1)
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`. The diff given is `git diff 44befaa7 -- <the plan>` (uncommitted), with G6-1 word for word.

I read only the diff. G6-1 is resolved. The `--private-list FILE` sentence now reads "given and FILE does not exist or cannot be read: a setup error, exit 2, printing `cannot read the private list`, naming no path, nothing scanned". That settles the ambiguity. The reflow of lines 101-104 keeps the other words unchanged. The sentence about the default being absent is the same, and the "any other line is exit 2 naming its line number" clause is only rewrapped. The diff adds no new problem.

read: diff

pass
