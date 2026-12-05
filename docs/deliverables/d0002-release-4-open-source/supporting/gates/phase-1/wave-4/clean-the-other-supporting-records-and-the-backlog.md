---
type: log
summary: Pre-review gate of phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog: each round's checker notes, word for word.
---

## Round 1 (full, incomplete)

- Checked: 8d830955
- Send-backs: 0 of 2, revision: draft
- Missing: docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, docs/deliverables/d0002-release-4-open-source/spec.md
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's five `checks` and `amc_check.py diff` against `amc/d0002/phase-1`, all ok. The builder's `suppression:` lines: none.
- Reading: by the owner's decision `supporting/decisions/20261202T175022Z-build-phase-1-bulk-rewrites-swap-list-and-sample.md`, the checker reads a generated list of every distinct text swap and one-sided edit, and the full diff of a sample of files, instead of every touched file.

I judged all 31 swap kinds, all 10 one-sided edits and the rename, and found one minor problem. The swaps follow the plan's rewrite rules, and the examples I opened bear that out.

What I checked:
- **Rewrite rules.** The home path became `~`. The user-name path form became `-home-user-`. Each project name became its label, consistently: the first project to `project-a`, the second to `project-p`, the third to `project-t`, the fourth to `project-v`, and the project-ag and project-af family to `project-af`, `project-ag` and `project-ah`. Absolute links into this repo became relative targets, and they still point at the same files (codex-d0001-phase-3/handoff-2/checks.md:12, :14, :20, :26, :32, :38).
- **One-sided edits.** All 10 are line-alignment artefacts of the diff: a name list reflowed across lines, or `old=` and `release=` lines paired with each other (release-1/codex-handback-5.md:186-188, release-3/codex-session-2.md:52-54, release-3/plan.md:583-585, release-3/summary.md:46-48, amc-builds-amc/plan.md:681-683). The `-release` removal and the `release=` to `old=` pairing are the same artefact. Content is preserved line for line.
- **Rename.** The rename is `docs/supporting/v1.2-build/run1-<project>-proposals.md`, shown at R075 in the evidence file. It is the single rename the brief allows, and it is inside the brief's folders.
- **docs/BACKLOG.md.** The diff is 36 lines changed, with no structural change. The quotes at BACKLOG.md:1261 and :1493 match the rewritten sources exactly: claude-usage-feedback/interview.md:41 and release-3-feedback/feedback.md:57. Commit hashes are untouched.

One note, minor:

G1-1 [minor] docs/supporting/codex-work-review/findings.md:243 — A project name written with a space and in prose was only half rewritten. The rewrite replaced the short name and left the second word, so the text now reads "project-p", and "project-p" at findings.md:411. The same residue is at docs/supporting/v1.2-build/plan.md:667 ("project-p usage"). The rewrite rule matches the short name as a bare word, not the full two-word name. The label is correct and no personal name is left whole, but the leftover word still belongs to the name and the sentence now reads oddly. Trigger: the plain-text form "project-p". Consequence: a fragment of another project's name stays in the records. The leak check passes anyway. Evidence: code path, from the swap list ('project-p' to 'project-p', 2 files; 'project-p' to 'project-p', 1 file) and the three diff hunks. Related, lower weight: `project-c` became `project-c` but `-research-engine` stays (claude-usage-feedback/interview.md:16, :18), and `project-a` became `project-a` (interview.md:25). Origin: new in this work, a limitation of the rewrite's matching. Change: edit the three lines by hand to drop the leftover word ("project-p"), or record that the rewrite leaves these residues and accept them. The brief says to edit by hand only what it names, so the decision is the orchestrator's.

read: docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md, docs/supporting/temp/gate-tools-20261202T155341Z-1/evidence-clean-the-other-supporting-records-and-the-backlog.md, docs/GLOSSARY.md, diff (all 14 sample files and docs/BACKLOG.md). I did not open the plan.md and spec.md sections the brief names; I judged the rewrite rules from the brief's own `## Context` list of them.

