---
type: review
summary: Implementation lap 1 of B8, the switch that lets AMC build AMC, the first lap on the change - ready, with no finding. The seven commits of the change (the guides' branch lines, RULE-25's new wording, tools/backlog.py show, the three guides, the size check's line, B7's known-issues line, the handover note) and its two record commits, read at a9e59ac4. Nothing for the Codex edition to adapt before release 2.
lap: 1
verdict: ready
reviewer: codex
codex_session: 01a20189-97ff-7d11-8a9e-0dac33814d2b
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: a9e59ac41f8c4450d128b770e0c3f8ddaf9d3d7a
---

# Codex lap 1

## Prompt

# Review request: implementation lap 1

You are the independent reviewer (RULE-3, RULE-25) of the change built from
`docs/supporting/amc-builds-amc/plan.md`, steps 2 and 3, in this repository. The change is
seven commits on `main`:

- `7a3a9487` (step 2): the guides' branch lines, in `AGENTS.md` and `claude/AGENTS.md`
- `8fd4f786`: RULE-25's new wording, in `common/CHARTER.md`
- `c639103d`: `tools/backlog.py show B<n>` and its tests
- `e79f2840`: the three guides (`AGENTS.md`, `claude/AGENTS.md`, `CLAUDE.md`)
- `dadefe7a`: the size check's line, in `common/reference/stage-common.md`
- `af5cc83b`: B7's line out of `docs/KNOWN-ISSUES.md`, with B7's entry in the backlog
- `dac09274`: the handover note to you, `docs/supporting/amc-builds-amc/codex-handover.md`

Two more commits hold its records: `c4b437cc` (step 2's "Progress", and B2's line in
`docs/BACKLOG.md`) and `4021c4a0` (step 3's "Progress", and B8's entry: `built`, its
commits and two more touches).

```
git show 7a3a9487 8fd4f786 c639103d e79f2840 dadefe7a af5cc83b dac09274
git show c4b437cc 4021c4a0 -- docs/BACKLOG.md
```

This is lap 1 of the implementation: review the complete scoped change. Your four plan
laps are `docs/supporting/amc-builds-amc/review/plan-lap-1.md` to `plan-lap-4.md`, with
their triages beside them; the fourth was ready. You run read-only. Write no file, and
launch no other agent or session.

Nothing under `codex/` is part of this change. The nine commits above are everything on
`main` since the plan's approval (`2da06def`), apart from the commit that holds this
request, which touches no file of the change. So the files are at `HEAD` as this change
left them.

Step 2 also changed branches, outside any commit. `main` is the work line and this
checkout is on it. `release` is the release, on GitHub at `f3059783` (release 1), and
`~/Projects/amc-release` follows it. `dev` is deleted here and on GitHub. `origin/main` is
at `7a3a9487`: the later commits are not pushed. The plan's "Progress" (lines 777 to 810)
records each command and its check. A read-only sandbox may not reach GitHub; judge that
part from the local refs and the record, and say so.

Not built yet, and not under review: release 2 (design 11) and the hand-off of the first
deliverable (design 12). Report them only where this change would make one of them fail.

## What the change must do

Let AMC be built with its own process, starting with the Claude edition. By the plan's
designs (line numbers are of the plan at `HEAD`):

- **Design 2** (from line 244): RULE-25 reads as the maintainer approved it, word for
  word, committed alone. No other rule, addendum or glossary row changes.
- **Design 3** (from line 272): the branch names, as above.
- **Designs 4 and 5** (lines 304 to 415): `AGENTS.md` → "How changes are made" and
  "Branches and releases" are the plan's block; the records bullet of "Areas and who edits
  them" is reworded; "Backlog" gains "An entry as a deliverable" and the `done` line names
  `main`; "Commands" gains `show`.
- **Design 6** (from line 417): `claude/AGENTS.md` → "How changes are made" and the
  release line of "Commands".
- **Design 7** (from line 446): three bullets of `CLAUDE.md`.
- **Design 8** (from line 465): `show B<n>` prints one entry exactly as it stands in the
  file and exits 2 with one line for an unknown id; the test class `Show`.
- **Design 9** (from line 475): B7's known-issues line is removed in the commit that moves
  B7 from Known gap to Next, so `tools/backlog.py check` passes at every commit.
- **Design 10** (from line 483): the handover note says what the design lists, and nothing
  under `codex/` is edited.
- **Design 13** (from line 576): a document round runs `<check> caps <deliverable-root>`
  where it ran `<check> caps docs`. The script is unchanged.
- **Design 1** (from line 180): B2's and B7's "What is known" lines.

Decided by the maintainer and not under review (the plan's "The interview, word for
word", and "Progress" lines 815 to 820):

- RULE-25's wording, approved as written on 2026-11-22.
- Release 1 is the line; the names are swapped in this repository, with no base-branch
  setting in the process; the switch is built by hand and features are built with AMC;
  the Claude edition switches first and yours after one deliverable (B59).
- One plan per vendor for now, the maintainer managing the drift between the editions,
  until a brief can be built by the other vendor (B61).
- The size check is fixed in the process, and the 36 old plans stay as they are.
- An improvement to how this repository works gets a backlog entry for the process (B60).

Your plan lap 4's one finding (where records go: `codex/AGENTS.md` line 18 and RULE-37's
sentence) keeps its standing disposition: the first is yours to change, named in the
handover note's section 6, and the second waits for the charter sitting (B17). Do not
report it again unless that disposition is wrong.

## The build's own choices

1. `<date>` in the guides is 2026-11-22, the day the maintainer approved RULE-25's
   wording.
