---
type: log
summary: Triage of Codex's lap 1 on the plan for group 12 (away from the desk) - verdict ready, no blocking finding; all five minor findings confirmed and fixed in the plan and in the texts it proposes, at the session's own discretion. In prose, with no machine block - a fixed row needs the fix commit's hash, and nothing was committed when this was written.
---

# Plan lap 1 disposition

The raw verdict is **ready**. No blocking finding. Five minor findings, all about wording
that claimed more than the one probe session showed, or that the saved record could not
back. The Claude session that wrote the plan checked each against the plan, the probe
record and its own transcript, confirmed all five, and fixed all five. None changes the
design or the maintainer's answers A1 to A4.

The maintainer on minor findings, 2026-11-19, when this session asked which to fix: "I
said for minors and nits it is up to the AI discretion to decide whether to fix or put in
known issues. If the ai can't decide it can escalate to the user". The session decided:
each fix is a sentence or two, and each makes a text say only what was seen, so fixing
costs less than listing.

- **L1-1, MINOR, confirmed, fixed.** "A session in auto mode cannot write an allow rule"
  and "C4's stall is covered" turned one refusal and four calls into guarantees, and a
  fresh session's first `ArtifactData` `get` was never exercised. The plan's summary,
  design 2, the facts block, the progress-page line and the open list now speak of the one
  probe session, and the `get` and a fresh session's first calls are listed as not
  verified.
- **L1-2, MINOR, confirmed, fixed.** "No allow rule anywhere", the exact content of the
  refused write and the facts about the session of 2026-11-07 were true but not in the
  probe record. The record's notes now carry all three with their sources, and the facts
  block says "no allow rule for either tool in the probe folder or in the user's settings
  files".
- **L1-3, MINOR, confirmed, fixed.** "Forwards every prompt" could not be observed, and
  "the prompt is seen again" reopens a question without closing one. Both known-issues
  lines now name a check that can be made (a probe on a later version; an allow rule the
  user adds shown to stop the prompt) and say that a recurrence is added to the line and
  removes nothing.
- **L1-4, MINOR, confirmed, fixed.** The open list had dropped two things `changes.md`
  still carried: why the approval of 2026-11-15 did not show, and whether push
  notifications are on. Both are back, in the plan and in `changes.md`. "Two sessions
  would settle both" is now conditional on a prompt showing at all.
- **L1-5, MINOR, confirmed, fixed.** "No test pins `claude/AGENTS.md`" was too broad: one
  test checks it for the removed route's names. The sentence now says that no test asserts
  the wording of step 1 or of the facts block. Both suites were run after the build.

No fix has been read by Codex. All five are minor, the policy asks for no further lap,
and a review of the change is where they would next be seen.

## How the lap ran

With the line in `claude/reference/host-claude.md`, from the repository root:
`codex exec --json -s read-only -C <repo> -m gpt-6-astra -c model_reasoning_effort=xhigh -c model_context_window=500000 --output-schema common/schemas/review.schema.json -o "$P.json" - < "$P" > "$P.events"`,
then `<check> codex-meta --session 01a1f20f-4699-7180-8432-924145588b69 --out "$P.meta.json"`
and `<check> review` with `--lap 1`. The prompt was `plan-lap-1-request.md` without its
frontmatter. The plan was as committed in `bcbc8e7a`; the request's two closing sections
had been changed to the house wording and were not committed, so the lap file has no
`reviewed` commit. The session (Codex CLI 0.167.2) records `gpt-6-astra` and `xhigh`. It
ran from 04:27:29 to 04:30:51 UTC, 3 min 22 s, and took 497,799 tokens: 490,420 input, of
which 414,336 cached, and 7,379 output. The estimate given to the maintainer beforehand
was 0.3M to 0.6M.

**The usage gate.** Before: `stop: codex_weekly 95% resets 2026-11-21T10:22:29+00:00
(needs 39.5% + reserve 3%, max 95%)`. The maintainer had said "If you're asking is a
review then codex can review now". After: the same line, still 95%.

## Why there is no machine block

A `fixed` row of an `amc-review-triage` block names the fix's commit and a decision
record holding the maintainer's answer (`common/scripts/amc_readiness.py`). When this was
written nothing was committed, and commits are made only when the maintainer asks. The
block can be added once the fix has a commit; until then `readiness` reports these five
as open for this review.
