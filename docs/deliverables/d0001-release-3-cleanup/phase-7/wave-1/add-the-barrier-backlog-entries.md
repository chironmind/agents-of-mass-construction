---
type: brief
summary: Append backlog entries B63 (G3, the diff check reports a deleted path still named elsewhere) and B64 (G5, the gate lists every added lint suppression for the checker) to docs/BACKLOG.md; text only, nothing else changes.
phase: 7
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [docs/BACKLOG.md]
test: "P=$HOME/Projects/amc-probes/add-the-barrier-backlog-entries && mkdir -p $P && ( export TMPDIR=$P PYTHONDONTWRITEBYTECODE=1; python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && python3 tools/backlog.py list | grep -F 'B63' | grep -q -F 'The diff check reports a deleted path still named elsewhere' && python3 tools/backlog.py list | grep -F 'B64' | grep -q -F 'The gate lists every added lint suppression for the checker' && ( for b in B63 B64; do ( for t in '- Priority: Later' '- Status: open' '- Date: 2026-11-22' '- Source: docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (Q20, gaps G3, G5)' '- Area: common' '- Plan: none' '- Approved at: —' '- Commits: —' '- 2026-11-22 · docs/deliverables/d0001-release-3-cleanup/supporting/intake.md · option you chose' '  > Sentences now, scripts later (Recommended)' '- nothing' '- common/scripts/amc_check.py → cmd_diff'; do python3 tools/backlog.py show $b | grep -q -x -F -- \"$t\" || exit 1; done ) || exit 1; done ) && ( for b in B63 B64; do python3 tools/backlog.py show $b | grep -q -E '^- Today.*cmd_diff' || exit 1; done ) && python3 tools/backlog.py show B63 | grep -q -E '^- Proposed:.*reports a deleted path still named elsewhere' && python3 tools/backlog.py show B64 | grep -q -E '^- Proposed:.*lists every added suppression for the checker' && python3 tools/backlog.py show B64 | grep -q -E '^- Proposed:.*never fails' && test $(grep -c -E '^## B[0-9]+ · ' docs/BACKLOG.md) = 64 && ! git diff $(git merge-base main HEAD) -- docs/BACKLOG.md | grep -E '^-[^-]'; s=$?; rm -rf $P; exit $s )"
status: merged
---

# Add the barrier backlog entries

## Task

Append two entries to `docs/BACKLOG.md`, after B62, in the form of `docs/templates/backlog-entry.md`: B63 for gap G3's script part and B64 for gap G5's. Change no other line of the file.

## Context

