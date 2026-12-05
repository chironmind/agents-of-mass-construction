---
type: review
summary: Implementation lap 1 of the small Claude-edition items (map group 15), the first lap on the change - ready, with 2 MINOR findings and no BLOCKING one. Both repeat the Claude pre-review's findings 1 and 2, already deferred into backlog entry B16: the builder's and writer's TMPDIR for test runs, and the Scratch section's /tmp sentence for project commands. No new regression, and nothing for the Codex edition to adapt.
lap: 1
verdict: ready
reviewer: codex
codex_session: 01a1ff23-bffd-7f30-a614-f183ec5f3082
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 940f632334ffb89bed8d59b01d6f916971627e19
---

# Codex lap 1

## Prompt

# Review request: implementation lap 1

You are the independent reviewer (RULE-3, RULE-25) of the change built from
`docs/supporting/small-claude-items/plan.md`, steps 1 to 3, in this repository. The change
is:

- the three commits `f6a39536` (step 1), `71c55597` (step 2) and `a7441a1b` (step 3)
  (`git log --reverse 4bacae2a..a7441a1b`), under `claude/` and `docs/`
- the commit `73b5c232`, which holds two fixes from a Claude pre-review on 2026-11-20
  (`implementation-lap-1-claude-prereview.md`: ready, 4 MINOR, two fixed, two deferred into
  backlog entry B16)

```
git diff 4bacae2a a7441a1b
git show 73b5c232
```

This is lap 1 of the implementation: review the complete scoped change. Your plan laps are
`review/plan-lap-1.md` (with its triage) and `plan-lap-2.md`. You run read-only. Write no
file, and launch no other agent or session.

Nothing under `common/` or `codex/` is part of this change. Your adaptation to the readiness
records and to the one review policy is not the subject of this lap. You made it in four
sessions on 2026-11-21: `d8541ee4`, `4435cb29` and `459498e2`, then the fixes `045c8dd8`,
`10389ce5`, `228bcf49`, `c27464b8`, `3e80c3e5` and `f915dd04`. A fresh Claude reviewer read
it in three laps (`docs/supporting/release-1/review/codex-adaptation-lap-1.md` to
`codex-adaptation-lap-3.md`). None of those commits touches a file of this change.

Later commits changed three files of this change, and are not the subject either:

- `claude/AGENTS.md`: `72dd2024` and `d2b3ef92` (the backlog and the release set-up, whose
  own lap comes after this one) changed its layout table, "Commands" and "How changes are
  made". That moved "Verified tool facts" down by seven lines and left its text as it was.
- `docs/KNOWN-ISSUES.md`: `d4612855`, `d04454e3`, `81f87e20`, `dd88180a`, `e2e5fbd8` and
  `cef1396e` added and removed other lines. This change's line is unchanged, at line 112,
  and is no longer the last.
- `docs/supporting/claude-usage-feedback/changes.md`: `7fe2355c`, `7d9b3e15`, `65a1bd64`
  and `d4612855` changed other parts of it. C5 to C7 are unchanged.

Since `73b5c232`, no commit has touched any other file under `claude/` that this change
edits. `73b5c232` also added one bullet to B16's entry in `docs/BACKLOG.md`, for the two
deferred findings.

The release ships these files as they are at `HEAD`. So read this change in its own range
for what it did, and judge it as it stands at `HEAD`. Report later work only where it
breaks something this change must do.

## What the change must do

C5: each phase line of the progress page shows its plan's summary, and the briefs board's
header no longer repeats it. C6: the session and every AMC agent write nothing under
`/tmp`, the scratchpad Claude Code names included, except the designer's Artifact files in
the scratchpad; Claude Code's own files there stay where it puts them; the facts behind it
are recorded in the edition's guide. C7: a new project's `AGENTS.md` asks for brevity, with
a review lap's verdict and blockers as the example.

Decided by the maintainer and not under review: answer A1 (phase summaries only, no brief
summaries, nothing in `common/`), and a shared `/tmp` line for both editions going to group
14 (backlog entry B16) rather than this group.

## The build's own choices

1. The tests are one new class, `SmallItems`, in `claude/tests/test_host_layer.py`. The
   scratch test loops over every file in `claude/agents/`, so an agent added later fails it
   until it carries the line. As built it also asserted that the folder holds exactly the
   five agents; since `73b5c232` it requires those five to exist without fixing the list
   (pre-review finding 4). The template test also asserts the bullet sits before
   `<!-- AMC:END -->`.
