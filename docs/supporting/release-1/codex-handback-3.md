---
type: supporting
summary: Codex's two fixes from adaptation lap 2, with stage-lock, native approval and branch-change evidence for Claude's follow-up review.
---

# Release 1 · Codex session 3 handback

Both lap-2 findings are fixed on `codex/deliverable-plan`. Work began at `7993152c`.
The signed fix commits are in order below. The commit containing this handback follows
them. [Session instructions](codex-session-3.md) · [Lap 2 findings](review/codex-adaptation-lap-2.md)

| Commit | Finding | Change |
|---|---|---|
| `c27464b8` | L2-1 · fixed | A mid-stage policy Stop or pending answer lets the stage return paused. The controller then releases the lock and leaves unfinished work for Resume. |
| `3e80c3e5` | L2-2 · fixed | A branch switch during the policy question names the branch change, preserves the answer and asks the owner to resume on the intended branch. |

## L2-1 · Stage lock and pending question

I took the reviewer's remedy. The controller catches `Pending` at the stage policy
check. It releases the lock after the server exits, the turn has completed, the stage
reports `paused` and worker tracking confirms that all workers finished. It saves any
pending question and returns before stage advancement. The controller and policy code
import the same `Pending` class when launched as a script or as a module.

- `ControllerAdoption.test_stage_stop_refuses_original_request_and_allows_paused_outcome`
  holds the lock through a branch switch and an owner Stop. It checks the refusal of a
  subsequent lock-release approval, the policy tool's reason, the committed Stop and
  the controller's lock release. The next invocation receives the policy and dirty-work
  questions, and the draft survives byte for byte.
- `ControllerAdoption.test_stage_pending_policy_answer_survives_pause_and_lock_release`
  gives “yes” on the new branch. The controller releases the lock, writes no policy or
  Stop record and saves “yes” under `unapplied_answers`. A fresh controller reads it
  and asks again. The same test passed with the controller loaded under a separate
  script module name. [Controller tests](../../../codex/tests/test_review_readiness.py)
- Three additional fixture runs checked that an active worker, unreliable worker
  tracking and a stage claiming `done` after Stop each leave the lock in place.

### Native checks

- **Git common directory.** In a disposable repository, `codex sandbox -P :workspace`
  could unlink a worktree marker. Unlinking the synthetic `.git/amc-run.lock` returned
  `EROFS` (errno 30) and left the lock in place. This checkout's active mount table
  likewise showed a writable worktree and a read-only Git common directory. An ordinary
  stage command needs additional write permission to release that lock in this profile.
- **Approval error.** I checked the upstream source tagged for the installed
  `codex-cli 0.167.2`. AMC sends a JSON-RPC error with code `-32000` and no
  turn-transition marker. For command approval the server denies execution, marks the
  command item failed and submits that decision to the thread. For file approval it
  submits a denial. Its denial reason is the generic “approval request failed”.
  The AMC policy tool now supplies the specific reason to the stage, and the controller
  prints it at the pause. This evidence comes from the tagged native handlers and the
  AMC transport test. A live model turn was not run.
  [Command handler](https://github.com/openai/codex/blob/rust-v0.167.2/codex-rs/app-server/src/bespoke_event_handling.rs#L2126-L2191) ·
  [File handler](https://github.com/openai/codex/blob/rust-v0.167.2/codex-rs/app-server/src/bespoke_event_handling.rs#L2023-L2052) ·
  [Turn-transition discriminator](https://github.com/openai/codex/blob/rust-v0.167.2/codex-rs/app-server/src/server_request_error.rs#L3-L12)

## L2-2 · Branch-change diagnostic

`ControllerAdoption.test_branch_switch_during_policy_question_explains_unapplied_answer`
switched from `main` to `amc/phase-1` while answering Adopt. It reproduced the unclear-answer
message before the fix. It now verifies the exact branch-change message, the unapplied
answer with its original question ID and the absence of a policy record on both branches.
The existing unmatched-answer and changed-scope tests also pass.
[Controller tests](../../../codex/tests/test_review_readiness.py)

## Release checks

All four suites passed at `3e80c3e5`, with no failing test IDs. Each command ran
from the repository root as `python3 -m unittest discover -s <suite>` with its own
`TMPDIR` under `~/Projects/amc-probes/release-1/codex-session-3.087qDEU0/`.

| Suite | Tests passed |
|---|---:|
| `common/tests` | 150 |
| `claude/tests` | 104 |
| `codex/tests` | 297 |
| `tools` | 31 |
| **Total** | **582** |

`python3 tools/backlog.py check` reported 57 entries and zero errors.

## Step-2 bookkeeping

The B4 touch audit flags the move of `Pending` for Claude's backlog update. The section
keys are `codex/scripts/amc_questions.py` → `(module)`, `Pending` and
`codex/scripts/amc_run.py` → `Pending`. Incremental B3 and B6 drift checks from
`7993152c` found no changed declared section. Neither fix requires a change in `common/`.
