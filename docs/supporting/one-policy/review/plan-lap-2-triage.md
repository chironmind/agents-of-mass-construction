---
type: log
summary: Triage of Codex's lap 2 on the plan for one review policy (map group 5) - verdict not ready; lap 1's findings 1, 2, 4 and 5 resolved, L1-3 not; two new blocking findings and two minor ones. All five open findings fixed in the plan with the reviewer's own remedies, no change to the maintainer's answers. In prose, with no machine block. Lap 3, narrow, reads the fixes.
---

# Plan lap 2 disposition

The raw verdict is **not ready**. Codex reports lap 1's findings 1, 2, 4 and 5 RESOLVED
and finding 3 NOT RESOLVED, and adds two BLOCKING and two MINOR findings. Three blocking
findings are open, and they are one matter: the policy record was recovered and checked
too late in the loop. The Claude session accepted all five open findings on the
reviewer's evidence and fixed them in the plan with the reviewer's own remedies. They were
not traced again by an agent: lap 3 reads the fixes.

- **L1-3, BLOCKING, not resolved by lap 1's fix, fixed again.** Lap 1's fix was an
  argument (a carried answer acts on a branch that passed the check) with no step moved.
  It does not hold for a record changed or left uncommitted since the stop. With L2-2
  below.
- **L2-1, BLOCKING, accepted, fixed in the plan.** An adoption interrupted before its
  commit, on a newly created plan branch, leaves the earlier spec review unsettled, so
  `status` selects `spec` and loop step 5 refuses `amc:plan` before "Resume" at step 6
  could recover the record. Lap 1's fix had put the recovery in "Resume". Now the adoption
  check has its own recovery and runs at step 4, before `status` is read.
- **L2-2, BLOCKING, accepted, fixed in the plan.** A carried approval or change request
  ran at step 4 before any recovery or check, and Setup no longer stopped on an unreadable
  record (lap 1's fix for finding 2). Now the adoption check runs at step 4 right after
  the lock, before the carried answer is acted on. If it stops the run, the answer is not
  acted on and is asked again by the stop's command.
- **L2-3, MINOR, accepted, fixed in the plan.** "The other branch" was `phase-<N>`, which
  is not defined for a draft spec or a revision (`active_phase` is empty). The source is
  now found by listing the deliverable's branches. Fixed and not listed: one sentence.
- **L2-4, MINOR, accepted, fixed in the plan.** The no-conflict claim holds only for
  copied, identical bytes. Two branches that already hold different records now stop the
  merge, and the user says which stands. Fixed and not listed: one sentence in the plan
  and one in `merge.md`.

What the fix removed: lap 1's change to "Resume" step 2 and to `stage-common.md` Setup
step 5. With recovery in the check at step 4, no policy record is uncommitted by step 6.

The shape after lap 2: one named procedure, "Adoption check" (recover, read, adopt), run
at step 4 on the checked-out branch and again at step 7 when the stage's branch step
changed the branch.

## How the lap ran

With the line in `claude/reference/host-claude.md`, from the repository root, as lap 1,
then `<check> codex-meta --session 01a1f2b2-1830-7af0-b8e6-4e46e0bf93f5 --out "$P.meta.json"`
and `<check> review` with `--lap 2 --previous plan-lap-1.md`. The prompt was
`plan-lap-2-request.md` without its frontmatter. Nothing of the changed plan was
committed: the reviewer read the working tree, so the lap file has no `reviewed` commit.
The session (Codex CLI 0.167.2) records `gpt-6-astra` and `xhigh`. It ran for about 25
minutes from 07:25 UTC and took 1,309,210 tokens: 1,294,424 input, of which 1,056,000
cached, and 14,786 output. The estimate given to the maintainer beforehand was about
1.5M.

**The usage gate.** Before: `stop: codex_weekly 96%`. The maintainer's standing word:
"We can do all the codex planning we want, we aren't going to do any codex
implementation". After: still 96%.
