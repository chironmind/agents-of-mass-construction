---
type: supporting
summary: The prompt for Codex's fourth release-1 session - change one sentence of its stage prompt, the MINOR finding of review lap 3 (review/codex-adaptation-lap-3.md; known-issues line "Codex adaptation L3-1"), at the maintainer's choice of 2026-11-21; that sentence only; done when all four suites pass; then a short handback note and stop. The maintainer starts this session.
---

# Codex session 4 for release 1: one sentence of the stage prompt

You are Codex, working in `~/Projects/amc` on the branch `codex/deliverable-plan`. Your
session-3 fixes were reviewed by a fresh Claude reviewer: **ready**, with both findings
RESOLVED and 1 new MINOR finding. Asked what should happen with it before the release, the
maintainer chose "Codex changes it, no new lap (Recommended)" on 2026-11-21.

Read `docs/supporting/release-1/plan.md` → "Rules for every step" first. While you work, no
Claude session edits this repository.

**There is no review lap after this session.** Claude checks your change against the
sentence below and runs the four suites. So change that sentence and nothing else.

## Scope

The finding is in `docs/supporting/release-1/review/codex-adaptation-lap-3.md` → "The reply,
as returned": the one entry of `findings`. Read its `problem` and `fix` there.

In `Controller.prompt` (`codex/scripts/amc_run.py`:680), replace

> At normal stage completion, finish all workers, save a committed handoff and release the stage lock.

with

> At every stage end except a false proceed from amc_check_review_policy, including a saved stop that returns paused, finish all workers, save a committed handoff and release the stage lock.

- The rest of that prompt stays as it is, including "Return only the required outcome JSON."
- If a test of yours pins the old sentence, change its expected text to the new sentence,
  and nothing else in that test.
- If the new sentence is wrong for your prompt, do not write another one. Say why in the
  handback and leave the old sentence.

## Not in scope

- **No change under `common/` or `claude/`**, and none to `docs/BACKLOG.md` or
  `docs/KNOWN-ISSUES.md`. Claude removes the line "Codex adaptation L3-1" when it has
  checked your change.
- No other edit in `codex/`: no other wording, no refactoring, no new test beyond the one
  expected-text change above.
- No package build or install, and no run in project-p.

## Done when

- **All four suites pass**, from the repo root, with `TMPDIR` set to a folder outside `/tmp`
  and outside this repository (for example `~/Projects/amc-probes/release-1/codex-session-4/`,
  removed after):
  - `python3 -m unittest discover -s common/tests`
  - `python3 -m unittest discover -s claude/tests`
  - `python3 -m unittest discover -s codex/tests`
  - `python3 -m unittest discover -s tools`
- **The commit** names this file and the finding, and carries `Backlog: B4`. Commits are
  signed automatically. Push nothing.
- `python3 tools/backlog.py check` passes.

## Handback

Write `docs/supporting/release-1/codex-handback-4.md`, a few lines:
- your commit
- whether the sentence is changed as given, or left and why
- any test whose expected text you changed
- the four suites' results by count

Commit the handback note with `Backlog: B4`. Then stop.
