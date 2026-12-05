---
type: supporting
summary: Review lap 2 of Codex's release-1 adaptation (plan.md step 2, repeated), 2026-11-21, by a fresh read-only Claude reviewer on Opus 5.5. Ready - all 8 findings of lap 1 RESOLVED, no BLOCKING finding, 2 new MINOR in the fixes (a refused stage can end with its run lock held; a wrong message when the branch changes during the policy question). Both are known-issues lines until fixed: asked, the owner chose that Codex fixes both before the release (codex-session-3.md). $3.45 at Opus list, measured.
---

# Review of Codex's adaptation, lap 2

- **Why:** step 2 of `docs/supporting/release-1/plan.md`, repeated on the commits of Codex's
  session 2 (`045c8dd8`, `10389ce5`, `228bcf49`, handback `b541acd3`). At the owner's word
  ("Let's ask codex to fix the minor issues this time") Codex fixed lap 1's eight findings.
- **Reviewer:** one fresh, read-only Claude subagent on `claude-opus-5-5`. Its instructions
  were `codex-adaptation-lap-2-request.md` beside this file.
- **Run:** 2026-11-21, about 13 minutes, 58 tool calls. It ran probes under
  `~/Projects/amc-probes/release-1/adaptation-review-2/` (removed after) and wrote nothing in
  the repository.
- **Cost, measured from its transcript** (`agent-ac729586cebd37e10.jsonl`, 56 requests,
  summed per message id): $3.45 at list price. The estimate given before it ran was $3.50,
  in a range of $2.50 to $5.
  - re-reads: 6.33M tokens, $1.27
  - newly cached (5-minute): 178k tokens, $0.89
  - output: 65k tokens, $1.29

## The reply, as returned

