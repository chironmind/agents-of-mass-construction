---
type: log
summary: build-phase-3-wave-1-approved: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Build, phase 3: wave 1 of 4 is merged into the phase branch (5 of 10 briefs). Continue to wave 2, or stop?

Readiness: Codex reviewed each of the five changes. Four were ready at their first lap with no finding (1 of 5 laps each). The stage-files change was not ready at its first lap, with one blocking finding; it was fixed and lap 2 found it resolved (2 of 5 laps). The latest fix was reviewed in a lap, so nothing is unreviewed. Effective readiness: ready for all five. Nothing is deferred or accepted, and the known issues list gained nothing.

The blocking finding: fixing a checker's minor note added "no required regression is left open" to the closeout checker's instructions in merge.md, with no exception, so it would have stopped a closeout even when you had recorded a decision to leave a regression open, which the brief keeps. The example wording came from the checker and I passed it on. It now reads "no required regression stays open without the user's recorded decision".

The gates: every command passed for each change. Two minor checker notes on the stage-files change were fixed now by your standing word and rechecked: merge.md had dropped the closeout checker's "required checks still pass", and plan.md still said "selected blocker fix". Two first checker rounds were incomplete (they read the plan and the spec only in part); fresh checkers reran them and read everything.

On the phase branch after the merges (20222bd1): all five briefs' tests pass; the five checks pass (158, 64 and 32 tests; plugin validation passed with warnings; 61 backlog entries, 0 errors); the Codex suite passes (299 tests). My first run of the checks put the temp folder inside the repo, which fails a test that needs a folder outside any repository; the rerun under ~/Projects/amc-probes/ passed, as the project guide says.

Until wave 2 lands, session.md and readiness.md still describe the adoption check and triage: that is the planned order.

The approval brief's doubts, checked:
- The review records' outcomes and the stage-files triage still use release 2's wording (effective readiness, a triage block naming the policy record). True, and correct: release 2 runs this build and requires them; wave 3 removes the code that reads them.
- Nobody compared stage-common's restored review steps with the pre-readiness model text after the build. True: its builder adapted them from the model, the brief's seven wording pins pass, and the checker and Codex checked them against the brief and the charter, not the model.

Two candidate issues, both from stage-common's builder: other files still cite triage (already scheduled in this phase's other briefs); the closeout might not list an extra lap (checked: the closeout template and merge.md already do).

Continue starts wave 2: removing the adoption check from session.md and deleting readiness.md, and writing Codex handoff 1. After wave 2 you start Codex's first change; wave 3 waits for its commit on the phase branch.

**Options:** Continue (Recommended) — Record wave 1 as approved and end this run; after you clear context, /amc:pbbm starts wave 2 in a fresh context. | Stop — Save a handoff note, commit, release the lock and stop; /amc:pbbm resumes at wave 2 later.

**Answer:** Continue (Recommended)

The approval brief, word for word (prepared by a read-only writer, `amc build phase 3: writer sonnet/medium`; the question above gave its doubts and facts but not this text, which the procedure says the question holds: an omission by the session, recorded here):

