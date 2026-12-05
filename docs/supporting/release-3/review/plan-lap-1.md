---
type: review
summary: Lap 1 of the review of the plan for release 3 by hand, 2026-11-30, by a fresh read-only Claude subagent on Opus 5.5 - not ready; 1 blocking (release-step commits without a Backlog line, against the guide) and 12 minor, all checked true and all fixed in plan.md, summary.md and codex-session-1.md; three were settled by the owner's answers (batch 3).
lap: 1
verdict: not ready
reviewer: claude
reviewer_model: claude-opus-5-5
reviewed: 64715fd0
---

# Review of the plan for release 3, lap 1

- **Why:** the owner typed after step 0 (2026-11-30): "Get Opus 5.5 to review please".
- **Reviewer:** one fresh, read-only Claude subagent on `claude-opus-5-5`, effort not set
  (its default). Its instructions: `plan-lap-1-request.md` beside this file. It reviewed
  `plan.md`, `summary.md` and `codex-session-1.md` as committed in `64715fd0`.
- **Cost:** 260,743 subagent tokens, 81 tool calls, about 16 minutes. The status file read
  Claude week 74% before and 75% after, this session's own work included.
- **The reply** is below, word for word, copied from the subagent's transcript by script.

## Triage

Each finding was checked against the repository before it was fixed. All 13 are true.