- Why: the owner chose "Sentences now, scripts later (Recommended)" (intake Q20): every barrier a sentence closes is written into the texts in phase 7; the parts that need script become backlog entries. G7's entry is phase `backlog-and-records`'s, not this brief's. Source of the gaps: `docs/deliverables/d0001-release-3-cleanup/supporting/intake.md` → `## Gaps in AMC's texts and checks, at release 2`, "G3 · A deletion or rename carries its references" and "G5 · Lint suppressions need a reason". The owner's answer is in the same file, Q20: "**Answer:** Sentences now, scripts later (Recommended)".
- The file: `docs/BACKLOG.md` ends with B62 (`## B62 · Codex's charter still describes the host takeover`, ends at its `### Touches` item `- codex/CHARTER.md → RULE-31`, line 1991, the last line). B63 and B64 follow, each preceded by one blank line. The next number is 63; ids never repeat or move.
- Form (copy the field order of B62, `docs/BACKLOG.md:1965-1991`): `## B<n> · <title>`, then `- Priority`, `- Status`, `- Date`, `- Source`, `- Area`, `- Plan`, `- Approved at`, `- Commits`, then `### Your words`, `### What is known`, `### What is still missing`, `### Touches`, each non-empty.
- Both entries, identical fields:
  - Priority `Later`; Status `open`; Date `2026-11-22`.
  - Source `docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (Q20, gaps G3, G5)`, written out as that path.
  - Area `common`; Plan `none`; Approved at `—`; Commits `—`.
  - Your words, exactly two lines:
    ```
    - 2026-11-22 · docs/deliverables/d0001-release-3-cleanup/supporting/intake.md · option you chose
      > Sentences now, scripts later (Recommended)
    ```
  - What is still missing: `- nothing` (the gap's text leaves no choice or fact open).
  - Touches: `- common/scripts/amc_check.py → cmd_diff` (`common/scripts/amc_check.py:355` is `def cmd_diff`).
- How `python3 tools/backlog.py check` validates (`tools/backlog.py:327-400`): ids increase; every field present and valid (priority, status, area, `YYYY-MM-DD` date); each Source path exists; a quote under Your words must be word for word, whitespace collapsed, in the file its line cites, and that file must hold no `## B<n> · ` entry headings outside code fences (`holds_entries`; `intake.md` holds none). The quote is a copy, never retyped.
- B63, title `The diff check reports a deleted path still named elsewhere`. What is known, as bullets, from G3; the `test` requires a bullet starting `- Today` that holds `cmd_diff`, and one starting `- Proposed:` that holds the words "reports a deleted path still named elsewhere":
  - Today `common/scripts/amc_check.py` `cmd_diff` checks paths against `files` only, so nothing checks that the plan put the files that name what a row deletes or renames into `files` (`stages/plan.md` → "Draft" asks for them, from phase `procedures`, as a sentence).
  - Proposed: the plan puts those files in the brief's `files` (built as a sentence in phase `procedures`, in `common/reference/stages/plan.md` → "Draft"), and `cmd_diff` reports a deleted path still named elsewhere. It applies to every removal.
  - Its sentence is built in phase `procedures`; this entry is the script part left over (intake Q20).
- B64, title `The gate lists every added lint suppression for the checker`. What is known, as bullets, from G5; the `test` requires a bullet starting `- Today` that holds `cmd_diff`, and one starting `- Proposed:` that holds the words "lists every added suppression for the checker" and "never fails":
  - Today the checker notes a lint suppression (`allow(`, `type: ignore`, `noqa`, `@ts-ignore`, `eslint-disable`) the diff adds whose reason neither the brief nor the builder's `suppression:` lines give (from phase `procedures`), but nothing lists the added suppressions for it, and `cmd_diff` checks paths only.
  - Proposed: the gate lists every added suppression for the checker, and each needs its own reason in the brief or the builder's report. The check lists, never fails, because some suppressions are legitimate.
  - Its sentences are built in phase `procedures`: the builder's and checker's texts, and the build stage passing the builder's `suppression:` lines to the checker. This entry is the script part left over (intake Q20).
- Write the facts as AMC's texts and scripts do or fail to say, not as this project's run (the template's "Only AMC's own problems").
- After the edit run `python3 tools/backlog.py check`; it must print no error.
- Leftover check: `git diff $(git merge-base main HEAD) -- docs/BACKLOG.md` (the phase branch's base against the working tree, so it holds after a commit) shows added lines only, none removed.
- The spec's `checks` apply (`<deliverable-root>/spec.md` → `checks`); the `test` runs them with `TMPDIR` in a folder outside the worktree (`~/Projects/amc-probes/add-the-barrier-backlog-entries/`), removed last, keeping the exit status. The `test` also fails unless both entries hold the fields above; its expected values are the plan's, not read from the entries' own text.

## Tests that pin this behaviour

none. `tools/test_backlog.py` builds its own backlog under a temporary folder (`:83`) and reads no entry of `docs/BACKLOG.md`; `common/tests`, `claude/tests` and `codex/tests` name neither `docs/BACKLOG.md` nor an entry number (`git grep -n -E 'BACKLOG|backlog' -- common/tests claude/tests codex/tests`: none). `python3 tools/backlog.py check` is the check on the file itself.

## New names

none