Approval brief: phase 3 ("minors-fixed") of d0001, wave 1 of 4, merged at `20222bd1` (5 of the phase's 10 briefs). I wrote no file.

Paths are under D = `docs/deliverables/d0001-release-3-cleanup` unless they start with `common/` or `claude/`. "Plan" is D/phase-3/plan.md.

**1. Purpose and non-goals**
- Wave 1 puts the review rule and lap rule back as `common/CHARTER.md` → `## Review` words them. Every finding is fixed, only the user's recorded decision leaves one open, and every fix gets another lap. It also removes the deferral wording from the texts, agents, templates, glossary and Claude guide (Plan:17-36, 125-128).
- It deletes no heading another text cites, and it touches no code under `common/scripts/` (Plan:127-128).
- Left to wave 2 (Plan:192-235):
  - Brief 6: `common/reference/session.md`'s `## Adoption check` and `common/reference/readiness.md`.
  - Brief 7: Codex handoff 1.
- Left to wave 3 (Plan:237-274): the `amc_check.py` readiness code and `test_readiness.py` (brief 8), and Codex handoff 2 (brief 9).
- Left to wave 4 (Plan:276-285): the `progress.html` lines and the phase-wide S1 to S4 sweep (brief 10).
- Stays outside this phase (Plan:54-62): the Codex-only review code and the `AGENTS.md` known-issues line.

**2. What each brief changed**
- `restore-the-review-rule-in-stage-common`: `stage-common.md`, 224 changed lines. The preamble and the triage are gone, "Review lap" steps 4-8 are restored, the lap-3 scope sentence is rewritten, and "Approval" and "Known issues" are redone. Brief lines 3 and 25.
- `remove-deferral-from-the-stage-files`: `stages/intake.md`, `spec.md`, `plan.md`, `briefs.md`, `merge.md` and `settings.md`. Adoption check and policy question removed. `merge.md`'s closeout fields reworded.
- `remove-deferral-from-the-agents-and-the-build-stage`: the builder, checker and writer agents, `stages/build.md` and `project-agents.md`. The checker tags notes by severity. The host-layer test is renamed `test_the_checker_tags_each_note_by_severity` (gate record, round 1, line 26).
- `remove-deferral-from-the-templates`: `review-document.md`, `review-briefs.md`, `review-change.md`, `closeout.md` and `known-issues.md`. In `test_common_layer.py`, `OnePolicy` is replaced by `TemplatesFollowReviewRules` (gate, round 1, line 21).
- `remove-deferral-from-the-glossary-and-the-claude-guide`: the glossary rows "readiness policy" and "triage" are deleted, and "outcome" and "candidate issue" are reworded. The `claude/AGENTS.md` review-feedback bullet follows the charter (gate, round 2, lines 42-47).
- The wave's diff `1e554076..20222bd1` over `common/` and `claude/`: 21 files, +226 / -267. No script was touched.

**3. Decisions taken in the build**
- Stage-files gate (`supporting/gates/phase-3/wave-1/remove-deferral-from-the-stage-files.md`):
  - Round 1 was incomplete. The checker skimmed the plan, spec and charter. It raised G1-1 [minor]: `merge.md` lost "required checks still pass" (line 23).
  - Round 2 re-raised G1-1 and added G2-1 [minor]: `plan.md:16` still said "selected blocker fix" (line 37).
  - Both were fixed under the owner's standing answer (`supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`: "Fixed, by your standing word") in `50e5b1cb`. Round 3 passed (lines 47-48).
- The one blocking finding, L1-1 (`supporting/reviews/phase-3/wave-1/remove-deferral-from-the-stage-files/lap-1.md`, Findings): `merge.md:47` said no required regression may stay open. That contradicted the user's leave-open route. Fix `7048a09a`: "…no required regression stays open without the user's recorded decision". Gate round 4 passed (lines 53-65), and lap 2 resolved it.
- The glossary gate had an incomplete round 1 (checker read the plan and spec only in part, gate lines 8-16). Round 2 was a full read and passed. The stage-files gate had one incomplete round, round 1. No other gate had one.
- Gates for stage-common, agents and templates passed in round 1 with no note. Stage-common's checker did not read the model text (its gate, line 13 and line 18). It checked against the brief and charter only.
- The gate rounds are not counted against the minor fixes: 1 of 2 send-backs was used, in stage-files only.

**4. Checks (run by the orchestrator, at `20222bd1`)**
- All five briefs' `test` fields pass.
- `python3 -m unittest discover -s common/tests`: 158 OK.
- `-s claude/tests`: 64 OK. `-s tools`: 32 OK.
- `claude plugin validate claude`: passed with warnings.
- `python3 tools/backlog.py check`: 61 entries, 0 errors.
- `-s codex/tests`: 299 OK.
- A first run with TMPDIR inside the repo failed `test_revision_tracks_head_independently_of_working_tree`. The run folder was at fault, not the change. The rerun with TMPDIR under `~/Projects/amc-probes/` passed (stage-files gate, round 1, line 13).

**5. Risk mitigations that bear on wave 1** (`phase-3/risks.md`)
- Question 4 (low, lines 43-54): each brief names its own `~/Projects/amc-probes/<slug>/` as TMPDIR, outside the worktree. Applied. The briefs' `test` fields use it (brief line 10).
- Question 6 (medium, lines 63-83): row 1's model line ranges are named in the brief. It passed the gate and lap 1.
- Question 7 (medium, lines 85-113): wave 1 builders each have their own TMPDIR folder. No two rows share a file. The Codex end condition and the S2 restriction belong to wave 2.
- Wave 1 starts no Codex change. Plan:77-80 says no Codex test reads the wave-1 or wave-2 texts. The Codex suite passes at 299.

**6. Deferred, accepted or left open**
- None. There is no known-issues line, and no finding was deferred or accepted.
- C22 (`supporting/issue-candidates.md` → `## C22`): other files still cite triage until the other phase-3 briefs land. Orchestrator disposition: already scheduled work, no known-issues line.
- C23 (`## C23`): checked and not an issue. `closeout.md` has `## Extra review laps` and `merge.md` reports it.
- Until wave 2 lands, the texts disagree. `session.md` and `readiness.md` still describe the adoption check and triage. That is the planned order.

**7. Review coverage** (`supporting/reviews/phase-3/wave-1/<slug>/`)
- Stage-common, agents, templates and glossary: Codex lap 1 each, verdict ready, no finding, 1 of 5 laps used. No fix followed, so nothing is unreviewed.
- Stage-files: lap 1 `not ready` on `50e5b1cb` (L1-1 blocking). Lap 2 `ready` on `7048a09a`, which is the latest fix, so the latest fix was reviewed in a lap. 2 of 5 laps used, follow-up complete.
- The two minor fixes G1-1 and G2-1 (`50e5b1cb`) were covered by lap 1's review of that revision. They were also checked at the gate.

**8. What "continue" permits**
Wave 2 (Plan:192-235, table lines 296-297):
- `remove-the-adoption-check-and-readiness-md` (`common/reference/session.md`, `common/reference/readiness.md`). Its `git rm` of `readiness.md` is the first removal of a whole file.
- `write-codex-handoff-1` (`D/phase-3/codex-handoff-1.md`). It describes the texts as waves 1 and 2 leave them.
- After wave 2 the user starts Codex's first change. Wave 3 waits for Codex's commit on `amc/d0001/phase-3`.
- The brief slugs for wave 2 are inferred from the titles. The wave-2 brief files were not read.

doubt: the review records' `## Outcome` sections still carry release 2's wording ("Effective readiness", "triage record") and `triage.md` carries an `amc-review-triage` block with the adoption policy path. Release 2 requires that today, so I read it as correct. The phase removes the check that reads these (brief 8).
doubt: the stage-common gate says its checker did not read the model text. Lap 1 (Codex) found nothing, but nobody compared the restored steps 4-8 with `git show f7e6c6cb^:common/reference/stage-common.md` after the build. The lap was told to read the brief, diff, touched files and glossary only. This is the least mechanical brief (`risks.md`, question 6).

No `candidate issue:` lines.
