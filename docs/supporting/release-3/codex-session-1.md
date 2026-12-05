---
type: supporting
summary: The prompt for Codex's first session of release 3 (plan.md, step 1) - delete the takeover entry from the Codex charter addendum at the maintainer's word (B62), check every line the addendum keeps against what phase 5 removed, and say with evidence whether the branch fix/codex-review-approval-handoff belongs in release 3; no review by Codex, by the maintainer's decision; then a handback note on main and stop. The maintainer starts this session.
---

# Codex's session for release 3: the charter entry, and your branch

You are Codex, working in `~/Projects/amc` on the branch `main`, the work line. The release
3 cleanup (`docs/deliverables/d0001-release-3-cleanup/`) has merged, all eight phases.
Nothing has been pushed since release 2, and `~/Projects/amc-release` is still release 2.

This is step 1 of `docs/supporting/release-3/plan.md`. Read `AGENTS.md`, your guide
(`codex/AGENTS.md`), then that plan's "Rules for every step" and "Step 1". While you work,
no Claude session edits this repository. When you stop, Claude checks what you did (step 2).

Where this prompt and `plan.md` differ, this prompt holds. `plan.md` is Claude's record: do
not edit it. Your record of this step is the handback.

## Why

The guide's three conditions for `main` to reach `release` hold (`AGENTS.md` → "Branches
and releases"). The release still waits for one backlog entry: B62, "Codex's charter still
describes the host takeover" (`docs/BACKLOG.md`). Its priority is Now, which the guide
defines as needed for the next release (`AGENTS.md` → "Backlog"). Read on 2026-11-30 at
`571c5d15`:

- `codex/CHARTER.md`, lines 70-73, the entry that begins `- **RULE-31** Takeover is explicit
  at a saved boundary` and ends `the run lock remains project-wide.`
- The common rule of that number is now "One command runs a phase" (`common/CHARTER.md`).
  It says nothing of takeover, and it already states the project-wide run lock.
- `git grep -n -i "takeover\|host transfer" -- codex` finds only those charter lines. Your
  phase 5 handback says the same (`docs/supporting/codex-d0001-phase-5/handback.md`,
  "Unsettled").
- `codex/tests/test_host_layer.py` checks only that each rule the addendum names exists in
  the common charter. The addendum still names that rule at line 28.

The addendum says "Only the maintainer changes this addendum". The maintainer decided on
2026-11-30 (`plan.md` → "The interview, word for word"):

- batch 1: "Delete it, Codex applies"
- batch 3: you check "Every kept line" of the addendum
- batch 3: "My check only". You run no review of this change. Claude checks the diff and
  the suites in step 2. It is the maintainer's exception to your guide's rule that your
  changes are reviewed, for a deletion of the maintainer's own text.

## Scope

Three things, in this order.

1. **Delete the takeover entry** from `codex/CHARTER.md`: the four lines above, whole.
   Nothing replaces it.
2. **Check every line the addendum keeps** against what phase 5 removed (the host
   takeover, the deliverable pin, its guards, the index hash; B62 → "What is still
   missing"). Two places to start from: lines 43-44, "Each stage or wave and its handoff
   retain the pinned deliverable identity", and line 67, "the host uses its guarded Git
   operations and dirty inventory". `codex/scripts/amc_run.py:631` still writes "Pinned
   deliverable and paths", so a line may well be current: say which it is, with the file
   and line.
   - A line that is current stays as it is.
   - For a line that is stale, ask the maintainer in this session, with the line as it
     reads and your proposed wording. Apply only what they answer. It is their text.
3. **Answer on your branch.** `fix/codex-review-approval-handoff` holds two commits of
   2026-11-29 that are not on `main` (`036ddead`, `8e73fe94`; 9 files; its
   `docs/supporting/review-transfer-handoff/verification.md` says it is based on release
   2's commit). `main` has 23 commits in `codex/` since release 2. The maintainer asked for
   your answer before deciding whether release 3 includes it. Say, with evidence:
   - whether what it repairs is still wrong on `main` (the file and line, or a test)
   - whether you need it in release 3, and what a project loses if it waits
   - what putting it in would take: your own plan and review, and the conflicts you expect
   - your recommendation, in one line

   Change nothing for this part: no merge, no rebase, no cherry-pick, and no change to the
   branch.

## Not in scope

- No review of this change by you or by a reviewer you launch (the maintainer's decision
  above).
- No other change under `codex/`, and none to `common/`, `claude/`, `tools/`,
  `docs/BACKLOG.md`, `docs/KNOWN-ISSUES.md` or `docs/supporting/release-3/plan.md`. Claude
  removes B62 from the backlog in step 2. A fault you find in your edition goes in the
  handback and becomes a backlog entry.
- No package build and no reinstall. Your package is built from the release, in a session
  after it (the plan's step 5).
- Nothing in `~/Projects/amc-release`, and nothing runs in project-p.
- Push nothing.

## Done when

- `git status --porcelain` was empty at the start, and `git rev-parse HEAD` is recorded as
  `<start>`.
- `git branch --show-current` prints `main`: your commits are on `main`, not on a branch of
  their own.
- `git grep -n -i "takeover\|host transfer" -- codex` finds nothing.
- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests` passes, with
  `TMPDIR` under `~/Projects/amc-probes/<dir>` (outside `/tmp` and outside this repository),
  removed after.
- `git diff --stat <start>..HEAD` names only `codex/CHARTER.md` and
  `docs/supporting/release-3/codex-handback-1.md`.
- `git rev-parse fix/codex-review-approval-handoff` still prints
  `8e73fe94d48c78479a987b151fc9763171368c26`.
- `git ls-remote origin refs/heads/main` still shows
  `28194b4887777894cd158ce361815d849d32798b`. If your session cannot reach GitHub, say so
  in the handback: Claude runs the same check in step 2.
- `python3 tools/backlog.py check` passes, and `git status --porcelain` is empty.

Stop and say so in the handback if one of these cannot be met. Do not work around it.

## Handback

Write `docs/supporting/release-3/codex-handback-1.md` (`type: supporting`) with:
- `<start>`, and each commit you made
- the deleted lines, as they read
- each kept line you checked: the line, `current` or `stale`, and the evidence (file and
  line); for a stale one, your question to the maintainer and their answer word for word,
  and what you applied
- your answer on the branch, in the four parts of scope 3
- the suite's result line ("Ran N tests", and OK or the failures)
- the output of each "Done when" command
- anything you did not do, and why, and any fault you found

Commit on `main` with a `Backlog: B62` line. Commits are signed automatically. Push
nothing. Then stop.
