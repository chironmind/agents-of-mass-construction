---
type: supporting
summary: The request to Codex for its review lap 1 of the plan for release 5 by hand (plan.md, summary.md and codex-session-1.md as they stand in 01347d2, after the Opus 5.5 reviewer's lap 1 and its fixes) - what to read, what to judge, how findings are classed and the shape of the reply. Written 2026-12-11 in step 1 of the plan, at the owner's answer "Both" to who reviews it. This file, whole, is the prompt as sent.
---

# Review request: Codex's plan lap 1

You are the independent reviewer of the plan for release 5 of AMC, in this repository, on
the branch `main`. You did not write the plan. You run read-only: write no file, make no
commit, push and fetch nothing, change nothing on GitHub or under `~/.codex`, install no
plugin, and launch no other agent or session.

The plan is three files in `docs/supporting/release-5/`:

- `plan.md`: the plan, the interview word for word, and "Progress"
- `summary.md`: its one-page summary for the owner
- `codex-session-1.md`: the prompt for Codex's first session, the plan's step 2

They were saved in commit `765d313` and changed in commit `01347d2`, which holds the fixes
from a first review lap by a Claude reviewer on Opus 5.5 (`review/plan-lap-1-request.md` and
`review/plan-lap-1.md` beside this file: ready, 12 minor findings, all fixed). Review the
three files as they stand in `01347d2`. `git show 765d313 --stat` and `git show 01347d2` are
the plan's own commits. Step 0 and the first half of step 1 have run; no other step has
started, and nothing is pushed.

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

The six answers in `plan.md` → "Your decisions" and "The interview, word for word", and the
owner's approval of the plan in plan mode on 2026-12-11:

- Both packages are published, Claude's first.
- The two texts (the root README's Codex install lines, the release step in `AGENTS.md`) are
  written in the release's plan and committed once an install from the published package has
  worked; the guide's deliverable rule is set aside for these lines.
- Codex drops its "Once the owner publishes…" line before the release.
- Both versions stay: `0.1.0` and `0.2.0`.
- The plan is reviewed by both: an Opus 5.5 reviewer and Codex.
- The tool-facts re-check at the new tool versions is a backlog entry at Next (B137).

Report a finding if the plan or the prompt does something other than what those answers say.
The answers themselves are not yours to reopen.

## Under review

1. **Lap 1's fixes.** Does each of the 12 hold (`review/plan-lap-1.md` → "Triage")? Did a
   fix break something: a contradiction between the three files, a check that cannot pass, a
   fact in the new text that is untrue, a cross-reference that no longer matches? Do not
   report a lap 1 finding again unless its fix is incomplete or wrong.
2. **The guide.** `AGENTS.md` → "How changes are made" (the bullet "By hand, outside a run")
   and "Branches and releases". Is each release condition checked by a step, and is anything
   the guide asks for at a release missing from the steps?
3. **Your edition's part, which you know best.**
   - `codex-session-1.md` against `codex/AGENTS.md`: can a Codex session follow it under its
     guide? Is each fact in it true, is "Done when" checkable and complete, and could Codex
     follow it and still leave the release blocked or the tree in a state step 3 does not
     expect?
   - Step 6 against `codex/README.md` → "Prepare a release package" and "Install locally",
     `codex/scripts/amc_package_release.py`, `.agents/plugins/marketplace.json`, and the
     Codex CLI's plugin commands at the installed version (`codex plugin marketplace add`,
     `codex plugin add amc@amc-codex`, `codex plugin list --json`). Is each command right as
     written? Would a trial install with its own `CODEX_HOME` work, and does it leave the
     owner's installed plugins and the Codex projects mid-run untouched?
   - What a Codex session started in this repository can and cannot do of step 6 under
     `.codex/config.toml`'s permission profile: the network, writes under `codex/.package/`
     and `~/Projects/amc-probes/`, the push. Does step 6 need a line it lacks?
4. **The order and the commands of steps 4 and 5.** Is each command right as written, is the
   order safe, and what state is left if one fails half-way? Rule 7 and step 4's "If a
   command fails or is declined" are new in `01347d2`: do they cover every stop?
5. **Step 7's two texts.** Are they right against `codex/README.md`, the scripts and the
   catalog files? Does anything pin the lines they replace?
6. **Steps 3 and 7.** Could a fresh session carry each out from `plan.md` alone? What would
   it have to guess? The history check in step 3's gate is new: is it sound, and does
   `review/plan-lap-1.md` → "The history check" say enough to repeat it?
7. **The summary.** Does it say what the plan says, within the template's form
   (`docs/templates/plan-summary.md`, at most 40 lines below the frontmatter)?
8. **What is missing.** Anything the first release to publish packages needs that no step
   names.

## Read

- The three files under review, whole, and `review/plan-lap-1.md`, whole. Its triage and its
  reply hold the GitHub facts as read on 2026-12-11 (the two rulesets, PR #1, the remote's
  branches, the CI runs): use them if your sandbox has no network, and say in the finding
  when a fact it rests on is one you could not check yourself.
- `AGENTS.md`, whole. `codex/AGENTS.md`, whole. `claude/AGENTS.md` for what it says about a
  release, by-hand work, review and the packages.
- `README.md` at the repo root, whole. `codex/README.md`, whole.
  `codex/reference/offerings.md` line 14 and `codex/tests/test_host_layer.py` around line 107.
- `.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json`,
  `claude/.claude-plugin/plugin.json`, `codex/plugin.json`, `.codex/config.toml`.
- `tools/release_package.py`, `tools/test_marketplace.py`, `tools/leak-check.sh`,
  `codex/scripts/amc_package_release.py`, `.github/workflows/ci.yml`.
- `docs/BACKLOG.md`: the entries B134 and B137. `docs/ROADMAP.md`: item 1.
  `docs/KNOWN-ISSUES.md`, whole.
- How release 3 was made: `docs/supporting/release-3/plan.md` → "Rules for every step", its
  steps and "Released"; `codex-session-2.md` beside it.
- `docs/supporting/codex-d0003-phase-3/review.md` → "Maintainer wording and remaining
  boundaries", and `docs/supporting/after-d0003/codex-check-2.md`.

Read further only where a finding needs it.

## How findings are classed

- **BLOCKING:** followed as written, the plan or the prompt would fail, break something that
  works, do something outward without the owner's word, or go against the guide or the
  owner's answers.
- **MINOR:** anything else that is wrong, untrue, unclear or missing.

Every finding is fixed before the next step, minor ones included, so report only what you
have checked. Report at most 10 findings, most important first, each with its file (from the
repo root), its line (null if none) and one concrete remedy in `fix`. In `problem`, say what
is wrong, what follows from it, and the evidence: the file and line, or the command and its
output. Suggest no speculative edge cases. No style or formatting findings.

## Reply

This is your lap 1: `resolved` is an empty list. Verdict: "not ready" when there is at least
one BLOCKING finding; "ready with edits" when there are only MINOR findings; "ready" when
there is none. The reply must match the JSON schema you were given.
