---
type: log
summary: Pre-review gate of phase-1/wave-2/add-the-leak-checks-rewrite-mode: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: 9b90513a
- Send-backs: 0 of 2, revision: draft
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's five `checks` and `amc_check.py diff` against `amc/d0002/phase-1`, all ok; suites ran with `TMPDIR=~/Projects/amc-probes/gate-leak-2` and `PYTHONDONTWRITEBYTECODE=1`. Questions given: the builder's four open choices from its `unsettled:` line, and candidate C11.

read: ~/Projects/amc/.git/amc-worktrees/d0002/phase-1-add-the-leak-checks-rewrite-mode/docs/deliverables/d0002-release-4-open-source/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md, ~/Projects/amc/.git/amc-worktrees/d0002/phase-1-add-the-leak-checks-rewrite-mode/docs/deliverables/d0002-release-4-open-source/phase-1/plan.md (lines 77-186), ~/Projects/amc/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0002/phase-1-add-the-leak-checks-rewrite-mode/tools/leak_check.py, ~/Projects/amc/.git/amc-worktrees/d0002/phase-1-add-the-leak-checks-rewrite-mode/tools/test_leak_rewrite.py

Builder's items (the wave-3 brief was not read, as the task excludes it; item 5 rests on the plan's brief-3 text and the wave-2 brief):

1. Labels file in messages: matches. The brief says the message gives "the file's `~/…` path", and the default prints exactly that. The withheld segments and the `labels file` fallback for a path outside the home are the builder's extension. They follow the private-list precedent (EXPLICIT_SHOWN) and the "output never holds a name or the home path" rule, and neither document covers that case.
2. Rescan path for a renamed folder: matches. Rule 6 renames a tracked file's path "by the same rules", and `Lantern/plan.md` is path form for the never-flag word. The brief says "a PATH renamed by rule 6 is replaced by its new path", so mapping a folder PATH with a trailing `/` is the same rename its files get.
3. Files that are not UTF-8: matches. The brief says "A hit it does not rewrite … stays, reported as the scan reports it: exit 1". The path is still renamed, the text is left alone, and the rescan reports any hit left in it.
4. Chained rename: matches the brief's literal text. The brief says "a rename onto an existing tracked path is exit 2 before any write", and its gaps are to be "read simply". The code also refuses two files renamed onto one new path.
5. C11, a tracked file missing from the working tree: it needs a requirement the brief and plan do not give, so it goes to the owner.
   - What happens now: a missing source gives text=None, nothing is written for it, then `git mv` fails and `rewrite()` stops with exit 2 after earlier files are already written.
   - Brief 2 allows "write per file" and gives only the rename collision as a refusal before writing.
   - The plan's brief-3 sentence, "it computes every new text and rename first", sets "nothing is written" only for a broken link. Computing a new text and path does not check that the source exists on disk, so that sentence does not cover it.
   - The owner has to choose between exit 2 before any write, as the collision gap does, and skipping the file. Neither document says which.
   - Once chosen, it is a small precomputation check for brief 3's writer.

notes:
G1-1 [minor] tools/leak_check.py:240 — Trigger: `<home>` is followed directly by `.`, `-` or `_`, such as a sentence-ending `<home>.`. The `self.home` regex has `(?![A-Za-z0-9._-])`, so rule 2 does not make it `~`. Rule 4 then turns the user name into `user`, giving `/home/user followed by the words "a full stop"`, and the committed home-path pattern excepts only a segment that is exactly `user`, so it still flags that. Consequence: a hit remains and every rerun exits 1, while the brief says `<home>` becomes `~` with no follower condition. Evidence: code path (`Rewriter.__init__` and `names`), unverified by a run. Origin: new in this work. — Relax the follower lookahead so that `<home>` followed by `.`, `-` or `_` becomes `~` (or state why the stricter form is wanted), and add a test line with a sentence-ending home path.

## Round 2 (recheck)