| Finding | Checked | Fixed by |
|---|---|---|
| L1-1 blocking: no `Backlog:` line on release-step commits | `AGENTS.md`:88-94; all 18 commits matching `^docs: release 1 step` carry one | `plan.md` decision 4 and rule 8: every commit carries `Backlog: B62`; `summary.md` decision 4 |
| L1-2: B62 does not block a release condition; it is priority Now | `AGENTS.md`:114-119, :164; `docs/BACKLOG.md`:16 | `plan.md` Context; `summary.md` Why; `codex-session-1.md` Why |
| L1-3: step 2's diff check could not pass | step 1 commits the handback too | step 2 lists the exact `--stat` paths, the charter diff, and the branch, Codex-branch and `origin/main` checks |
| L1-4: the prompt was widened past the owner's answer; "line 44" starts on 43 | batch 1's option text; `codex/CHARTER.md`:43-44 | the owner's answer "Every kept line" (batch 3); the prompt says "lines 43-44" |
| L1-5: the prompt does not say which text holds against `plan.md` | step 1 and the prompt differed on three points | the prompt holds for Codex, and Codex does not edit `plan.md`; step 1 now matches the prompt |
| L1-6: nothing checks the work is on `main` or that nothing moved | release 2's prompt said "on `main`" | three checks in "Done when"; the handback is committed on `main` |
| L1-7: Codex's review left open, with no cost | `codex/AGENTS.md`:13-16; phase 5's 4 plan and 5 implementation laps, Claude Opus 5.5 at `xhigh` | the owner's answer "My check only" (batch 3): no review by Codex; step 2's check is its review |
| L1-8: rename detection hides one removed path | git detects renames by default (lap 2 found `diff.renames` unset, so this cell's first reading, "`true`", was wrong); one rename out of `common/scripts/` | `--no-renames` in step 3; 238 and 13 in "What was measured"; the moved file listed with where it went |
| L1-9: a stop between the merge and `main`'s fast-forward leaves no record; the pull has no "run in use" check | rules 1 and 7; release 2's pull question | step 4: the fast-forward is command 4, right after the fetch; the pull asks about a run in use, and a "not yet" is owed; a half-way stop is recorded |
| L1-10: checks only in "Verification"; "Progress" after a Codex step | the resume prompt read only the rules and "Progress" | the resume prompt reads the named step; each check moved into its step; "Progress" names the handback a step waits for |
| L1-11: step 2's next if the branch goes in; step 6's summary status | `docs/templates/plan-summary.md`:13; release 2's `summary.md` | both said in the steps |
| L1-12: no trial of the release on another project | `AGENTS.md`:52 | "Not in this plan" names it |
| L1-13: the summary departs from the template | template lines 20, 28, 30-31 | `summary.md` rewritten: a source path, GitHub and the two outside places in Where, a reason per decision, the plan's wording on the notes, estimates labelled as such |

The owner's three answers that settled L1-4, L1-7 and a second lap are in `plan.md` → "The
interview, word for word", batch 3.

## The reply

Verdict: not ready

## Findings

### L1-1 · BLOCKING · plan.md → "Decisions this plan makes without you", 5 (and summary.md → decision 5)
- What is wrong: Decision 5 says release-step commits carry no `Backlog:` line. The guide says by-hand commits, release steps included, carry one, and every step commit of releases 1 and 2 did.
- Evidence: AGENTS.md:88-94 ("Backlog entries, known-issues lines the maintainer decides, release steps and their records … Their commit messages name their source and carry a `Backlog: B<n>` line"). plan.md:59-60 and summary.md:38 say the opposite. `git log --grep='^docs: release 1 step'`: each of the 8 step commits has a Backlog line (`Backlog: B1, B2`, `Backlog: B2`, and so on). Release 2's step commits fe7b7d62, 9539d398 and 28194b48 each carry `Backlog: B8`.
- Suggested fix: Replace decision 5 with "Every commit of this plan carries `Backlog: B62`, the plan's own entry (frontmatter `backlog: B62`), also after B62 leaves the file. A number with no entry names a removed one (docs/BACKLOG.md:16)." Remove item 5 from summary.md and renumber.

### L1-2 · MINOR · plan.md → Context; summary.md → Why; codex-session-1.md → Why
- What is wrong: The plan says two of the guide's three release conditions hold and "the third is blocked" by B62. B62 blocks none of the three, because it is `open` and not going in. The release waits for B62 because priority Now means "needed for the next release" and the owner chose Now for it.
- Evidence:
  - AGENTS.md:114-119 lists the three conditions: the suites; no entry going in is `planned`, `approved` or `built`; the KNOWN-ISSUES release conditions.
  - AGENTS.md:164 says "Now (needed for the next release)". docs/BACKLOG.md:819-820 shows B62 as Priority Now, Status open.
  - The owner's answer is in the message of d06cca37: "Now (Recommended) — Needed for release 3…".
  - The wrong account is at plan.md:16-19, at summary.md:14-15 ("the guide's other release conditions hold") and at codex-session-1.md:18-20.
- Suggested fix: Rewrite plan.md:16-19 as "The guide's three conditions for `main` to reach `release` hold (AGENTS.md → 'Branches and releases'). The release still waits for one entry: B62 is priority Now, which the guide defines as needed for the next release (AGENTS.md → 'Backlog'), by your answer of 2026-11-28." Make the same correction in summary.md "Why" and codex-session-1.md "Why".

### L1-3 · MINOR · plan.md → Step 2
- What is wrong: Step 2 expects `git diff <start>..HEAD` to show only the deleted entry plus anything the owner answered. Step 1 itself commits the handback, and the prompt also allows Codex's review records. The check cannot pass as written, so Rule 4 would stop the step.
- Evidence: plan.md:126-127, against plan.md:121-122 and codex-session-1.md:85-87, :94 and :105.
- Suggested fix:
  - "`git diff --stat <start>..HEAD` names only `codex/CHARTER.md`, `docs/supporting/release-3/codex-handback-1.md` and any record of Codex's review under `docs/supporting/release-3/`."
  - "`git diff <start>..HEAD -- codex/CHARTER.md` removes lines 70-73, plus only the changes the handback quotes as your answers."
  - "`git branch --show-current` is `main`, `fix/codex-review-approval-handoff` is still `8e73fe94d48c78479a987b151fc9763171368c26`, and `origin/main` is still `28194b4887777894cd158ce361815d849d32798b`."

### L1-4 · MINOR · codex-session-1.md → Scope 2
- What is wrong: The prompt asks Codex to check every line the addendum keeps. The owner's chosen option and the approved step 1 cover the two "pinned deliverable" phrases only, and the prompt was widened after approval without the owner's word. The quoted "line 44" sentence also starts on line 43.
- Evidence: plan.md:217 (option "Delete it, Codex applies (Recommended)": "…checks the addendum's two 'pinned deliverable' phrases against its code"); plan.md:115-116; codex-session-1.md:43-51; plan.md:242-247 ("Corrected after approval…"); codex/CHARTER.md:43-44. Support for the wider check: docs/BACKLOG.md:838 asks "Whether Codex's other charter lines name the deliverable pin, guards or index hash that phase 5 also removes."
- Suggested fix: Before step 1, ask the owner one plain question: keep the check of every line (B62 → "What is still missing" asks for it), or check only lines 43-44 and 67. Record the answer in "Progress". Write "lines 43-44".

### L1-5 · MINOR · codex-session-1.md → opening paragraph
- What is wrong: The prompt tells Codex to read plan.md's "Rules for every step" and "Step 1", which contradict it on three points, and it does not say which text holds:
  - Step 1's "Done when" allows only the charter and the handback.
  - Step 1 checks only two phrases.
  - Rule 1 puts the step's record in "Progress", which is an edit of plan.md that the prompt's "Done when" does not allow.
- Evidence: codex-session-1.md:12-13; plan.md:114-116 and :119-120, against codex-session-1.md:43-51 and :85-87; plan.md:65-66.
- Suggested fix: After line 14, add: "Where this prompt and plan.md differ, this prompt holds. plan.md is Claude's record: do not edit it. Your record of this step is the handback."

### L1-6 · MINOR · codex-session-1.md → Done when, Handback
- What is wrong: "Done when" never checks that the work is on `main`, that Codex's branch is unchanged, or that nothing was pushed. Codex's previous by-hand fix went on its own branch. A session that commits on a side branch would pass every line and leave `main` without the change that step 2 and the gate need.
- Evidence:
  - codex-session-1.md:79-88 checks only against `<start>..HEAD`.
  - :105 says "Commit with a `Backlog: B62` line" and names no branch. Release 2's prompt said "Commit the handback note on `main`" (docs/supporting/amc-builds-amc/codex-session-release-2.md:100).
  - Scope 3's "no change to the branch" (:62-63) has no check.
  - `git branch -vv` shows Codex's previous fix on `fix/codex-review-approval-handoff`.
- Suggested fix: Add to "Done when":
  - "`git branch --show-current` prints `main`."
  - "`git rev-parse fix/codex-review-approval-handoff` prints `8e73fe94d48c78479a987b151fc9763171368c26`."
  - "`git ls-remote origin main` still shows `28194b4887777894cd158ce361815d849d32798b`."

  At :105, write "Commit on `main` with a `Backlog: B62` line."

### L1-7 · MINOR · plan.md → decision 4; codex-session-1.md → line 65 and Handback
- What is wrong: Decision 4 leaves Codex's review of its change to its guide, with no limit. That guide prefers Claude Code at xhigh, Claude's week is at 74-75%, and neither the plan nor the summary estimates the cost. The handback's "if it was" (line 102) also reads as if review were optional, which the guides do not say. The owner should be asked about decision 4.
- Evidence:
  - plan.md:57; codex-session-1.md:65 and :102.
  - codex/AGENTS.md:13-16 and AGENTS.md:50-52 ("Codex plans and builds `codex/` with a reviewed plan").
  - Codex's last by-hand change ran 4 plan laps and 5 implementation laps with Claude (docs/supporting/codex-d0001-phase-5/reviews/plan/lap-1..4.md and implementation/lap-1..5.md; lap 1's frontmatter: claude-opus-5-5, xhigh).
  - The owner's words: docs/BACKLOG.md:159, "Letting it run Claude code itself was catastrophic and burnt an incredible amount of tokens for no reason."
  - Usage: plan.md:39; `status` today reads claude_weekly 75%, resets 2026-12-05. summary.md:41 says "the rest unmeasured".
