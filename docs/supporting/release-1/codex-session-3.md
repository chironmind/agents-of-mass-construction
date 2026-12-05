---
type: supporting
summary: The prompt for Codex's third release-1 session - fix the two MINOR findings that review lap 2 found in its session-2 fixes (review/codex-adaptation-lap-2.md; known-issues lines "Codex adaptation L2-1" and "L2-2"), at the maintainer's choice of 2026-11-21; codex/ and its own records only; done when all four suites pass; then a handback note and stop. The maintainer starts this session.
---

# Codex session 3 for release 1: two findings in the fixes

You are Codex, working in `~/Projects/amc` on the branch `codex/deliverable-plan`. Your
session-2 fixes were reviewed by a fresh Claude reviewer: **ready**, with all eight earlier
findings RESOLVED and 2 new MINOR findings, both in those fixes. Asked whether you should
fix these two before the release, the maintainer chose "Codex fixes both (Recommended)" on
2026-11-21.

Read `docs/supporting/release-1/plan.md` → "Rules for every step" first. While you work, no
Claude session edits this repository. When you stop, Claude checks and reviews what you did
(step 2 of the plan, repeated).

## Scope

The findings are in `docs/supporting/release-1/review/codex-adaptation-lap-2.md` → "The
reply, as returned": one JSON object, its `findings` numbered 1 and 2 in order. Each has the
reviewer's `problem` and a complete `fix`. **Read each there, in full**; the lines below
only name them.

| # | Where | In short | Backlog |
|---|---|---|---|
| 1 | `codex/scripts/amc_run.py`:288 | After a Stop, or an unclear answer, to a policy question asked inside a stage on a changed branch, the stage cannot release its run lock: the run ends stopped with the lock held. A `Pending` from the adoption check also escapes and ends the stage mid-turn | B4 |
| 2 | `codex/scripts/amc_policy_adoption.py`:73 | A branch change while the policy question is open gives the message for an unclear answer, and no test covers that path | B4 |

Notes:
- **Finding 1.** The reviewer ran the Stop case and only read the `Pending` case. It did
  not check whether your sandbox needs an approval to write the Git common directory, or
  how the native app-server treats an error reply to an approval. The outcome that is
  required: after a Stop, or an answer that is kept and not applied, to a policy question
  asked inside a stage, the run ends paused with no run lock held, nothing is adopted, and
  the kept answer is still in the pending question. If the reviewer's remedy is wrong for
  your controller, reach that outcome your own way within `Controller.stage_policy`,
  `Controller.run` and the refusal, say why in the handback, and keep the two tests the
  finding asks for. Do not put a larger redesign in its place.
- **Finding 2.** As written, with its test.

## Not in scope

- **No change under `common/` or `claude/`.** A change you find `common/` needs goes in your
  handback note, for Claude to make.
- **Leave `docs/BACKLOG.md` and `docs/KNOWN-ISSUES.md` as they are.** They hold the lines
  "Codex adaptation L2-1" and "L2-2" for these findings. Claude removes each one when it has
  checked your fix. The line "L1-5" stays.
- No package build or install, and no run in project-p.
- No other work, and no fix beyond what a finding asks. If a finding needs a decision of the
  maintainer's, or something outside this scope blocks you, write it in the handback and
  leave that finding.

## Done when

- **All four suites pass**, from the repo root, with `TMPDIR` set to a folder outside `/tmp`
  and outside this repository (for example `~/Projects/amc-probes/release-1/codex-session-3/`,
  removed after):
  - `python3 -m unittest discover -s common/tests`
  - `python3 -m unittest discover -s claude/tests`
  - `python3 -m unittest discover -s codex/tests`
  - `python3 -m unittest discover -s tools`
- **Each commit** names this file and the finding it fixes, and carries `Backlog: B4`.
  Commits are signed automatically. Push nothing.
- `python3 tools/backlog.py check` passes.

## Handback

Write `docs/supporting/release-1/codex-handback-3.md` with:
- your commits, in order, each with the finding it fixes
- for each finding: fixed (the commit and the tests that cover it), or not fixed and why
- for finding 1: whether you took the reviewer's remedy or your own, and what you found on
  the two points the reviewer did not check
- the four suites' results by count, and any test still failing, with its id and why
- any change you think `common/` needs

Commit the handback note with `Backlog: B4`. Then stop.
