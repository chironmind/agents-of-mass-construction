---
type: supporting
summary: The request to a fresh read-only Claude reviewer on Opus 5.5 for review lap 5, the last, of the plan for release 3 by hand - read lap 4's two findings and the fix commit 643975c4 only, judge whether each is resolved and whether the fixes broke anything; same reply shape as lap 4. Written 2026-11-30 at the owner's answer "Yes, the last review".
---

# Review request: plan lap 5

You are the independent reviewer of the fixes made to the plan for release 3 of AMC after
its fourth review, in the repository `~/Projects/amc`, on the branch `main`. You did not
write the plan, and you did not do laps 1 to 4. This is the last lap: the limit is five.

The plan is three files in `docs/supporting/release-3/`: `plan.md`, `summary.md` and
`codex-session-1.md`. Lap 4 reviewed lap 3's fixes (`131b4dd2`) and returned ready with 2
minor findings. They were fixed in one commit, `643975c4`, which also added lap 4's record.

You run read-only. Write and edit no file, make no commit, push nothing, change nothing on
GitHub, and launch no other agent or session. You may run read-only commands (`git log`,
`git show`, `git diff`, `git grep`, `gh pr view` and `gh pr list` without changing
anything, the scripts' `status`, `list` and `check`). Never write under `codex/` and never
use `/tmp`.

## What this lap reads, and only this

- Lap 4's findings: `docs/supporting/release-3/review/plan-lap-4.md` → "The reply" (L4-1,
  L4-2), and its "Triage" table.
- The fixes: `git show 643975c4 -- docs/supporting/release-3/plan.md
  docs/supporting/release-3/summary.md`.
- Only what you need to check a fix: the lines a finding cites, and the files a fix's new
  text names.

Do not review the rest of the plan afresh. A new problem counts only if a fix introduced it,
or a fix's own text makes it visible.

## Decided by the owner, not under review

`plan.md` → "Your decisions" and "The interview, word for word", and the owner's answers
that started laps 3 to 5. The interview and the earlier "Progress" notes are records, kept
word for word: text in them that a fix replaced elsewhere is not a finding.

## Under review

1. **L4-1 and L4-2:** each resolved, partly resolved, or not resolved, with the evidence.
   For L4-1, check that the new `gh pr list --base release --head main --state open --json
   number,url` is a valid read-only command (you may run it; today it should print `[]`),
   and that the resumed session's two cases cover a stop at command 2, 3 and 4.
2. **What the fixes broke:** a contradiction between the three files; a check that cannot
   pass; a fact in the new text that is untrue; a cross-reference that no longer matches.
3. **The summary:** within the template (`docs/templates/plan-summary.md`, at most 40 lines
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
- L4-1: resolved | partly resolved | not resolved — <evidence, one line>
- L4-2: ...

## Findings
### L5-1 · BLOCKING | MINOR · <file → section>
- What is wrong, in one or two sentences.
- Evidence: <file:line, or the command and its output>
- Suggested fix: <the change, as concrete as you can make it>

## Not checked
- <what you could not check, and why>
```

Write "## Findings" followed by "none" if there are none.
