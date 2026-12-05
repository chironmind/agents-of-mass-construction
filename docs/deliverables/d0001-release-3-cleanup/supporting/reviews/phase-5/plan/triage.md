---
type: log
summary: Orchestrator triage of the phase 5 plan's reviews - laps 1 and 2 found five blocking findings, all fixed, and lap 3 found them resolved with no new finding; nothing is deferred or accepted.
---

# Triage: phase 5 plan

The fenced record below binds the latest lap, lap 3. The passes of laps 1 and 2 are kept as written; their records bound `lap-1.md` (in this file's history at 36df3e39) and `lap-2.md` (at f4b40afc), each as it stood before its outcome was appended.

## Lap 1

One triage pass by the orchestrator, 2026-11-25, over the three open findings of `lap-1.md`. The severities are the reviewer's and are not changed; each was checked against HEAD before this record.

- L1-1 (BLOCKING) stays blocking. Row 3 (plan lines 183-186) has Codex drop "its own `Controller.recover` ... at every call site". `codex/scripts/amc_run.py:330-345` shows that method also archives a checkpoint, retires pending questions and restores saved answers, independent of the start journal; `codex/tests/test_questions.py:320-329` pins a saved answer surviving a crash through `resumed.recover()`. Phase 4's handoff (`phase-4/codex-handoff-1.md:102`) and the intake (`supporting/intake.md:256`) name it only as phase 5's handoff item, not as wholly removed. Dropping it would regress required resume behaviour.
- L1-2 (BLOCKING) stays blocking. Wave 3 (plan lines 194-198) runs rows 4 and 5 in parallel, and each builder stops unless `git worktree list` shows only the main checkout and its own worktree. The build stage creates each ready brief's worktree and spawns their builders in parallel (`amc-release/common/reference/stages/build.md:40-50`), so both builders see two brief worktrees and stop: wave 3 cannot be built.
- L1-3 (BLOCKING) stays blocking. Row 2 (plan lines 156-162) indexes every `GitRepo` fixture and moves only the paths S5 finds; S5 (plan line 110) matches `docs/...` paths, while `ApproveCommand`'s tests use root-level `plan.md`, `draft.md`, `glossary.md`, `a.md` and others (`common/tests/test_amc_check.py:940-1007`). With an index, `cmd_approve` refuses paths outside the active deliverable (`common/scripts/amc_check.py:1228-1229`, "Approval paths must belong to the active deliverable"), so the common suite fails at row 2.

All three go to a fresh writer of the plan, with the before revision (e11e7e6c), the reviewer's evidence and fix, and the checks that protect the plan's other rows, its leftover allowances and its 300-line cap. No finding of this subject is deferred or accepted, so `docs/KNOWN-ISSUES.md` gains nothing.

## Lap 2

One triage pass by the orchestrator, 2026-11-25, over `lap-2.md`. Lap 2 reports L1-1, L1-2 and L1-3 RESOLVED. Its two new findings are the reviewer's severities, unchanged; each was checked against HEAD before this record.

- L2-1 (BLOCKING) stays blocking. Row 2 (plan lines 164-165) has only `StatusCommand`'s walk and compact tests call the index helper. `test_open_intake_keeps_the_stage_until_done_is_committed` (`common/tests/test_amc_check.py:681-693`) writes `docs/supporting/intake.md`, an S5 path that moves under D1, with no index, so the resolver's unindexed `d0001` (`common/scripts/amc_context.py:140-141`, base `docs`) no longer finds it; `test_compact_status_is_the_current_work_only` (`:695-707`) writes and expects `docs/supporting/handoff.md`, which S5 does not match (plan line 110), so once the test is indexed status looks for D1's handoff. The common suite would fail at row 2.
- L2-2 (BLOCKING) stays blocking. Row 2 (plan lines 166-168) makes `DeliverableAttribution`'s `d0001` entry nested (`slug: first`) and moves its lap, but the fixture (`claude/tests/test_usage.py:624-631`) writes an intake only for `d0002`; `common/scripts/amc_context.py:143-145` raises "Indexed intake is missing" for a nested entry without one, until wave 4 changes that code. The Claude suite would fail at row 2.

Both go to a fresh writer of the plan, with the before revision (9dffa85a), the reviewer's evidence and fix, and an instruction to replay row 2's whole fixture change over every test file row 2 changes, so that no third gap of this kind is left. No finding of this subject is deferred or accepted, so `docs/KNOWN-ISSUES.md` gains nothing.

## Lap 3

One triage pass by the orchestrator, 2026-11-25, over `lap-3.md`. Lap 3 reports L2-1 and L2-2 RESOLVED and no new finding, so no finding is open in the review this record binds. No finding of this subject is deferred or accepted, so `docs/KNOWN-ISSUES.md` gains nothing.

```amc-review-triage
{
  "actor": "orchestrator",
  "policy": {
    "path": "docs/supporting/review-policy.md"
  },
  "review": {
    "path": "docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-5/plan/lap-3.md",
    "sha256": "b2f19927e8dc66d60e68487a61228650d99f8263fe50abaca535672832a8faeb"
  },
  "findings": []
}
```
