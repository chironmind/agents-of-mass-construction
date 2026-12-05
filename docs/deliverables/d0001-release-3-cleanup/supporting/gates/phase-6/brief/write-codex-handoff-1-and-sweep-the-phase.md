---
type: log
summary: Pre-review gate of phase-6/brief/write-codex-handoff-1-and-sweep-the-phase: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): no blocking note. G1-1 and G1-2 are minor, as the checker tagged them, and are fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. They go to a fresh writer as send-back 1. No severity is changed. Orchestrator evidence for G1-2: `git grep -n -E 'start_deliverable|review_admission' -- codex` at HEAD gives `codex/scripts/amc_review_session.py:584` as a `check.start_deliverable` call and `codex/tests/test_deliverables.py:240` as a patch of it; the plan's `## Approach` table lists `:584` beside `check.review_admission` and does not list `:240`. Both of those table rows name row 1 as the row that changes the call inside, so the plan's meaning holds: the approved plan stays as it is, and the brief has its builder list the lines as measured and name the difference under "Differences from the plan" (as phase 5's gate settled its row 8 note at the brief). The draft checked here is the writer's draft after the orchestrator gave it the path of phase 5's handoff, which the plan names as "phase 5's shape" and the writer had reported as a gap. The `read:` line holds every path under the task's `Must read:`.

I found no blocking problems, only two minor ones. The `test` string, the frontmatter and the section structure match the plan and phase 5's handoff.

Checks run:
- **Extra check 1:** `wave: 3`, the title and `files` match row 5 of the plan's `## Briefs` table. The `depends_on` slugs match the four brief files that exist in `wave-1/` and `wave-2/`.
- **Extra check 2:** the brief's only new name is `D/phase-6/codex-handoff-1.md`, which rows 1 to 4 do not create. Nothing else shares wave 3.
- **Extra check 3:** there is no design folder, so nothing to check.
- **Search forms (S1 to S5):** I read the YAML escapes in the `test` string and they unescape to exactly the plan's patterns (S1 to S5, including `lap-\(\\d\+\)`).
  - I ran the same searches at HEAD over A. Every hit is one the plan lists as removed or allowed. Each file-level filter is a superset of the plan's allowed lines, which the task text says it is.
  - The pipe-through-`grep -v` and `!` logic fails the test on any leftover hit and passes when nothing is left.
  - The `amc-run.lock` and stamp count checks use `git grep -c` on a single path, so they print `path:N`, and `cut -d: -f2` gives `N`.
- **Handoff content against code:** the Codex lines I checked in `codex/` all hold. These are `amc_host.py:56-58` and `:84`, `amc_usage.py:70, 75, 241, 322-331`, `amc_manage.py:142-145`, `amc_run.py:467, 510`, and the `test_runtime.py:329-335` pin.
  - `project_status(` appears 21 times, always with `root` alone.
  - `git grep -n -E 'cmd_status|check> stage|_lap_sessions|LAP_FILE|STAGE_MARK|lap-\(\\d' -- codex` finds only `amc_host.py:84`.
  - The five heading names in the status skill, `host-codex.md`, `project-agents.md` and `README.md` exist.
  - `git grep -n -i -E 'codex-handoff'` over `common claude tools codex AGENTS.md` finds nothing, so "Tests that pin this behaviour: none" is correct.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-3/write-codex-handoff-1-and-sweep-the-phase.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/codex-handoff-1.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-3/write-codex-handoff-1-and-sweep-the-phase.md:70 — Section 5 says to re-measure "with `git grep -n` over `codex/`" and gives `project_status\(` and `check> stage|STAGE_MARK|_lap_sessions|LAP_FILE|lap-\(\\d`, without `-E`. The plan writes these as `git grep -n -E`. Evidence: code path. I ran `git grep -c 'project_status\('`, which fails with "Unmatched ( or \(". In basic regex the `|` is a literal, so a plain `git grep -n` of the second pattern finds nothing, and the builder could record "none" without a real search. Trigger: a builder who copies the patterns as written. Consequence: a false "none" or a failed command in the handoff's counts. The brief's own text expects 21 and "none". Origin: new in this brief, a different form from the plan's. Fix: write both patterns as `git grep -n -E` (or say "all `git grep -n -E`") in section 5 and in the lead paragraph's description of the re-measure.
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-3/write-codex-handoff-1-and-sweep-the-phase.md:60-62 — Item 4's table lists `amc_review_session.py:243, 584, 597` under `core.review_location` and `check.review_admission`, and lists `check.start_deliverable` only at `amc_run.py:751`, `test_deliverables.py:20` and `test_runtime.py:48`. At HEAD `amc_review_session.py:584` is `check.start_deliverable(fixture, ...)`, not a `review_admission` call (`:243` and `:597` are). `codex/tests/test_deliverables.py:240` (`patch.object(check, 'start_deliverable', ...)`) is also a Codex use of `start_deliverable` and is not listed. Evidence: `git grep -n -E 'start_deliverable|review_admission' -- codex`. Consequence: a builder who copies the lines gives Codex a mislabelled call and a missing pin for the `start_deliverable` row. The brief does tell the builder to re-measure and list differences, which softens this. Origin: the plan's table has the same lines, so it is inherited; unknown whether the plan's author saw it. Fix: tell the builder to list `amc_review_session.py:584` and `test_deliverables.py:240` under `check.start_deliverable`, and keep `:243, 597` under `review_admission`. Or say item 4's lines are a starting point, to be re-read call by call, with any difference going in "Differences from the plan".

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): pass; G1-1 and G1-2 are resolved and no new note is raised. The fix writer's own report, kept here: its `review_location` search over `codex` also printed `codex/tests/test_review_policy.py:246` (a patch of `check.review_location`), which the plan's table does not list, so the brief lists it too; the brief names the known differences from the plan's table (`amc_review_session.py:584` under `review_admission` in the plan; `codex/tests/test_deliverables.py:240` and `codex/tests/test_review_sessions.py:205` missing from it). The approved plan is not changed.

