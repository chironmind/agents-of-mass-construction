---
type: supporting
summary: The prompt for Codex's second release-1 session - fix the eight MINOR findings of the review of its adaptation (review/codex-adaptation-lap-1.md), at the maintainer's word of 2026-11-21; codex/ and its own records only; done when all four suites pass; then a handback note and stop. The maintainer starts this session.
---

# Codex session 2 for release 1: the review's minor findings

You are Codex, working in `~/Projects/amc` on the branch `codex/deliverable-plan`. Your
adaptation (session 1) was reviewed by a fresh Claude reviewer: **ready**, with no BLOCKING
finding and 8 MINOR ones. The maintainer's word on 2026-11-21: "Let's ask codex to fix the
minor issues this time". This session fixes them, before the release.

Read `docs/supporting/release-1/plan.md` → "Rules for every step" first. While you work, no
Claude session edits this repository. When you stop, Claude checks and reviews what you did
(step 2 of the plan, repeated).

## Scope

The findings are in `docs/supporting/release-1/review/codex-adaptation-lap-1.md` → "The
reply, as returned": one JSON object, its `findings` numbered 1 to 8 in order. Each has the
reviewer's `problem` and a complete `fix`. **Read each there, in full**; the lines below
only name them.

| # | Where | In short | Backlog |
|---|---|---|---|
| 1 | `codex/scripts/amc_policy_adoption.py`:128 | An answer to the policy question that is neither Adopt nor Stop is dropped, and the owner's words are kept nowhere | B4 |
| 2 | `codex/scripts/amc_run.py`:219 | After a stage's branch step, the adoption check runs only when the stage model calls the tool | B4 |
| 3 | `codex/tests/test_review_sessions.py`:534 | No test proves that a native lap missing its sidecar stops before a provider is dispatched | B3 |
| 4 | `codex/scripts/amc_review.py`:47, `codex/reference/host-codex.md`:373-377 and :237 | The `claude-plugin:` input has no test, and two host-file passages are stale | B3 |
| 5 | `codex/scripts/amc_policy_adoption.py`:85, `codex/reference/host-codex.md` → "Review readiness" | Keeping an interrupted Stop ends the run, where `session.md` goes on to ask; your host file does not say so | B4 |
| 6 | `codex/scripts/amc_review_session.py`:189 | No test pins a saved session's key | B3 |
| 7 | `codex/scripts/amc_review_session.py`:663 | `_qualify` saves an admission refusal without its text | B3 |
| 8 | `docs/supporting/release-1/codex-handback-1.md`:81 | The handback does not say that your suite passes only from `4435cb29` | B3, B4 |

Notes on three of them:
- **Finding 2.** The reviewer read this and did not run it. If its remedy is wrong for your
  controller, say why in the handback and leave the item. Do not put a larger redesign in
  its place.
- **Finding 4.** Take the first remedy: add the test and correct the two passages. Do not
  remove the `claude-plugin:` input; which review inputs exist is B13's to decide.
- **Finding 5.** The remedy is the sentence in your host file. Name the difference from
  `common/reference/session.md` in your handback. `session.md` is not changed in this
  release.

## Not in scope

- **No change under `common/` or `claude/`.** A change you find `common/` needs goes in your
  handback note, for Claude to make.
- **Leave `docs/BACKLOG.md` and `docs/KNOWN-ISSUES.md` as they are.** They hold three
  known-issues lines ("Codex adaptation L1-1", "L1-2", "L1-5") and a bullet in B13 for these
  findings. Claude removes each one when it has checked your fix.
- No package build or install, and no run in project-p.
- No other work, and no fix beyond what a finding asks. If a finding needs a decision of the
  maintainer's, or something outside this scope blocks you, write it in the handback and
  leave that finding.

## Done when

- **All four suites pass**, from the repo root, with `TMPDIR` set to a folder outside `/tmp`
  and outside this repository (for example `~/Projects/amc-probes/release-1/codex-session-2/`,
  removed after):
  - `python3 -m unittest discover -s common/tests`
  - `python3 -m unittest discover -s claude/tests`
  - `python3 -m unittest discover -s codex/tests`
  - `python3 -m unittest discover -s tools`
- **Each commit** names this file and the finding numbers it fixes, and carries the
  `Backlog:` line of the table above. Commits are signed automatically. Push nothing.
- `python3 tools/backlog.py check` passes.

## Handback

Write `docs/supporting/release-1/codex-handback-2.md` with:
- your commits, in order, each with the findings it fixes
- for each of the 8 findings: fixed (the commit and the test that covers it), or not fixed
  and why
- the four suites' results by count, and any test still failing, with its id and why
- the difference from `session.md` that finding 5 names
- any change you think `common/` needs

Commit the handback note with `Backlog: B3, B4`. Then stop.
