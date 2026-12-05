---
type: log
summary: Pre-review gate of phase-1/wave-4/clean-the-d0001-records: each round's checker notes, word for word.
---

## Round 1 (full, incomplete)

- Checked: 5af05a09
- Send-backs: 0 of 2, revision: draft
- Missing: docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, docs/deliverables/d0002-release-4-open-source/spec.md, docs/GLOSSARY.md
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's five `checks` and `amc_check.py diff` against `amc/d0002/phase-1`, all ok. The builder's `suppression:` lines: none.
- Reading: by the owner's decision `supporting/decisions/20261202T175022Z-build-phase-1-bulk-rewrites-swap-list-and-sample.md`, the checker reads a generated list of every distinct text swap and one-sided edit, and the full diff of a sample of files, instead of every touched file.

Round 1 (full), clean-the-d0001-records. I found one minor note and no blocking ones.

Swaps judged against the brief and the plan's rewrite rules. I opened the example of each non-trivial swap and read the full diff of all 5 sample files.
- Home path to `~`: 2169 swaps. Every one is a straight replacement, and in the sample files nothing else on the line changed.
- The user name to `user` inside `-home-<user name>-`: confirmed at demo-and-backlog-tools.md:12. The evidence's `user -> us` entry is that same swap, truncated to the changed piece.
- Project names to labels (project-a, project-p, project-v, project-t): the sample lines match the plan's labels, and the labels are used consistently across files. `project-t -> project-` is the `project-t -> project-t` swap, truncated to the changed piece.
- One-sided edits: 0. File statuses: all 175 are plain modifies, so there are no renames.
- Link-comparison claim: zero relative links is true. I searched the folder at both the base and HEAD for `](target)` links that are not http or `#` anchors. The only matches are regex fragments inside test strings, for example `[.](readiness_adoption|…)` and `['"](layout|index_hash)`. They are not markdown links, so `links resolved: base 0 now 0` is correct and the comparison missed nothing.

G1-1 [minor] docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T182501Z-intake-steering-no-compatibility.md:10 — Trigger: the rewrite swapped the bare word `project-p` to `project-p` in the user's verbatim answer, which wrote the project name as two words. Consequence: the line now reads "project-a and project-p". The second half of that project's name stays in the record, so the name is only partly masked. The same text is at supporting/intake.md:598, which has the same swap. Evidence: code path, the swap list's `'project-p' -> 'project-p'`, 2 swaps in 2 files, and `git grep -niE 'project-p|project-p'` on the folder, which finds exactly these two lines. Origin: new in this work (the rewrite's label rules). — Change the two lines to the label alone, "project-p", with no trailing "sky". Say so in the commit as a hand edit the brief's rewrite did not make. Or add a two-word variant to the labels so the rewrite masks it whole.

read: docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-d0001-records.md, docs/supporting/temp/gate-tools-20261202T155341Z-1/evidence-clean-the-d0001-records.md, diff
(diffs read for the 5 sample files. I did not open plan.md, spec.md or docs/GLOSSARY.md, because no swap needed them.)

notes:
G1-1 [minor] docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T182501Z-intake-steering-no-compatibility.md:10 — the bare word `project-p` was swapped to `project-p`, leaving "project-p" (same at supporting/intake.md:598), so half the project name stays — change both lines to the label alone, or add a two-word variant to the labels so it masks whole

## Round 2 (full)

- Checked: 5af05a09
- Send-backs: 0 of 2, revision: draft
- Commands before the checker, in the worktree: unchanged since round 1 (`Checked:` the same HEAD), all ok.
- Reading: by the owner's decision `supporting/decisions/20261202T175022Z-build-phase-1-bulk-rewrites-swap-list-and-sample.md`, the checker read a generated list of every distinct text swap and one-sided edit, and the full diff of a sample of files, instead of every touched file. Round 1's incomplete note G1-1 given to settle first.

read: docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-d0001-records.md, docs/deliverables/d0002-release-4-open-source/phase-1/plan.md (### Rewrite mode, ### Placeholders and labels, ### Spec-change proposal, ### Cleanup briefs), docs/deliverables/d0002-release-4-open-source/spec.md (## Constraints, ## Phases, ## Checks), docs/GLOSSARY.md, docs/supporting/temp/gate-tools-20261202T155341Z-1/evidence-clean-the-d0001-records.md, diff (the five sample files)

Every swap kind in the evidence file is one the brief and the plan's rewrite rules allow:
- the home path to `~`;
- the user name to `user`, including inside the transcript folder name, which becomes `-home-user-`;
- project names to labels.

The evidence lists no non-modify status and no one-sided edit. The sample diffs show no link change.

The "project-t" to "project-" swap is only the changed piece of a whole-word change from one project name to its label. The "user" to "us" swap is the user name becoming `user`.

notes:
G1-1 [minor] open — The two lines still read "project-a and project-p": the label replaced the bare word, so the second word of the two-word project name remains. They are docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T182501Z-intake-steering-no-compatibility.md:10 and docs/deliverables/d0001-release-3-cleanup/supporting/intake.md:598. Evidence: `code path`, the "project-p" to "project-p" swap in the evidence file, both lines confirmed by reading and by `git grep`. Origin: an existing limitation of the rewrite's whole-word rule, new in this change's output. The owner's decision 20261202T180652Z has this brief's fix builder fix it with a script over its own files, so it stays open until that fix.

## Round 3 (recheck)

- Checked: 6d4f3263
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's five `checks` and `amc_check.py diff` against `amc/d0002/phase-1`, all ok. Notes given: G1-1, word for word, with the owner's decision `supporting/decisions/20261202T180652Z-build-phase-1-two-word-name-leftovers-scripted-fix-per-brief.md`; diff `git diff 5af05a09..HEAD -- docs/deliverables/d0001-release-3-cleanup/`.

G1-1 [minor] resolved. The fix diff (5af05a09..HEAD, pathspec docs/deliverables/d0001-release-3-cleanup/) touches exactly the two named lines: supporting/decisions/20261122T182501Z-intake-steering-no-compatibility.md:10 and supporting/intake.md:598. Each changes only "project-a and project-p" to "project-a and project-p". The sentence still reads sensibly. The script diff shows only the folder limit differs from the gated script (the usage comment on line 1 and the ls-files pathspec on line 21). The dry run of the fix script prints "a: 0 in 0 files, b: 0 in 0 files, c: 0 in 0 files". The session's counter reads 0 for all three classes for clean-the-d0001-records. The same counter shows nonzero counts only for clean-the-other-supporting-records-and-the-backlog, another brief that this fix does not touch. The fix does what decision 20261202T180652Z says (the label alone, by a script over this brief's own files) and nothing else. No new notes.

read: diff, ~/Projects/amc-probes/wave-4-codex-plugin-fix/fix.py (diff -q only), ~/Projects/amc-probes/wave-4-d0001-fix/fix.py (diff and dry run), docs/supporting/temp/gate-tools-20261202T155341Z-1/residue.py (run), docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T180652Z-build-phase-1-two-word-name-leftovers-scripted-fix-per-brief.md

pass