notes:
G1-1 [minor] docs/supporting/codex-work-review/findings.md:243 — a name in its two-word prose form is left half rewritten ("project-p", also findings.md:411 and v1.2-build/plan.md:667) — edit the three lines by hand to drop the leftover word, or have the owner accept the residue

## Round 2 (full)

- Checked: 8d830955
- Send-backs: 0 of 2, revision: draft
- Commands before the checker, in the worktree: unchanged since round 1 (`Checked:` the same HEAD), all ok.
- Reading: by the owner's decision `supporting/decisions/20261202T175022Z-build-phase-1-bulk-rewrites-swap-list-and-sample.md`, the checker read a generated list of every distinct text swap and one-sided edit, and the full diff of a sample of files, instead of every touched file. Round 1's incomplete note G1-1 given to settle first.

read: docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md, docs/deliverables/d0002-release-4-open-source/phase-1/plan.md (### Rewrite mode, ### Placeholders and labels, ### Cleanup briefs), docs/deliverables/d0002-release-4-open-source/spec.md (## Constraints, ## Phases), docs/GLOSSARY.md, docs/supporting/temp/gate-tools-20261202T155341Z-1/evidence-clean-the-other-supporting-records-and-the-backlog.md, diff (full diff of all 14 sample files and of docs/BACKLOG.md; plus a read-only git grep of the worktree for leftover forms and for the demo-restart mentions)

Judgement of the swaps, one-sided edits and the rename:
- Every swap kind in the evidence file is one of the plan's rewrite rules: the home path to `~`, `-home-<user>-` to `-home-user-`, the user name to `user`, each project or short name to its label, and the markdown links into this repo to relative targets. I opened the examples I judged not plainly one of them: the codex-d0001-phase-3/handoff-2/checks.md links, the release-1/codex-handback-5.md lines, and the release-3 plan, summary and codex-session-2 lines. The links keep their `:<line>` suffixes and point at files that exist.
- The 10 one-sided edits are line re-wraps: the removed line and the added line are the same text with the same rewrite applied. Nothing is lost.
- The rename is only R075, `run1-<ai demo project>-proposals.md` to `run1-project-t-proposals.md`. Its two mentions in docs/supporting/demo-restart/plan.md (lines 35 and 156) are rewritten to match.
- docs/BACKLOG.md is a pure rewrite. The B78 and B87 quotes and the project-v path are changed the same way as the sources they cite, and no backlog structure is touched.
- I found no other rewrite error, and no test is weakened.

notes:
G1-1 [minor] open — the three label-plus-second-word leftovers are still there (code path: the rewrite's whole-word rule; reproduced by git grep): docs/supporting/codex-work-review/findings.md:243 and :411 and docs/supporting/v1.2-build/plan.md:667 each read the label followed by the second word of the original two-word name. This is the leftover class the owner's decision assigns to the fix builder's script, so the note stays open until that fix. Origin: new in this work. Change: drop the second word on those three lines by the scripted fix.
G2-1 [minor] docs/supporting/claude-usage-feedback/interview.md:16 — compound names keep their tail after the label. Trigger: the rewrite replaced only the matched head of a hyphenated name. Consequence: line 16 and line 18 read a label followed by `-research-engine` (the tail of the other project's folder name), and line 25 reads a label followed by `-engine`. docs/supporting/release-3/summary.md:47 reads a label followed by `(-assets)`. That is 4 compound tails in 2 files, matching the session's count. Evidence: code path (the rewrite's whole-word rule), reproduced by git grep. Origin: new in this work. Change: the scripted fix for this class (the tail dropped, or the whole compound turned into one label), applied to those 4 lines.
G2-2 [minor] docs/supporting/ (4 files, 5 whole two-word names, not located) — the whole two-word names left in prose. I did not find them. A grep for them would need the names written in the command, and I was told never to write them. They are part of the scripted-fix class the owner decided, so they stay open until that fix. Evidence: the session's count, unverified by me. Change: the fix builder's script reports them by file:line, and the fix removes them.

## Round 3 (recheck)

- Checked: 197b94ca
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's five `checks` and `amc_check.py diff` against `amc/d0002/phase-1`, all ok. Notes given: lap 1's L1-1 and G1-1, G2-1, G2-2, word for word, with the owner's decision `supporting/decisions/20261202T180652Z-build-phase-1-two-word-name-leftovers-scripted-fix-per-brief.md`; diff `git diff 8d830955..HEAD -- <the brief's files>`.

read: diff, ~/Projects/amc-probes/wave-4-other-supporting-fix/fix.py (the script, read in full), plus the output of the script's dry run and of the session's residue counter

- The script writes only under `--apply`. The dry run prints `a: 0, b: 0, c: 0 (dry run)`. The residue counter prints 0 for all three classes, for this change and for the three sibling changes.
- Lines in the diff: each reads sensibly and uses the same label as the surrounding records. The `docs/BACKLOG.md` quotes at :1261 and :1383 match their sources (`docs/supporting/backlog/migration.md:403`, `docs/supporting/release-3-feedback/feedback.md:43`, `docs/supporting/claude-usage-feedback/interview.md:41`).
- Scope: the fix touches only leftovers of the one-word rewrite.
- `docs/supporting/claude-usage-feedback/interview.md:16`: the label at the head belonged to a different project than the tail's owner, and the script wrote the tail owner's label. Line 18 says the run the user calls by that name is the project folder carrying this label, so the choice is consistent.

L1-1 [minor] resolved. `docs/supporting/release-3/summary.md:47` now reads `project-ag, project-ah and project-v`, which matches the plan and handoff project list.
G1-1 [minor] resolved. The three label-plus-second-word lines (`docs/supporting/codex-work-review/findings.md:243` and :411, `docs/supporting/v1.2-build/plan.md:667`) now carry the label alone.
G2-1 [minor] resolved. `docs/supporting/claude-usage-feedback/interview.md:16`, :18 and :25 and `docs/supporting/orchestrator-context/plan.md:27` no longer have compound tails.
G2-2 [minor] resolved. The five whole two-word names are replaced: `docs/BACKLOG.md:1383` and :1392, `docs/supporting/release-3-feedback/feedback.md:43`, `docs/supporting/v1.1-build/plan.md:178`, `docs/supporting/v1-build/plan.md:216`. The dry run and the residue counter find none left.

notes:
L1-1 [minor] resolved
G1-1 [minor] resolved
G2-1 [minor] resolved
G2-2 [minor] resolved
G3-1 [minor] docs/supporting/claude-usage-feedback/interview.md:18 — Trigger: the script replaced both names in `The run the user calls "<name A>" or "<name B>"` with the same label. Consequence: the line now reads `calls "project-a" or "project-a"`, so the sentence no longer tells the reader that two spellings were in use. This is a code path (the script's compound rule plus the whole-name rule) and is reproduced in the diff. Origin: new in this fix. — Change: reword the line to `The run the user calls "project-a" is ~/Projects/project-a.`

## Round 4 (recheck)

- Checked: cb1c5f4f
- Send-backs: 0 of 2, revision: minor fix of lap 2
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's five `checks` and `amc_check.py diff` against `amc/d0002/phase-1`, all ok. Notes given: G3-1, word for word; diff `git diff 197b94ca..HEAD -- <the brief's files>`.

pass

G3-1 [minor] resolved. The diff of 197b94ca..HEAD for docs/supporting/claude-usage-feedback/interview.md changes one line, 18. It reads `The run the user calls "project-a" is ~/Projects/project-a.` (path in backticks). That matches the requested edit, and the line reads sensibly. No other file or line changed in the pathspec. No new note.
