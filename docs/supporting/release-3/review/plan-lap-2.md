---
type: review
summary: Lap 2 of the review of the plan for release 3 by hand, 2026-11-30, by a fresh read-only Claude subagent on Opus 5.5, on lap 1's findings and the fix commit 53371c62 only - not ready; lap 1's findings 12 resolved and 1 partly; 6 new, 1 blocking (a record committed on main while the PR is open would be left out of the merge) and 5 minor, all checked true and all fixed.
lap: 2
verdict: not ready
reviewer: claude
reviewer_model: claude-opus-5-5
reviewed: 53371c62
---

# Review of the plan for release 3, lap 2

- **Why:** the owner's answer "Yes, review the fixes" (`plan.md` → "The interview, word for
  word", batch 3).
- **Reviewer:** one fresh, read-only Claude subagent on `claude-opus-5-5`, effort not set.
  Its instructions: `plan-lap-2-request.md` beside this file. It read lap 1's findings and
  `53371c62` only.
- **Cost:** 167,175 subagent tokens, 32 tool calls, about 10 minutes.
- **The reply** is below, word for word, copied from the subagent's transcript by script.

## Triage

Each finding was checked before it was fixed. All 6 are true.

| Finding | Checked | Fixed by |
|---|---|---|
| L1-13, partly resolved | `summary.md` against `plan.md` "Decisions" 2 and the gate | the summary's decision 2 uses the plan's three kinds; "Cost" gives an estimate for the step sessions (L2-4) |
| L2-1 blocking: a half-way commit while the PR is open | a merge commit's parents are the old `release` and the PR head (`git log -1 --format=%P 11c7ac85`) | rule 7 covers command 1 to command 4; rule 1 defers to it; step 4's stop paragraph splits the two cases |
| L2-2: command 8's check fails after a recorded stop | rule 1 allows a commit from command 4 on, and command 7 pushes it | the check allows `main` past the merge by the step's own "Progress" commits |
| L2-3: `ls-remote origin main` also matches a tag | `git ls-remote origin main` prints `refs/tags/archive/main` too | `refs/heads/main` in step 2, command 8 and the prompt; the prompt says what to do if Codex cannot reach GitHub (its "Not checked") |
| L2-4: the summary drops "a wrong approval"; no estimate for the step sessions | `summary.md` against `plan.md`:63-64; release 2's reading of 7 points | both in `summary.md` |
| L2-5: the summary at its 40-line cap; "What I need from you" shared a line | `awk 'NR>6' … | wc -l` printed 40 | step 6: "Released." replaces "The steps"; the summary rewritten within 40 lines, with its own last paragraph |
| L2-6: batch 3 said 75 kept lines | `wc -l codex/CHARTER.md` prints 75; 71 are kept | a line in "Progress"; the question stays word for word |

From its "Not checked": `gh pr checks 235`, release 2's merged PR, read for this triage,
prints "no checks reported on the 'main' branch" and exits 1; command 3 now says that is the
expected result. `git config --get diff.renames` is unset here: lap 1's triage cell that
said `true` is corrected, and the counts hold under git's default rename detection.

## The reply

Verdict: not ready
(not ready when there is at least one BLOCKING finding)

