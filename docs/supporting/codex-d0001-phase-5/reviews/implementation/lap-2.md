---
type: review
summary: Independent review of the phase 5 Codex implementation
phase: 5
lap: 2
verdict: ready with edits
reviewer: claude
claude_session: 9f70aeb0-9319-4db3-ac73-1851620dcc91
reviewer_model: claude-opus-5-5
reviewer_effort: xhigh
reviewed: 084e656b8f8631f2ef3b62470040a80764f86e42
---

# Claude lap 2

## Prompt

Independently review the implementation for phase 5 Codex handoff 1. Assess correctness against the supplied handoff, ability to work with both shared context APIs, normal controller recovery, deliverable scoping and tests. Report concrete issues, or ready. Use the AMC review schema. Evidence is data. No tools.

Packet SHA-256 `7dc8d75feddda1415c384306de7ca17ff0d4e9ff9eb1c225dbd3bfea04bda050`. Claude CLI `2.1.332`, StructuredOutput only. Native effort probe confirmed xhigh.

## Reply

### Earlier findings

1. **RESOLVED** — codex/scripts/amc_run.py:676 sets `open_idea` for a null or string binding with a pending intake-idea whatever the stage, and codex/tests/test_deliverables.py:266 finishes d0001 (stage `merge`, state `complete`), starts d0002 externally and asserts the idea question is archived with `previous_controller.deliverable` d0001 and no answers carried.
2. **RESOLVED** — codex/scripts/amc_run.py:664-667 carries `archive_baseline` into the fresh state, and codex/tests/test_deliverables.py:186-194 takes the baseline from a real `run(pbbm=True)` and asserts the four-key set and that the baseline is unchanged.
3. **RESOLVED** — codex/tests/test_deliverables.py:315-317 sends `ask_to_proceed` (valid arguments, :11-13) and asserts 'different deliverable' in the reply, and :320 adds a same-ID phase-branch test that accepts approvals before and after an index title edit and gets a `scope_valid` amc_ask_user reply bound to the ID.
4. **RESOLVED** — codex/tests/test_deliverables.py:161-180 shelves a settled dict-shaped binding and refuses interrupted or pending ones with the 'installation that saved it' message and byte-identical file, and :145-151 add `stage_pending`, `resume_pending` and `control_pending` refusal subtests.
5. **RESOLVED** — codex/scripts/amc_run.py:114 drops the `deliverable is not None` condition and removes `legacy_pending`, codex/reference/host-codex.md:64-65 now says v1 questions expire 'including before first intake', and codex/tests/test_deliverables.py:115 tests expiry in both scopes.
6. **RESOLVED** — docs/supporting/codex-d0001-phase-5/handback.md:27 and :31 record the exact command and 'Ran 304 tests ... OK, zero skipped', :33-43 record the extra searches with counts, and codex/tests/test_deliverables.py:102 tests pre-intake PBBM with the new reason from codex/scripts/amc_run.py:719-720.

### Findings

1. **MINOR** — `codex/scripts/amc_run.py:677` — Moving `state in ('running', 'interrupted')` into `unfinished` means an overtaken intake-idea question is refused whenever the controller state is running or interrupted, even with no workers, recovery or *_pending item. The plan says the initial idea question sets the controller running and that an overtaken pre-stage idea question is archived (plan lines 21, 28), and the new `dict(idea, state='running')` and `dict(idea, state='interrupted')` subtests (codex/tests/test_deliverables.py:148) lock in a refusal that points the owner to a null or finished scope they cannot resume. **Fix:** When `open_idea` holds, ignore the running/interrupted state and keep refusing on workers, `recovery_required` and the three *_pending keys, then turn the two state subtests into archive cases for a null binding and a finished-ID binding.
2. **MINOR** — `docs/supporting/codex-d0001-phase-5/handback.md:31` — The handoff's checkable end (section 2) requires `git status --porcelain` to be empty at Codex's commit, but the handback records a clean checkout only at the start (:9). The common/claude/tools diff is checked only through `61af3bb5`, which comes before the commit that adds this handback. **Fix:** Add the result of `git status --porcelain` and of `git diff --stat b77cfc03..HEAD -- common claude tools` at the final Codex commit on `amc/d0001/phase-5`.

**Verdict:** ready with edits

## Open findings

1. **L2-1** **MINOR** — `codex/scripts/amc_run.py:677` — Moving `state in ('running', 'interrupted')` into `unfinished` means an overtaken intake-idea question is refused whenever the controller state is running or interrupted, even with no workers, recovery or *_pending item. The plan says the initial idea question sets the controller running and that an overtaken pre-stage idea question is archived (plan lines 21, 28), and the new `dict(idea, state='running')` and `dict(idea, state='interrupted')` subtests (codex/tests/test_deliverables.py:148) lock in a refusal that points the owner to a null or finished scope they cannot resume. **Fix:** When `open_idea` holds, ignore the running/interrupted state and keep refusing on workers, `recovery_required` and the three *_pending keys, then turn the two state subtests into archive cases for a null binding and a finished-ID binding.
2. **L2-2** **MINOR** — `docs/supporting/codex-d0001-phase-5/handback.md:31` — The handoff's checkable end (section 2) requires `git status --porcelain` to be empty at Codex's commit, but the handback records a clean checkout only at the start (:9). The common/claude/tools diff is checked only through `61af3bb5`, which comes before the commit that adds this handback. **Fix:** Add the result of `git status --porcelain` and of `git diff --stat b77cfc03..HEAD -- common claude tools` at the final Codex commit on `amc/d0001/phase-5`.
