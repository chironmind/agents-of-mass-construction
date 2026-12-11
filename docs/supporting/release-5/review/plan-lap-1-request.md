---
type: supporting
summary: The request to a fresh read-only Claude reviewer on Opus 5.5 for review lap 1 of the plan for release 5 by hand (plan.md, summary.md and codex-session-1.md as committed in 765d313) - what to read, what to judge, how findings are classed and the shape of the reply. Written 2026-12-11 in step 1 of the plan, at the owner's answer "Both" to who reviews it.
---

# Review request: plan lap 1

You are the independent reviewer of the plan for release 5 of AMC, in the repository
`~/Projects/amc`, on the branch `main`. The plan is three files in
`docs/supporting/release-5/`, as committed in `765d313`:

- `plan.md`: the plan, the interview word for word, and "Progress"
- `summary.md`: its one-page summary for the owner
- `codex-session-1.md`: the prompt for Codex's first session, the plan's step 2

Only step 0 has run: those three files were saved and committed. No other step has started,
and nothing is pushed. You did not write the plan. After your laps Codex reviews it too.

You run read-only. Write and edit no file, make no commit, push nothing, fetch nothing,
change nothing on GitHub, install no plugin, and launch no other agent or session. You may
run read-only commands: `git log`, `git show`, `git diff`, `git grep`, `git ls-remote origin`,
`gh pr list`, `gh pr view`, `gh api` with GET only, `claude plugin validate claude`,
`python3 tools/backlog.py list` and `check`, `bash tools/leak-check.sh`, and the check
script's `status`. A script run from `~/Projects/amc-release` gets
`PYTHONDONTWRITEBYTECODE=1`. If a finding depends on a test suite's result, you may run that
suite with `TMPDIR` and `PYTHONPYCACHEPREFIX` under `~/Projects/amc-probes/release-5-review/`
and remove that folder after. Never use `/tmp`, the session's scratchpad included. Never
write under `codex/`.

Your reply is committed to a public repository. Name no other project of this machine, no
home path, no user name and no email in it: say "a Claude project", "a Codex project", and
write paths as `~/…` or from the repo root.

## What the plan must do

Release what is on local `main` to the branch `release`, as the repository's guide says a
release is made. Publish both package branches for the first time, `claude-package` and then
`codex-package`, each proved by a trial install from its marketplace. Close the one backlog
entry marked as needed for this release (B134): the root README's Codex install lines and
the guide's release step for the Codex package. All of it without breaking what works, here
or in the projects on this machine that use AMC, and without doing anything outward that the
owner has not been asked about on its own.

## Decided by the owner, not under review

The five answers in `plan.md` → "The interview, word for word", and the owner's approval of
the plan in plan mode on 2026-12-11:

