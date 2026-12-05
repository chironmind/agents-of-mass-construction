---
type: log
summary: Pre-review gate of phase-8/brief/write-codex-handoff-1: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-30): no blocking note. G1-1, G1-2 and G1-3 are minor, as the checker tagged them, and are fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. They go to a fresh writer as send-back 1. No severity is changed. How each is fixed: G1-1, the count of the backlog search over `codex/` is re-measured in the `test`; G1-2, the handoff's section 5 names each copy's original (the pairs at known-issues lines 42/54, 44/56, 46/58, 48/66, 50/68 and 86/88, which the wave 4 known-issues brief's writer worked out the same way) and tells Codex that a line and its carried copy are one finding and get the same word; a pair whose two words differ is decided by no script: the wave 4 brief's builder stops and reports it in `unsettled:`; G1-3, `<evidence>` is the rest of the line after the third ` | `. The `read:` line holds every Must-read path. The `test` holds the words 'one scripted `git rm`' as a phrase the handoff must contain; it runs no removal. Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c` (both ok).

I read the brief against the plan and today's tree and found no blocking note. I did not run the `test`.

Your four checks:

1. **The `test` does require each section's content.** It fails on empty headings. It requires every item the plan's "Test:" line lists:
   - `:491`, `:513` and `:570`;
   - the five folders, each with its count;
   - 222;
   - the 20 rows with their ids and `decision:` paths;
   - the handback path;
   - the start and end commands.

   It re-measures three things itself:
   - the 222 total and each folder's count (115, 24, 4, 77, 2 today);
   - the `render_lap(` hits (5 today, with `:491`, `:513`, `:570` as the three with no `meta`);
   - each of the 20 KI lines' id and `decision:` path, read from the file.

   One count is not re-measured in the `test` (G1-1).
2. **Counts and commit.**
   - The brief says every count and line is measured at Base, the builder's `git rev-parse HEAD`.
   - It says 222 holds there and gives 225 as the count before row 2.
   - Today the count is 225, so the `test`'s hard-coded 222 can only pass once wave 1's record-code brief has merged.
   - The KI line numbers are the file's at Base. No earlier wave touches KI, so they match today's 20 lines.
3. **Handback form.** `- KI <line> | <id> | <word> | <evidence>` identifies each line without doubt.
   - Six ids repeat, not two: `R6 L1-3`, `L1-4`, `L1-5`, `R4 L1-1`, `R4 L1-3` and `RC integration Codex L1-4`. The line number tells each pair apart.
   - A script can read the form with two gaps (G1-2, G1-3).
4. **Codex's parts against the plan.** I found nothing added or left out. The brief matches "Codex in step", O4 and the owner's answer on the handback:
   - the write scope;
   - the `meta` end condition;
   - the table's three parts, including `one scripted git rm`;
   - the 20 lines by line, id and `decision:` path;
   - the `unsettled:` contents.

   The wave 3 brief table row, the files, the new-names check against the other wave 3 brief, the leftover check and the probe folder all hold. The `test` does not remove the probe folder.

read: ~/Projects/amc/docs/supporting/temp/briefs-task-20261130T105939Z-1/checker-common.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-3/write-codex-handoff-1.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-3/add-the-new-backlog-entries-and-rewrite-the-re-checked-ones.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/codex-handoff-1.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md (also read: `docs/KNOWN-ISSUES.md` lines by `sed`/`grep`, `codex/tests/test_review_sessions.py` 466-577, and `git ls-files`/`git grep` counts)

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-3/write-codex-handoff-1.md:10 — Section 3's re-run of the backlog search (`git grep -n -E 'backlog|BACKLOG|plan-summary|claude/templates' -- codex`) must put its count in the sentence (task text, Context item 3). The `c 3` check greps only fixed phrases, so any number, or none, passes. The writer's report says the `0` is checked; it is not. Evidence: code path in the `test`, `c 3 'row 1' … 'nothing Codex reads'`. The search gives 0 today. New in this work; the plan's "Test:" line does not list this count, so it is not blocking. — Add to `c 3` a phrase built from the measured count, for example `"$(git grep -n -E 'backlog|BACKLOG|plan-summary|claude/templates' -- codex | wc -l)"` beside a fixed label, and use that label in the Context text.
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-3/write-codex-handoff-1.md:84-89 — Section 7 says row 7 removes each `fixed` or `gone` line "with its carried copy". Section 5 names the six copies (54, 56, 58, 66, 68, 88) but not which of 42, 44, 46, 48, 50, 86 each copies. The handback gives one independent word per line, so an original reported `fixed` and its copy `unfixed` (or the reverse) has no stated outcome. Wave 4's script would have to infer the pairs from shared ids and guess the conflict. Evidence: code path, the Context text for sections 5 and 7 against the KI ids (duplicate ids at 42/54, 44/56, 46/58, 48/66, 50/68, 86/88). New in this work. — State each copy's original in section 5 (a column or a sentence), and say a pair gets one word, or what row 7 does when the two words differ.
G1-3 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-3/write-codex-handoff-1.md:86-87 — "fields split on ` | `" does not say what happens to a ` | ` inside the free-text `<evidence>`, so a plain split yields extra fields and a script reading four fields would fail or misread. Evidence: code path, the Context text for section 7, whose form has free text as its last field. New in this work. — Say `<evidence>` is the rest of the line after the third ` | ` (split at most three times), or that it holds no ` | `.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-30): G1-1, G1-2 and G1-3 are resolved. One new note, G2-1, minor as the checker tagged it, on a line the fix changed: the evidence sentence writes the separator as a space and a bar where the line form has ` | `. The orchestrator had seen it in the fixed text and put it to this checker to judge. It is fixed now, not deferred (the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`), and goes to a fresh writer as send-back 2 of 2. No severity is changed. Commands before the checker: `frontmatter` ok, `caps` ok (133 of 150 lines); the `test` value decodes with `json.loads` and parses with `bash -n -c`. Diff: `git diff 583959ff -- <the brief>`. The fix writer's own report, kept here: it did not run the `test` end to end.

read: diff, ~/Projects/amc/docs/KNOWN-ISSUES.md (lines 42-88 pairs), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-3/write-codex-handoff-1.md (lines 84-100), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-4/sweep-the-known-issues-list.md (grep)

notes:
G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G2-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-3/write-codex-handoff-1.md:86-87 — The fix removed the sentence "fields split on ` | `". Section 7 now says `<evidence>` is "the rest of the line after the third ` |`" (a reader splits at most three times). The three-character separator ` | ` therefore appears only inside the line-form template, and the new sentence writes it as ` |` (space, bar). A Codex reader could take the evidence to start with a leading space, or read the separator as a bare bar. Wave 4 splits on ` | ` with at most three splits and strips the evidence, so the script copes; the doubt falls on Codex's handoff reader. Code path: the section 7 text against wave 4's `P=[l.split(" | ",3) ...]` and its `p[3].strip()`. Evidence: code path. New in this work. — Write the separator as ` | ` in the sentence, for example "fields split on ` | `, at most three times; `<evidence>` is the rest of the line after the third ` | `". Keep `rest of the line` and `at most three` so the `c 7` check still passes.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, revision: draft
- Disposition (orchestrator, 2026-11-30): pass; G2-1 is resolved and no new note is raised (the reply lists the resolved note under `notes:` and ends there). Commands before the checker: `frontmatter` ok, `caps` ok (133 of 150 lines); the `test` value, unchanged by this fix, decodes with `json.loads` and parses with `bash -n -c`. Diff: `git diff d1a984fc -- <the brief>`, one line.

The fix settles G2-1, and the diff adds no new note.

Line 89 now reads "fields split on ` | ` (a space, a bar, a space), at most three times; `<evidence>` is the rest of the line after the third ` | `". The separator is written in full as ` | ` and spelled out. A Codex reader will not take it for a bare bar or expect a leading space on the evidence.

The `c 7` check in line 10 still requires `rest of the line` and `at most three`, and both are still in that one line. The `test` did not change.

notes:
G2-1 [minor] resolved
