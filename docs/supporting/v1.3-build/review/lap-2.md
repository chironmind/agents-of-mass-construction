---
type: review
summary: Codex lap 2 on the v1.3 plan: not ready; 8 of 9 resolved, L1-8 open, 3 new blocking, all accepted and fixed.
lap: 2
verdict: not ready
codex_session: 01a19faa-a9f0-70c2-a8c9-b5c3700a418f
---

# Codex lap 2

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation plan for the AMC Claude Code plugin in this repository. Read only: <plan> (the plan), CHARTER.md, GLOSSARY.md, AGENTS.md, defaults.json, reference/session.md, reference/stage-common.md, reference/stages/*.md, agents/*.md, skills/*/SKILL.md, templates/plan.md, templates/progress.html (its ROLES list only), scripts/amc_check.py, scripts/amc_statusline.py, tests/ where a plan step changes what they test, and, read-only, the demo project's maintainer notes: `git -C ~/Projects/project-t show amc/phase-1:docs/supporting/amc-notes.md`. Do not look anywhere else, and change nothing.

What this plan must do: fix what demo run 2 showed, keeping v1.2's other behaviour (subagents per role, the usage gate, one command per phase, resume from committed records, the progress page): (1) the orchestrator session runs each stage itself instead of in background stage agents, and the user types /clear after intake, after the spec and at each stop; (2) the pre-review checker gate converges by mirroring RULE-12: blocking and minor notes, re-checks narrowed to the open notes plus the fix's diff, an "accept with the open notes recorded" option, and notes committed word for word; (3) the design step moves into intake; (4) project setup writes a project AGENTS.md and a CLAUDE.md pointing to it when missing; (5) the run 2 fixes in the plan's step 6.

Review as an adversary, but only for what matters:
1. Steps that would break a run: a stage that cannot resume after /clear or after a usage stop, a question that can no longer be asked or recorded, an approval or commit that fails, token attribution that becomes wrong, a gate that still cannot converge or that now lets broken work through.
2. Contradictions between the plan and the charter, glossary, AGENTS.md, or the procedures and scripts it leaves unchanged; gaps that leave the implementer unable to act.
3. A fix that does not address the run 2 evidence it cites.
4. Keys, tokens or other secrets in any file you read (RULE-17).
Suggest no speculative edge cases.

A finding is BLOCKING only if it would change behaviour (break a run, lose a record, or leave a run 2 problem unfixed); anything else is MINOR (RULE-12). No prose style, formatting or line wrapping. Report at most 10 findings, most important first, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

This is lap 2; the plan has changed since lap 1. Read everything the first paragraph lists, in full. These findings were open after lap 1; `resolved` uses their numbers:
1. **L1-1** **BLOCKING** — `<plan>:144` — The new gate records are not connected to build resume: reference/stages/build.md:22-24 still resumes `fixing` from Codex findings or reruns the gate because checker notes supposedly are not committed. After a usage stop, this can restart the wrong fix and lose the bounded recheck state. **Fix:** Update resume and build markers to recover the pending gate's open notes, checked commit, send-back count and user decision from its committed record.
2. **L1-2** **BLOCKING** — `<plan>:201` — Step 6 promises spec/glossary amendments in the approval commit, but step 3 commits checked revisions and the retained Stopping procedure commits all work in progress. A usage stop before approval can therefore commit substantive amendments while the spec still says approved, contrary to reference/stage-common.md:201-203. **Fix:** Keep proposed amendments in a committed supporting record for review, then apply them to the approved documents in the user's approval commit.
3. **L1-3** **BLOCKING** — `<plan>:147` — Committing every gate round leaves nothing for the existing draft-for-risk-check, risk-report, mitigation and closeout commits to commit, repeating the empty-commit problem recorded in run 2. Simply skipping the mitigation commit also loses the body that the approval procedure reads. **Fix:** Explicitly permit empty milestone commits at these steps while preserving their required subjects and bodies.
4. **L1-4** **BLOCKING** — `<plan>:148` — The plan creates gate decision records and approval commit bodies but leaves the closeout inputs restricted to lap files and commit subjects in reference/stages/merge.md:20-29. Accepted checker notes, extra attempts and approval conditions therefore remain absent from closeout, reproducing the run 2 omission. **Fix:** Give the closeout writer and checker the relevant gate records and decision-bearing commit bodies, and require those decisions to be reported.
5. **L1-5** **BLOCKING** — `<plan>:149` — "Subjects as Codex's" does not identify every gate: Codex reviews briefs as one set, whereas their gates are individual, and risk reports and closeouts have no Codex subject. Reusing a brief's build-change subject for its document gate also mixes distinct full checks and revision histories. **Fix:** Define distinct gate subjects for individual brief documents, build changes, risk reports, closeouts and RULE-16 proposals.
6. **L1-6** **BLOCKING** — `<plan>:162` — A usage stop during intake design commits the unfinished intake record, but scripts/amc_check.py:509-513 treats any committed intake record as completed and recommends `/amc:spec`. The new project instructions explicitly use that recommendation, so continuation can skip unfinished design. **Fix:** Record intake completion and pending design state explicitly, and keep status and resume on intake until design is saved, skipped or unavailable.
7. **L1-7** **BLOCKING** — `<plan>:198` — Proceeding from commits and gate results after another placeholder report preserves the missing evidence identified in run 2: the scaffold report did not establish how `uv lock`/`uv sync` ran or whether required permission was obtained. Neither commit contents nor passing checks recover that execution record. **Fix:** Recover and record the missing execution and approval evidence before continuing, treating unrecoverable required evidence as a blocker.
8. **L1-8** **BLOCKING** — `<plan>:128` — Attributing each session turn to the first following commit assigns a stage's post-commit progress update and `/clear` instruction to the next stage's first commit. Those turns initially appear as `session` and later change attribution merely because another stage runs. **Fix:** Attribute session turns using explicit stage boundaries tied to their session or command, with fixtures covering post-commit finishing turns across `/clear`.
9. **L1-9** **BLOCKING** — `<plan>:126` — The claim that these descriptions preserve attribution misses the newly introduced intake designer: `STAGE_DESCRIPTION` at scripts/amc_check.py:717 does not recognize `amc intake`. Its tokens remain attributed to `session` instead of intake. **Fix:** Extend the description parser to recognize intake and test attribution of its designer create, revise and save calls.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence. Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — <plan>:166-168 explicitly connects gate records to setup and build-marker resume, retaining open notes, checked commit, send-back count and user decisions.
2. **RESOLVED** — <plan>:223-229 keeps proposed amendments in a supporting record and applies them to approved documents only after approval.
3. **RESOLVED** — <plan>:169-172 permits empty milestone commits while retaining their required subjects and bodies.
4. **RESOLVED** — <plan>:230-232 adds phase gate records and commit bodies to closeout inputs and requires their user decisions to be reported.
5. **RESOLVED** — <plan>:160-162 defines distinct subjects for brief documents, build changes, risk reports, closeouts and spec-change proposals.
6. **RESOLVED** — <plan>:137-139 introduces explicit intake completion and keeps status on intake while it remains open.
7. **RESOLVED** — <plan>:218-222 requires execution details for permission-sensitive commands, requests a missing report again and treats continued absence as a blocker before the gate.
8. **NOT RESOLVED** — <plan>:126-134 logs the stage end at lock release before the final /clear message, so that finishing turn is still attributed to session.
9. **RESOLVED** — <plan>:129-130 adds intake to the description parser, with attribution tests required at line 264.