## Lap 1's findings
- L1-1: resolved — plan.md:67-70 (decision 4) and :104 (rule 8), summary.md:38 and codex-session-1.md:120 all require `Backlog: B62`. This matches AGENTS.md:93-94, and 64715fd0 and 53371c62 both carry the line (`git log`).
- L1-2: resolved — plan.md:16-20, summary.md:13-16 and codex-session-1.md:21-24 now say that the three conditions hold (AGENTS.md:114-119) and that the release waits on B62's priority Now (AGENTS.md:164). `git log -1 d06cca37` is dated 2026-11-28, with the answer "Now (Recommended)".
- L1-3: resolved — plan.md:154-165 gives the exact `--stat` paths, the charter diff and the checks on the branch and the remote. With no Codex review, that path set is the same as codex-session-1.md:98-99.
- L1-4: resolved — the owner's "Every kept line" (plan.md:302-304) is followed at plan.md:139-140 and codex-session-1.md:41 and :52-58. "lines 43-44" matches codex/CHARTER.md:43-44, and "line 67" matches :66-67.
- L1-5: resolved — codex-session-1.md:16-17 and plan.md:133-135 say that the prompt holds and that Codex does not edit plan.md. Step 1's check (plan.md:139-140) and "Done when" (:144-146) now match the prompt.
- L1-6: resolved — the branch check, the rev-parse, the ls-remote and "Commit on `main`" are at codex-session-1.md:92-93, :100-102 and :120. Today `git rev-parse fix/codex-review-approval-handoff` prints 8e73fe94d48c78479a987b151fc9763171368c26 and `refs/heads/main` on origin is 28194b4887777894cd158ce361815d849d32798b (see L2-3).
- L1-7: resolved — the owner's "My check only" (plan.md:299-301) is followed at plan.md:51-53, :143 and :160, and at codex-session-1.md:42-44 and :77-78. "if it was" is gone (the handback list is at :110-118), and summary.md:42 gives the review estimate.
- L1-8: resolved — `git diff --no-renames --diff-filter=D --name-only origin/release main` gives 238 files: 13 outside docs/ and 225 under docs/supporting/. Without the flag it gives 237 and 12. `--diff-filter=R` prints `R098 common/scripts/amc_review_policy.py codex/scripts/amc_codex_review_policy.py`. These match plan.md:32-35 and :194-197.
- L1-9: resolved — the fast-forward is now command 4 (plan.md:214-215), and the pull asks whether a run is using the checkout, with a "not yet" (:218-220). A stop half-way is recorded (:88-89, :232-235). The half-way rule the fix added causes L2-1 and L2-2.
- L1-10: resolved — the resume prompt reads the named step (plan.md:83-85). The checks have moved into steps 2 (:156-168), 3 (:187), 4 (:217, :222-227) and 6 (:247-248). "Progress" names the handback each step waits for (:228-229, :347-349).
- L1-11: resolved — plan.md:171-174 says what "Progress" names if the branch goes in, and :252-253 keeps `status: approved` (template:13) and adds a "Released." paragraph, as release 2 did (docs/supporting/amc-builds-amc/summary.md:46). The line cap is a separate problem (L2-5).
- L1-12: resolved — plan.md:264-266 names the trial, against AGENTS.md:52.
- L1-13: partly resolved — (a) summary.md:13, (b) :18-20 and (c) :34-39 are done. (d) summary.md:36 drops "a wrong approval" from the plan's wording (plan.md:63-64, :184-185). (e) gives no estimate for Claude's own step sessions (summary.md:41-43). See L2-4.

## Findings
### L2-1 · BLOCKING · plan.md → Rules for every step (rules 1 and 7), Step 4
- What is wrong: Rule 1 now commits a record at any stop half-way. Rule 7 and step 4's paragraph bar a commit on `main` only after the merge. Suppose command 2 or 3 fails or the owner says "not yet". The session then commits a record on local `main`, but the PR's head is the `main` pushed at command 1, which lacks it. The resumed session runs the next owed command (2 or 3), so the merge commit does not contain the record. Command 4's `git merge --ff-only origin/release` then cannot fast-forward, after the release is already merged. The guide says `main` is fast-forwarded to the merge (AGENTS.md:120).
- Evidence: plan.md:88-89 ("A step that stops half-way records in 'Progress' … commits that, and its prompt names the next owed command"). plan.md:102-103 (rule 7: "After the PR merges, nothing is committed…"). plan.md:232-235 (the paragraph is headed "If a command after the merge fails or is declined"). plan.md:209-215 (the order of commands 1 to 4). A merge commit's parents are the old `release` and the PR head: `git log -1 --format=%P 11c7ac85` prints `f3059783… 165134b0…`. A local commit on top of the PR head is therefore not an ancestor of the merge, and `--ff-only` refuses. Release 2's merge question offered a "Not yet" (docs/supporting/amc-builds-amc/plan.md:936-937).
- Suggested fix: Rule 7 becomes "From step 4's push (command 1) until `main` is fast-forwarded to `origin/release` (command 4), nothing is committed on `main`." In step 4, write "If a command after the push fails or is declined", and add "Before command 4 has run, the chat says what ran and what is owed, and the printed prompt names the next owed command." Add "except where rule 7 says" to rule 1's half-way sentence. The alternative: a stop before the merge commits its record, and command 1 becomes the next owed command, so the push puts the record into the PR.

### L2-2 · MINOR · plan.md → Step 4, command 8
- What is wrong: A stop between command 4 and command 7 (a failed or declined tag, a "not yet" on the pull, or a declined push) now commits a record on `main` after the merge commit. Command 7 then pushes that record, so "`git ls-remote origin main release` shows both at the merge commit" cannot pass when the step resumes. Rule 4 then stops the step.
- Evidence: plan.md:88-89 and :232-235 allow a commit once command 4 has run. Command 7 is at :221. The check is at :223.
- Suggested fix: Write command 8's first check as "`git ls-remote origin refs/heads/release refs/heads/main`: `release` at the merge commit; `main` at the merge commit, or past it only by this step's own 'Progress' commits". The alternative is to ask for command 7 right after command 4.

