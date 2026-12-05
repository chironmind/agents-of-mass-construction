---
type: log
summary: Pre-review gate of phase-8/brief/require-lap-metadata-when-writing-a-lap-file: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-30): no blocking note. G1-1 is minor, as the checker tagged it, and is fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. It goes to a fresh writer as send-back 1: "the three no-metadata calls (the plan's four tests)". No severity is changed. Orchestrator evidence at HEAD: `git grep -n 'render_lap(' -- codex/tests` prints five calls, three of them at `test_review_sessions.py:491, 513, 570`. The `read:` line holds every Must-read path. Commands before the checker: `frontmatter` ok, `caps` ok; the `test` value decodes with `json.loads` and parses with `bash -n -c`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-4/require-lap-metadata-when-writing-a-lap-file.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-4/sweep-the-known-issues-list.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/common/scripts/amc_check.py (lines 660-690, 720-726), ~/Projects/amc/common/tests/test_amc_check.py (lines 343-347, 795-830), ~/Projects/amc/docs/supporting/temp/briefs-task-20261130T105939Z-1/checker-common.md; diff: n/a (git grep of render_lap and S4 at HEAD)

The three points you asked about hold:
- Build order: the signature check fails on today's tree, so the `test` fails before the build. It passes after, given that Codex's calls pass metadata. The brief covers a Codex call that still lacks metadata: it goes in `unsettled:`, and the builder never writes under `codex/`.
- Codex suite: the `test` relies on the exit status through `&&` and never searches the suite's output. The brief names the "FAIL synthetic failure" text.
- Fixed wording: the signature, docstring and test call match the plan word for word.

The brief's line numbers match HEAD: `:662-670`, `:723-724`, `:815-816`, `:345`, `:797`, `:826` and the two S4 hits. The commit `324b3b4a` it names exists. I found no clash with the sweep brief: it edits only `docs/KNOWN-ISSUES.md`, and neither brief creates a name. The writer's four readings are supported by the plan, or left open by it in a way the builder can act on.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-8/wave-4/require-lap-metadata-when-writing-a-lap-file.md:34 — The brief says "the four no-metadata calls `codex/tests/test_review_sessions.py:491, 513, 570`" but lists three call sites. The plan's table has the same "(4 tests)" wording, so one call site may carry more than one test, but the brief does not say so. A builder checking Codex's calls by count could be unsure whether a fourth call is missing. Evidence is the code path: `git grep -n 'render_lap(' -- codex/tests` shows five calls, and only three of them are 6-positional. The consequence is confusion only, since the `ast` walk in the `test` does the real check. Origin: new in this work. — Change "the four no-metadata calls" to "the three no-metadata calls (the plan's four tests)", or drop the count.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-30): pass; G1-1 is resolved and no new note is raised. Commands before the checker: `frontmatter` ok, `caps` ok; the `test` value is unchanged by the fix. Diff: `git diff c64d566c -- <the brief>`, one line.

G1-1 [minor] resolved

The diff changes line 34 to "the three no-metadata calls (the plan's four tests)". That matches the grep, which shows three 6-positional calls at :491, :513 and :570. The diff also shows :472 passing seven arguments and test_runtime.py:115 using `meta=`. I found no new note on the changed line.

pass