- Checked: b1d22933
- Send-backs: 0 of 2, revision: fix of lap 1
- Commands before the checker, in the worktree: the brief's `test`, the spec's five `checks` and `amc_check.py diff`, all ok. Open items given: L1-1, L1-2, L1-3 and G1-1, with the fix builder's account of G1-1, and candidate C12. Diff: `git -C <worktree> diff 9b90513a..HEAD -- tools/leak_check.py tools/test_leak_check.py tools/test_leak_rewrite.py`.

notes:
L1-1 [blocking] resolved. The diff replaces the tilde-rewritten absolute path with `os.path.relpath(abspath(join(root, p)), top)` before `Rewriter.path`. The new `test_an_absolute_path_is_rescanned_at_its_files` covers an absolute file and an absolute folder.
L1-2 [blocking] resolved. `Rewriter.text` now maps both the file's folder and the link target through `self.path`, which is rule 6's mapping. The line and fragment suffixes are unaffected because the regex excludes `:` and `#`. The new test `test_rule_1_a_link_to_a_file_rule_6_renames_follows_the_new_path` covers `docs/Lantern.md`, `:3` and `#top`.
L1-3 [minor] resolved. The lookahead is now `(?![A-Za-z0-9]|[._-]+[A-Za-z0-9])`, so `<home>.` becomes `~.`. The new test `test_rule_2_a_home_path_ending_a_sentence_becomes_the_tilde` covers `.`, `...` and `_`, and checks that `<home>.old` and `<home>-2` stay as they are.
G1-1 [minor] resolved. This is the same lookahead change and test as L1-3. The builder's remainder (a letter or digit after the punctuation means another home folder) matches the code and the test.

Symlinked absolute PATH candidate: I recommend treating it as a separate case, not as L1-1 left unfixed, and sending it to the owner.
- L1-1's stated trigger was the home prefix becoming a literal `~` on an unrenamed path. That is gone: `rewrite()` now builds `rel` with `relpath(abspath(...), abspath(root))`, which is a purely lexical normalization.
- The symlink case is a different trigger, because `abspath` does not resolve symlinks.
- `tracked_files` passes the raw PATH to git, so git does the symlink handling itself.
- The consequence (a `../` path giving a false exit 0) is unverified. I read only the diff and could not probe it, and git might instead error on a path outside the repository.
- I did not read the brief or plan, so I cannot say whether they cover this.
- I raise no new note, since the issue is not on a line this diff changed for a reason on my list. The owner should decide whether to require `os.path.realpath` on both sides.

read: diff, tools/leak_check.py

## Round 3 (recheck)

- Checked: 7d6e414d
- Send-backs: 0 of 2, revision: fix of lap 2
- Commands before the checker, in the worktree: the brief's `test`, the spec's five `checks` and `amc_check.py diff`, all ok. Open items given: L2-1, the fix builder's `unsettled:` line (exit 1 on a link to a top-level never-flag file) and candidate C13. Diff: `git -C <worktree> diff b1d22933..HEAD -- tools/leak_check.py tools/test_leak_check.py tools/test_leak_rewrite.py`.

L2-1 is resolved by the diff. I read the diff and the brief's lines only, and did not rerun anything. The fix runs rule 5's names() pass only on the text between links, so a link target that rules 1 and 6 already settled is no longer relabelled. The new test test_rule_1_a_link_to_a_root_file_rule_6_keeps_still_reaches_it covers a root-level never-flag filename. It asserts that ../Lantern.md stays, that the file resolves, and that the exit code is 1.

A. Yes, exit 1 matches the brief. The brief's `## Task` says "A hit it does not rewrite ... stays, reported as the scan reports it: exit 1". Rule 6 leaves root-level Lantern.md alone, so the remaining ../Lantern.md path-segment hit stays and is reported. The test pins exit 1.

B. I read this as a separate case for the owner, not as L2-1 left unfixed.
- L2-1 was about the first run breaking a link, and that is fixed.
- The brief's "second run changes no file and exits 0" follows from a first run that ended at exit 0. Here the first run left a reported hit and exited 1.
- Rule 5 relabelling a hand-written relative link that holds a never-flag name was already how the pre-fix code behaved, so this is not a regression.
- The brief does not say what a relative link to a top-level never-flag file should become. The owner has to decide that behaviour.

I raise no new notes.

read: diff

notes:
L2-1 [blocking] resolved