```json
{"verdict": "ready", "resolved": [{"finding": 1, "status": "RESOLVED", "evidence": "codex/scripts/amc_policy_adoption.py:46-59 and :73-74 move an unmatched or scope-invalid answer into a new pending question's unapplied_answers under a fresh ID and raise Pending, nothing reads unapplied_answers to apply it, and the tests at codex/tests/test_review_readiness.py:90 and :110 would fail at f0b2f313, which returned 'paused' and dropped the words."}, {"finding": 2, "status": "RESOLVED", "evidence": "codex/scripts/amc_run.py:224-228 and :285-299 run adoption_check before every amc_ask_user, requestUserInput and approval request once the branch differs from policy_branch, and codex/tests/test_review_readiness.py:230 switches branch inside a fake stage without the tool and asserts that the copied record is in HEAD before each request is answered; a new defect in the refusal path is reported below."}, {"finding": 3, "status": "RESOLVED", "evidence": "codex/tests/test_review_sessions.py:571 commits the sidecar deletion and calls review_selected for lap 2 under both budget patches, asserting the missing-sidecar CheckError while invoke and amc_review_codex.AppServer are never called; both attempts stop in prior_lap at codex/scripts/amc_review.py:643, before routing."}, {"finding": 4, "status": "RESOLVED", "evidence": "codex/tests/test_review_sessions.py:223 records a manifest-backed claude-plugin: input and checks its packet label, verify_lap, and its source, path and hash in the sidecar, and codex/reference/host-codex.md:239 and :376-379 now match review_admission and prior_lap."}, {"finding": 5, "status": "RESOLVED", "evidence": "codex/reference/host-codex.md:158-159 says that keeping an interrupted Stop record commits it and ends the run, with the next command asking again, which matches recover_records at codex/scripts/amc_policy_adoption.py:100-108, and codex-handback-2.md under 'Shared procedure' names the difference from session.md."}, {"finding": 6, "status": "RESOLVED", "evidence": "codex/tests/test_review_sessions.py:211 pins Session.key to hashed([sha(common_dir), subject, None, None]), the key built at codex/scripts/amc_review_session.py:189, and resumes the recorded index as a continued session."}, {"finding": 7, "status": "RESOLVED", "evidence": "codex/scripts/amc_review_session.py:663-664 now keeps the text of a CheckError, and codex/tests/test_review_sessions.py:202 asserts the exact admission reason with review.review never called; at f0b2f313 the reason would have read 'CheckError'."}, {"finding": 8, "status": "RESOLVED", "evidence": "docs/supporting/release-1/codex-handback-1.md:78 says that the Codex suite passes only from 4435cb29 and that this commit carries B3's 'Review lap' passages and the _review_hash rename, and git show 4435cb29 -- codex/tests/test_review_readiness.py confirms the rename."}], "findings": [{"severity": "MINOR", "file": "codex/scripts/amc_run.py", "line": 288, "problem": "Workflow: session.md 'Run lock' requires the stage to release its lock before the run ends, and the refusal text tells the stage to 'release the stage lock and return paused'. Trigger: once stage_policy has set policy_stop (the owner answers Stop on a changed branch), it refuses every later gated request, including the commandExecution approval the stage needs to run the lock release or commit its checkpoint; separately, a Pending from adoption_check (the owner answers 'yes', or the scope changes during the mid-stage policy question) escapes Controller.request, which catches only ValueError, KeyError and TypeError, and AppServer.pump re-raises it, killing the stage mid-turn. Impact: the run ends 'AMC stopped: Stage did not save a clean checkpoint and release its run lock' (or ends on the Pending text) with amc-run.lock held, and the next run must ask 'workers stopped; resume' and 'release verified stale lock' before it asks the policy question again. At f0b2f313 a false proceed left approvals served, so the stage could pause cleanly. Evidence: I ran a probe on the ControllerAdoption fixture in which a fake stage writes amc-run.lock, switches to an unadopted amc/phase-2 and gets the answer Stop; its release approval was refused with the policy_stop text, run raised that ValueError, the lock remained and the state was 'interrupted'. I read the Pending path and did not run it. I did not check whether the native sandbox needs an approval to write the git common directory, or how the native app-server treats a JSON-RPC error reply to an approval; test_stage_stop_refuses_original_request_and_allows_paused_outcome passes only because its fake stage holds no lock. MINOR: a mid-stage policy question arises only when neither the new branch nor its source branch holds a record, the owner's Stop is honoured, nothing is adopted or recorded, and Resume recovers with the owner's confirmation.", "fix": "In Controller.stage_policy, catch Pending from adoption_check and treat it as a failed check: set self.policy_stop to 'Review policy question pending on <branch>: <message>; return paused', return False, and leave the saved retry question in state. In Controller.run, when self.policy_stop is set and the completed turn returned paused with no workers, unlink amc-run.lock in the controller after the server context exits instead of raising 'Stage did not save a clean checkpoint and release its run lock', and leave any uncommitted work for the next run's Resume question. Change the refusal text to 'Review policy not adopted on <branch>: return paused; the controller releases the stage lock', and change the 'Review readiness' sentence in codex/reference/host-codex.md to match. Add two ControllerAdoption tests whose fake stage writes amc-run.lock and switches to an unadopted branch: one answers Stop and has its release approval refused, the other answers 'yes'. Both must end 'paused' with no lock, and in the 'yes' test the answer must be in the pending question's unapplied_answers."}, {"severity": "MINOR", "file": "codex/scripts/amc_policy_adoption.py", "line": 73, "problem": "Requirement: a refusal tells the owner why their answer was not applied. Trigger: the branch changes while the policy question is open. ask() now sends this case to retry_policy_answer even after a valid Adopt or Stop, so the owner is told 'Answer Adopt or Stop; your answer was kept and not applied', and the earlier 'Branch changed during the policy question. Resume on the intended branch.' can no longer be reached for kind 'policy'; no test covers this path. Evidence: I ran a probe whose input function switches to amc/phase-1 and answers 'Adopt'; run raised that Pending, the retry's context was amc/phase-1 and its unapplied_answers held ['Adopt']. MINOR: only the diagnostic is wrong; no authority is applied and the next run asks again.", "fix": "Give retry_policy_answer a message parameter. When ask() finds current_branch != branch, raise Pending('Branch changed during the policy question; your answer was kept and not applied. Resume on the intended branch.'), and keep 'Answer Adopt or Stop; your answer was kept and not applied' for an unmatched choice. Add a ControllerAdoption test whose input function switches branch and answers 'Adopt', asserting that message, that no policy record is written and that the answer is in the pending question's unapplied_answers."}]}
```

