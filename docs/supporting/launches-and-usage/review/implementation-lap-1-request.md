---
type: supporting
summary: The request to Codex for review lap 1 of the change built from the plan for group 11 (launches and usage) - the diff from d9a1b2d3, what the change must do, the build's two own choices, what to read and judge, how findings are classed and the shape of the reply. Written 2026-11-19. Updated 2026-11-21 for release 1's step 3b - it names the change's own commits with the pre-review fix c502585b in place of a diff to HEAD, gives line numbers as they are at HEAD, and names, as context that is not under review, Codex's adaptation commits and the one later commit on a file of this change.
---

# Review request: implementation lap 1

You are the independent reviewer (RULE-3, RULE-25) of the change built from
`docs/supporting/launches-and-usage/plan.md`, steps 1 to 4, in this repository. The change
is:

- the four commits `ba4f3bd3` to `ba5f2a23`, one per step
  (`git log --reverse d9a1b2d3..ba5f2a23`), under `claude/`, `common/` and `docs/`
- the commit `c502585b`, which fixed the three findings of a Claude pre-review run on
  2026-11-20 while your week was used up (`implementation-lap-1-claude-prereview.md`:
  ready, 3 MINOR, all fixed)

```
git diff d9a1b2d3 ba5f2a23
git show c502585b
```

This is lap 1 of the implementation: review the complete scoped change. Your plan laps are
`review/plan-lap-1.md` (with its triage) and `plan-lap-2.md`. You run read-only. Write no
file, and launch no other agent or session.

Nothing under `codex/` is part of this change. Your adaptation to the readiness records and
to the one review policy is not the subject of this lap. You made it in four sessions on
2026-11-21: `d8541ee4`, `4435cb29` and `459498e2`, then the fixes `045c8dd8`, `10389ce5`,
`228bcf49`, `c27464b8`, `3e80c3e5` and `f915dd04`. A fresh Claude reviewer read it in three
laps (`docs/supporting/release-1/review/codex-adaptation-lap-1.md` to
`codex-adaptation-lap-3.md`). Report it only where it shows that this change's handover
note or its shared texts are wrong.

One later commit changed a file of this change, and is not the subject either: `71c55597`
(the small Claude-edition items) added the "Scratch" section to
`claude/reference/host-claude.md`, above "Subagent", which moved the sections this change
edits down by ten lines. Its own lap comes after this one. Since `c502585b`, no commit has
touched a file under `claude/` or `common/` that this change edits.

The release ships these files as they are at `HEAD`. So read this change in its own range
for what it did, and judge it as it stands at `HEAD`. Report later work only where it
breaks something this change must do.

## What the change must do

C1 puts role, model, effort and brief in each subagent launch's label, which is also the
key `usage` attributes a subagent's tokens by, and has the orchestrator say one chat line
per batch. C2 makes the usage gate use the default until 10 launches of a role (or 10
laps) are measured on a window, ignore a measurement spanning over 5 hours, and answer
"fits k of n" so the largest batch that fits starts instead of a refusal.

Decided by the maintainer and not under review: C2's two parts as the plan's "Your answers"
words them, answer A1 (the 5-hour limit), and the glossary's *usage gate* row, applied
exactly as approved (design 7).

## The build's own choices

1. A pair is ignored when the time of either of its records cannot be read. The plan's
   design 4 says "a record whose time cannot be read ends no pair"; a pair whose first time
   is unreadable cannot be measured against the 5-hour limit either.
2. When nothing fits, `stop:` names the window that holds the batch to none (the first in
   checking order on a tie). The old code named the first window the whole batch failed;
   the two differ only when two windows both fail, and the text's format is unchanged.

## Verified by the build

- Suites after each step, with `TMPDIR` and the bytecode cache outside the repository:
  common 148 pass; Claude 99 after step 1, 100 after step 3; Codex 290 with the same 58
  failing by name as at `d9a1b2d3` (groups 4 and 5, listed in `review/plan-lap-1-triage.md`).
- Each new or changed test failed against the code before its step: the four budget tests
  against `d9a1b2d3`'s `amc_host.py`, the attribution test against `b6a99ff4`'s.
- A replay of every ledger record by import of the built code (not committed): project-a's
  record 34 (counted from 0; 26 writers) becomes `ok` and record 528 (13 checkers at weekly
  91%) "fits 9 of 13"; no other decision changes; the old code's replay matches all 538
  recorded decisions. This repo: nothing changes; a lap needs 1% (39.5% before).
- `budget --codex-laps 1` here, on 2026-11-19: `stop: codex_weekly 98% … (needs 1% +
  reserve 3%, max 95%)`. Since your week's reset on 2026-11-21 the same command prints
  `ok`: it admitted lap 4 of the readiness records, and it runs again before this lap.
- One Haiku subagent labelled `amc build phase 1: builder haiku/low wave-1/probe`: its
  `.meta.json` records the label, `haiku` and `low`; `usage --root .` attributes its two
  calls to `build phase 1`.
- At `HEAD`, after your adaptation and the later work, all four suites pass, each as its
  own process with `TMPDIR` outside the repository: common 151, Claude 104, Codex 297 and
  `tools` 31. A read-only sandbox may not let you run them; judge by reading, and say so
  where a finding rests on something you could not run.

## Read

Line numbers are of the files as they are at `HEAD`.

- The plan, in full, and the two diffs above.
- `claude/scripts/amc_host.py` lines 46 to 60 (the constants and the pattern), 194 to 233
  (`claude_transcripts`), 510 to 594 (`_read_log`, `_estimate`, `cmd_budget`).
- `claude/tests/test_usage.py` lines 198 to 213 and 307 to 465.
- `claude/reference/host-claude.md` lines 36 to 54 ("Subagent"), 117 to 139 ("Usage") and
  the "Design" line at 310; `common/reference/stage-common.md` lines 51 to 111.
- `docs/supporting/launches-and-usage/codex-handover.md`, and
  `docs/supporting/claude-usage-feedback/changes.md`, C1 and C2. The note's line numbers
  are of the files as `ba5f2a23` left them: its three for `amc_host.py` are one lower than
  at `HEAD`, since `c502585b` added a line to that file's docstring, and its three for
  `codex/` still hold.
- `AGENTS.md` (root), lines 28 to 42; `common/CHARTER.md` RULE-32 and RULE-37.

## Judge

1. Does each step do what the plan says: designs 1 to 8, the tests it lists, and its
   Verification?
2. Does anything break behaviour that worked at `d9a1b2d3`: a batch that fits wholly
   (`ok`, `unknown …`) or not at all (`stop:`), the ledger's records and later estimates,
   attribution of labels that were already in use, and status's usage block?
3. Do the tests prove what they claim?
4. Are the build's two choices sound?
5. Is there anything in the shared texts your edition must adapt that the handover note
   misses?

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

Verdict: "ready", "ready with edits" or "not ready". Use "ready" when no blocking edit is
required, even with MINOR findings open or deferred. This is lap 1: `resolved` is an empty
list. The reply must match the JSON schema you were given.
