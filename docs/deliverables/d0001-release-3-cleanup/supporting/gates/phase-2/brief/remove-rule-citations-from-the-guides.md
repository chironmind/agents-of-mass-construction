---
type: log
summary: Pre-review gate of phase-2/brief/remove-rule-citations-from-the-guides: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): one minor note, G1-1. It goes to a fresh writer and is fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. Checked first: `grep -n RULE AGENTS.md`, less the lines with `RULE-` and a digit, finds lines 178 and 179. No known-issues line is written.

I found one minor gap in the brief and nothing else. Both extra checks pass.

Extra check 1: the brief's `wave` (1), title ("Remove rule citations from the guides") and `files` (`AGENTS.md`, `CLAUDE.md`, `claude/AGENTS.md`) match the plan's `## Briefs` row.

Extra check 2: `## New names` is "none". No other wave-1 brief creates a name this brief also creates. The other three briefs' files are disjoint from this one's.

I checked the brief's facts against the project's files. The id counts (22, 4 and 16), the heading and line positions, the 7 ids inside the `AMC:START` to `AMC:END` block, and the claims about which tests read the guides all hold. The leftover grep also covers the files the brief lists.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-rule-citations-from-the-guides.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-the-rule-citation-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/stop-the-backlog-check-reading-touches.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/write-codex-handoff-1.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-rule-citations-from-the-guides.md:34 — The brief says "Never write `RULE` anywhere in these files afterwards, not even in prose." But `AGENTS.md` lines 178-179, under `## Backlog` → "Touches are section keys", contain `RULE` without a digit: "a Markdown heading without its `(RULE-…)` list" and "a charter's `RULE-<n>`, or a glossary's term". The edit list names neither line, and the leftover grep `RULE-[0-9]+` does not match them. Trigger: a builder who follows the "never write RULE" line must rewrite these two bullets, with no instruction on how. Consequence: the builder either guesses a rewording or leaves them and breaks the brief's own rule. A reworded bullet may also misdescribe the section-key form `tools/backlog.py` `_heading` and `_md_keys` still use, because those lines document that form until phase `backlog-and-records`. Evidence: code path, `git grep -n RULE -- AGENTS.md` at lines 178-179. Origin: new in this work. To fix: add `AGENTS.md` 178-179 to the edit list and say what they become, for example drop "without its `(RULE-…)` list" and say "a charter rule id" in words. Or narrow line 34 to "no `RULE-<n>` id or `(RULE-…)` list", and widen the leftover grep to `RULE` so the check matches the sentence.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed the open notes. The checker finds each resolved and raises no new note: the gate passes. Nothing is deferred and no known-issues line is written.

Recheck round 2 on ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-rule-citations-from-the-guides.md: G1-1 is resolved by the diff, and I found no new note.

The writer took neither of your two options. The brief now says to keep `AGENTS.md` lines 178-179 unchanged, and it narrows line 34 to no `RULE-<n>` id, no `(RULE-…)` list and no `RULE id`. That removes the contradiction. A builder no longer has to reword the two bullets, and the "Touches are section keys" form that `tools/backlog.py` `_heading` and `_md_keys` still use stays accurate until phase `backlog-and-records`. I did not read the plan's Touches decision section, only the brief's own citation of it.

The writer also added a second leftover check, `git grep -n RULE -- AGENTS.md CLAUDE.md claude/AGENTS.md`, which must return only those two bullets. That covers the plain `RULE` match, so not widening the first grep is fine.

Besides lines 178-179, the only plain-`RULE` lines I saw in the current tree are `RULE-<n>` ids and one "RULE id" phrase. The existing edit list and the first grep already cover those. The line-152 "RULE-24's wording" case is also matched by the `RULE-[0-9]+` grep.

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed L1-1 of review lap 1 (`supporting/reviews/phase-2/briefs/lap-1.md`, triage in `triage.md` beside it) and proved the new `test` shape with stand-ins for each step. The checker finds it resolved and raises no new note: the gate passes. Review coverage: not re-reviewed until lap 2. No known-issues line is written.

The fix settles L1-1, so I raised no new note. I read the new `test:` line in the shell and traced each case.

- **Suites' status:** `s=$?` captures the status of the two suites joined by `&&`. If the first suite fails, the second is skipped and `s` holds the failing status. The `rm -rf` cleanup then runs and does not change `s`.
- **Leftover search:** `[ $s -eq 0 ] && ! git grep ...` is the last command, so its status is the test's exit status.
  - Suites pass and no citations remain: `git grep` exits 1, `!` turns that into 0, and the test succeeds.
  - Citations remain: `git grep` exits 0, `!` turns that into 1, and the test fails.
  - A suite failed: the `[` test fails, so the test fails.
- **Syntax:** the `{ ...; }` group is closed correctly, and the `mkdir -p … && { … }` wrapper skips everything if `mkdir` fails.

read: diff

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: RULE-16 small correction
- Commands (orchestrator, in the main checkout, both pass): `amc_check.py frontmatter <the brief>` (ok); `amc_check.py caps docs/deliverables/d0001-release-3-cleanup` (ok). The spec's `doc_checks` is empty.
- Diff given to the checker: `git diff da8eff03 -- docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-rule-citations-from-the-guides.md` (`da8eff03` is round 3's commit). It shows the `test` field, which is the correction (`4666ba71`), and `status: draft` to `status: approved`, which is the owner's approval of the brief set.
- Disposition (orchestrator, 2026-11-23): the note is the brief's builder's report, kept word for word as candidate issue C17 (`supporting/issue-candidates.md`): the brief's `test` exits 1 before and after the change, because `unittest discover -s <folder> -t .` refuses `claude/tests` and `common/tests`, which are not importable packages. The session confirmed it by running the command in the worktree at `7710b0f4` and on the phase branch, and ran the corrected command at both (exit 0 with the change, 1 without it) before ordering it. A fresh writer changed only the `test` field (`4666ba71`, "RULE-16 correction"): both ` -t .` removed, nothing else. The checker finds C17 resolved, both its lines, and raises no new note: the gate passes. No known-issues line is written.

Both C17 entries are resolved. The diff drops `-t .` from both `unittest discover` calls, which removes the cause of the failure on folders without `__init__.py`.

The diff brings in no new problem:
- The command is otherwise identical: the same `mkdir`, the same `TMPDIR` probe folder `b3`, the same two suites (`claude/tests`, then `common/tests`), and the same `s=$?`, `rm -rf` and `[ $s -eq 0 ] && ! git grep ...` tail with the same grep pattern and files.
- The only other change is `status: draft` to `approved`, which is expected.

notes:
C17 [minor] resolved
C17 [minor] resolved
