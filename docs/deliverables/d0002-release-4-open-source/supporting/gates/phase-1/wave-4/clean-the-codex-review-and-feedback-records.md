---
type: log
summary: Pre-review gate of phase-1/wave-4/clean-the-codex-review-and-feedback-records: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: c1c7cbe5
- Send-backs: 0 of 2, revision: draft
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's five `checks` and `amc_check.py diff` against `amc/d0002/phase-1`, all ok. The builder's `suppression:` lines: none.
- Reading: by the owner's decision `supporting/decisions/20261202T175022Z-build-phase-1-bulk-rewrites-swap-list-and-sample.md`, the checker read a generated list of every distinct text swap and one-sided edit, and the full diff of a sample of files, instead of every touched file.

Gate round 1 (full), subject phase-1/wave-4/clean-the-codex-review-and-feedback-records.

What I judged, swap by swap, against the brief and the plan's rewrite rules (`### Rewrite mode`, `### Cleanup briefs`):
- Home path to `~`: the 478 swaps and the JSON path swaps follow rule 2. The `package-validation.json`, `investigation.json` and `package-probe*.json` diffs show only path changes. The `~/…` forms are well formed.
- The oddities the session flagged in the JSON records are diff-alignment artifacts, not edits. 'visual' to 'brief', '' to ',' and 'laude' to 'ommon/scripts' come from pairing lines inside sorted or reordered lists. In the full diffs each changed line differs from its original only by the home path becoming `~`. Every list entry and its order is intact. The 96 one-sided edits are the same artifact: removed and added lines are offset by one position and carry the same content.
- The absolute links into this repo are relinked correctly (rule 1). `interview.md:14` gets `../rc2-protocol-observation.json`, `authoring/attempt-1/prompt.md:1169` gets `../../../…`, and `reviews/rc2-plan-lap-6/prompt.md:4052` gets `../../…`. The target `docs/supporting/claude-reviewer-continuity/rc2-protocol-observation.json` exists, and each relative depth resolves to it. `git diff --name-status` shows only plain modifies, and no path lies outside the three folders.
- Project names become their labels: project-p, project-t, and the matching label for the short transcript-style forms. They are applied consistently across the sample. Nothing else changed in the sample files; word-level diffs of the long JSON lines in the `prompt.md` and `review.md` files show only the home path and the two names.
- `implementation.patch` has one change, a name swapped to its label inside patch text. The record stays, but that patch hunk would no longer apply byte for byte. This is the expected effect of the rewrite and the plan accepts it, so I raise no note.

The two-word name split across a line break (`docs/supporting/codex-usage-feedback/plan.md:232-234`): the rewrite replaced only the first word and the part after the slash. At 232 the first word became project-p, and at 234 the second word stayed before `/project-t`. The line break itself is preserved, so nothing is corrupted. The first-word-only replacement is not limited to the line break, though. See G1-1.

notes:
G1-1 [minor] docs/supporting/codex-usage-feedback/plan.md:25 — Trigger: the rewrite matches only the one-word short name, so the prose form of a two-word project name becomes the label plus the name's untouched second word, a capitalised word (for example `plan.md:25`, `plan.md:233` after the line break, `proposal.md:18`). Consequence: 323 lines in the three folders now read label-then-second-word. Over 100 files have it, including all the `reviews/*/prompt.md` and `review.md` copies. Half of another project's name stays in tracked files. The scan cannot see it, so the leak check and the brief's test pass anyway, and this partly misses the spec's Goals and Constraints ("each other project's name a neutral label"). Evidence: code path and the diffs above (`git grep -n -i -E 'project-p[ -]sky'` over the three folders returns 323 lines), reproduced in the sample diffs. Origin: a limit of the tool's rules (rule 5, whole-word match on the name or short name), new in this work; the brief forbids hand edits, so the builder could not fix it. What to change: the owner decides whether to accept the fragment. If not, add a tool or plan step that also rewrites the whole two-word prose form, including across a line break. Re-run it over the three folders, then re-check the test's links part. The brief itself needs no change.

