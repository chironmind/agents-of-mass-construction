---
type: review
summary: Implementation lap 1 of the backlog and the release set-up (B1, B2), the first lap on the change - ready, with 2 MINOR findings and no BLOCKING one. L1-1 - backlog entry B24 declares the class Lifecycle, which does not key its methods, so overlaps misses what it shares with B21 and B22. L1-2 - the build record gives 27 tools tests where the committed suite has 28. The script, the section keys on the Codex edition's files, the migration, the guides and the B1, B6 and B11 settlement were found sound.
lap: 1
verdict: ready
reviewer: codex
codex_session: 01a1ff3f-b97a-7081-8149-350ae3f48f88
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 54985d0c41c00e6e39f60381264ac7eb3aadc2e4
---

# Codex lap 1

## Prompt

# Review request: implementation lap 1

You are the independent reviewer (RULE-3, RULE-25) of the change built from
`docs/supporting/backlog/plan.md` (B1, B2), steps 0 to 3, in this repository. The change is:

- `384073ff` (step 0): the plan's records
- `7b243764` (step 1), `d4612855` (step 2) and `72dd2024` (step 3): the build
- `ae89e129`: step 3's record. It set B1 and B2 to `built` and held this request as first
  written
- `d2b3ef92`: ten fixes from a Claude pre-review on 2026-11-20
  (`implementation-lap-1-claude-prereview.md`: ready, 10 MINOR, all fixed)
- `516f950c`: one fix of 2026-11-21, in records only. Since `d2b3ef92` B1 declares
  `claude/AGENTS.md` whole, which paired it in `overlaps` with B6 and B11. They did not name
  each other, so `overlaps` exited 1. B1's plan and summary and B6's and B11's entries now
  name each other.

```
git show --stat 384073ff 7b243764 d4612855 72dd2024 ae89e129 d2b3ef92 516f950c
```

This is lap 1 of the implementation: review the complete scoped change. The plan's own
review lap 1 ran with a fresh Claude reviewer while your week was at 98% (`plan-lap-1.md`
beside this file). You run read-only. Write no file, and launch no other agent or session.

This lap is step 3d of release 1 (`docs/supporting/release-1/plan.md`), the last of your
four laps before the release gate. The other three were ready: group 4's lap 4, and lap 1
of groups 11 and 15.

Not the subject of this lap:

- **Your adaptation** to the readiness records and to the one review policy. You made it in
  four sessions on 2026-11-21: `d8541ee4`, `4435cb29` and `459498e2`, then the fixes
  `045c8dd8`, `10389ce5`, `228bcf49`, `c27464b8`, `3e80c3e5` and `f915dd04`. A fresh Claude
  reviewer read it in three laps (`docs/supporting/release-1/review/codex-adaptation-lap-1.md`
  to `codex-adaptation-lap-3.md`). None of those commits touches a file of this change.
  `459498e2` did what this change's handover asked in its section 3, points 2 and 3.
- **The release runbook.** `e74de494` wrote the gate and the release steps from design 5
  and the plan's step 4. `ccffab4b` moved them into `docs/supporting/release-1/plan.md`,
  which the maintainer approved on 2026-11-21 as the release's one runbook; `3813ef67` and
  `f930dafc` added its rule 7. It is being followed now. Read its "The gate" and "The
  release steps" as context for point 4 under "Judge", and report a problem there only
  where your edition cannot follow it.
- **Later commits on two files of this change:**
  - `docs/BACKLOG.md`: `d04454e3`, `81f87e20`, `dd88180a`, `e2e5fbd8`, `6c545a64`,
    `cee94b8d` and `7b2b7bc4` updated the entries B3, B4, B5, B6 and B16 as release 1's
    steps 2 to 3c went. B3 and B4 now declare the `codex/` sections your adaptation
    touched, in place of whole files, and B3, B5 and B6 each record their lap. The head and
    every other entry are as `d2b3ef92` left them, apart from the two lines `516f950c`
    added to B6 and B11.
  - `docs/KNOWN-ISSUES.md`: `d04454e3`, `81f87e20`, `dd88180a`, `e2e5fbd8` and `cef1396e`
    added and removed other lines. This change's three lines (B7, B37, B38) are unchanged,
    at lines 114, 116 and 118.

