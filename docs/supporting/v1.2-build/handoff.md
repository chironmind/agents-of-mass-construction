---
type: log
summary: Where v1.2 stands (2026-11-02) - merged (PR #226); step 11 done with demo/restart.py (PR #227), project-t restarted; next is demo run 2.
---

# v1.2 build: handoff after step 10

- **Branch:** `v1.2-build`, signed commits `v1.2 step <n>: …`.
  - Steps 0–3: see `git log` (probes, Charter Draft 5, settings and status line, stage
    agents and `/amc:pbbm`).
  - Step 4 `7c04e0d1`: checker, writers by role, the plan's test list, `## New names`.
  - Step 5 `161d0e18`: stable open-finding ids, scoped laps from lap 3, minor fixes without
    a lap, phase branch merged before any later builder, `doc_checks`.
  - Step 6 `54689030`: risk check before review, `questions_for`/`checked_with`.
  - Step 7 `ed84171f`: `amc_check usage` and `budget`. On run 1's data: session 163.4M
    tokens, writers 1.37M output (1.32M Fable + 0.05M Opus), Codex 5.6M in 50 sessions.
  - Step 8 `d3843ae6`, `32630d68`: `status --question/--awaiting`, proposals; the
    reworked progress page.
  - Step 9 `8de0fac8`: optional design step, `amc:amc-designer`.
  - Step 10 `dc8a1fa5`: `PROPOSALS.md`, `type: log`, RULE-4 and RULE-13, housekeeping.
  - A consistency pass over all plugin text followed step 10 (see `git log`).
- **Authority:** `plan.md` here. Its "After approval" section now also holds the
  maintainer's step 4–10 decisions: the collision guard is about duplicated work (checker
  judges), `budget`'s ratio-of-sums estimate with "next check ends it", a subagent builds
  the design, and the RULE-4/RULE-13 wording.
- **Merged:** v1.2 as PR #226. Step 11, made reusable as `demo/restart.py` with
  `/amc:intake` reading a file (`docs/supporting/demo-restart/`), as PR #227.
- **Step 11 done (2026-11-02):** project-t's `main` is one signed commit,
  `archive: demo run 1 (AMC v1.1)`. The old `main` is tag `run-1/amc-v1.1` (`5e21a71`),
  and its branches are `run-1/amc-phase-1..3`. `archive/amc-v1.1/` holds run 1's files,
  outputs, memory notes, the 12 proposals, and `RUN.md`/`usage.json` (188.5M Claude
  tokens). `--clean` removed the leftovers and memory notes after comparing the copies.
- **Next:** demo run 2, in a fresh session:
  `cd ~/Projects/project-t && claude --plugin-dir ~/Projects/amc`, then
  `/amc:intake ~/Projects/amc/demo/rough-idea.md`. Then compare run 2 with
  `archive/amc-v1.1/RUN.md`.

## Unverified until demo run 2

- `amc:amc-stage` (no `tools:` list) loading `ArtifactData` in an interactive session.
- The Design flow inside `amc:amc-designer`; whether `save` copies the Design type's own
  files or only the artifact's.
- The status line's `rate_limits.*.resets_at` format (`budget` accepts epoch or ISO), and
  whether the snapshot keeps refreshing while the session waits on a stage agent.
- ArtifactData's 256 KiB document cap against a large brief set sent with `--awaiting`.

## Known choices and open points

- **Open, not decided:** RULE-1 says the session records answers. They are recorded only
  where a procedure says (a lap file's `## User decision`, RULE-16 commits, approval and
  design commits).
- Codex's spec and plan laps don't get the risk report as an input.
- Without a `plan` stop, risk mitigations are applied without the user seeing them.
- `usage` reads only the project root's transcript folder; a session started in a worktree
  has another folder and isn't counted.
- The designer runs on `roles.design_writer` (Opus by default).
- A spec revised during a phase is committed on `main` and not merged into the open phase
  branch, so later stages there read the old spec. Left under RULE-20 until it happens.
- A usage stop in the session between an answer and the next stage agent drops that answer;
  the resumed stage asks its question again.

## How to work (RULE-2)

- Keep the session thin: one subagent per step with a focused brief (the plan's step text,
  the files, any parallel agent's interface, what not to read). `model` per subagent
  (RULE-31): opus for skills, reference and charter-level text; sonnet for scripts.
- Check each diff, then `python3 -m unittest discover -s tests` and
  `claude plugin validate .` before committing.