- Suggested fix: Before step 1, ask the owner how this four-line deletion of their own text is reviewed:
  - as Codex's guide says, with no limit
  - one Claude lap on the diff
  - none, since it is the owner's text deleted at the owner's word

  Put the answer in the prompt in place of line 65, drop "if it was" at line 102, and add the expected Claude cost to the summary's "Cost".

### L1-8 · MINOR · plan.md → Step 3, "what it removed, by path" (and "What was measured")
- What is wrong: The deleted-files command uses git's rename detection, which is on here. `common/scripts/amc_review_policy.py` left `common/` for the Codex area, so it shows as a rename and would be missing from the list of removed paths.
- Evidence:
  - `git config diff.renames` prints `true`.
  - `git diff --diff-filter=R --name-status origin/release 571c5d15` prints `R098 common/scripts/amc_review_policy.py codex/scripts/amc_codex_review_policy.py`.
  - With `--no-renames --diff-filter=D` there are 238 deleted files, 13 outside `docs/`, against the plan's 237 and 12.
  - The command and the counts are at plan.md:150-151 and :31-32.
- Suggested fix: Use `git diff --no-renames --diff-filter=D --name-only origin/release main`, or list renames that leave an area beside the 12. In "What was measured", write "237 deleted and 1 moved out of `common/`".