Since `d2b3ef92`, no commit has touched `tools/`, `docs/templates/`, `AGENTS.md`,
`CLAUDE.md`, `claude/AGENTS.md`, either PROPOSALS file, or the pointer lines `d4612855`
added to `changes.md`, `findings.md` and `pass-3.md`. Under `docs/supporting/backlog/`, only
`516f950c` has changed a file of this change (`plan.md` and `summary.md`).

The release ships these files as they are at `HEAD`. So read this change in its own commits
for what it did, and judge it as it stands at `HEAD`. Report later work only where it breaks
something this change must do.

## What the change must do

The plan's design 1 to 7 (`plan.md` → "Design"), as triaged after plan lap 1, and its
"Build record". No plugin behaviour changes. No commit of this change edited `codex/`.

## Verified by the build, and at `HEAD`

- At the build (`72dd2024`): common 148, Claude 103 and `tools` 27, all passing. Your suite
  failed the same 58 tests by id as before the change, all of them waiting on your
  adaptation.
- At release 1's baseline (`e74de494`, after `d2b3ef92`): common 150, Claude 104 and
  `tools` 31, all passing, and the same 58. They are listed in
  `docs/supporting/release-1/plan.md` → "Codex's failing tests at step 0 (58)".
- Your adaptation has since emptied that set. At `HEAD` all four suites pass, each as its
  own process with `TMPDIR` outside the repository: common 151, Claude 104, Codex 297 and
  `tools` 31.
- At `HEAD`:
  - `check`: 57 entries, 0 errors.
  - `overlaps` exits 0: 11 planned pairs, each naming the other.
  - `commits B1` to `B6`: every touched section declared.
  - `drift B1` and `drift B2`: no declared section changed after approval.
- A read-only sandbox may not let you run the suites, and it may refuse the script's `git`
  calls. Judge by reading then, and say so where a finding rests on something you could not
  run.

## Read

- The `git show --stat` above. Then the diffs of `7b243764`, `72dd2024`, `d2b3ef92` and
  `516f950c` in full, and of `d4612855` all but `docs/BACKLOG.md`'s entries.
- `docs/supporting/backlog/plan.md`: "Design", "Shared with (this plan)" and "Build record".
- `tools/backlog.py` and `tools/test_backlog.py` in full. Both are at `HEAD` as `d2b3ef92`
  left them.
- `docs/BACKLOG.md`: its head and the entries B1 to B7, B18 and B37 to B40. Sample others
  as you choose against `migration.md` and `amc-notes-triage.md`.
