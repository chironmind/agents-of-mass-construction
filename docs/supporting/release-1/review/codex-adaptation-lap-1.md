---
type: supporting
summary: Review lap 1 of Codex's release-1 adaptation (plan.md step 2), 2026-11-21, by a fresh read-only Claude reviewer on Opus 5.5. Ready - no BLOCKING finding, 8 MINOR. One is settled in the backlog (B3); three are known-issues lines; four are deferred into B13. Changed the same day at the owner's word: all eight go to Codex to fix before the release, in codex-session-2.md, and step 2 repeats on its commits. $6.35 at Opus list, measured.
---

# Review of Codex's adaptation, lap 1

- **Why:** step 2 of `docs/supporting/release-1/plan.md`, approved by the owner on
  2026-11-21. Codex wrote the adaptation (`d8541ee4`, `4435cb29`, `459498e2`, handback
  `d96ee850`), so the reviewer is from the other vendor (RULE-3).
- **Reviewer:** one fresh, read-only Claude subagent on `claude-opus-5-5`. Its instructions
  were `codex-adaptation-lap-1-request.md` beside this file.
- **Run:** 2026-11-21, about 16 minutes, 98 tool calls. It ran two probes under
  `~/Projects/amc-probes/release-1/adaptation-review/` (removed after) and wrote nothing in
  the repository.
- **Cost, measured from its transcript** (`agent-a514565c9a920d35c.jsonl`, 91 requests,
  summed per message id): $6.35 at list price. The estimate given before it ran was $5, in
  a range of $4 to $7.
  - re-reads: 15.93M tokens, $3.19
  - newly cached (5-minute): 282k tokens, $1.41
  - output: 88k tokens, $1.75

## The reply, as returned

