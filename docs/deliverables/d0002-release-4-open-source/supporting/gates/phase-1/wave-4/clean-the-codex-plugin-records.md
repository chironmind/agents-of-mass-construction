---
type: log
summary: Pre-review gate of phase-1/wave-4/clean-the-codex-plugin-records: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: b07fa780
- Send-backs: 0 of 2, revision: draft
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's five `checks` and `amc_check.py diff` against `amc/d0002/phase-1`, all ok. The builder's `suppression:` lines: none.
- Reading: by the owner's decision `supporting/decisions/20261202T175022Z-build-phase-1-bulk-rewrites-swap-list-and-sample.md`, the checker read a generated list of every distinct text swap and one-sided edit, and the full diff of a sample of files, instead of every touched file.

read: docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-plugin-records.md, docs/deliverables/d0002-release-4-open-source/phase-1/plan.md (`### Rewrite mode`, `### Placeholders and labels`, `### Cleanup briefs`), docs/deliverables/d0002-release-4-open-source/spec.md (`## Goals`, `## Constraints`), docs/GLOSSARY.md, docs/supporting/temp/gate-tools-20261202T155341Z-1/evidence-clean-the-codex-plugin-records.md, diff of docs/supporting/codex-plugin/demo-run-6/legacy-audit-command.json, diff of docs/supporting/codex-plugin/investigation.md, diff of docs/supporting/codex-plugin/demo-runbook.md

I judged each swap against the brief and the plan's rewrite rules. I opened the evidence file's example for the home-path swap and the three swaps for the other project's name and the user name, in the sample diffs. I ran no further `git diff` or `git grep`.

- Home path to `~` (1123 swaps, 84 files): this is rewrite rule 2. The sample diffs show `~/Projects/...` and `~/.claude/...` paths, with `~/Projects/amc/...` kept. The brief's link comparison printed 85 resolved links at the base and 85 now.
- Other project's name to its label (645 swaps in 55 files, and 164 swaps in 69 files): this is rule 5. The evidence shows only the changed piece, as the lower-case and capitalised halves of one name. Both become the same label, which matches the labels file's `project-<letter>` form from the plan's `### Placeholders and labels`. The sample diffs show the lower-case and capitalised forms ending up as one label in prose, in the transcript-folder path and in a JSON argument. The JSON stays valid.
- User name to `user` (17 swaps, 3 files): this is rule 4, plus rule 3 for the transcript-folder form, which the runbook diff shows as `-home-user-Projects-<label>-`. The evidence's changed piece is partial because the swap shares a trailing `er` with its replacement.
- One-sided edits and file statuses: the evidence lists none. There are no renames, adds or deletes, so the path set is unchanged, as the brief's link comparison expects.
- Nothing else changed: the three sample diffs show no edit outside these rules, and commit hashes such as `a520e04` and `a66aa4df…` are unchanged.
- Scope: the evidence lists no file outside `docs/supporting/codex-plugin/`.

pass

## Round 2 (recheck)

- Checked: 59bc25c7
- Send-backs: 0 of 2, revision: user's edits
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's five `checks` and `amc_check.py diff` against `amc/d0002/phase-1`, all ok. Subject of the fix: the owner's decision `supporting/decisions/20261202T180652Z-build-phase-1-two-word-name-leftovers-scripted-fix-per-brief.md` (no open notes or findings); diff `git diff b07fa780..HEAD -- docs/supporting/codex-plugin/`.

The fix does what the decision says and nothing else. I found no new notes.

- **Scope:** the diff is one line in `docs/supporting/codex-plugin/demo-run-6/status.json:40`, a class (b) two-word name replaced by its label.
- **Label:** the replacement is the same label used for that project at `status.json:7` and `:19`, and in the other `demo-run-6` files.
- **JSON:** `status.json` parses as valid JSON.
- **Script:** I read the fix script `~/Projects/amc-probes/wave-4-codex-plugin-fix/fix.py`. It only writes when `--apply` is passed. It limits itself to `docs/supporting/codex-plugin/`, reads names and labels at run time, and names no project.
- **Dry run:** the script's dry run reports a: 0, b: 0, c: 0.
- **Counter:** the session's counter `residue.py` reports 0 in all three classes for `clean-the-codex-plugin-records`. It also reports 0 for `clean-the-codex-review-and-feedback-records`.
- **Other changes:** `clean-the-d0001-records` and `clean-the-other-supporting-records-and-the-backlog` still show counts. Those belong to other briefs and are outside this change.

read: diff, docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T180652Z-build-phase-1-two-word-name-leftovers-scripted-fix-per-brief.md, ~/Projects/amc-probes/wave-4-codex-plugin-fix/fix.py

pass
