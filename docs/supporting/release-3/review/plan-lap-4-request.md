---
type: supporting
summary: The request to a fresh read-only Claude reviewer on Opus 5.5 for review lap 4 of the plan for release 3 by hand - read lap 3's three findings and the fix commit 131b4dd2 only, judge whether each is resolved and whether the fixes broke anything, with step 4's stop rules re-walked; same reply shape as lap 3. Written 2026-11-30 at the owner's answer "Yes, a fourth review".
---

# Review request: plan lap 4

You are the independent reviewer of the fixes made to the plan for release 3 of AMC after
its third review, in the repository `~/Projects/amc`, on the branch `main`. You did not
write the plan, and you did not do laps 1 to 3.

The plan is three files in `docs/supporting/release-3/`: `plan.md`, `summary.md` and
`codex-session-1.md`. Lap 3 reviewed lap 2's fixes (`f7ac6f0c`) and returned ready with 3
minor findings. They were fixed in one commit, `131b4dd2`, which also added lap 3's record.

You run read-only. Write and edit no file, make no commit, push nothing, change nothing on
GitHub, and launch no other agent or session. You may run read-only commands (`git log`,
`git show`, `git diff`, `git grep`, `git ls-remote`, `gh pr view` on an existing PR, the
scripts' `status`, `list` and `check`). Never write under `codex/` and never use `/tmp`.

## What this lap reads, and only this

- Lap 3's findings: `docs/supporting/release-3/review/plan-lap-3.md` → "The reply" (L3-1 to
  L3-3, and its "Not checked" line on `gh pr merge`), and its "Triage" table.
- The fixes: `git show 131b4dd2 -- docs/supporting/release-3/plan.md
  docs/supporting/release-3/summary.md`.
- Only what you need to check a fix: the lines a finding cites, and the files a fix's new
  text names.

Do not review the rest of the plan afresh. A new problem counts only if a fix introduced it,
or a fix's own text makes it visible.

## Decided by the owner, not under review

`plan.md` → "Your decisions" and "The interview, word for word", and the owner's answers
that started laps 3 and 4. The interview and the earlier "Progress" notes are records, kept
word for word: text in them that a fix replaced elsewhere is not a finding.

## Under review

1. **L3-1 to L3-3:** each resolved, partly resolved, or not resolved, with the evidence.
2. **Step 4's stop rules after the fix:** rule 1's half-way sentence, rule 7, and step 4's
   "If a command fails or is declined". Walk commands 1 to 9 with a stop after each in
   turn, as lap 3 did, and say for each whether the rules now agree and resume correctly.
   Check that `gh pr view <n> --json state,mergeCommit` is a valid read-only command whose
   output says whether the PR has merged (you may run it on release 2's PR, #235).
3. **What the fixes broke:** a contradiction between the three files; a check that cannot
   pass; a fact in the new text that is untrue; a cross-reference that no longer matches.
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
- L3-1: resolved | partly resolved | not resolved — <evidence, one line>
- L3-2: ...
- L3-3: ...

## Step 4, stop by stop
- After command <n>: <what the plan says to do; committed or not; resumes correctly or not>

## Findings
### L4-1 · BLOCKING | MINOR · <file → section>
- What is wrong, in one or two sentences.
- Evidence: <file:line, or the command and its output>
- Suggested fix: <the change, as concrete as you can make it>

## Not checked
- <what you could not check, and why>
```

Write "## Findings" followed by "none" if there are none.