- Both packages are published, Claude's first.
- The two texts (the root README's Codex install lines, the release step in `AGENTS.md`) are
  written in the release's plan and committed once an install from the published package has
  worked; the guide's deliverable rule is set aside for these lines.
- Codex drops its "Once the owner publishes…" line before the release.
- Both versions stay: `0.1.0` and `0.2.0`.
- The plan is reviewed by both: an Opus 5.5 reviewer and Codex.

Say so if the plan or the prompt does something other than what those answers say. The
answers themselves are not yours to reopen.

## Under review

1. **Is the plan's account true?** Check each fact in "Context" and "What was measured"
   against the repository, GitHub and this machine yourself. The suite counts are from a run
   at `d404f4a`; repeat one only if a finding depends on it.
2. **Does it meet the guide?** `AGENTS.md` → "How changes are made" (the bullet "By hand,
   outside a run") and "Branches and releases". Is each release condition checked by a step,
   and is anything the guide asks for at a release missing from the steps?
3. **The seven decisions the plan made without the owner.** Does each hold against the
   guide, the backlog and the records? Say which, if any, the owner should be asked about.
4. **The order and the commands of steps 4, 5 and 6.** Is each command right as written
   (`git`, `gh`, `tools/release_package.py`, `claude plugin …`, `codex plugin …`,
   `codex/scripts/amc_package_release.py`), is the order safe, and what state is left if one
   fails half-way? Do the two rulesets and the CI job allow each push and the merge as
   planned? Would a trial install with its own config folder work as written, and does it
   leave the owner's installed plugins and the projects mid-run untouched?
5. **The prompt for Codex** (`codex-session-1.md`). Does it ask for what the owner decided
   and no more? Is each fact in it true? Is "Done when" checkable and complete? Could Codex
   follow it and still leave the release blocked, or the tree in a state step 3 does not
   expect?
6. **Steps 1, 3 and 7.** Could a fresh session carry each out from `plan.md` alone? What
   would it have to guess? For step 7: are the two proposed texts right against
   `codex/README.md`, the scripts and the catalog files, and does anything pin the lines
   they replace (`tools/test_marketplace.py`, the suites)?
7. **The summary.** Does it say what the plan says, within the template's form
   (`docs/templates/plan-summary.md`)?
8. **What is missing.** Anything a release of this size, the first to publish packages,
   needs that no step names.

## Read

- The three files under review, whole.
- `AGENTS.md`, whole. `CLAUDE.md`, whole. `claude/AGENTS.md` and `codex/AGENTS.md` for what
  each says about a release, by-hand work, review, records and the packages; in
  `claude/AGENTS.md` the tool facts dated 2026-12-07 on marketplaces.
- `README.md` at the repo root, whole. `codex/README.md`, whole.
  `codex/reference/offerings.md` line 14 and `codex/tests/test_host_layer.py` around line 107.
- `.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json`,
  `claude/.claude-plugin/plugin.json`, `codex/plugin.json`.
- `tools/release_package.py`, `tools/test_marketplace.py`,
  `codex/scripts/amc_package_release.py`, `.github/workflows/ci.yml`, `.gitignore`.
- `docs/BACKLOG.md`: the entry B134, and `python3 tools/backlog.py list`. `docs/ROADMAP.md`:
  item 1. `docs/KNOWN-ISSUES.md`, whole.
- How earlier releases were made: `docs/supporting/release-3/plan.md` → "Rules for every
  step", its steps and "Released"; `pr.md` and `codex-session-2.md` beside it;
  `docs/supporting/release-4-github-steps.md`.
- What is being released: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` and its
  phases' closeouts; `docs/supporting/after-d0003/read-in.md` and `codex-check-2.md`;
  `docs/supporting/codex-d0003-phase-3/review.md` → "Maintainer wording and remaining
  boundaries".
- `claude/reference/host-claude.md` → "Review lap" and the usage gate, for step 1's commands.
- The git and GitHub state: `git status`, `git log --oneline origin/main..main | wc -l`,
  `git branch -vv`, `git worktree list`, `git stash list`, `git ls-remote origin`,
  `gh pr view 1`, the rulesets (`gh api repos/chironmind/agents-of-mass-construction/rulesets`
  and each ruleset by id).
- This machine, read-only: `~/Projects/amc-release` (its branch and head), which AMC copy
  each project that uses AMC names in its own guide files and whether it is on a phase
  branch, and `~/.codex/plugins/cache/`.

Read anything else you need.

## How findings are classed

- **BLOCKING:** followed as written, the plan or the prompt would fail, break something
  that works, do something outward without the owner's word, or go against the guide or
  the owner's answers.
- **MINOR:** anything else that is wrong, untrue, unclear or missing.

Every finding is fixed before the next step, minor ones included, so report only what you
have checked. Give the evidence for each: the file and line, or the command and its output.
A doubt you could not check goes under "Not checked", not among the findings.

## The reply

Return your reply as text, in this shape:

```
Verdict: ready | not ready
(not ready when there is at least one BLOCKING finding)

## Findings
### L1-1 · BLOCKING | MINOR · <file → section>
- What is wrong, in one or two sentences.
- Evidence: <file:line, or the command and its output>
- Suggested fix: <the change, as concrete as you can make it>

## Checked and true
- <each fact or claim you checked and found true, one line each, with how you checked>

## Not checked
- <what you could not check, and why>
```

Write "## Findings" followed by "none" if there are none.
