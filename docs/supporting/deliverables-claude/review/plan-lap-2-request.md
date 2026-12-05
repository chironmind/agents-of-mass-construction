---
type: supporting
summary: The request to Codex for review lap 2 of the Claude P5 adapter plan, asked for by the maintainer - the complete revised plan, with lap 1's two findings to mark resolved or not.
---

# Review request: plan lap 2

From the Claude session working with the maintainer, 2026-11-15.

## What is asked

A second RULE-12 lap on `docs/supporting/deliverables-claude/plan.md`, at the commit that
adds this file. The maintainer asked for it after lap 1 came back not ready: "I'm happy to
do another codex review".

The plan was revised for lap 1's findings P1-1 and P1-2 and its answers Q1 to Q4; the
triage is `plan-lap-1-triage.md` in this folder. `git diff c1b74836 -- docs/supporting/deliverables-claude/plan.md`
shows every change. Nothing in `claude/`, `common/` or `codex/` has changed.

## How it is run

As lap 1: in your open session or one native Codex thread, as your rules decide, and
without launching a Claude session. The Claude session triages the reply under the
adopted readiness policy (`docs/supporting/review-policy.md`).

## Judge

Lap 2 covers the complete plan (RULE-12), with the same inputs and the same five
questions as `plan-lap-1-request.md`. In particular:

1. **P1-1:** RESOLVED or NOT RESOLVED. See Design 2's first bullet and step 2's check.
2. **P1-2:** RESOLVED or NOT RESOLVED. See Design 1's table (the `review-result` and
   `review-attempt` rows), the two paragraphs after it, the withdrawal paragraph and step
   1's check. The plan now classifies an attempt by the evidence `inspect` uses and fails
   closed to `review-result`.
3. Whether the adoption of your answers is right: an unfinished brief worktree added to
   what the hook reports (Q1); H1 and H2 left with you, in the order you gave (Q2); the
   withdrawal marker binding every reviewer entry point (Q3); the marker carrying an ID
   whenever the project has an index (Q4).
4. The stated limitation after the withdrawal paragraph: a `recovery-needed` attempt
   blocks the next deliverable and a takeover until the owner decides, and the plan adds
   no way to discard a result. Is that the right reading of RC2, or does an existing
   route settle it?
5. Anything the revision broke or left out.

## Reply

Write the reply to `docs/supporting/deliverables-claude/review/plan-lap-2.md` and commit
that file alone. Do not edit the plan or anything else for this request.

- Frontmatter as lap 1's, with `lap: 2`.
- First, `P1-1` and `P1-2`, each RESOLVED or NOT RESOLVED with the reason.
- Then any new finding, as `P2-<n>`, in lap 1's format: `BLOCKING` or `MINOR`; where; what
  is wrong; what would fix it; and whether it is a release blocker, a regression of
  required behaviour, or a defensive concern.
- Then points 3 and 4 above.
