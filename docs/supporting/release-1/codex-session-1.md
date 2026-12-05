---
type: supporting
summary: The prompt for Codex's first release-1 session (step 1 of plan.md) - adapt the Codex edition to the shared changes of groups 4 and 5 from their handover notes, plus group 1's marker tests, group 3's receipt drop, the git hook's two reads and the RC3 record; codex/ only; done when all four suites pass; then a handback note and stop. The maintainer starts this session.
---

# Codex session 1 for release 1: adapt to groups 4 and 5

You are Codex, working in `~/Projects/amc` on the branch `codex/deliverable-plan`. This is
step 1 of `docs/supporting/release-1/plan.md` (approved by the maintainer on 2026-11-21).
Read its "Rules for every step" first. While you work, no Claude session edits this
repository; when you stop, Claude checks and reviews what you did (step 2).

## Scope

Adapt the Codex edition to the shared changes of groups 4 and 5, on this branch, **editing
only `codex/`**. Read, in order:

1. `docs/supporting/readiness-records/codex-handover.md`, all of it, including its last
   section (2026-11-20).
   - It carries group 3's receipt drop (`docs/supporting/lap-past-limit/codex-handover.md`).
   - It also carries group 1's three marker tests
     (`docs/supporting/reviewer-route-removal/codex-handover.md`).
   - Classify `for-each-ref --contains` and `merge-base --is-ancestor` as reads in your
     `git` hook (`codex/scripts/amc_host.py`).
2. `docs/supporting/one-policy/codex-handover.md`.
3. `docs/supporting/backlog/codex-handover.md`, **points 2 and 3 only**:
   - record the maintainer's RC3 deferral (B37) in your own records
   - correct the "Review and approval state" of `docs/supporting/codex-usage-feedback/plan.md`

   Point 1, the package from the release, is a later session (step 6).

## Not in scope

- **No change under `common/` or `claude/`.** A change you find `common/` needs goes in your
  handback note, for Claude to make.
- No package build or install, and no run in project-p.
- No other work. If something outside this scope blocks you, write it in the handback and
  stop.

## Done when

- **All four suites pass**, from the repo root, with `TMPDIR` set to a folder outside
  `/tmp` and outside this repository (for example `~/Projects/amc-probes/codex-session-1/`,
  removed after):
  - `python3 -m unittest discover -s common/tests`
  - `python3 -m unittest discover -s claude/tests`
  - `python3 -m unittest discover -s codex/tests`
  - `python3 -m unittest discover -s tools`

  At step 0 the Codex suite had 58 failing tests. They are listed by id at the end of
  `plan.md`; all of them wait on this adaptation.
- **Each commit** names the handover note it follows and carries a `Backlog: B3` line
  (group 4) or `Backlog: B4` line (group 5). Commits are signed automatically. Push
  nothing.
- `python3 tools/backlog.py check` passes.

## Handback

Write `docs/supporting/release-1/codex-handback-1.md` with:
- your commits, in order, each with one line on what it does
- the four suites' results by count, and any test still failing, with its id and why
- anything the notes asked that you did not do, and why
- any change you think `common/` needs
- what a reviewer of your adaptation should read (files and commits)

Commit the handback note with `Backlog: B3, B4`. Then stop.
