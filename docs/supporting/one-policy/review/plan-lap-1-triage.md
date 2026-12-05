---
type: log
summary: Triage of Codex's lap 1 on the plan for one review policy (map group 5) - verdict not ready, five blocking findings; four confirmed and one partly confirmed against the files, all five fixed in the plan with no change to the maintainer's answers. In prose, with no machine block. Lap 2 reads the fixes.
---

# Plan lap 1 disposition

The raw verdict is **not ready**: five findings, all BLOCKING. Each was traced in the
texts and the code by one Opus agent working read-only for the Claude session, which then
spot-checked the lines the findings rest on (`spec.md:15`, `briefs.md:7`, `intake.md:57`
to `:61`, `session.md:43`, `:140` to `:147` and the loop's steps 4 to 7,
`stage-common.md:10` and Setup step 5, `amc_check.py:1713`). Four are confirmed and one
partly. All five are fixed in the plan. None needs a new answer from the maintainer: A1 to
A4 are carried out as given.

- **L1-1, BLOCKING, confirmed, fixed in the plan.** The plan read `adopted` in Setup and
  asked at loop step 6, but the stage switches branch at step 7: a spec revision started
  on an adopted phase branch would switch to `main`, find no record and be refused with no
  question asked; briefs and plan switch the same way. The plan's own "known limit"
  (asked again on `main`) was worse than stated: a second record on `main` would conflict
  at the phase merge. Now the check runs in step 7, after the stage file's branch step, on
  that branch; a record committed on the deliverable's other branch is copied unchanged
  and not asked again (choices 1 and 3).
- **L1-2, BLOCKING, confirmed, fixed in the plan.** Intake writes the record and commits
  it only at Finish (`intake.md:60`), and `readiness` fails on a file that is not
  committed. The plan made that failure stop Setup, before "Resume" could commit the kept
  record: a regression the plan itself introduced, since Setup stops on nothing today. Now
  Setup shows the failure and goes on, "Resume" commits a kept adoption record alone
  without a writer or a gate, and the adoption check after it stops on any error left
  (choice 11).
- **L1-3, BLOCKING, partly confirmed, fixed in the plan.** The order is real: a carried
  approval or change request is acted on at step 4, before the question. But a stop is
  asked only after a commit on the stage's branch, and nothing changes branch before step
  7, so once the check sits on the stage's branch (L1-1) every stop is asked on a branch
  that already holds the record. What is left is a stop opened before step 1 of the plan
  is in place; the plan says project-a has none open and now verifies it before step 1. Choice 1
  states the reasoning. Not checked: project-a itself.
- **L1-4, BLOCKING, confirmed, fixed in the plan.** Step 1 renamed the heading while its
  three references changed in step 4, so the reference test of each suite failed in
  between (`test_common_layer.py:77`; in the Claude suite `test_host_layer.py:68`, not
  `:73` as cited). The three references now change in step 1.
- **L1-5, BLOCKING, confirmed by reading, fixed in the plan.** Codex's continuity
  qualification (`amc_review_session.py:595` to `:606`, run by `amc_preflight.py
  --review-continuity`) builds a fixture project with no adoption record, spends a native
  request, then records the lap through `review`, which the new check would refuse. The
  handover now has item 4a for it. Traced in the code; the probe was not run.

Four things the agent noticed that the reviewer did not, all taken into the plan: "Stop"
is recorded with `<check> decision --project`, since the policy is the project's; the
check runs `readiness` again instead of using the value read in Setup, which "Resume" can
make stale; a kept, uncommitted adoption record outside intake would have gone to a writer
and the gate (`stage-common.md` Setup step 5); and RULE-36's heading has an uncommitted
change from other work, so step 5 commits only its own lines.

One addition is the session's own: each stage file's branch step gets a one-line pointer
to the check (choice 10).

No fix has been read by Codex. Lap 2 is requested for that
(`plan-lap-2-request.md`).

## How the lap ran

With the line in `claude/reference/host-claude.md`, from the repository root:
`codex exec --json -s read-only -C <repo> -m gpt-6-astra -c model_reasoning_effort=xhigh -c model_context_window=500000 --output-schema common/schemas/review.schema.json -o "$P.json" - < "$P" > "$P.events"`,
then `<check> codex-meta --session 01a1f29d-c97f-7393-aa6d-51100c97093d --out "$P.meta.json"`
and `<check> review` with `--lap 1`. The prompt was `plan-lap-1-request.md` without its
frontmatter. The plan was as committed in `2c3a5027`; the working tree also held
uncommitted work of map group 12, so the lap file has no `reviewed` commit. The session
(Codex CLI 0.167.2) records `gpt-6-astra` and `xhigh`. It ran for about 5 min 20 s from
07:03 UTC and took 1,459,871 tokens: 1,448,762 input, of which 1,308,160 cached, and
11,109 output. The estimate given to the maintainer beforehand was 0.8M to 1.3M.

**The usage gate.** Before: `stop: codex_weekly 95% resets 2026-11-21T10:22:29+00:00`.
The maintainer had said "We can do all the codex planning we want, we aren't going to do
any codex implementation". After: 96%.

**The checking agent.** Claude Opus 5.5, read-only, 40 calls, 3,844,635 tokens, $2.90 at
list price (cached re-reads 3,622,039, $0.72; newly cached 151,474, $0.76; output 71,042,
$1.42), against about $2 estimated.
