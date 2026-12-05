---
type: supporting
summary: The orchestrator's triage of Codex's implementation lap 1 for B8 (AMC builds AMC, the switch) - ready, with no finding, so nothing was fixed and nothing deferred; what the reviewer said it checked and what it did not run, one check the session added (this repository's first deliverable gets a numbered folder), how the lap ran and its usage. In prose, with no machine block. No further lap.
---

# Implementation lap 1: triage

One triage pass by the orchestrator (RULE-11, RULE-12, RULE-36), 2026-11-22, of
[implementation-lap-1.md](implementation-lap-1.md). The raw verdict is **ready**. It was
the first lap on the change: the seven commits `7a3a9487`, `8fd4f786`, `c639103d`,
`e79f2840`, `dadefe7a`, `af5cc83b` and `dac09274`, with the two record commits `c4b437cc`
and `4021c4a0`, read at `a9e59ac4`.

## The findings

There are none: `findings` is an empty list, and `resolved` is empty because this is lap 1.
Nothing was fixed, nothing goes to `docs/KNOWN-ISSUES.md` or to a backlog entry, and no
further lap is needed.

Plan lap 4's one minor finding (where records go: `codex/AGENTS.md` line 18 and RULE-37's
sentence) was not reported again. Its disposition stands: the first is Codex's to change,
named in the handover note's section 6, and the second is in B17.

## What the reviewer said it checked

The session's four progress messages are quoted here because the lap's event file is
deleted once recorded:

1. "I’ll compare the scoped commits with the approved plan, then trace the size-check
   context and Codex handover against the current code. I’ll keep the review read-only and
   use local refs and the recorded checks for the remote branch changes."
2. "The scoped diff matches the plan’s listed files, and RULE-25 was committed on its own.
   I’m now checking the document-root resolution and the `show` command’s exact output;
   these are the two behavior changes that could affect existing projects."
3. "The plan blocks match, and the backlog check, touch audit and drift check pass. Both
   editions resolve `<deliverable-root>` before document gates; all five capped document
   types remain inside that root, and legacy projects still use `docs`. Local refs and the
   release checkout agree with the branch-change record; I have not queried GitHub or rerun
   the filesystem-writing suites."
4. "`show` reproduced all 61 current entries byte for byte. Both new test bodies passed
   with in-memory fixtures, and separate checks confirmed EOF preservation. The Codex
   package includes both changed shared files and has a new hash, as the handover states.
   Full-suite and plugin-validation results remain the build’s recorded evidence; I did not
   rerun them during this read-only review."

The session ran 24 commands. The working tree and the release checkout were clean after
it. What the commands show, beyond reading the files the request lists:

- **The plan's blocks.** One script compared the built texts with the plan: RULE-25 and the
  blocks of designs 6 and 7 match exactly, and those of designs 4 and 5 match when
  whitespace is ignored (the build's choice 3, the rewrapped lines). The same script found
  no change under `codex/`, in either addendum or in either glossary since `2da06def`,
  that `8fd4f786` touches `common/CHARTER.md` alone, and that the tag `release-2026-11-21`
  is on `f3059783`.
- **The backlog.** `check` (61 entries, 0 errors), `commits B8` (every touched section is
  declared) and `drift B8` (no declared section changed after approval).
- **The process on this repository.** The working copy's `context`, and the release's
  `status` run here: no start blockers.
- **`show`.** The command's output for each of the 61 entries equals the bytes of
  `docs/BACKLOG.md` between that entry's heading and the next. Both `Show` tests passed
  with their file fixture replaced by memory, and the last entry printed as the file ends
  with no, one and two closing newlines. A first attempt at that probe exited 1 on its own
  fixture, which had not replaced `Path.exists`; the second passed.
- **Codex's package.** Its inputs are 97 files. Against release 1, only
  `common/CHARTER.md` and `common/reference/stage-common.md` differ, so the package's hash
  changes, as the handover note's section 9 says. Codex's marketplace source is still the
  release checkout.
- **Branches.** Local refs, the release checkout's branch and
  `git merge-base --is-ancestor origin/release main`.

Three commands exited 2: each ended in a search that named a path that does not exist
(`codex/scripts/build_package.py`, `codex/tests/test_package.py`, and one whose error text
the command itself discarded). What came before the search in each was printed and read.

Not run by the reviewer, by its own words: the four suites, `claude plugin validate
claude`, and any query of GitHub. The first two are run by this step, below; the third
rests on step 2's record.

## Checked by the session, beyond the reply

Design 13's proof is the first deliverable's document gate, and it holds only if that
deliverable gets a numbered folder: in a project whose deliverable root is `docs`, the size
check would still read all of `docs/`. Read on 2026-11-22:

- `common/scripts/amc_context.py`, `start` (from line 292): a project is empty when it has
  no deliverable index, no `docs/spec.md` and no `docs/supporting/intake.md`. It is refused
  as "Incomplete legacy records" when it has `docs/risks.md`, files under `docs/design/`,
  a `docs/phase-<N>/` folder or anything under `docs/supporting/reviews/`.
- This repository has none of those, and no `amc.json`. So `/amc:intake` starts `d0001` as a
  numbered deliverable under `docs/deliverables/d0001-<slug>/`, and the gate's size check
  reads that folder.
- The release runs the same code: between `origin/release` and `HEAD` nothing under
  `common/scripts/` differs.

## How the lap ran

The lap ran with the line in `claude/reference/host-claude.md` → "Review lap", from the
repository root. The prompt was `implementation-lap-1-request.md` without its frontmatter,
as committed at `a9e59ac4`, and the working tree was clean. Then
`<check> codex-meta --session 01a20189-97ff-7d11-8a9e-0dac33814d2b` and `<check> review`
with `--lap 1 --reviewed a9e59ac4`.

- **Model:** the session records `gpt-6-astra`, `xhigh` and a context window of 475,000,
  with Codex CLI 0.167.2.
- **Time:** 3 min 10 s, from 04:35 UTC on 2026-11-22.
- **Tokens:** 1,270,019. That is 1,263,675 input, of which 1,139,712 cached, and 6,344
  output.
- **The usage gate:** `ok` before the lap. Codex's weekly reading in the lap's own session
  file was 7% at its start and 8% at its end; it resets on 2026-11-28 at 12:53 UTC.

## After the lap

- **Suites**, each as its own process with `TMPDIR` under
  `~/Projects/amc-probes/amc-builds-amc/`, with these records in the working tree: common
  151 tests, Claude 104, Codex 297 and `tools` 33, all passing. `claude plugin validate
  claude` passes, with the directory warnings the guide expects (README, LICENSE, icon).
- **Backlog:** B8 goes from `built` to `done`: reviewed ready, and on `main`. Its `Commits`
  and touches are unchanged, because nothing was fixed. `drift B8` was read before the
  change, since it reads only approved and built entries: no declared section changed
  after approval. After it, `check` gives 61 entries and 0 errors, and `commits B8` finds
  every touched section declared.