## Triage (the orchestrator's, one pass)

**Lap 1's findings.** All eight are RESOLVED, so their records are closed:

| # | Record closed |
|---|---|
| 1 | The known-issues line "Codex adaptation L1-1" is removed. |
| 2 | The known-issues line "Codex adaptation L1-2" is removed. New finding 1 below is a defect in this fix. |
| 3, 4, 6, 7 | B13's bullet is removed. |
| 5 | The known-issues line "Codex adaptation L1-5" is reworded. The finding is resolved: the Codex host file now says what its edition does. The difference between the editions remains and stays on the list. `session.md` is not changed in this release: the case has not happened in a run (RULE-20). |
| 8 | Nothing to close. B3's note stays true. |

**The two new findings.** Both are MINOR and both are in `codex/`, which Claude does not
edit (RULE-37).

| # | Finding | Disposition |
|---|---|---|
| 1 | After a Stop, or an unclear answer, to a policy question asked inside a stage on a changed branch, the stage cannot release its run lock, and the run ends stopped with the lock held | `docs/KNOWN-ISSUES.md`, "Codex adaptation L2-1". The reviewer's severity is kept. The fix for lap 1's finding 2 brought it in: at `f0b2f313` the stage could pause cleanly. The reviewer: a policy question inside a stage arises only when neither the new branch nor its source branch holds a record. The next run recovers with two questions. |
| 2 | A branch change while the policy question is open gives the message for an unclear answer | `docs/KNOWN-ISSUES.md`, "Codex adaptation L2-2". Only the message is wrong. No answer is applied, and the next run asks again. |

The owner is asked whether Codex fixes these two before the release, as it did lap 1's, or
whether they stay on the list. The lines stay either way until a fix is checked.

## The owner's choice (2026-11-21)

Asked, with the two findings set out in the chat first:

> Codex's fixes were reviewed ready, with all 8 findings resolved, but the review found 2
> new minor issues inside those fixes: a rare case where a Codex run ends with its lock
> still held (L2-1), and a wrong message when the branch changes during the policy question
> (L2-2). Should Codex fix these two before the release?

The options:
- **Codex fixes both (Recommended):** "I write codex-session-3.md for you to start in Codex.
  When it hands back, I run a narrow follow-up lap on just these two fixes: about $3 for the
  reviewer and about $2 of this session, at list price. Step 3a waits until then."
- **Leave both on the list:** "They stay as the known-issues lines 'Codex adaptation L2-1'
  and 'L2-2', already committed. No further Codex session before the release. Step 3a
  (Codex's review lap 4 of group 4) is next, at your word."

The answer: "Codex fixes both (Recommended)".

So both findings are handed to Codex in `docs/supporting/release-1/codex-session-3.md`, with
`Backlog: B4`. Step 2 repeats on its commits, with a lap 3 on those two fixes only. The two
lines stay until each fix is checked.

## Checks at this step

- **Suites** at `b541acd3`, with `TMPDIR` under `~/Projects/amc-probes/release-1/`: common
  150, Claude 104, Codex 295 and `tools` 31, all OK. After this step's edits, which change
  no script, the common, Claude and `tools` suites passed again.
- **Signatures:** Codex's four commits are signed and carry their `Backlog:` lines. The range
  touches only `codex/` and Codex's two handback notes.
- **`commits B3`, `commits B4`:** the new sections are declared. B3 gains `host-codex.md` →
  "Cross-host review history" and `test_review_sessions.py` → (module). B4 gains
  `amc_rpc.py` and three `Controller` sections of `amc_run.py`. Every touched section is
  declared.
- **`overlaps`:** unchanged for `codex/`.
- **`drift`, since `f0b2f313`:** B3 and B6, no change. B4: `045c8dd8` changed
  `host-codex.md` → "Review lap". Read: one sentence now says a lap past `review_laps`
  needs the owner's answer committed on the preceding lap, as "Review lap" step 6 of
  `stage-common.md` does.
- **`check`:** 57 entries, 0 errors.