2. The verified-facts entry in `claude/AGENTS.md` follows the 2026-11-18 entry, in three
   bullets (the scratchpad, background output, `CLAUDE_CODE_TMPDIR`'s scopes), and names the
   plan as its source.
3. The screenshots showed an older cosmetic problem: a station's label sits a few pixels off
   its neighbours where the text under the stations differs in height. It is outside the
   approved text, so it is listed in `docs/KNOWN-ISSUES.md`, not fixed.

## Verified by the build

- Suites after each step, with `TMPDIR` and the bytecode cache outside the repository:
  common 148 pass; Claude 101 after step 1, 102 after step 2, 103 after step 3; Codex 290
  with the same 58 failing by name as at `4bacae2a` (groups 4 and 5, listed in
  `docs/supporting/launches-and-usage/review/plan-lap-1-triage.md`).
- The page's script run under Node v24 with a stub DOM and a stub `window.claude` db serving
  project-a's real `status` (`0b7a2d74`; its `git status` clean before and after): phases 1 to 4
  print name, stations and summary (395 to 501 characters); phases 5 to 15 have no plan and
  print name and stations only; the board header is "Phase 4 · candle-kernels"; no console
  errors.
- The same page and stub as a local file in Firefox 154 headless at 1080 and 360 px wide:
  the summaries wrap under the stations, nothing overflows, and the board header carries no
  summary. No artifact was published. Both runs were made before `73b5c232` added
  `overflow-wrap: anywhere` to the summary's rule; no record says the page was rendered
  again after it.
- `claude plugin validate claude` passes (the icon and README warnings, as before);
  `plugin details` lists 8 skills and 5 agents.
- At `HEAD`, after your adaptation and the later work, all four suites pass, each as its
  own process with `TMPDIR` outside the repository: common 151, Claude 104, Codex 297 and
  `tools` 31. A read-only sandbox may not let you run them; judge by reading, and say so
  where a finding rests on something you could not run.

## Read

Line numbers are of the files as they are at `HEAD`.

- The plan, in full, and the two diffs above.
- `claude/templates/progress.html` lines 91 to 108 (the line's CSS) and 362 to 413
  (`renderLines`, `renderBoard`).
- `claude/reference/host-claude.md` lines 8 to 29 ("Plugin root", "Scratch"); the five
  files in `claude/agents/`; `common/reference/stage-common.md` lines 60 to 90 (`<check>
  temp`).
- `claude/AGENTS.md` lines 259 to 295 (the entries of 2026-11-18 and 2026-11-19);
  `claude/templates/project-agents.md`.
- `claude/tests/test_host_layer.py` lines 240 to 269.
- `docs/supporting/claude-usage-feedback/changes.md`, C5 to C7; line 112 of
  `docs/KNOWN-ISSUES.md`.
- `AGENTS.md` (root), lines 18 to 42; `common/CHARTER.md` RULE-22, RULE-24, RULE-28 and
  RULE-35.

## Judge

1. Does each step do what the plan says: designs 1 to 6, the tests it lists, and its
   Verification?
2. Does anything break behaviour that worked at `4bacae2a`: the page for a phase without a
   plan, an older snapshot, the board; the designer's `create`, `revise` and `save`; the
   writer's and builder's committed files (a scratch folder left behind, or committed); the
   reviewer bullet's effect in a project's `AGENTS.md`?
3. Do the tests prove what they claim?
4. Are the build's own choices sound?
5. Does anything here need your edition to adapt?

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

## Reply

### Findings

1. **MINOR** — `claude/agents/amc-builder.md:18` — For tests requiring temporary directories outside a Git worktree, this TMPDIR override can cause worker-only failures because the gate does not apply it; common/tests/test_amc_check.py:515 demonstrates the dependency (code inspected, reproduction not rerun). This remains pre-review finding 1, deferred to B16 and MINOR because no affected authorized project run is evidenced; the writer has the same exposure. **Fix:** In B16, specify a consistent temporary-directory policy for worker and gate commands that accommodates tests requiring a location outside a Git worktree.
2. **MINOR** — `claude/reference/host-claude.md:22` — When project checks use the default /tmp, the session's blanket prohibition lacks instructions for redirecting their temporary files: stage-common.md:133–134 and stages/merge.md:60 run checks without specifying TMPDIR. This remains pre-review finding 2, deferred to B16 and MINOR as an instructional gap without an observed regression; command behavior was not exercised in this read-only lap. **Fix:** In B16, add an explicit session TMPDIR instruction for project commands, consistent with the worker policy.

**Verdict:** ready

## Open findings

1. **L1-1** **MINOR** — `claude/agents/amc-builder.md:18` — For tests requiring temporary directories outside a Git worktree, this TMPDIR override can cause worker-only failures because the gate does not apply it; common/tests/test_amc_check.py:515 demonstrates the dependency (code inspected, reproduction not rerun). This remains pre-review finding 1, deferred to B16 and MINOR because no affected authorized project run is evidenced; the writer has the same exposure. **Fix:** In B16, specify a consistent temporary-directory policy for worker and gate commands that accommodates tests requiring a location outside a Git worktree.
2. **L1-2** **MINOR** — `claude/reference/host-claude.md:22` — When project checks use the default /tmp, the session's blanket prohibition lacks instructions for redirecting their temporary files: stage-common.md:133–134 and stages/merge.md:60 run checks without specifying TMPDIR. This remains pre-review finding 2, deferred to B16 and MINOR as an instructional gap without an observed regression; command behavior was not exercised in this read-only lap. **Fix:** In B16, add an explicit session TMPDIR instruction for project commands, consistent with the worker policy.
