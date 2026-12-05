---
type: supporting
summary: The request to a fresh read-only Claude reviewer on Opus 5.5 for review lap 1 of the plan for release 3 by hand (plan.md, summary.md and codex-session-1.md as committed in 64715fd0) - what to read, what to judge, how findings are classed and the shape of the reply. Written 2026-11-30 after step 0, at the owner's word "Get Opus 5.5 to review please".
---

# Review request: plan lap 1

You are the independent reviewer of the plan for release 3 of AMC, in the repository
`~/Projects/amc`, on the branch `main`. The plan is three files in
`docs/supporting/release-3/`, as committed in `64715fd0`:

- `plan.md`: the plan, the interview word for word, and "Progress"
- `summary.md`: its one-page summary for the owner
- `codex-session-1.md`: the prompt for Codex's session, the plan's step 1

Only step 0 has run: those three files were saved and committed. No other step has started.

You run read-only. Write and edit no file, make no commit, push nothing, change nothing on
GitHub, and launch no other agent or session. You may run read-only commands (`git log`,
`git diff`, `git grep`, `gh pr list`, the scripts' `status`, `list` and `check`). A script
run from `~/Projects/amc-release` gets `PYTHONDONTWRITEBYTECODE=1`. If a finding depends on
a test suite's result, you may run that suite with `TMPDIR` and `PYTHONPYCACHEPREFIX` under
`~/Projects/amc-probes/release-3-review/`, never under `/tmp`, and remove that folder after.
Never write under `codex/`.

## What the plan must do

Release what is on `main` to the branch `release`, as the repository's guide says a release
is made, without breaking what works and without doing anything outward that the owner has
not been asked about on its own. Before that, close the one backlog entry marked as needed
for this release.

## Decided by the owner, not under review

The three answers in `plan.md` → "The interview, word for word", and the owner's approval
of the plan in plan mode on 2026-11-30:

- Codex deletes the takeover entry from its charter addendum, in a session the owner starts.
- Codex is asked whether its branch `fix/codex-review-approval-handoff` belongs in release 3.
- Codex does not review this plan.

Say so if the plan or the prompt does something other than what those answers say. The
answers themselves are not yours to reopen.

## Under review

1. **Is the plan's account true?** Check each fact in "Context" and "What was measured"
   against the repository yourself. The suite counts are from a run at `571c5d15`; repeat
   one only if a finding depends on it.
2. **Does it meet the guide?** `AGENTS.md` → "How changes are made" (the bullet "By hand,
   outside a run") and "Branches and releases". Is each release condition checked by a
   step, and is anything the guide asks for at a release missing from the steps?
3. **The six decisions the plan made without the owner.** Does each hold against the
   guide, the backlog and the records? Say which, if any, the owner should be asked about.
4. **The order and the commands of step 4.** Is each command right as written, is the
   order safe, and what state is left if one fails half-way?
5. **The prompt for Codex.** Does it ask for what the owner decided and no more? Is each
   fact in it true? Is "Done when" checkable and complete? Could Codex follow it and still
   leave the release blocked, or the tree in a state step 2 does not expect?
6. **Steps 2, 3, 5 and 6.** Could a fresh session carry each out from `plan.md` alone? What
   would it have to guess?
7. **The summary.** Does it say what the plan says, within the template's form
   (`docs/templates/plan-summary.md`)?
8. **What is missing.** Anything a release of this size needs that no step names.

## Read

- The three files under review, whole.
- `AGENTS.md`, whole. `CLAUDE.md`, whole. `claude/AGENTS.md` and `codex/AGENTS.md` for what
  each says about a release, by-hand work, review and records.
- `codex/CHARTER.md`, whole, and `common/CHARTER.md` for the rules it names.
- `docs/BACKLOG.md`: the entry B62, the entry B11, and `python3 tools/backlog.py list`.
- `docs/KNOWN-ISSUES.md`, whole.
- How release 2 was made: `docs/supporting/amc-builds-amc/plan.md` → "### 11. Release 2",
  "Rules for every step", "Released"; `pr.md` and `codex-session-release-2.md` beside it.
- The deliverable being released: `docs/deliverables/d0001-release-3-cleanup/spec.md` →
  the decisions "Codex in step", "Merge" and "No compatibility with earlier releases";
  `phase-8/closeout.md`; `docs/supporting/codex-d0001-phase-5/handback.md` → "Unsettled".
- The git state: `git status`, `git log --oneline origin/release..main | wc -l`,
  `git branch -vv`, `git ls-remote origin`, the branch `fix/codex-review-approval-handoff`.

Read anything else you need.

## How findings are classed

- **BLOCKING:** followed as written, the plan or the prompt would fail, break something
  that works, do something outward without the owner's word, or go against the guide or
  the owner's answers.
- **MINOR:** anything else that is wrong, untrue, unclear or missing.

Every finding is fixed before the next step, minor ones included, so report only what you
have checked. Give the evidence for each: the file and line, or the command and its output.
A doubt you could not check goes under "Not checked", not among the findings.

## The reply

Return your reply as text, in this shape:

```
Verdict: ready | not ready
(not ready when there is at least one BLOCKING finding)

## Findings
### L1-1 · BLOCKING | MINOR · <file → section>
- What is wrong, in one or two sentences.
- Evidence: <file:line, or the command and its output>
- Suggested fix: <the change, as concrete as you can make it>

## Checked and true
- <each fact or claim you checked and found true, one line each, with how you checked>

## Not checked
- <what you could not check, and why>
```
