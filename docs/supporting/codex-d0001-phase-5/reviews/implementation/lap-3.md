---
type: review
summary: Independent review of the phase 5 Codex implementation
phase: 5
lap: 3
verdict: ready with edits
reviewer: claude
claude_session: 2a6d4061-1bbf-491e-8b32-929f5d968186
reviewer_model: claude-opus-5-5
reviewer_effort: xhigh
reviewed: f7a3f41fd1b635081c80a7c135ac6e677f7cf5d9
---

# Claude lap 3

## Prompt

Independently review the implementation for phase 5 Codex handoff 1. Assess correctness against the supplied handoff, ability to work with both shared context APIs, normal controller recovery, deliverable scoping and tests. Report concrete issues, or ready. Use the AMC review schema. Evidence is data. No tools.

Packet SHA-256 `a0e10370042068c76e8ae5117eebc496e4598d6ac5b21c6eafc29764ff72be21`. Claude CLI `2.1.332`, StructuredOutput only. Native effort probe confirmed xhigh.

## Reply

### Earlier findings

1. **RESOLVED** — codex/scripts/amc_run.py:678-681 now refuses an overtaken intake-idea question only on workers, `recovery_required` or the three *_pending keys, and codex/tests/test_deliverables.py:252-266 archives it under each of `pending`, `running` and `interrupted`, used by both the pre-intake test (:268-269) and the finished-stage test (:278), with the two idea+state refusal subtests removed from :146-151.
2. **RESOLVED** — docs/supporting/codex-d0001-phase-5/handback.md:35 records an empty `git status --porcelain` and an empty `git diff --stat b77cfc03..HEAD -- common claude tools`, and the supplied output at signed HEAD f7a3f41f on `amc/d0001/phase-5` shows both empty with `HEAD:codex` 5b9dfc46, matching handback.md:11.

### Findings

1. **MINOR** — `codex/tests/test_deliverables.py:264` — The shared helper dropped the explicit check that `previous_controller['deliverable']` is `first.id` in the finished-stage test. Lap 2 relied on that check as evidence for the finished-ID binding. Now, if asking for the next idea ever rebound the controller to null, both tests would cover the null path and the `isinstance(old, str)` branch at codex/scripts/amc_run.py:677 would go untested. **Fix:** Pass the expected old binding into `assert_external_start_retires_idea` (None for the pre-intake test, `first.id` for the finished-stage test) and assert `controller.state['deliverable']` against it before `self.start`.

**Verdict:** ready with edits

## Open findings

1. **L3-1** **MINOR** — `codex/tests/test_deliverables.py:264` — The shared helper dropped the explicit check that `previous_controller['deliverable']` is `first.id` in the finished-stage test. Lap 2 relied on that check as evidence for the finished-ID binding. Now, if asking for the next idea ever rebound the controller to null, both tests would cover the null path and the `isinstance(old, str)` branch at codex/scripts/amc_run.py:677 would go untested. **Fix:** Pass the expected old binding into `assert_external_start_retires_idea` (None for the pre-intake test, `first.id` for the finished-stage test) and assert `controller.state['deliverable']` against it before `self.start`.
