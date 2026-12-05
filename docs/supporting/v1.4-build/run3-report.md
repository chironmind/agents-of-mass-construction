---
type: log
summary: Demo run 3 (AMC v1.3 on project-t, 2026-11-03) - what the maintainer's feedback and the 11 maintainer notes come from, with evidence, as measured for the v1.4 plan.
---

# Demo run 3: findings for v1.4

Run 3 ran AMC v1.3 on project-t on 2026-11-03: intake, spec, phases 1 and 2, both merged
(`b3e8030 merge phase 2: approved by user`). The maintainer: "The third run was a lot
better". `run3-audit.txt`: 153,667,659 context tokens (session 133.3M, writers 10.0M,
checkers 5.4M, builders 3.1M, designer 1.3M, scout 0.5M). Run 2 used 124M for phase 1 alone.
Session transcripts: `~/.claude/projects/-home-user-Projects-project-t/`
(`ca3aef51…` spec, `3e99f842…` plan 1, `e64f6307…` briefs to merge 1, `a1b72572…` briefs to
merge 2). Maintainer notes: project-t `docs/supporting/amc-notes.md`.

## Two /amc:pbbm per phase

- `defaults.json` `"stops": ["plan", "merge"]`; RULE-27 ends the run at each stop
  (`reference/session.md` → "Finishing a stage").
- `3e99f842…`: `/amc:pbbm` 16:12 UTC, stage plan phase 1, "Type `/clear`, then `/amc:pbbm`"
  16:40. `e64f6307…`: `/amc:pbbm` 17:39, stage markers briefs 17:40, build 18:15, merge 18:36.
- Session context at the plan stop: 131,921 (plan phase 1), 147,820 (plan phase 2). Phase 2's
  briefs-to-merge session: 196 requests, largest context 501,565. Carrying the plan stage's
  context through those requests would re-read roughly 20M more tokens (estimate).
- Claude Code 2.1.317 has `showClearContextOnPlanAccept` (binary strings and the settings
  docs); see `plan.md` → Facts.

## Risk questions

| Report | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Q9 |
|---|---|---|---|---|---|---|---|---|---|
| run 2 spec | low | low | medium | low | low | "not yet" | low | low | none |
| run 2 plan 1 | low | low | low | medium | low | medium | low | low | low |
| run 3 spec | low | medium | low | medium | low | low | low | low | low |
| run 3 plan 1 | low | medium | none | medium | low | low | low | low | low |
| run 3 plan 2 | low | medium | low | medium | none | low | low | low | none |

Run 1 had no risk check (added in v1.2). Branches: `run-2/amc-phase-1` and `amc/phase-2`.
Applied mitigations in run 3 (diff from the risk report commit to `apply risk mitigations`):
- spec (`cc7a3b1..b01add5`): 17 lines: one real response per source kind as a saved sample, a
  manual smoke run outside checks and Codex, stubbable browser and `claude -p` calls.
- plan 1 (`c1cc868..037c943`): `--tools ""`, never `--bare`, what a builder does without
  network.
- plan 2 (`461c8cf..16a910d`): the session saves real responses before the briefs; that fetch
  found the Reddit listing blocked (HTTP 403) and Bluesky's unsigned search refused, before any
  builder ran (RULE-16 change `647f0dd`).
- Side effects: notes 4, 6 and 7 below.
- Cost: the scout used 500,977 context tokens (0.3%), plus the mitigation writer and a gate.

## Known issues

Closeouts of phases 1 and 2: "Findings the user chose to leave unfixed: none" for all 19
briefs. Limitations that exist: 8 `sources.toml` entries commented out with reasons, Reddit
comment counts dropped (403), Bluesky hashtag search needs a sign-in, source failures shown on
stderr only; spread over `sources.toml`, the closeouts and `docs/PROPOSALS.md`.

## Maintainer notes (11) and their causes

1. Spec lap inputs lack `docs/risks.md` and the gate record (`reference/stages/spec.md` step 3).
2. Lap-3 prompt: a finding named a document by role (`templates/review-document.md` lap-3
   paragraph).
3, 8. A writer edited files through Bash (a Python script; a heredoc and `echo`). Run 3: 57
   writers, 128 Bash calls: `grep` 21, `git grep` 6, `git ls-files` 5, `wc` 21, `sed` 8,
   `python3` 8, `cat` 4, others; writers search tests by procedure (`stages/plan.md:18`,
   `stages/briefs.md:24`).
4. The plan left three YouTube channel IDs to the user; an agent resolved them in seconds.
5, 10, 11. Bare `placeholder` builder reports. Every subagent's first `SubagentHandback`
   across the four project-t sessions of runs 1-3: Sonnet builders 9 bare of about 60; Opus
   builders 0 of 18; writers, checkers, scouts, designers 0 of about 550. The builder calls
   the hand-back with the literal text right after its `git commit`
   (`a1b72572…/subagents/agent-acb117d9141369eaa.jsonl`). SendMessage recovered 5 of 5 in run 3.
6. A plan mitigation gave the session pre-briefs work; `stages/briefs.md` has no step for it.
7. That work led to a RULE-16 change in the briefs stage with no named gate subject.
9. Codex lap step 7 runs the minor fix only when Codex has open minor findings
   (`reference/stage-common.md` → "Codex lap").

## Found while measuring

- Stage attribution: `STAGE_CALL` (`scripts/amc_check.py`) needs the literal
  `amc_check.py stage`. The session ran `C="python3 …/amc_check.py"; $C stage …` at 17:40,
  18:15, 21:36 and 22:07, so the session's briefs and build phase 1 tokens landed in `session`
  (35.4M) and build and merge phase 2 in `briefs phase 2` (62.2M).
- Empty `apply risk mitigations` commits: by design (`stage-common.md` → "Commits"); the
  change is in the gate commit before each.