2. "An entry as a deliverable" sits after the whole "Entries" list and before "Overlapping
   entries" (`AGENTS.md` lines 186 to 198). The plan says "after Statuses"; placed directly
   after that bullet it would have taken the list's last bullet, the section keys, with it.
3. Two lines of design 4's "By hand, outside a run" bullet were rewrapped; no word
   changed. The other guide texts were taken from the plan's blocks by script.
4. At step 2, `claude/AGENTS.md`'s branch sentence was written in design 6's words, ahead
   of step 3, because it was the one other live line that named `dev`.
5. `cmd_show` finds entry headings with `without_fences`, as the tool's own parsing does,
   so a heading inside a code fence does not end an entry. The last entry is printed as
   the file ends, with no newline added. An unknown id prints `<id>: no such entry`.
6. The handover note has one section beyond design 10's list: section 8, "Also new in the
   shared areas".
7. `commits B8` named two undeclared touches, both `(module)`: the docstring's usage list
   and the section comment in `tools/backlog.py`, and the blank lines before the new class
   in `tools/test_backlog.py`. Both were added to B8's touches.
8. Left as found, outside design 3: the release checkout keeps its own unused local `main`
   branch at `f3059783`, and an `origin/dev` ref from an earlier fetch.

## Verified by the build

- The four suites passed on the tree that became `dac09274`, each as its own process with
  `TMPDIR` outside the repository: common 151 tests, Claude 104, Codex 297, tools 33 (31
  and the two new). `claude plugin validate claude` passed, with the directory warnings the
  guide expects. Since then only `docs/BACKLOG.md`, the plan and this request have
  changed. A read-only sandbox may not let you run the suites; judge by reading, and say
  so where a finding rests on something you could not run.
- `git grep 'caps docs' -- common claude` finds nothing.
- Today, before this request: `tools/backlog.py check` gives 61 entries and 0 errors;
  `commits B8` says every touched section is declared; `drift B8` says no declared section
  changed after approval.
- At step 2: `git ls-remote origin main release dev` showed `main` at `7a3a9487`, `release`
  at `f3059783` and no `dev`; the release checkout showed `## release...origin/release` at
  `f3059783`; the tag `release-2026-11-21` is on `f3059783`.

## Read

Line numbers are of the files as they are at `HEAD`.

- The plan: "Design" (lines 178 to 593), "Shared with", "Steps", "Verification", and
  "Progress" from line 762 (steps 2 and 3).
- `common/CHARTER.md` lines 301 to 314 (RULE-25, RULE-37).
- `AGENTS.md`, whole (230 lines).
- `claude/AGENTS.md` lines 41 to 91 ("Commands", "How changes are made"); `CLAUDE.md`,
  whole.
- `common/reference/stage-common.md` lines 112 to 135 ("Pre-review gate"), with whatever
  defines `<deliverable-root>` for each stage that runs a document round;
  `common/scripts/amc_check.py` lines 333 to 343 (`cmd_caps`).
- `tools/backlog.py` lines 1 to 12, 459 to 473 (`cmd_show`) and 667 to 708 (`main`);
  `tools/test_backlog.py` lines 414 to 430 (`Show`).
- `docs/BACKLOG.md`: B2 (from line 58), B7 (from line 283), B8 (from line 308).
  `docs/KNOWN-ISSUES.md`, for the line that is gone.
- `docs/supporting/amc-builds-amc/codex-handover.md`, whole, against your own edition:
  `codex/AGENTS.md`, `codex/README.md` and what your package takes from `common/`.

## Judge

1. **Each design.** Does each text do what its design says: the plan's blocks word for
   word where it gives one, and nothing changed that the plan leaves alone?
2. **True at `HEAD`.** Do the charter, the three guides and the handover note agree with
   each other and with what the process's procedures do: what intake takes as its
   argument, where a deliverable's records go, the `status` command line, the `checks`,
   the Codex suite before the merge question, hand commits on `main` only while no phase
   branch is open?
3. **The size check.** Is `<deliverable-root>` known at every point where a document round
   runs `<check> caps <deliverable-root>`, in both editions, the spec stage's draft
   included? Does any document with a cap that a round changes sit outside that folder, so
   that its size is no longer checked?
4. **`show`.** Does it print an entry exactly, and do the two tests prove what they claim?
5. **Regressions.** Does anything that worked at `2da06def` no longer work: the backlog
   tool's other commands, the document gate in a project begun before deliverables were
   numbered, your edition's suite or package?
6. **Your edition.** Is every statement of the handover note true from your side, and is
   anything missing that your edition must adapt to before release 2? Report it as a
   finding.
7. **The next steps.** Would anything in this change make release 2 (design 11) or the
   first deliverable's intake (design 12) fail?
8. **The build's own choices.** Are they sound?

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when evidenced impact prevents this change from working as
planned or the next authorized step from proceeding, violates an essential release
constraint, or is an unintended regression of previously working required behaviour.
Other defects and defensive improvements are MINOR: they do not hold the verdict back,
and the orchestrator decides each by context, fixed or recorded for later. A defensive
safeguard against credible serious harm can still block. That the two editions may drift
under the workaround is the maintainer's recorded decision, not a finding.

Report at most 10 findings, most important first, each with its file, its line (null if
none) and one concrete remedy in `fix`. In `problem`, state the workflow or requirement,
the trigger, the impact, the evidence and the reason for the severity. Label anything you
could not check. The orchestrator records the final disposition.

## Reply

Verdict: "ready", "ready with edits" or "not ready". Use "ready" when no blocking edit is
required, even with MINOR findings open. This is lap 1: `resolved` is an empty list. The
reply must match the JSON schema you were given.

## Reply

### Findings

None.

**Verdict:** ready

## Open findings

None.
