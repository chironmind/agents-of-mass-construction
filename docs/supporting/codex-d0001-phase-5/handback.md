---
type: log
summary: Phase 5 Codex handoff 1 implementation, search results, review and wave 3 handback.
phase: 5
---

# Phase 5 Codex handback

Branch `amc/d0001/phase-5`. Start `b77cfc03396d0ecfdf2df033f11403c8986b5330`. The wave 1 and 2 briefs were merged. The phase checkout was clean and was the only worktree. There were no brief branches.

The signed implementation is `69ff8b3e7db10b3ed341c6e7acd49514ba60f6c6`, Codex tree `f326d341cb0aa23a97ab0800c32275b8b50ca698`. The [plan](plan.md) and its [four review laps](reviews/plan/) are signed in `00607ae1`. Claude's fourth plan lap returned ready with no open findings.

Claude's [fifth implementation lap](reviews/implementation/lap-5.md) returned **ready**, with all findings resolved. It verified the final tree and the full-suite result at signed handback `e0218551`. The Codex handoff is complete. Wave 3 can begin on this phase branch.

The [first implementation review](reviews/implementation/lap-1.md) returned ready with edits on `84a72f24`. The first correction is `61af3bb5`. The [second implementation review](reviews/implementation/lap-2.md) closed all six earlier findings and requested two edits, addressed in `16669026` and its handback.

The controller uses the shared start and records the resulting ID. A first intake asks for the idea, preserves its decision at project scope and commits the new deliverable. On resume, same-deliverable questions retain their answer and record. A later deliverable starts with its own decisions, review ledger, assets and grants. A refused start names the idea decision. The owner can resolve the refusal and supply the idea explicitly. Codex's host-switch CLI, hooks and transition journal reader have been removed.

## Checks

The searches are the exact commands in the [handoff](../../deliverables/d0001-release-3-cleanup/phase-5/codex-handoff-1.md), section 5. Counts are matching lines and files.

| Search | At start | At implementation |
|---|---:|---:|
| C1 | 43 / 12 | 0 / 0 |
| C2 | 43 / 7 | 0 / 0 |
| C3 | 18 / 17 | 0 / 0 |
| C4 | 106 / 13 | 0 / 0 |
| Run recovery calls | 22 / 5 | 22 / 5 |

The suite command was `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests`, with a disposable TMPDIR under `~/Projects/amc-probes`. At `84a72f24` it ran 300 tests in 162.121 seconds, OK, zero skipped. This included the saved-answer publication crash, linked-checkout review and recovery, scoped brief markers, and exits on both sides of the shared start commit. A development run had reported “Qualification binding changed during probes” while the source was being edited. The probe passed on the signed tree.

After lap 1, the focused deliverable and question suites ran 59 tests in 11.333 seconds, OK. They exercise a separately started intake overtaking either the first or a later pending idea, preserving the archive recovery baseline, and refusing to shelve unfinished work. They also check actual approval requests on a phase branch before and after a title edit, rejection of another deliverable's request, expiry of unscoped questions in both scopes, and preservation of PBBM input before first intake.

On signed implementation `61af3bb5`, the full suite printed `Ran 304 tests in 153.871s` and `OK`, zero skipped. The extra searches below and all section 5 counts were repeated on that tree. `git diff --stat b77cfc03..61af3bb5 -- common claude tools` returned no paths.

After lap 2, the three focused recovery tests passed. A pending intake-idea question exists before stage dispatch, which clears it. The tests resume after an external first or later intake with each saved state label (`pending`, `running`, `interrupted`). Remaining workers, recovery and parked questions still prevent rollover.

The intermediate run at `16669026` printed `Ran 304 tests in 148.934s` and `OK`, zero skipped.

The [third implementation review](reviews/implementation/lap-3.md) confirmed both lap 2 fixes at signed handback `f7a3f41f` and requested an explicit check on the fixtures' original deliverable IDs. Both tests passed with that assertion. They verify a null ID before first intake and the completed deliverable's ID before the next intake.

The [fourth implementation review](reviews/implementation/lap-4.md) confirmed the assertions on `69ff8b3e` and requested the full suite result for its tree. At that commit on `amc/d0001/phase-5`, C1–C4 returned zero matches and the recovery search returned 22 lines in five files. Both `git status --porcelain` and `git diff --stat b77cfc03..HEAD -- common claude tools` exited successfully with empty output.

At `69ff8b3e`, on Codex tree `f326d341cb0aa23a97ab0800c32275b8b50ca698`, `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests` exited 0. It printed `Ran 304 tests in 151.427s` and `OK`, zero skipped.

The following extra searches used `git grep -inE`. Counts are matching lines and files.

- In `codex/`, `index_hash|--boundary|amc-transition[.]json|require_transition_finished|\bscoped[(]` returned 0 / 0. The prose search `host takeover|host transfer|on takeover|host transition|legacy layout|unindexed` returned 1 / 1, the maintainer's charter line below.
- In `codex/scripts` and `codex/tests`, the following pattern for paths built from components returned 0 / 0.

  ```text
  ['"]docs['"]\s*/\s*['"](spec[.]md|risks[.]md|phase-|design|supporting)['"]|['"]amc-runs['"]\s*/\s*f?['"]phase
  ```

- In those same directories, `docs/supporting/(handoff[.]md|executions)` returned 24 / 11. All are project-wide execution evidence. `amc[-/]worktrees` returned 5 / 2, all test worktree locations.
- In `codex/scripts`, `[.]slug\b` returned 4 / 3. The four checks are named below.

## Unsettled

- Baseline counts match the handoff. No C2 or C4 lines remain. No Codex caller reads a deliverable's layout key, index digest or missing index to select a records folder.
- Wave 2 common still returns a slugless context before first intake. `amc_state.context` treats it as absent, `amc_state.decision_roots` and `amc_sites.projection` omit it from enumeration, and `amc_review_records.validate_review_scope` requires a scoped canonical destination. Wave 5's null context and empty history are the permanent shared interface. Project-wide execution evidence and project decisions continue to work before intake.
- The maintainer-owned Codex charter still describes host transfer in RULE-31. The text belongs to the maintainer's charter sitting. The phase 5 handoff removes the implementation.
