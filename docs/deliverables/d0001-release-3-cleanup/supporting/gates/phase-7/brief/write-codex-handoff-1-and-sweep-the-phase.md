---
type: log
summary: Pre-review gate of phase-7/brief/write-codex-handoff-1-and-sweep-the-phase: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): one blocking note, G7-1, sent back. G7-2 to G7-4 are minor, as the checker tagged them, and are fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. All four go to a fresh writer as send-back 1. No severity is changed. The checker numbered this round's notes `G7-<n>` although the round is 1; they keep the ids it gave. Orchestrator evidence: the draft's `test` line (`:10`) checks section 4 with `grep -E '^\| ' | sed -n 3p | grep -qF 'codex/reference/host-codex.md:37'`, and phase 6's handoff (`phase-6/codex-handoff-1.md`), whose shape the plan names, has one table separator line starting `|---` and none starting `| ---` (G7-1); the `test` line has no `PYTHONDONTWRITEBYTECODE` and runs `python3 -m unittest discover -s codex/tests -p test_host_layer.py` (G7-2); `codex/README.md:202` reads "Resume, Revise current scope, or Stop. Execution grants and stage decisions apply" (G7-3; the orchestrator did not rerun the S2 search over `codex/` for the count of 31); the section-7 check is `c 7 'blocker for the owner' 'unsettled:'` (G7-4). The checker's answers to the writer's three readings are in the reply: all three supported. The gate's commands passed (`frontmatter`, `caps`; the spec's `doc_checks` is empty). The `read:` line holds every path under the task's `Must read:`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-4/write-codex-handoff-1-and-sweep-the-phase.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/codex-handoff-1.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/AGENTS.md (`## Commands` only), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-3/write-codex-handoff-1-and-sweep-the-phase.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261129T170206Z-plan-phase-7-second-worktree-closed-first.md, the phase-7 wave-1 to wave-3 brief file names (listed with `ls`, not read), source checks on `codex/reference/host-codex.md`, `common/scripts/amc_check.py`, `codex/README.md`, `codex/.gitignore`

**Checks 1 to 3.**
- The `wave`, title and `files` match row 9.
- The brief creates only the handoff, which no earlier brief creates.
- All eight `depends_on` slugs match their file names exactly.
- `model` is sonnet and `effort` is high.
- The start condition uses the brief-branch list and does not rely on a one-line `git worktree list`. The `test` never calls `git worktree list`.
- `## Tests that pin this behaviour` is `none`. `git grep -i codex-handoff` over `common claude tools codex AGENTS.md` finds nothing, so that holds.
- `## New names` lists the one file.
- `codex/reference/host-codex.md:37` and `common/scripts/amc_check.py:533` (the `set up before it existed` docstring) are at the cited place.
- The handoff's shape matches phase 6's: same frontmatter, same lead and the numbered sections 1 to 8. The plan's content is present, with CX `:37` first.
- The `test` is valid bash joined with `&&`, with the folder removed last and the exit status kept.
- S1 to S5 are all run, with the plan's allowed remainders.

**Check 4.**
- a. The plan's Checks point gives the Codex suite to row 1 only. Its row 9 text asks only for S1 to S5 and the CX `:37` and fix-branch-command checks. The spec's `## Checks` keeps the Codex suite out of `checks`. It requires `PYTHONDONTWRITEBYTECODE=1` wherever the Claude side runs it. The reading is supported. The brief's one extra whole-suite run is not required, and it does not contradict anything. G7-2 covers the missing environment variable.
- b. The plan gives the 7 lines without counting them. Having the builder state the measured count against 7 is supported (see G7-3).
- c. The `test` still passes when the branch no longer exists. `git diff` errors, stderr goes to `/dev/null`, `grep -c` prints 0, and the handoff states that 0. When the branch is merged the count is also 0. The `test` accepts the real number either way.

**Section-by-section reading of the `test`.**
- Sections 1, 2, 3, 4, 5 and 8 each require verbatim strings that headings alone do not contain. Section 4 also requires the `host-codex.md:37` row, but see G7-1.
- Section 6 re-measures every labelled count (`common-reference lines`, `dropped-term lines`, `fix-branch inserted lines`, `host-layer failures`, `stage-documents headings`, `risk questions`, `stage-common.md lines`, `stage-documents.md lines`). A wrong count fails.
- Section 7 is nearly vacuous (G7-4).

notes:
G7-1 [blocking] docs/deliverables/d0001-release-3-cleanup/phase-7/wave-4/write-codex-handoff-1-and-sweep-the-phase.md:10 — The section-4 check is `grep -E '^\| ' | sed -n 3p | grep -qF 'codex/reference/host-codex.md:37'`. The brief calls this "the third `|` line (the first data row)", but the pattern `^\| ` (pipe, space) does not match a separator written `|---|---|---|`. The plan's table and phase 6's tables both use `|---|`. Under that style the matching lines are the header, the first data row and the second data row, so `sed -n 3p` selects the second data row, the Codex-only terms row, and the check fails. It passes only if the builder writes `| --- |` by chance. Evidence: code path (the `grep`/`sed` pipeline on line 10). Origin: new in this work. Change: match every table line with `grep -E '^\|'` so the separator counts, or take the first line after the separator, and say in the Context which separator form to use.

G7-2 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/wave-4/write-codex-handoff-1-and-sweep-the-phase.md:10 — The `test` runs `python3 -m unittest discover -s codex/tests -p test_host_layer.py` without `PYTHONDONTWRITEBYTECODE=1`. The spec's `## Checks` requires that variable wherever the Claude side runs the Codex suite, so nothing is written under `codex/` (RULE-37). The Task's "run the whole Codex suite once" has no variable or `TMPDIR` either. The run writes `__pycache__` under `codex/`. `codex/.gitignore` ignores it, so `git status` stays clean, but the spec rule is broken. Evidence: code path. Origin: new in this work. Change: prefix both runs with `PYTHONDONTWRITEBYTECODE=1`, and give the whole-suite run its `TMPDIR` under `~/Projects/amc-probes/`.

G7-3 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/wave-4/write-codex-handoff-1-and-sweep-the-phase.md:84 — The brief has `dropped-term lines` count S2 over `codex/` and "say which" of the plan's 7 lines they are. S2 is case-sensitive and finds 31 lines at this checkout. One of the plan's 7 lines, `codex/README.md:202` ("Execution grants and stage decisions apply"), is not among them. The builder cannot place all 7 inside the count and may wrongly report a differing line. Evidence: reproduced (`git grep -n -E` of S2 over `codex/`; `sed -n 202p codex/README.md`). Origin: existing plan wording. Change: tell the builder that the 7 are a subset of the Codex-only terms and that `README.md:202` is outside S2, and have it list the 7 separately from the 31.

G7-4 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/wave-4/write-codex-handoff-1-and-sweep-the-phase.md:10 — The section-7 check `c 7 'blocker for the owner' 'unsettled:'` is partly vacuous. The section's own required heading, ``## 7. What Codex hands back in `unsettled:` ``, contains `unsettled:`, so only `blocker for the owner` proves content. The same holds for a handoff whose section 3 or 4 is only a keyword list, since the `test` cannot tell a row's description from its words. Evidence: code path (the `sed` range includes the heading). Origin: same weakness as phase 6's `test`. Change: require a phrase that is not in the heading, for example `a part it cannot finish` or `a count or line that differs`.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): pass; G7-1 (blocking) and G7-2 to G7-4 are resolved and no new note is raised. G7-4's remark on sections 3 and 4 is not an open note: the reply says a string-presence `test` cannot tell a row's description from its words, which the note's own change (a phrase that is not in the heading) does not ask it to; the built handoff's content is read by the change's checker and reviewer at the build. The checker says it did not search for five of the plan's seven lines one by one; the brief has the builder measure and list them at build time. The fix writer's own report, kept here: the brief is 139 of 150 lines; a probe handoff under `~/Projects/amc-probes/` with `|---|` separators and the two data rows in the plan's order passed the section-4 check, and failed with the rows swapped; the whole-suite Codex run is in the Task, not in the `test` line, which runs `test_host_layer.py` only; S2 over `codex/` finds 31 lines at this checkout. The gate's commands passed (`frontmatter`, `caps`), and the orchestrator decoded the `test` value with Python's `json.loads` and ran `bash -n -c` on the result: both pass. The writers' stray check for this batch passed.

All four notes are resolved by the diff, and I have no new notes.

- G7-1 [blocking] resolved. The section-4 check now uses `grep -E '^\|'`, and the Context says to write the separator as `|---|---|---|`. Phase 6's `codex-handoff-1.md` writes its tables that way (lines 72-73: header, then `|---|`). The pipeline therefore takes the header, separator and first data row as lines 1 to 3, and `sed -n 3p` selects the first data row. The check is still in the `&&` chain, and `rc=$?; rm -rf "$D"; exit $rc` still removes the probe folder last and keeps the exit status.
- G7-2 [minor] resolved. `PYTHONDONTWRITEBYTECODE=1` now prefixes the `test`'s host-layer run. The Task's whole-suite run also has it, plus a `TMPDIR` under `~/Projects/amc-probes/<dir>`, removed afterwards. This matches the rule at `spec.md:146` in `## Checks`.
- G7-3 [minor] resolved. S2 over `codex/` finds 31 lines, as the brief now says. `codex/README.md:202` reads "Execution grants and stage decisions apply" with a capital E, so the case-sensitive S2 misses it. `codex/README.md:14` is found. Plan line 7 of the Approach text lists the same seven lines the brief now gives. The brief has the builder list the seven separately from the count and put the difference under "Differences from the plan:". I did not search for each of the other five lines individually.
- G7-4 [minor] resolved. Section 7's check now requires `blocker for the owner`, `a count or line that differs` and `a part it cannot finish`. Each phrase is in the brief's Task text for section 7, word for word, and none is in the section heading. Its remark about sections 3 and 4 needs no change. A string-presence `test` cannot check semantic content, so a keyword list passing is a limit of that kind of check, not a defect of this brief. It is also the same limit as in phase 6. It stays a recorded minor limitation.

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/codex-handoff-1.md (table lines), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md (line 146), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md (lines 80-119), codex/README.md (line 202, S2 search)

pass
