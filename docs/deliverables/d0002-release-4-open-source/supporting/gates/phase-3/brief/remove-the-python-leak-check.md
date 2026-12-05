---
type: log
summary: Pre-review gate of phase-3/brief/remove-the-python-leak-check: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the staged draft found 0 hits

read: ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/remove-the-python-leak-check.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md, ./docs/deliverables/d0002-release-4-open-source/spec.md, ./docs/GLOSSARY.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/give-repo-relative-paths-in-the-common-procedures.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/give-repo-relative-paths-in-the-agent-files.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

I did not run the decoded `test`. I read the brief's checks against today's `ci.yml`, `docs/KNOWN-ISSUES.md` and a whole-repo `git grep`.

- **Extra check 1:** wave, title and `files` match the plan row.
- **Extra check 2:** no overlap. This brief creates nothing, and neither brief of its wave creates a name. `docs/KNOWN-ISSUES.md` is also edited by brief 6, but that is wave 3, so it follows this brief.
- **Check 4:** the plan's minimum for brief 2 is covered. The test checks the three files are gone, `ci.yml` has the run line and no `leak_check`, and `docs/KNOWN-ISSUES.md` has 6 entries and the leftover search is clean. It also checks each of the four removed lines by its text and each of the six kept lines by a string.
- **Check 5:** it fails before the build. `tools/leak_check.py` exists today, so the first `test ! -e` stops it. `ci.yml:46` names `leak_check`. `docs/KNOWN-ISSUES.md` has 10 `- ` lines (8 to 26), and four lines name `tools/leak_check.py`. Nothing relies on `git diff` or `git status`.
- **Check 6:** the C6 line stays here, and the test asserts it. The count of 6 then drops to 5 in brief 6. Brief 1 removes `## B117`, the only `docs/BACKLOG.md` line that names a removed thing. The leftover search reproduces the plan's list. Today it also finds `docs/GLOSSARY.md`, `docs/deliverables/`, `ci.yml`, `docs/KNOWN-ISSUES.md` and the three files this brief deletes. No file under the Codex edition's folder matches.
- **Check 7:** `depends_on: [wave-1/add-the-grep-leak-check]`, sonnet and medium fit the task and the plan's `## Waves`. Under `common/tests`, `claude/tests` and `tools`, `git grep` finds no test that reads `ci.yml` or quotes a removed entry. The `docs/KNOWN-ISSUES.md` tests use fixtures, so `## Tests that pin this behaviour` holds.
- **Check 8:** there is no `rm`, scratch is under `$HOME/Projects/amc-probes/`, and the leftover search is `git grep`. The hand-pattern advice matches plan C22.
- **Check 9:** the brief holds no absolute home path, user name, email or other project's name.
- **Check 10:** all four readings agree with the plan and spec.
  - The leak run covers only `ci.yml` and `docs/KNOWN-ISSUES.md`.
  - The count of 6 is this brief's.
  - The leftover check depends on brief 1 having removed `## B117`.
  - The whole-repo `git grep` covers the Codex edition's folder without naming it.

notes:
G1-1 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/remove-the-python-leak-check.md:10 — The Task and Context say "No other line of the file changes" for `ci.yml`, and that each deleted `docs/KNOWN-ISSUES.md` line goes "with the blank line after each". The `test` pins neither (code path: the `grep -A2 '^      - name: Leak check$'` check and the `grep -c '^- '` count). A builder who also deleted the step's `if: ${{ !cancelled() }}` line (`ci.yml:45`) still passes, because `-A2` still reaches the run line. A builder who left a doubled blank line in `docs/KNOWN-ISSUES.md` also passes. Origin: new in this work. — Add a check that the `if: ${{ !cancelled() }}` line directly follows `- name: Leak check`. Then either assert `ci.yml` has the same line count (46 lines) as today, or check there are no two consecutive blank lines in `docs/KNOWN-ISSUES.md`.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the brief found 0 hits

G1-1 [minor] resolved

Evidence: the new `test` in ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/remove-the-python-leak-check.md adds three checks:
- `grep -A1 '^      - name: Leak check$' $ci | tail -n 1 | grep -qxF '        if: ${{ !cancelled() }}'` requires the `if` line directly after the step name, so deleting ./.github/workflows/ci.yml:45 now fails the test.
- `test "$(wc -l < $ci)" = 46` pins the `ci.yml` line count. `ci.yml` is 46 lines today, and a one-line command swap keeps it at 46.
- `test "$(wc -l < $ki)" = 18` pins the line count of ./docs/KNOWN-ISSUES.md, so a doubled or missing blank line fails.

New-value checks:
- 18 for ./docs/KNOWN-ISSUES.md: the file is 26 lines today. The four deleted entries are lines 18, 20, 22 and 24, each followed by a blank line, and the last entry (line 26) is untouched. 26 − 8 = 18, so the value is correct. The `6` entry count also holds.
- 46 for ./.github/workflows/ci.yml: the Leak check step is lines 44-46, and the command change replaces line 46 in place. The value is correct.
- "brief 6 later takes it to 16": brief 6 (./docs/deliverables/d0002-release-4-open-source/phase-3/wave-3/add-the-agents-line-and-the-sandbox-fact.md, item 3) removes the C6 entry plus its blank-line separator, which is 2 lines, and leaves 5 entries. 18 − 2 = 16, so it agrees with brief 6.

No new notes.

read: diff, ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/remove-the-python-leak-check.md, ./.github/workflows/ci.yml, ./docs/KNOWN-ISSUES.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-3/add-the-agents-line-and-the-sandbox-fact.md

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: small correction (the counts after wave 1's newline-path known issues line, candidate C27)
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, and the leak check on the brief found 0 hits

read: docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/remove-the-python-leak-check.md (diff only), docs/KNOWN-ISSUES.md

I checked each corrected number by hand against the current docs/KNOWN-ISSUES.md.

- Today's counts: `grep -c '^- '` gives 11 and `wc -l` gives 28. That is a 7-line head (front matter, blank, title, blank) plus 11 entries with 10 blank lines between them, which comes to 28.
- After this brief: deleting four entries and their four blank lines leaves 7 entries in 20 lines. After brief 6 removes the C6 entry and its blank line, it is 6 entries in 18 lines. Both match the brief.
- The four deleted entries: the brief's four strings (C11, C12, C13, C14) each match exactly one entry, at lines 18, 20, 22 and 24. Those four are the only lines in the file naming `leak_check`, `test_leak` or `leak-check-labels`. So the test's `! grep -q 'leak_check'` holds once they are gone, and the newline-path entry does not trip it.
- The kept list: the test names seven strings: Phone, Progress, B37, B38, C6 (`a new record that names your ordinary-word project folder`), SECURITY.md, and the newline-path entry (`a tracked file whose path holds a newline`). That is exactly the seven entries that stay. The kept-entry check does not name any deleted entry, and the newline string matches once.
- Failure cases: the test fails if a kept entry is lost, because the kept-list loop and the `7` count both catch it. It fails if a blank line is doubled or dropped, because the `20` line count catches it. It passes on a correct build.
- Everything else in the diff: the only other changes are `status: approved`, "five" becoming "six" for the other kept entries, and the prose counts (7/6, 20/18, 28 less 8). Nothing else changed meaning.

pass
