---
type: supporting
summary: A Claude pre-review of group 4's build (B3), 2026-11-20, ahead of Codex's implementation lap 4, at the owner's request. Not ready - 1 BLOCKING (a fixed row could not settle a change-review finding, since its fix sits on an unmerged brief branch), 1 MINOR (a lap could be written over another lap's file); both fixed. The carried plan finding 1 stays deferred (known-issues line "Readiness records L1-6"). $4.97 at Opus list, measured. Not a review lap of record.
---

# Pre-review of group 4 (readiness records)

- **Asked by the owner (2026-11-20):** "Can we get opus sub agents to review what codes
  needs to review, to catch the obvious things out first, so that the codex tub is quick
  and hopefully doesn't return anything big".
- **Reviewer:** a fresh, read-only Opus 5.5 subagent. Its instructions were
  `implementation-lap-4-request.md` beside this file. Codex's pending adaptation was
  excluded from its findings.
- **Cost, measured from its transcript (73 requests):** $4.97 at list price.
  - re-reads: 11.66M tokens, $2.33
  - newly cached: 251k tokens, $1.25
  - output: 69k tokens, $1.38
- Not a lap of record. Codex's lap 4 still runs, and reads the fix commit (`Backlog: B3`).

## The reply, as returned

```json
{"verdict": "not ready", "resolved": [{"finding": 1, "status": "NOT RESOLVED", "evidence": "_listed (common/scripts/amc_readiness.py:77-90) now needs a commit in the history of src.ref or HEAD that removed the row's six-part line, but it still matches the line only by its issue and location text, so a line reworded without its row is still reported resolved; the standing deferral and its line remain (docs/KNOWN-ISSUES.md:106)."}, {"finding": 2, "status": "RESOLVED", "evidence": "The plan's Verification sends the five review triages to --review, the two amc-issue-triage records to --triage and P5 to Git history only; run read-only, each record reports its removed lines under resolved_findings with commit 30696687."}, {"finding": 3, "status": "RESOLVED", "evidence": "The plan's Verification now checks P5 implementation I1-2 in Git history only, and readiness --triage on docs/supporting/deliverables-claude/review/implementation-lap-1-triage.md still fails with 'Review lacks its final Open findings section', as the plan says it will."}, {"finding": 4, "status": "RESOLVED", "evidence": "Part 4's L2-1 bullet (plan.md:152-160) now says that a saved lap with a dated appendix computes a different hash, names project-a's check-parity-coverage lap-5, and says no saved triage or settlement binds such a hash; the 26 readable AMC triages still validate."}], "findings": [{"severity": "BLOCKING", "file": "common/scripts/amc_readiness.py", "line": 100, "problem": "Workflow: plan part 1 (owner answer A2) and readiness.md 'Accepted, fixed, and removing a line' let a finding be settled by a `fixed` row: fixed with no further lap, including at the lap limit. For a change, build.md steps 5 and 6 put the fix on the brief branch in its worktree and merge that branch only once effective readiness is complete. Trigger: a `fixed` row for a phase-N/wave-M/<slug> finding whose fix_commit is on the brief branch, which is not merged yet. Impact: `_answered` requires fix_commit to be an ancestor of the main checkout's HEAD. So `readiness` raises 'The fix commit must be a full hash in the project history' and `status` reports the subject unsettled and holds the build stage. The merge that the gate guards never comes, so the `fixed` disposition cannot settle any change-review finding without breaking step 6's order. That includes the project-a case of a wave subject past its limit. Evidence: a probe on the SmallRow fixtures (fix committed on a branch, triage and decision on the trunk) raised that error, and it passed only after `git merge`. Severity: one of the four planned dispositions does not work for the main kind of review, so the change does not work as planned. It is not a regression: the removed settlement path had the same ancestry rule. Document subjects are unaffected.", "fix": "Accept a full-hash fix_commit that names a commit contained in HEAD or in a local branch (for example `git for-each-ref --contains <hash> refs/heads` is non-empty). Update readiness.md:83 to match, and add a SmallRow test with the fix on an unmerged brief branch."}, {"severity": "MINOR", "file": "common/scripts/amc_check.py", "line": 814, "problem": "Requirement: stage-common.md:276 and review_admission's docstring say a committed lap is never written a second time. Trigger: laps 1 and 2 are committed, then `<check> review ... --lap 3 --out <subject>/lap-2.md --previous <subject>/lap-2.md` runs with plain metadata as the Claude edition's codex-meta writes it, with no review_scope. Impact: admission checks --lap, which is 3 and so the next lap, while the file written is the one named by --out. Only validate_review_scope compares the two, and it runs only when the metadata has a review_scope. So the committed lap-2.md is overwritten with a file whose frontmatter says lap 3, and _subject_laps then refuses every later admission for that subject. Evidence: a probe on the LapPastTheLimit fixtures exited 0 and left lap-2.md modified. Severity: it needs an operator error, Git can restore the file, and before this change any lap could be overwritten, so it is not a regression.", "fix": "In cmd_review, before admission, refuse when the lap number in the --out filename (already matched by review_location) differs from --lap, and add a test with plain metadata."}]}
```

## Triage (the orchestrator's, one pass)

| Item | Disposition |
|---|---|
| Carried finding 1 (NOT RESOLVED) | Stays deferred, as triaged at plan lap 3. The known-issues line "Readiness records L1-6" covers it, and nothing in this change makes it worse. |
| BLOCKING, `fixed` rows on a brief branch | Fixed. `_in_history` accepts a `fix_commit` in the history of the ref read or on a local branch. `readiness.md` names that. The test `SmallRow.test_a_fix_on_an_unmerged_brief_branch_settles_the_finding` passes with the fix only on the brief branch, and is refused again once that branch is deleted. Codex's git hook does not yet classify `for-each-ref` (nor the existing `merge-base`) as reads; this is noted in its handover. |
| MINOR, a lap written over another | Fixed. `cmd_review` refuses an `--out` that is not `lap-<--lap>.md`, before admission, in the ledger's existing wording. The test `LapPastTheLimit.test_lap_k_is_never_written_over_another_laps_file` covers it. |

Suites after the fixes, with TMPDIR under `~/Projects/amc-probes/`: common 150 OK, Claude 104
OK; Codex 58 failing, the same set by test id as before.