### L1-9 · MINOR · plan.md → Step 4 (a stop half-way)
- What is wrong: A stop between the merge (4.3) and `main`'s fast-forward (4.6) leaves the merge with no committed record. The stop could be a failed fetch or tag, or a "not yet" to the tag or to the release-checkout pull. Rule 7 bars any commit on `main` until 4.6, while Rule 1 ends every step with a commit. The pull also has no "a run is using it" check and no "not yet" path, both of which release 2's question had.
- Evidence: plan.md:65-66, :85-86 and :163-176. Release 2's pull question is at docs/supporting/amc-builds-amc/plan.md:942-943 ("Only do this while no AMC run is using that checkout"; option "Not yet, a run is using it").
- Suggested fix:
  - In 4.4, right after `git fetch origin`, run `git merge --ff-only origin/release` on `main`. It is local, and from then on a record can be committed. 4.6 keeps only `git push origin main`.
  - Add: "If a command after 4.3 fails or is declined, commit the 'Progress' record of what ran and what is owed, and print the resume prompt naming the next owed command."
  - The pull's question says whether an AMC run is using `~/Projects/amc-release`. A "not yet" is recorded as owed, and step 5 waits for it.

### L1-10 · MINOR · plan.md → Rules for every step (rule 1), Verification, Progress
- What is wrong: Some step checks exist only under "Verification", which neither the resume prompt nor the step texts name:
  - after step 4: `git ls-remote`, `git tag -v`, and the release checkout clean at the tag
  - after step 2: `backlog.py list` shows nothing under Now

  Also, after a Codex step, "Progress" still names that Codex step as next, because Codex does not write to it.
