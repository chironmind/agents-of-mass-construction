---
type: review
summary: Lap 3 of the review of the plan for release 3 by hand, 2026-11-30, by a fresh read-only Claude subagent on Opus 5.5, on lap 2's findings, lap 1's partly resolved L1-13 and the fix commit f7ac6f0c only, with a stop-by-stop walk of step 4 - ready; all 7 earlier findings resolved; 3 new minor findings, all checked true and all fixed.
lap: 3
verdict: ready
reviewer: claude
reviewer_model: claude-opus-5-5
reviewed: f7ac6f0c
---

# Review of the plan for release 3, lap 3

- **Why:** the owner's answer "Yes, a third review (Recommended)" (2026-11-30, after lap 2).
- **Reviewer:** one fresh, read-only Claude subagent on `claude-opus-5-5`, effort not set.
  Its instructions: `plan-lap-3-request.md` beside this file.
- **Cost:** 136,738 subagent tokens, 21 tool calls, about 10 minutes.
- **The reply** is below, word for word, copied from the subagent's transcript by script.

## Triage

Each finding was checked before it was fixed. All 3 are true.

| Finding | Checked | Fixed by |
|---|---|---|
| L3-1: a failed command 4 falls under the bullet that commits | the bullet read "from command 4 on"; rule 7 read "until `main` is fast-forwarded" | rule 7 and both bullets name states: "until command 1 has pushed, or once command 4 has fast-forwarded `main`", and "a failed command 4 included" |
| L3-2: in the window, what ran reaches a fresh session only through the chat | the printed prompt carried only the next owed command; `<n>` is needed by command 3 | the printed prompt names what ran, with the PR's number and URL; a stopped session's "Progress" lines go into the first commit after command 4 |
| L3-3: "Cost" dropped Codex's two sessions | `git show f7ac6f0c -- …/summary.md` removes the line | `summary.md` "Cost" names them, within 40 lines |

From its "Not checked": if GitHub merges but the client reports a failure, a resumed session
could run the merge again. The resumed session now reads the PR's state first
(`gh pr view <n> --json state,mergeCommit`).

## The reply

Verdict: ready
(not ready when there is at least one BLOCKING finding)

## Earlier findings
- L1-13: resolved — Part (d): summary.md:33-34 now reads "lost work, a wrong approval or a run that cannot continue", the same words as plan.md:63-64 and :188-189. Part (e): summary.md:39-41 gives Claude's step sessions a labelled estimate of "about 7 points". Its basis matches docs/supporting/amc-builds-amc/plan.md:1098, which measures from the planning session's start to the start of step 5, and step 5 was the release (:656).
- L2-1: resolved for the case it named — rule 7 (plan.md:102-106) now bars any commit from command 1's push until command 4's fast-forward, rule 1 defers to it (:89), and the second bullet (:242-244) covers a stop at command 2 or 3. A failure of command 4 itself falls on the boundary between the two bullets (L3-1).
- L2-2: resolved — command 8 (plan.md:228-230) now reads "`main` at the merge commit, or past it only by this step's own 'Progress' commits". Only the first bullet (:240-241) commits, and only from command 4 on. Command 7 (:226) pushes those commits.
- L2-3: resolved — `git ls-remote origin refs/heads/main` prints only `28194b48… refs/heads/main`, while `git ls-remote origin main release` also prints `c53384dc… refs/tags/archive/main`. The refs/heads form is used at plan.md:162, plan.md:228 and codex-session-1.md:102, and `git grep -n ls-remote` finds no other use in the three files. codex-session-1.md:103-104 points to the same check in step 2 (plan.md:162-163).
- L2-4: resolved — decision 2 is at summary.md:33-34 and the estimate at :39-41, as for L1-13. The rewrite of "Cost" dropped one line, though (L3-3).
- L2-5: resolved — `awk 'NR>6' docs/supporting/release-3/summary.md | wc -l` prints 40. "What I need from you" has its own paragraph again (:46). Step 6 now puts "Released." in place of "The steps" (plan.md:261-263). The summary is at the cap again, so adding lap 3's result to "Reviewed" needs a trim elsewhere.
- L2-6: resolved — plan.md:370 adds the line, and batch 3's question is still word for word (:312). `wc -l codex/CHARTER.md` prints 75, and the entry is at lines 70-73 (RULE-31, "Takeover is explicit…").