read: docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-review-and-feedback-records.md, docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, docs/deliverables/d0002-release-4-open-source/spec.md, docs/GLOSSARY.md, docs/supporting/temp/gate-tools-20261202T155341Z-1/evidence-clean-the-codex-review-and-feedback-records.md, diff (the full diff of every file under the evidence file's `## Sample`: the JSON, `plan.md`, `interview.md`, `proposal.md`, `authoring/attempt-1/prompt.md`, the `reviews/*` prompt and review files, the three resumption files, `implementation.patch`, and the three `package-probe*.json`; the large prompt and review files and `implementation.patch` by word-level and `-U0` views of their full diffs, `implementation.patch` including its stat), plus targeted `git grep` and `git diff` into `reviews/rc2-plan-lap-6/prompt.md` and the relinked files.

notes:
G1-1 [minor] docs/supporting/codex-usage-feedback/plan.md:25 — the rewrite replaced only the one-word short name, so 323 lines in 100+ files now read label-then-second-word, which leaves half of another project's name in tracked files; the scan and the brief's test cannot see it — the owner decides whether to accept it; if not, extend the rewrite to the whole two-word prose form (line breaks included), re-run it over the three folders and re-check the links test.

## Round 2 (recheck)

- Checked: 7f7abfc0
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's five `checks` and `amc_check.py diff` against `amc/d0002/phase-1`, all ok. Notes given: G1-1, word for word, with the owner's decision `supporting/decisions/20261202T180652Z-build-phase-1-two-word-name-leftovers-scripted-fix-per-brief.md`; diff `git diff c1c7cbe5..HEAD -- docs/supporting/codex-usage-feedback/ docs/supporting/vendor-split-codex/ docs/supporting/claude-reviewer-continuity/`, read through its generated swap list and a sample by the owner's decision `supporting/decisions/20261202T175022Z-build-phase-1-bulk-rewrites-swap-list-and-sample.md`.

Round 2 recheck of clean-the-codex-review-and-feedback-records: G1-1 is resolved and I raised no new notes.

G1-1 [minor] resolved.
- Dry run: ~/Projects/amc-probes/wave-4-codex-review-fix/fix.py writes only inside `if apply and t!=o` (line 37), so it writes only with --apply. Its dry run on the worktree prints a 0, b 0, c 0.
- Counter: docs/supporting/temp/gate-tools-20261202T155341Z-1/residue.py prints 0 in 0 files for all three classes (label + second word, two-word display name, label + rest of a compound) for this brief. Its non-zero counts are for clean-the-other-supporting-records-and-the-backlog, a different brief.
- Scope: the evidence file lists only the swaps and one-sided removals the decision allows. There are 4 distinct swaps, 134 in all: label plus second word becomes the label, label plus second word plus `-style` becomes label plus `-style`, and 18 line-start continuation fragments become the label. There are 226 one-sided removals, all of the second word or of a leftover label whose second word was removed on the joined line. Nothing else changed.
- Joined lines: 18 files have one more removed line than added: plan.md plus 17 copies of the same list item in resumption-* and reviews/*. I read each diff. The join is `…live trials on <label>` followed by `/project-t. Passing suites or external review is not owner acceptance.` Punctuation, the `/` and the two-space list indent on the first line all survive. The other lines in r6-lap-1 and r7/codex-lap-1 change in place.
- Diff and JSON structure: no .diff record is among the files with a line-count change, so every `-`/`+` prefix there is untouched; only the word was removed in place. Every .json file in the change parses the same before (c1c7cbe5) and after, as JSON or JSON-lines.

docs/supporting/codex-usage-feedback/proposal.md:9 now reads "project-p project changes". It is a leftover of the removal rather than damage, and I raised no note.

read: diff

pass

## Round 3 (recheck)

- Checked: 44bab23f
- Send-backs: 0 of 2, revision: fix of lap 2
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's five `checks` and `amc_check.py diff` against `amc/d0002/phase-1`, all ok. Notes given: review lap 2's L2-1, word for word; diff `git diff 7f7abfc0..HEAD -- docs/supporting/codex-usage-feedback/ docs/supporting/vendor-split-codex/ docs/supporting/claude-reviewer-continuity/`.

I checked L2-1 against the fix's diff and all three counters.

- **Diff:** it has 10 files, one line each. Every changed line is a numbered transcript line (212, 228, 233 and similar). The line-number prefix and the leading indent are kept. The text after the removed word is unchanged: `/project-t. Passing suites or external review is not owner acceptance.` Only the removed second word differs. Nothing else changed. The two locations named in L2-1 are covered: docs/supporting/codex-usage-feedback/reviews/r0-lap-11/review.md:1698 and docs/supporting/codex-usage-feedback/reviews/plan-lap-1/prompt.md:457-458.
- **Scripts:** ~/Projects/amc-probes/wave-4-codex-review-fix-2/fix.py writes only when `--apply` is passed. loose.py only reads.
- **Dry run of fix.py:** it reports a 0, b 0, c 0, so nothing is left to replace.
- **Loose search (loose.py):** it prints no matches.
- **Session counter (docs/supporting/temp/gate-tools-20261202T155341Z-1/residue.py):** it reports 0 for all three counts (label plus second word, two-word display name, label plus rest of compound) for this brief and for the three sibling briefs.
- **Worktree:** `git status` is clean.

L2-1 [blocking] resolved

pass