- Evidence: plan.md:68-72 (the resume prompt reads only "Rules for every step" and "Progress"); :193-200 ("Verification"); :172-175 (step 4.7's checks); :126-133 (step 2); :254-255 ("Next: step 1").
- Suggested fix:
  - Move each "Verification" line into its own step, or add "Steps → that step" and "Verification" to the resume prompt.
  - In "Progress", write "Next: step 2, once `codex-handback-1.md` is committed on `main`". Do the same at 4.8, naming step 6 and `codex-handback-2.md`.

### L1-11 · MINOR · plan.md → Steps 2 and 6 (what a fresh session must guess)
- What is wrong: Step 2 does not say what "Progress" names as next if the branch goes in. Step 6's "summary.md → approved and released" is not a status the template has.
- Evidence: plan.md:131-133 and :190-191. docs/templates/plan-summary.md:13 allows `status: <draft | approved>`. Release 2's close kept `status: approved` and added a "**Released.**" paragraph (docs/supporting/amc-builds-amc/summary.md:5, :46).
- Suggested fix:
  - Step 2: "If the branch goes in, 'Progress' names Codex's own plan for the branch, in a session the owner starts, as next. This plan resumes at step 3 once the branch has merged on `main` and its suite has passed."
  - Step 6: "summary.md keeps `status: approved`, gains a '**Released.**' paragraph (the PR, the merge commit, the tag), and its 'What I need from you' says what comes next."

### L1-12 · MINOR · plan.md → Not in this plan
- What is wrong: The guide says each release is tried on other projects. No step and no "Not in this plan" line names release 3's trial.
- Evidence: AGENTS.md:52 ("Each release is tried on other projects."); plan.md:202-208. Release 2 named its trials under "After release 2": "project-p from the new package" and "The demo run from the release (project-t)" (docs/supporting/amc-builds-amc/plan.md, "After release 2").
- Suggested fix: Add to "Not in this plan": "Trying release 3 on another project (AGENTS.md → 'How changes are made'): the first run after project-a's or project-p's move, or the demo project, at your word."

### L1-13 · MINOR · summary.md → Why, Where, decisions, Cost
- What is wrong: Five parts depart from the template or from plan.md:
  - (a) "Why" cites "this session" instead of a source path.
  - (b) "Where" leaves out GitHub, `~/Projects/amc-release` and Codex's installed package, all of which steps 4 and 5 change.
  - (c) Decisions 2 to 6 carry no "why".
  - (d) Decision 2 says the gate "skims" the notes, while the plan reads them once against named criteria.
  - (e) "Cost" gives no estimate and does not say where its readings come from.
- Evidence:
  - (a) docs/templates/plan-summary.md:20 asks for "(<date>, <source path>)"; summary.md:13 has "(2026-11-30, this session)".
  - (b) summary.md:17-18, against plan.md:161-182. Release 2's summary.md:22 listed "GitHub and `~/Projects/amc-release`".
  - (c) The template, line 28, asks for "one line each, with why"; see summary.md:35-39.
  - (d) summary.md:35, against plan.md:54-55 ("show you any line that describes lost work, a wrong approval or a run that cannot continue").
  - (e) The template, lines 30-31, asks for an estimate; summary.md:41 has "the rest unmeasured". plan.md:234-235 says the readings came from the status file, not from a `/usage` reading.
- Suggested fix:
  - (a) Cite `docs/supporting/release-3/plan.md` → "The interview, word for word".
  - (b) Add a Where line: "GitHub (`main`, `release`, the tag), `~/Projects/amc-release`, Codex's installed `amc@amc-local`".
  - (c) Give each decision a short reason.
  - (d) Use the plan's wording.
  - (e) Give usage-point estimates for the two Codex sessions and the Claude sessions, including any Claude review of Codex's change (see L1-7). Label them as estimates and say the readings are from the status file.

## Checked and true
- 64715fd0 adds only the three files (406 lines), carries `Backlog: B62`, and its signature verifies with key 4CA6811F18BF7078 (`git show --stat`, `git verify-commit`).
- plan.md lines 8-208 are the plan-mode file `~/.claude/plans/glimmering-zooming-hearth-of-b92fc0aa-….md` byte for byte, apart from one trailing blank line (`diff`).
- At 571c5d15, `main` is 1,315 commits ahead of `origin/release`, which is its ancestor (`git rev-list --count`, `git merge-base --is-ancestor`). `main` is 1,316 ahead now.
- Nothing has been pushed since release 2. `origin/main` is 28194b48, release 2's close, 3 commits past `origin/release` 11c7ac85 (`git ls-remote origin`, `git log`).
- GitHub runs no check, and its settings allow the plan's merge (`ls .github`, `git ls-tree origin/release`, `gh repo view`, `gh pr list`):
  - There is no `.github` folder in the tree, and the repository is private.
  - Merge commits are allowed, `deleteBranchOnMerge` is false and the default branch is `main`.
  - No PR is open.
  - The only release tags are `release-2026-11-21` and `release-2026-11-22`. `tag.gpgSign` is true.
- With default rename detection, 991 files changed since release 2 and 237 were deleted: 12 outside `docs/`, 225 under `docs/supporting/`, none elsewhere in `docs/` (`git diff --name-only` and `--diff-filter=D`).
- Codex's charter and its test (read; the test result after the deletion was not run):
  - codex/CHARTER.md:70-73 is the takeover entry.
  - RULE-31 is "One command runs a phase" and states the project-wide run lock (common/CHARTER.md:186-190).
  - `git grep -i "takeover\|host transfer" -- codex` finds only codex/CHARTER.md:70 and :72.
  - claude/CHARTER.md has no RULE-31 key.
  - codex/tests/test_host_layer.py:57-62 checks only that every rule the addendum cites is defined. RULE-31 stays cited at codex/CHARTER.md:28, so the test still holds after the deletion.
- The prompt's line facts: codex/CHARTER.md:44 has "pinned deliverable identity", :67 has "guarded Git operations and dirty inventory", and :72 has "pinned active deliverable", inside the entry. codex/scripts/amc_run.py:631 writes "Pinned deliverable and paths". The phase 5 handback says the same (docs/supporting/codex-d0001-phase-5/handback.md:49 and :63).
- Codex's branch `fix/codex-review-approval-handoff` (`git log main..branch`, `git merge-base`, `git diff --stat`, `git rev-list --count origin/release..571c5d15 -- codex`, `git show branch:…/verification.md`):
  - It holds 036ddead and 8e73fe94, both of 2026-11-29, touching 9 files.
  - Its merge-base with `main` is 11c7ac85, release 2, and its verification.md says it is based on 11c7ac85.
  - `main` has 23 commits in `codex/` since then.
- docs/KNOWN-ISSUES.md has 4 lines, each ending with a decision path that exists (`git ls-files`).
- The backlog (`python3 tools/backlog.py check` and `list`; `git show origin/release:docs/BACKLOG.md`):
  - `check` gives 44 entries and 0 errors, and Now holds only B62.
  - B11 is `approved` in Next, and it was `approved` at `origin/release` too.
- d0001's spec lists B11 among its non-goals (spec.md:40), so decision 1 holds.
- docs/supporting/amc-notes.md has 105 notes and docs/PROPOSALS.md has 3 proposals (`grep -c`).
- Decision 2 holds against AGENTS.md:88-93 and :98-100: the window after the last phase stays open through the release.
- Decision 3 holds against AGENTS.md:96-97: only the owner changes the addenda, and Codex applies only the owner's answer.
- Decision 6 matches AGENTS.md:108-109 (`release-YYYY-MM-DD`).
- The `status` of both the release and `main` reports stage `done`, next_deliverable `/amc:intake` and no start blockers (`PYTHONDONTWRITEBYTECODE=1 … status`). Usage today is Claude week 75% and Codex week 91%, resetting 2026-12-06.
- `claude/skills` holds 8 skills and `claude/agents` holds 5 agents (`ls`).
- `~/Projects/amc-release` is clean on `release` at 11c7ac85 (tag `release-2026-11-22`) and tracks `origin/release` (`git -C … status`, `branch -vv`).
- Codex's installed `amc@amc-local` 0.2.0 has hash a57c28b1… over 97 files, and the marketplace source is `~/Projects/amc-release/codex` (`~/.codex/config.toml`, `amc-package.json`).
- No phase branch is open. `git branch --no-merged main` lists only the Codex fix branch and `d0001-phase-4-before-split`, and there is one worktree.
- `~/Projects/amc-probes/release-3-check/` is gone (`ls`).
- Step 4's commands and their order match the ones release 2 ran cleanly (docs/supporting/amc-builds-amc/plan.md:520-528 and :952-962).
- PR size is no obstacle: release 1's PR #234 merged 2,309 files in 426 commits (`gh pr view 234`).
- Nothing in the push looks like a token or is large (`git diff origin/main main`, `git cat-file --batch-check`):
  - The token-pattern scan of the unpushed diff (sk-ant, ghp_, gho_, github_pat_, AKIA, PRIVATE KEY) finds 0 matches.
  - The largest blob in the push is about 112 KB.
- The plan follows d0001's spec on the release:
  - Nothing is pushed until the release, which is a PR from `main` to `release` (spec.md:191-193).
  - The PR text states there is no compatibility with earlier releases (spec.md:163-167).
- The owner's three answers are followed:
  - Codex deletes the entry, in a session the owner starts.
  - Codex is asked about its branch, with no merge, rebase or cherry-pick.
  - No Codex review of the plan is scheduled.
- The interview holds all three questions with every option and answer, and nothing is shortened with "…".
- summary.md has 39 lines below its frontmatter, within the template's 40.

## Not checked
- The four suites, `claude plugin validate claude` and `plugin details` were not run, since no finding depends on them. The counts match the message of 571c5d15 (common 137, Claude 57, tools 11, Codex 315, validate passing with warnings).
- The usage readings at planning time, and "the usage check says one Codex review fits". Only today's `status` readings could be read.
- The owner's approval in plan mode itself. I checked only that plan.md's body equals the plan-mode file.
- How `gh pr checks <n>` exits on a PR with no checks. Running it would be outward.
- Where Codex's review tooling would write its records, and how many Claude laps it would run for this change. That is Codex's choice and cannot be seen before step 1.
- Whether an AMC run in project-a or project-p is using `~/Projects/amc-release` or the installed Codex package right now.
- Whether release 3's Codex package builds and installs cleanly (step 5). Building it would write `~/Projects/amc-release/codex/.package/`.