## Step 4, stop by stop
(Here "after command n" means that command n fails or the owner declines it, so commands before n have run.)
- After command 1: Rule 7 and the second bullet say nothing is committed, the chat says what is owed, and the prompt names command 1. A declined push also fits "before command 1" (:240). Either reading is safe, because nothing has reached GitHub and a commit made now would go out with the later push. Nothing is committed where it must not be. It resumes correctly: origin's `main` (28194b48) is an ancestor of `main` (`git merge-base --is-ancestor` exits 0), so the push is a fast-forward.
- After command 2: `main` has been pushed. Nothing is committed (rule 7) and the prompt names command 2. It resumes correctly: the PR head is the pushed `main`, so the merge contains everything on `main`. If the PR was created and the session then ended, the fresh session needs the PR's number, which only the chat holds (L3-2).
- After command 3: The PR is open (an unexpected check result, or the owner's "not yet" on the merge). Nothing is committed and the prompt names command 3, which needs `<n>` (L3-2). `gh pr checks 235` prints "no checks reported on the 'main' branch" and exits 1, as command 3 now says. If the merge ran and the session then ended, ":243-244" puts command 4 first. It resumes correctly. Release 2's merge 11c7ac85 and its PR head 165134b0 have the same tree (b861a1d9), so the fast-forward changes no file, even with a stopped session's uncommitted lines in plan.md.
- After command 4: The merge is on GitHub but `main` has not fast-forwarded. Rule 7 (:102-104) and command 4's own text ("From here", :220) bar a commit. The first bullet ("from command 4 on", :240-241) says to commit (L3-1). Following "(rule 1)" through to rule 7, nothing is committed, command 4 is owed, and the step resumes correctly. Following the bullet as worded, a record lands on `main` before the fast-forward, the resumed `--ff-only` refuses, and rule 4 stops the step.
- After command 5: `main` is at the merge. The first bullet applies: the record is committed on local `main` and the prompt names the owed part of command 5. Command 7 pushes the record, and command 8 allows such commits. It resumes correctly. If the tag already exists locally, decision 5 (:71, "If it exists, I ask") applies.
- After command 6: The pull failed or the owner said "not yet". The first bullet applies: the record is committed and the prompt names command 6, which agrees with command 6's own "step 5 waits for it" (:225). The release checkout is clean, on `release` tracking origin/release, at 11c7ac85, so the step must not go on to command 8, whose "at the tag" check would fail there. The stop prevents that. It resumes correctly.
- After command 7: The record is committed locally and the prompt names command 7. The resumed push carries every record, and command 8's check passes. It resumes correctly.
- After command 8: A check fails. Rule 4 stops and asks (:95-96). The record is committed after command 7's push and stays local. Command 8 reads origin's `main`, which holds only what command 7 pushed, so the rerun passes once the failing fact is fixed. It resumes correctly.
- After command 9: Writing or committing codex-session-2.md fails. The record is committed if committing works at all; otherwise rule 4 applies. The prompt names command 9. The local commits are pushed at step 6's own question (:264). It resumes correctly.

## Findings
### L3-1 · MINOR · plan.md → Step 4, "If a command fails or is declined"
- What is wrong: The first bullet commits a record "from command 4 on", so a failure of command 4 itself (the fetch or the fast-forward) falls under it. Rule 7 and command 4 bar any commit until `main` has fast-forwarded. Read through "(rule 1)" → "except where rule 7 says", nothing is committed, so the plan read as a whole resolves this. Taken as worded, though, the bullet commits before the fast-forward, which is L2-1's failure again: the resumed `--ff-only` refuses. Also, no command comes "before command 1", so a declined command 1 fits both bullets (harmless either way).
- Evidence: plan.md:240-241 ("before command 1, or from command 4 on: … it is committed"); :102-104 (rule 7: "until `main` is fast-forwarded to `origin/release` (command 4)"); :219-220 ("From here a record can be committed on `main`"); :89; :243-244 ("Once the merge has run, command 4 comes first"). `git log -1 --format=%P 11c7ac85` prints `f3059783… 165134b0…`: a merge's parents are the old `release` and the PR head, so a local commit on the PR head is not in the merge.
- Suggested fix: Tie the bullets to states rather than command numbers. First bullet: "until command 1 has pushed, or once command 4 has fast-forwarded `main`: 'Progress' records … committed … (rule 1)". Second bullet: "from command 1's push until command 4's fast-forward, a failed command 4 included: nothing is committed (rule 7) …". In rule 7, write "until command 4 has fast-forwarded `main` to `origin/release`".

### L3-2 · MINOR · plan.md → Rules for every step, rule 7; Step 4, "If a command fails or is declined"
- What is wrong: Inside the window nothing is committed, and "what ran" is said only in the chat, which a fresh session never sees. The printed prompt carries only "the next owed command". After a stop at command 3 (the merge is the owner's release decision), the fresh session needs the PR's number for `gh pr checks <n>` and `gh pr merge <n>`. After command 4 it must also record in "Progress" what the earlier session ran (rule 1). Nothing says either reaches it. A session that stops in the window also leaves its rule 6 starting readings uncommitted in plan.md, and nothing says the next session keeps them. Rule 4 stops at "a git state the step does not expect".
- Evidence: plan.md:104-106 and :242-243 ("the chat says what ran …, and the printed prompt names the next owed command"); :82-86 (the prompt reads only the plan); :215-217 (`<n>`); :100-101 (rule 6); :95-96 (rule 4). The uncommitted lines do not block command 4: 11c7ac85 and 165134b0 share the tree b861a1d9.
- Suggested fix: In rule 7 and the second bullet, write: "the printed prompt names what ran, with the PR's number and URL once command 2 has run, and the next owed command. 'Progress' lines a stopped session wrote (rule 6) stay uncommitted and go into the first commit after command 4, with what the earlier session ran."

### L3-3 · MINOR · summary.md → Cost
- What is wrong: The rewrite dropped the line saying that Codex's two sessions have no measurement to estimate from. The summary now gives Codex's week at 91% but says nothing about the two Codex sessions still to come, which is why the plan tracks Codex usage at all.
- Evidence: `git show f7ac6f0c -- docs/supporting/release-3/summary.md` removes "Codex's two sessions and step 3's eight readers have no measurement to estimate from". summary.md:39-41 now covers only Claude. plan.md:42-43 ("The usage check says one Codex review fits"); :298 (batch 2: "two Codex sessions are still needed"). Release 2 gives no reading to go by: "It was not read after the package session" (docs/supporting/amc-builds-amc/plan.md:1085-1086).
- Suggested fix: Add to "Cost": "Codex's two sessions: no reading to go by (release 2's package session was not read)." Stay within 40 lines, for example by shortening "(usage from the status file; estimates labelled)" to "(status-file readings; estimates labelled)".

## Not checked
- Whether Codex's session can reach GitHub. `.codex/config.toml` sets only `extends = ":workspace"` and a read-only `claude` root, and network access cannot be seen without running Codex. codex-session-1.md:103-104 and :107 now cover both outcomes.
- The summary's "Now" readings (Claude week 75%, Codex week 91%). plan.md records Codex at 89% and 90% (:42, :322-323) and has no reading after lap 2. The status file as it read when f7ac6f0c was committed cannot be read again.
- Command 8's `claude --plugin-dir ~/Projects/amc-release/claude plugin details amc`, the four suites and `claude plugin validate claude`: not run. The lap is read-only and the fix did not change them.
- How `gh pr merge` behaves if GitHub completes the merge but the client reports a failure. In that case the paragraph's "Once the merge has run" depends on the fresh session checking GitHub. Testing it needs a PR, which is outward.