- `AGENTS.md` → "Areas and who edits them", "How changes are made" (with its "Branches and
  releases"), "Commands" and "Backlog".
- `docs/supporting/backlog/codex-handover.md`: what is asked of your edition. Of its
  section 3, you did points 2 and 3 in `459498e2`, point 1 is the release runbook's step 6,
  and point 4 is this lap.

You may run, read-only:
- `python3 tools/backlog.py check`, `list`, `overlaps`, `commits B1` to `B6`, `drift` and
  `touched <revision>`
- `python3 -m unittest discover -s tools`, with `TMPDIR` outside `/tmp` and outside this
  repo, where the sandbox lets you

## Judge

1. **The script against design 2.** Do `check`, `overlaps`, `commits`, `drift` and `touched`
   do what the design says?
   - section keys, including `ast` spans, title headings, charter bullets and both glossary forms
   - merges left out, renames counted on both paths
   - a shared commit checked against both entries' touches
   - `drift` leaving out tests and `docs/KNOWN-ISSUES.md`
   - the pre-review's fixes: a `(new)` section counting as declared once built,
     `drift --since <rev>`, and a merge given as a single revision refused

   Do the tests cover each? Is there a false alarm or a gap that would make it ignored?
2. **Section keys on your edition's files.** Run `touched` on commits of your adaptation,
   for example `d8541ee4` and `045c8dd8`. Do your scripts and procedures key sensibly? B3
   and B4 have declared those sections since `d04454e3`.
3. **The backlog.** Is any open item from the listed sources missing or misstated? Is any
   quote not the maintainer's own words? Are any touches wrong for your edition's work? Is
   the settlement of `516f950c` sound under `AGENTS.md` → "Overlapping entries": B1 shares
   a file with B6 and B11 only because it declares that file whole, and its commits never
   changed their section, "Verified tool facts"?
4. **The guides.** Can your edition follow `AGENTS.md` → "Backlog" and "Branches and
   releases" as written? Your package build and reinstall at each release is in your
   handover.
5. **Scope.** Is it true that no plugin behaviour changed? Do the two PROPOSALS pointers
   keep the frontmatter the common suite checks? Does anything in this change account for
   a test of your suite failing, among the 58 then or at `HEAD`?

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when evidenced impact prevents this change from working as
planned or the next authorized step from proceeding, violates an essential release
constraint, or is an unintended regression of previously working required behaviour.
Other findings are MINOR. The orchestrator decides by context whether to fix each one or
record it in the known issues list, and asks the maintainer when it cannot decide.

Report at most 10 findings, most important first, each with its file, its line (null if
none) and one concrete remedy in `fix`. In `problem`, state the workflow or requirement,
the trigger, the impact, the evidence and the reason for the severity. Label anything you
could not check.

## Reply

This is lap 1: `resolved` is an empty list. Verdict: "ready", "ready with edits" or "not
ready". Use "ready" when no blocking edit is required, even with MINOR findings. The reply
must match the JSON schema you were given.

## Reply

### Findings

1. **MINOR** — `docs/BACKLOG.md:872` — B24 declares Lifecycle, but method bodies have separate keys: read-only checks confirm this declaration excludes Lifecycle._committed and Lifecycle._next_id, which S32 changes and B21/B22 also declare, so overlaps misses those shared sections. This is MINOR because B24 is unplanned Later work and does not block the release. **Fix:** Declare the affected Lifecycle methods explicitly using S32's locations, then rerun check and overlaps.
2. **MINOR** — `docs/supporting/backlog/plan.md:435` — The build record reports 27 tools tests here and at line 488, while read-only inspection finds 28 test methods at both 7b243764 and 72dd2024; d2b3ef92 adds three to reach 31. This historical evidence discrepancy remains despite pre-review finding 9 being marked fixed, but is MINOR because it does not affect release behavior; the historical suites were not rerun. **Fix:** Reconcile the recorded run with the committed 28-test suite and correct both counts, documenting any test omitted from the reported 27-test run.

**Verdict:** ready

## Open findings

1. **L1-1** **MINOR** — `docs/BACKLOG.md:872` — B24 declares Lifecycle, but method bodies have separate keys: read-only checks confirm this declaration excludes Lifecycle._committed and Lifecycle._next_id, which S32 changes and B21/B22 also declare, so overlaps misses those shared sections. This is MINOR because B24 is unplanned Later work and does not block the release. **Fix:** Declare the affected Lifecycle methods explicitly using S32's locations, then rerun check and overlaps.
2. **L1-2** **MINOR** — `docs/supporting/backlog/plan.md:435` — The build record reports 27 tools tests here and at line 488, while read-only inspection finds 28 test methods at both 7b243764 and 72dd2024; d2b3ef92 adds three to reach 31. This historical evidence discrepancy remains despite pre-review finding 9 being marked fixed, but is MINOR because it does not affect release behavior; the historical suites were not rerun. **Fix:** Reconcile the recorded run with the committed 28-test suite and correct both counts, documenting any test omitted from the reported 27-test run.
