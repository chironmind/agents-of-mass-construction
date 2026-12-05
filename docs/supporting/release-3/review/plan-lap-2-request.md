---
type: supporting
summary: The request to a fresh read-only Claude reviewer on Opus 5.5 for review lap 2 of the plan for release 3 by hand - read lap 1's 13 findings and the fix commit 53371c62 only, judge whether each finding is resolved and whether the fixes broke anything; same reply shape as lap 1. Written 2026-11-30 at the owner's answer "Yes, review the fixes".
---

# Review request: plan lap 2

You are the independent reviewer of the fixes made to the plan for release 3 of AMC after
its first review, in the repository `~/Projects/amc`, on the branch `main`. You did not
write the plan, and you did not do lap 1.

The plan is three files in `docs/supporting/release-3/`: `plan.md`, `summary.md` and
`codex-session-1.md`. Lap 1 reviewed them as committed in `64715fd0`. Its 13 findings were
all fixed in one commit, `53371c62`, which also added lap 1's record.

You run read-only. Write and edit no file, make no commit, push nothing, change nothing on
GitHub, and launch no other agent or session. You may run read-only commands (`git log`,
`git show`, `git diff`, `git grep`, the scripts' `status`, `list` and `check`). A script run
from `~/Projects/amc-release` gets `PYTHONDONTWRITEBYTECODE=1`. Never write under `codex/`
and never use `/tmp`.

## What this lap reads, and only this

The owner's answer was to review the fixes, so this lap is narrow:

- Lap 1's findings: `docs/supporting/release-3/review/plan-lap-1.md` → "The reply", and its
  "Triage" table, which says how each was fixed.
- The fixes: `git show 53371c62 -- docs/supporting/release-3/plan.md
  docs/supporting/release-3/summary.md docs/supporting/release-3/codex-session-1.md`.
- Only what you need to check a fix: the lines a finding cites, and the files a fix's new
  text names (for example `AGENTS.md`, `docs/BACKLOG.md`, `codex/CHARTER.md`,
  `docs/templates/plan-summary.md`, `docs/supporting/amc-builds-amc/plan.md`).

Do not review the rest of the plan afresh. A new problem counts only if a fix introduced it,
or a fix's own text makes it visible.

## Decided by the owner, not under review

`plan.md` → "Your decisions", 1 to 7, and "The interview, word for word", batches 1 to 3.
In batch 3 the owner decided three things: Codex runs no review of its charter deletion
(step 2's check is its review); Codex checks every line its addendum keeps; and this lap.
Say so if a fix does something other than what an answer says. The answers themselves are
not yours to reopen.

The interview and the earlier "Progress" notes are records, kept word for word: text in them
that a fix replaced elsewhere is not a finding.

## Under review

1. **Each of lap 1's 13 findings:** resolved, partly resolved, or not resolved, with the
   evidence. A finding settled by an owner's answer is resolved when the plan and the prompt
   follow that answer.
2. **What the fixes broke:** a contradiction between `plan.md`, `summary.md` and
   `codex-session-1.md`; a step that can no longer be carried out as written; a check that
   cannot pass; a fact in the new text that is untrue; a numbering or cross-reference that no
   longer matches (for example "step 4, command 4", "decision 5", "batch 3").
3. **Step 4's new order** (the fast-forward right after the merge, before the tag): is it
   safe, and is the half-way stop now recordable as the plan says?
4. **The summary:** within the template (`docs/templates/plan-summary.md`, at most 40 lines
   below the frontmatter), and saying what the plan says.

## How findings are classed

- **BLOCKING:** followed as written, the plan or the prompt would fail, break something
  that works, do something outward without the owner's word, or go against the guide or
  the owner's answers.
- **MINOR:** anything else that is wrong, untrue, unclear or missing.

Every finding is fixed, minor ones included, so report only what you have checked. Give the
evidence for each: the file and line, or the command and its output. A doubt you could not
check goes under "Not checked".

## The reply

Return your reply as text, in this shape:

```
Verdict: ready | not ready
(not ready when there is at least one BLOCKING finding)

## Lap 1's findings
- L1-1: resolved | partly resolved | not resolved — <evidence, one line>
- ... (all 13)

## Findings
### L2-1 · BLOCKING | MINOR · <file → section>
- What is wrong, in one or two sentences.
- Evidence: <file:line, or the command and its output>
- Suggested fix: <the change, as concrete as you can make it>

## Not checked
- <what you could not check, and why>
```

Write "## Findings" followed by "none" if there are none.