G1-1 and G1-2 are both resolved by the diff, and I found no new note.

- G1-1: The lead paragraph now says `git grep -n -E`, and section 5 says every search is `git grep -n -E` over `codex/`, so the patterns will run as intended.
- G1-2: I ran `git grep -n -E 'start_deliverable|review_admission'` and `git grep -n -E 'review_location'` over `codex` at HEAD. Every line in the changed table matches what they print under its call:
  - `core.review_location`: `amc_review.py:197, 241, 371`, `amc_review_records.py:49`, `test_review_policy.py:242, 246`.
  - `check.review_admission`: `amc_review.py:679`, `amc_review_session.py:243, 597`, `test_review_sessions.py:176, 205`.
  - `check.start_deliverable`: `amc_review_session.py:584`, `amc_run.py:751`, `test_deliverables.py:20, 240`, `test_runtime.py:48`.
- The brief also tells the builder to re-read the lines call by call after waves 1 and 2 have merged, and to name each difference from the plan's table in "Differences from the plan:". This is the fix the orchestrator decided on.

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1's minor finding
- Disposition (orchestrator, 2026-11-29): pass. Review finding L1-1 (minor, fixed now by the owner's standing answer at intake, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`) is reported resolved and no new note is raised; no note of this subject is open. The fix writer's own report, kept here: a probe handoff under `~/Projects/amc-probes/` with the frontmatter and nine empty sections failed the new assertions, and one with the required strings and the live counts passed; the whole `test` was not run, since waves 1 and 2 have not merged; the three counts in section 5 are measured over `codex/` when the `test` runs, which holds while Codex has not yet changed `codex/`. The checker's reply puts `pass` first and adds a `read:` line; it is kept as given.

pass

I read the diff and the brief's task, ran `bash -n` on the unescaped `test` string, and ran the three count searches over `codex`.

- **Empty handoff fails (a).** The helper `c` takes section N's text with `sed -n "/^## N\. /,/^## N+1\. /p"` and runs `grep -qF` for each required string, returning 1 on a miss. A handoff with the frontmatter and nine empty `## N. ` sections therefore fails at `c 1`, because `git worktree list` is missing.
- **A handoff written as the task requires passes (c).**
  - Every required string appears in the task's section text or in its new verbatim paragraph, and none contradicts what the section holds.
  - Section 9 has no `## 10.` heading, so its range runs to end of file, which is harmless.
  - `H` is set before `c` is first called, and `c` reads it when called.
- **Valid bash (c).** `bash -n` on the string reports no syntax error.
- **Counts.** The searches run without a regex error:
  - `project_status\(` gives 21, matching the task's "21 calls".
  - `start_deliverable|review_admission|review_location` gives 16.
  - `check> stage|STAGE_MARK|_lap_sessions|LAP_FILE|lap-\(\\d` gives 0, matching the task's "none".
  - The test computes each count itself at run time, and the task tells the builder to write each count under the labels `project_status calls: <n>`, `table lines: <n>` and `none-pattern lines: <n>`.

L1-1 [minor] resolved

read: diff