### Findings

1. **BLOCKING** — `<plan>:155` — The new gate passes based solely on open blocking notes and offers acceptance through Send-back, but the retained procedure also sends failed tests, checks and file-scope commands through that path (reference/stage-common.md:69-91). Without separating command failures from waivable checker notes, acceptance can advance failing or out-of-scope changes despite RULE-9. **Fix:** Require all deterministic gate commands to pass before review or merge, and restrict acceptance to checker notes.
2. **BLOCKING** — `<plan>:215` — Retaining a missing window until its reset while updating the snapshot's shared timestamp makes an old percentage appear freshly observed: scripts/amc_statusline.py:29-32 timestamps each save, and scripts/amc_check.py:1024-1044 checks only that shared timestamp. During the partial-window updates seen in run 2, this defeats the existing ten-minute freshness guard and can admit batches using an obsolete percentage. **Fix:** Preserve an observation timestamp per window and make read_windows enforce freshness against that timestamp without refreshing it when carrying a window forward.
3. **BLOCKING** — `<plan>:230` — The expanded closeout inputs include only the phase's gate records and main..phase commit bodies, excluding spec gate decisions and spec approval bodies already on main. The retained spec history supplies only subjects (reference/stages/merge.md:21-24), so phase 1 still loses those pre-phase decisions despite RULE-10. **Fix:** Include spec gate records and body-bearing spec commit history in phase 1's closeout writer and checker inputs.

**Verdict:** not ready

## Open findings

1. **L1-8** **BLOCKING** — `<plan>:128` — Attributing each session turn to the first following commit assigns a stage's post-commit progress update and `/clear` instruction to the next stage's first commit. Those turns initially appear as `session` and later change attribution merely because another stage runs. **Fix:** Attribute session turns using explicit stage boundaries tied to their session or command, with fixtures covering post-commit finishing turns across `/clear`.
2. **L2-1** **BLOCKING** — `<plan>:155` — The new gate passes based solely on open blocking notes and offers acceptance through Send-back, but the retained procedure also sends failed tests, checks and file-scope commands through that path (reference/stage-common.md:69-91). Without separating command failures from waivable checker notes, acceptance can advance failing or out-of-scope changes despite RULE-9. **Fix:** Require all deterministic gate commands to pass before review or merge, and restrict acceptance to checker notes.
3. **L2-2** **BLOCKING** — `<plan>:215` — Retaining a missing window until its reset while updating the snapshot's shared timestamp makes an old percentage appear freshly observed: scripts/amc_statusline.py:29-32 timestamps each save, and scripts/amc_check.py:1024-1044 checks only that shared timestamp. During the partial-window updates seen in run 2, this defeats the existing ten-minute freshness guard and can admit batches using an obsolete percentage. **Fix:** Preserve an observation timestamp per window and make read_windows enforce freshness against that timestamp without refreshing it when carrying a window forward.
4. **L2-3** **BLOCKING** — `<plan>:230` — The expanded closeout inputs include only the phase's gate records and main..phase commit bodies, excluding spec gate decisions and spec approval bodies already on main. The retained spec history supplies only subjects (reference/stages/merge.md:21-24), so phase 1 still loses those pre-phase decisions despite RULE-10. **Fix:** Include spec gate records and body-bearing spec commit history in phase 1's closeout writer and checker inputs.