```json
{"verdict": "ready", "resolved": [], "findings": [{"severity": "MINOR", "file": "codex/scripts/amc_policy_adoption.py", "line": 128, "problem": "session.md 'Asking the user' says every answer is recorded word for word, and readiness.md offers two options. An answer to the policy question that matches neither Adopt nor Stop (for example 'yes'), or one whose question scope changed, makes adoption_check clear the pending question and return False, so the run prints only 'AMC paused' and keeps the owner's words nowhere. I ran this: a probe on ControllerAdoption's fixture with the answer 'yes' returned 'paused' with no output, no policy file, no decision record and no pending question. MINOR because nothing is adopted and the next command asks again.", "fix": "When reply['choice'] is neither 'Adopt' nor 'Stop', keep the policy question pending, move pending['received'] into pending['unapplied_answers'] so that the next run asks afresh, save, and raise Pending('Answer Adopt or Stop; your answer was kept and not applied'), and add a ControllerAdoption test that controller(['yes']).run(pbbm=True) writes no record and keeps the answer in the state."}, {"severity": "MINOR", "file": "codex/scripts/amc_run.py", "line": 219, "problem": "session.md 'The loop' step 7 runs Read and Adopt again when a stage's branch step changes the branch. The controller does this only when the stage model calls amc_check_review_policy, as the prompt at line 643 asks, and never checks the branch itself, so a model that skips the call drafts, gates and records stage decisions on a branch with no adoption record. I read this and did not run it. MINOR because shared review_admission still refuses every lap there. Q1: no path admits or records a lap without the committed record, or past the limit without the committed answer, because subject_scope, Session.packet, _qualify and the recording wrapper (through cmd_review) all reach review_admission and take its limit.", "fix": "Save in the controller state the branch on which adoption_check last returned True, and in Controller._request, before serving amc_ask_user, item/tool/requestUserInput and approval requests, run adoption_check(self) when `git branch --show-current` differs; when it returns False, refuse the request with 'Review policy not adopted on <branch>: release the stage lock and return paused', and add a test that switches branch inside a fake stage without calling the tool."}, {"severity": "MINOR", "file": "codex/tests/test_review_sessions.py", "line": 534, "problem": "The removed test test_bare_parent_pair_is_refused_before_either_native_adapter checked, for both providers, that a lap whose native frontmatter has lost its sidecar stops review_selected before any invoke or AppServer call. That refusal is still required, but its replacement, test_native_missing_sidecar_refuses, calls prior_lap directly, so no remaining test proves that no provider is dispatched. I read this: grep finds no other test asserting the no-dispatch refusal. MINOR because subject_scope calls prior_lap on every lap before dispatch today.", "fix": "Extend test_native_missing_sidecar_refuses to commit the sidecar deletion, then call review.review_selected(self.root, 'Review', ['value.txt'], subject=self.scope['subject'], lap=2) once on the Claude route and once with usage.budget patched to stop Claude, and assert the 'missing its metadata sidecar' CheckError while review.invoke and amc_review_codex.AppServer are patched to raise AssertionError if called."}, {"severity": "MINOR", "file": "codex/scripts/amc_review.py", "line": 47, "problem": "The only test of an explicit `--input claude-plugin:<path>` input was test_foreign_plugin_is_explicit_and_new_host_can_record_followup, which was removed with the marker. evidence() still supports that input, and host-codex.md 'Cross-host review history' (lines 373-377) still says a same-named Codex file 'does not satisfy that foreign boundary', a boundary that only marker laps produced and that prior_lap no longer returns; line 237 still speaks of 'subject-specific owner-authorized extra laps'. I read this: git grep at d96ee850 finds no codex test using 'claude-plugin:'. MINOR: a live path is untested and the text is stale, but I saw no wrong behaviour.", "fix": "Either add a test that evidence() labels a `claude-plugin:` input whose plugin root carries `.claude-plugin/plugin.json` as source 'claude-plugin' and that the lap records and passes verify_lap, or remove that input support; and rewrite host-codex.md lines 373-377 to say that a Claude-edition lap has no sidecar and gets a fresh complete baseline with all its carried findings, and line 237 to say that a lap past `review_laps` needs the owner's answer committed on the previous lap."}, {"severity": "MINOR", "file": "codex/scripts/amc_policy_adoption.py", "line": 85, "problem": "session.md 'Adoption check' goes on from Recover to Read and Adopt after a Keep. recover_records instead returns False after keeping an interrupted Stop decision record (lines 104-108 do the same after a checkpointed Keep), so the run ends instead of asking, and the handback says the requests are covered without naming this difference. I ran this: an interrupted Stop followed by Keep committed 'policy: not adopted' and paused, and the next run asked again and adopted. Q2: no Stop or interruption left a state treated as adopted, because policy() needs the committed, unchanged record and a Stop never writes it. MINOR because the behaviour honours the owner's Stop.", "fix": "State in host-codex.md 'Review readiness' that keeping an interrupted Stop record completes that Stop and ends the run, with the next command asking again, and list this in the handback as a difference from session.md for the Claude side to adopt or reject."}, {"severity": "MINOR", "file": "codex/scripts/amc_review_session.py", "line": 189, "problem": "The readiness-records note requires a key computed for a saved session to keep matching. Session.__init__ and recorded() (line 414) keep the null slot, so by reading the keys still match, but no Codex test pins the key: the only test that compared keys (the split child baselines test) was removed. I read this: grep finds no test of `.key` or `hashed([`. MINOR because a later edit could orphan saved review-session indexes without any test failing.", "fix": "Add a ProductionSession test asserting that sessions.Session(self.root, self.scope, self.binding, None, []).key == sessions.hashed([sessions.sha(str(state.common_dir(self.root))), 'continuity-test', None, None]), and that an index saved under that name is found as a continued session."}, {"severity": "MINOR", "file": "codex/scripts/amc_review_session.py", "line": 663, "problem": "_qualify now catches check.CheckError from the fixture's review_admission, but proof['reason'] keeps the message only for a ValueError, and CheckError subclasses Exception, not ValueError. An admission refusal in the continuity probe is therefore saved with reason 'CheckError' and no text. I read this and did not run it. MINOR: only the diagnostic is lost, and the probe still ends unqualified before any native request.", "fix": "Change the condition at line 663 to isinstance(error, (ValueError, check.CheckError)) so that the refusal text is kept in proof['reason']."}, {"severity": "MINOR", "file": "docs/supporting/release-1/codex-handback-1.md", "line": 81, "problem": "The session prompt asks each commit to carry its group's Backlog line. d8541ee4 (B3) on its own leaves ReadinessSessionStatus calling the removed check._split_review_hash (test_review_readiness.py:33 at that commit) and host-codex.md still describing the extra-lap-N.json receipt and the partition process; both are fixed only in 4435cb29, under Backlog: B4. I read this with git show; the handback's section lists otherwise match `backlog.py touched` per commit. MINOR bookkeeping: the handback says where these changes landed, but not that the Codex suite passes only from 4435cb29.", "fix": "Add one line to the handback's 'Scope and step-2 bookkeeping' saying that the Codex suite passes only from 4435cb29, and that 4435cb29 also carries B3's host-codex.md 'Review lap' passages and the ReadinessSessionStatus rename."}]}
```

## The two explicit questions

The reviewer answered them inside findings 2 and 5:
- **A lap without the record, or past the limit without the answer:** no path admits or
  records one. `subject_scope`, `Session.packet`, `_qualify` and the recording wrapper all
  reach the shared `review_admission` and take its limit.
- **A Stop or an interruption treated as adopted:** none. `policy()` needs the committed,
  unchanged record, and a Stop never writes it.

## Triage (the orchestrator's, one pass)

No finding is BLOCKING, so nothing is handed to Codex before the release and step 2 does not
repeat. Claude does not edit `codex/` (RULE-37), so each `codex/` finding is deferred. The
owner schedules deferred work.

| # | Finding | Disposition |
|---|---|---|
| 1 | An answer to the policy question that is neither Adopt nor Stop is dropped | Deferred: `docs/KNOWN-ISSUES.md`, "Codex adaptation L1-1". Nothing is adopted and the next command asks again. |
| 2 | The check after a branch step runs only when the stage model calls the tool | Deferred: `docs/KNOWN-ISSUES.md`, "Codex adaptation L1-2". The shared admission still refuses every lap on a branch with no record. The Claude edition's step 7 is followed by a model too. |
| 3 | No test proves a native lap missing its sidecar stops before a provider is dispatched | Deferred into B13 ("What is known"), which decides where the continuation machinery lives. |
| 4 | The `claude-plugin:` input has no test; two host-file passages are stale | Deferred into B13. |
| 5 | Keeping an interrupted Stop ends the run, where `session.md` goes on to ask | Deferred: `docs/KNOWN-ISSUES.md`, "Codex adaptation L1-5". The Stop is honoured either way. `session.md` is not changed: the case has not happened in a run (RULE-20). |
| 6 | No test pins a saved session's key | Deferred into B13. |
| 7 | `_qualify` saves an admission refusal without its text | Deferred into B13. |
| 8 | The handback does not say the Codex suite passes only from `4435cb29` | Settled in the backlog: B3's "What is known" says which of its changes landed in `4435cb29`, and that the suite passes only from there. The handback is Codex's record and is left as written. |

## Changed at the owner's word (2026-11-21)

Shown this triage, the owner answered: "Let's ask codex to fix the minor issues this time".

- All eight findings are handed to Codex in `docs/supporting/release-1/codex-session-2.md`,
  which the owner starts. Its commits carry `Backlog: B4` for findings 1, 2 and 5, and
  `Backlog: B3` for findings 3, 4, 6 and 7.
- Step 2 then repeats on those commits: the handback, the four suites, `commits`, `drift`
  and a follow-up review lap.
- The three known-issues lines and B13's bullet stay until then, because each describes the
  code as it is today. Each is removed in the commit that records its fix as checked. A
  finding Codex leaves unfixed keeps its line.
- Finding 8 stays settled in B3 as well: its note is true whether or not the handback gains
  its line.
- Finding 4 has two remedies. The prompt asks for the first, the test and the corrected
  text: removing the `claude-plugin:` input would decide a review input, which is B13's.

## Checks at this step

- **Suites** at `d96ee850`, with `TMPDIR` under `~/Projects/amc-probes/release-1/`: common
  150, Claude 104, Codex 287 and `tools` 31, all OK. No failing Codex test is left. They
  passed again after this step's edits, which change no script.
- **Signatures:** Codex's four commits are signed and carry their `Backlog:` lines. The range
  touches only `codex/`, `docs/supporting/codex-usage-feedback/` and the handback note.
- **`commits B3`, `commits B4`:** B3 and B4 now declare the `codex/` sections the commits
  show, in place of whole files. Every touched section is declared. `commits B3` notes two
  sections as declared, not touched, because their changes landed in `4435cb29` under
  `Backlog: B4`.
- **`overlaps`:** `codex/reference/host-codex.md` → "Review lap" is shared by B3, B4 and
  B13; `codex/scripts/amc_review_session.py` by B3 and B13 (B13 declares it whole). B13 is
  not planned.
- **`drift`, since `ccffab4b`:** B4 and B6, no change. B3: `4435cb29` changed
  `host-codex.md` → "Review lap". Read: it is B3's own handed-over change. The partition
  process, the active-split paragraph and the `extra-lap-N.json` paragraph are gone, with a
  pointer to step 6 of "Review lap" in `stage-common.md`.
- **`check`:** 57 entries, 0 errors.
