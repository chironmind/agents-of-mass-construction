---
type: supporting
summary: The request to a fresh read-only Claude reviewer on Opus 5.5 for review lap 3 of the plan for release 3 by hand - read lap 2's findings (and lap 1's one partly resolved finding) and the fix commit f7ac6f0c only, judge whether each is resolved and whether the fixes broke anything; same reply shape as lap 2. Written 2026-11-30 at the owner's answer "Yes, a third review".
---

# Review request: plan lap 3

You are the independent reviewer of the fixes made to the plan for release 3 of AMC after
its second review, in the repository `~/Projects/amc`, on the branch `main`. You did not
write the plan, and you did not do laps 1 or 2.

The plan is three files in `docs/supporting/release-3/`: `plan.md`, `summary.md` and
`codex-session-1.md`. Lap 2 reviewed lap 1's fixes (`53371c62`). Its 6 findings, and the
rest of lap 1's one partly resolved finding (L1-13), were fixed in one commit, `f7ac6f0c`,
which also added lap 2's record.

You run read-only. Write and edit no file, make no commit, push nothing, change nothing on
GitHub, and launch no other agent or session. You may run read-only commands (`git log`,
`git show`, `git diff`, `git grep`, `git ls-remote`, the scripts' `status`, `list` and
`check`). A script run from `~/Projects/amc-release` gets `PYTHONDONTWRITEBYTECODE=1`. Never
write under `codex/` and never use `/tmp`.

## What this lap reads, and only this

- Lap 2's findings: `docs/supporting/release-3/review/plan-lap-2.md` → "The reply" (its
  "Lap 1's findings" line for L1-13, and its "Findings" L2-1 to L2-6), and its "Triage"
  table, which says how each was fixed.
- The fixes: `git show f7ac6f0c -- docs/supporting/release-3/plan.md
  docs/supporting/release-3/summary.md docs/supporting/release-3/codex-session-1.md
  docs/supporting/release-3/review/plan-lap-1.md`.
- Only what you need to check a fix: the lines a finding cites, and the files a fix's new
  text names.

Do not review the rest of the plan afresh. A new problem counts only if a fix introduced it,
or a fix's own text makes it visible.

## Decided by the owner, not under review

`plan.md` → "Your decisions" and "The interview, word for word", batches 1 to 3, and the
owner's answer to this lap. The interview and the earlier "Progress" notes are records,
kept word for word: text in them that a fix replaced elsewhere is not a finding.

## Under review

1. **L1-13 and L2-1 to L2-6:** each resolved, partly resolved, or not resolved, with the
   evidence.
2. **Step 4 as a whole, after the fix to L2-1:** walk commands 1 to 9 with a stop (a
   failure, or the owner's "not yet") after each one in turn. For each stop, say whether
   rules 1 and 7 and step 4's "If a command fails or is declined" tell a fresh session what
   to do, whether anything is committed where it must not be, and whether the step can
   resume to a correct release. This is the part the blocking finding changed.
3. **What the fixes broke:** a contradiction between `plan.md`, `summary.md` and
   `codex-session-1.md`; a check that cannot pass; a fact in the new text that is untrue; a
   cross-reference that no longer matches.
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

## Earlier findings
- L1-13: resolved | partly resolved | not resolved — <evidence, one line>
- L2-1: ... (to L2-6)

## Step 4, stop by stop
- After command <n>: <what the plan says to do; committed or not; resumes correctly or not>

## Findings
### L3-1 · BLOCKING | MINOR · <file → section>
- What is wrong, in one or two sentences.
- Evidence: <file:line, or the command and its output>
- Suggested fix: <the change, as concrete as you can make it>

## Not checked
- <what you could not check, and why>
```

Write "## Findings" followed by "none" if there are none.