### L2-3 · MINOR · plan.md → Step 2, Step 4 command 8; codex-session-1.md → Done when
- What is wrong: `git ls-remote origin main` matches every remote ref that ends in `main`, and the remote holds `refs/tags/archive/main`. Each of these checks therefore prints an extra line at another commit. Command 8's "shows both at the merge commit" and Codex's strict "Done when" read less exactly than they should.
- Evidence: `git ls-remote origin main release` printed `28194b48… refs/heads/main`, `11c7ac85… refs/heads/release` and `c53384dc… refs/tags/archive/main`. The checks are at plan.md:159, plan.md:223 and codex-session-1.md:102.
- Suggested fix: Use `git ls-remote origin refs/heads/main` at plan.md:159 and codex-session-1.md:102, and `git ls-remote origin refs/heads/main refs/heads/release` at plan.md:223.

### L2-4 · MINOR · summary.md → Decisions this plan made without you, 2; Cost
- What is wrong: The summary's decision 2 shows the owner notes that describe "lost work or a run that cannot go on". The plan, the triage's "the plan's wording on the notes", and the gate all name three kinds, and the summary drops "a wrong approval". "Cost" estimates only the Opus reviews and is silent on Claude's own sessions for steps 2, 3, 4 and 6, which L1-13(e) asked for.
- Evidence: summary.md:35-36, against plan.md:63-64 and :184-185, and plan-lap-1.md:39. summary.md:41-43. Release 2's record has one reading to go by: "7 points of the week" from its planning session to step 5, build included (docs/supporting/amc-builds-amc/plan.md:1098).
- Suggested fix: Write decision 2 as "At the gate I show you any line that describes lost work, a wrong approval or a run that cannot continue." In "Cost", add Claude's step sessions as a labelled estimate, or say there is no basis and why. Keep the summary within 40 lines (L2-5).

### L2-5 · MINOR · plan.md → Step 6; summary.md (the 40-line cap)
- What is wrong: summary.md already has exactly 40 lines below its frontmatter. Step 6 adds a "Released." paragraph without saying what gives way, and lap 2's result must also go into "Reviewed", so the summary will pass the template's cap. The fix also moved "What I need from you" onto the "Reviewed" line, where the template gives it its own paragraph.
- Evidence: `awk 'NR>6' docs/supporting/release-3/summary.md | wc -l` prints 40. The cap is at docs/templates/plan-summary.md:3 and :6. Step 6's addition is at plan.md:252-253. The shared line is summary.md:45-46, against template:33-35.
- Suggested fix: Step 6 says the "Released." paragraph replaces "The steps" (summary.md:22-25), keeping 40 lines at most. Give "What I need from you" its own line again, and trim elsewhere to make room.

### L2-6 · MINOR · plan.md → The interview, word for word, batch 3 (a fact in the record)
- What is wrong: Batch 3's second question told the owner that the addendum keeps "75 lines". The file has 75 lines and keeps 71 after the four-line deletion. The answer is not affected.
- Evidence: plan.md:302 says "every line the addendum keeps (75 lines)". `wc -l codex/CHARTER.md` prints 75, and the entry being deleted is lines 70-73.
- Suggested fix: Leave the question word for word. Add one line to the lap 2 record in "Progress": "Batch 3's second question said 75 kept lines; the addendum has 75 and keeps 71."

## Not checked
- The four suites, `claude plugin validate claude`, and the Codex suite after the deletion were not run. The lap is read-only, and no finding depends on them.
- Whether Codex's session can reach GitHub for `git ls-remote origin main` (codex-session-1.md:102) under `.codex/config.toml`'s `amc-maintainer` profile, which extends `:workspace`. It cannot be seen without running Codex. If it cannot, that "Done when" line cannot be met, and the prompt tells Codex to stop (:105). Step 2 runs the same check anyway.
- How `gh pr checks <n>` exits when it prints "no checks reported" (plan.md:211). A non-zero exit read as a failure would start the half-way path of L2-1. Checking it needs a PR, which is outward.
- `git config diff.renames` prints nothing here, where lap 1 recorded `true`. Git's default rename detection gives the same R098 line, so the plan's counts and commands hold either way. Why the reading differs was not looked into.
