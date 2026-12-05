---
type: supporting
summary: The request to Codex for review lap 1 of the plan for B8, the switch that lets AMC build AMC (RULE-25's new wording, the branch-name swap, the rewritten guides, tools/backlog.py show, release 2 and the hand-off of B58 to /amc:intake) - what to read, what to judge, how findings are classed and the shape of the reply. Written 2026-11-22 at step 0; the maintainer approved the lap with the plan. Not yet run.
---

# Review request: plan lap 1

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/amc-builds-amc/plan.md` in this repository, as it is in the working tree.
It is a plan: none of its changes has been made. You run read-only. Write no file, and
launch no other agent or session.

## What the plan must do

Let AMC be built with its own process, starting with the Claude edition. Three things
stand in the way today:

- RULE-25 says the plugin is not built with its own process "until v1 is done".
- The process is fixed on a branch named `main` (intake runs on it; phases branch from it
  and merge into it). In this repository `main` is the release and work is on `dev`.
- The guides (`AGENTS.md`, `claude/AGENTS.md`, `CLAUDE.md`) describe building by hand.

The plan covers the switch only, built by hand: RULE-25's new wording (the maintainer
approves it; it is applied word for word), swapping the branch names in this repository
(`main` becomes the work line, `release` the release), new guide texts, a
`tools/backlog.py show B<n>` command, removing B7's known-issues line, a handover note
for you, a small release 2, and the hand-off of backlog entry B58 to `/amc:intake` as the
first deliverable. It changes no plugin behaviour and edits nothing in `codex/`.

Decided by the maintainer on 2026-11-21 and not under review (the plan's "The interview,
word for word"):

- Release 1 is the line: the charter's three v1 tests stay but no longer gate this.
- RULE-25 changes now, on its own, not at the charter sitting (B17).
- The names are swapped in this repository; no base-branch setting is added to the plugin.
- The switch is built by hand; the two plugin features (B58) are built with AMC.
- The plugin's project list takes the backlog's form; intake asks the priority, then only
  what cannot be looked up. Both are inputs to B58, not designed here.
- The Claude edition switches first; your edition switches after one deliverable (B59).
- On 2026-11-22 (the interview's batch 3): overlap tracking and a release line for the
  process are a new entry, B60, which this plan does not build; and the guide gains a
  rule that an improvement to how this repository works gets a backlog entry for the
  process (the last-but-one bullet of design 4's text). The rule's wording is under
  review; the decision to have it is not.

Under review: whether the plan's account is true, whether each change does what it says
without breaking what works, the wording of every proposed text, whether the order of the
branch commands is safe, whether the scope claim holds, and whether the first run would
start as the plan says.

## Read

- The plan, in full (575 lines). Its designs are numbered 1 to 12.
- `common/CHARTER.md`: RULE-24 (from line 275), RULE-25 (lines 301 to 305), RULE-37
  (lines 306 to 312), "Not in v1" and "v1 is done when" (lines 366 to 384).
- `AGENTS.md`, whole (167 lines): "How changes are made" (lines 44 to 75), "Commands"
  (77 to 97), "Backlog" (99 to 153).
- `claude/AGENTS.md`: "Commands" (lines 41 to 58) and "How changes are made" (60 to 89).
- `CLAUDE.md`, whole (30 lines).
- `docs/BACKLOG.md`: B8 (from line 306), B17 (from line 670), B58 (from line 1801), B59
  (from line 1852), B60 (from line 1881). `docs/templates/backlog-entry.md`, whole.
- `tools/backlog.py`: the status, plan, approval and commit rules of `check` (lines 340
  to 372) and `main` (lines 648 to 684). `tools/test_backlog.py`: the class list.
- `common/reference/stages/intake.md`: "Before the first question" (lines 8 to 43).
- `common/reference/session.md`: "Project setup" (lines 59 to 100), "Resume" (from line
  139), "Adoption check" (from line 160), "The loop" (from line 195).
- `common/reference/stages/plan.md`: "Branch" (lines 5 to 11).
  `common/reference/stages/merge.md`: "Merge" (from line 94).
- `common/scripts/amc_context.py`: lines 266 to 274 (a start needs a clean `main`).
- `claude/reference/host-claude.md`: "Project files" (lines 343 to 357), for its denied
  paths rule.
- `common/reference/readiness.md`: "Accepted, fixed, and removing a line" (lines 124 to
  144). `docs/KNOWN-ISSUES.md`: line 114 (B7).
- `docs/supporting/release-1/plan.md`: "The gate" and "The release steps" (lines 243 to
  352), which release 2 follows with the names swapped.
- Your own edition, for what it would have to adapt: `codex/AGENTS.md`, `codex/README.md`
  ("Install locally"), and whatever in `codex/` names the `main` or `dev` branch of this
  repository as the release or the work line.
- To check the branch facts, as far as you choose: `git branch -a`, `git log --oneline -1
  origin/main dev main`, `git merge-base --is-ancestor`, and
  `git -C ~/Projects/amc-release status -sb`. Say which you could not read.

## Judge

1. **The account.** Is every statement the plan makes about the current texts, scripts,
   branches and records true ("What was read", and the facts inside each design)? Name any
   the files do not bear out.
2. **RULE-25's wording (design 2).** Does the proposed text say what the maintainer
   decided? Does it contradict another rule: RULE-37 (each vendor owns its edition),
   RULE-24 (during a run, agents never write to the plugin's folders), RULE-3 and RULE-12,
   or "v1 is done when"? Is anything left that still depends on "v1 is done"?
3. **The branch names (design 3).** Is the order of the commands safe at every point: can
   the release checkout, or anything that loads it, ever follow the work line? Is anything
   that follows this repository's `main` or `dev` missed: a script, a setting, your
   edition's install or package, the status line, a project's pointer?
4. **The guides (designs 4 to 7).** Are the new texts consistent with each other, with the
   charter and with the process as its procedures stand? In particular: commits made by
   hand on `main` between stages (can they break a run's resume, stray or adoption
   checks?); the rule for a `common/` change that fails your suite; one entry as one
   deliverable; where records go.
5. **The backlog rules and `show` (designs 1, 5 and 8).** Do the statuses the plan gives a
   deliverable's entry (`planned` with the deliverable's root as `Plan`, then `done` with
   `Approved at` and `Commits`) pass `check` as it is written, and do `commits` and
   `overlaps` still mean what `AGENTS.md` says? Is `show` specified well enough to build
   and test?
6. **Scope.** Is it true that no plugin behaviour changes and that your edition has nothing
   to adapt? If it has, report it as a finding. Does the handover note (design 10) tell
   you what you need?
7. **Release 2 (design 11).** Are the gate and the steps complete and safe with the names
   swapped? Is the reason for releasing before the first deliverable sound?
8. **The hand-off (design 12).** Would the release's `/amc:intake` start on this
   repository as described? Are the three named risks real, and is there another that
   would stop the first run before it produces anything?
9. **Choices.** Are the eight "Decisions this plan made without you" (the summary beside
   the plan, `summary.md`) sound? Is any of them something the maintainer should be asked
   rather than told?

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when evidenced impact prevents this change from working as
planned or the next authorized step from proceeding, violates an essential release
constraint, or is an unintended regression of previously working required behaviour.
Other defects and defensive improvements are MINOR: they are recorded for later and
require no fix or extra lap. A defensive safeguard against credible serious harm can still
block.

Report at most 10 findings, most important first, each with its file, its line (null if
none) and one concrete remedy in `fix`. In `problem`, state the workflow or requirement,
the trigger, the impact, the evidence and the reason for the severity. Label anything you
could not check. If your edition has something to adapt, report it as a finding. The
orchestrator records the final disposition.

## Reply

This is lap 1: `resolved` is an empty list. Verdict: "ready", "ready with edits" or "not
ready". Use "ready" when no blocking edit is required, even with MINOR findings. The reply
must match the JSON schema you were given.
