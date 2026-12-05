---
type: log
summary: PBBM continuation validation and retained failures; final acceptance still requires a demo with the refreshed package.
status: 162 tests pass; Claude ready; live user-reply probe pending
---

# Validation

The deterministic fixtures exercise a single guided invocation through four distinct
native-client thread IDs, with plan and merge approvals, and one-shot runs covering
either one or both synthetic phases. They use actual Git branches, committed documents,
approval receipts and status computation; model output alone does not advance stages.
They also cover saved-plan reuse, explicit stops, stale receipts, ambiguous setup,
PR-mode limits, dirty recovery, host permissions, typed pending questions and the
ignore-rule check on main. An open private log remains ignored during local merge.

Transport tests use a real subprocess PTY. Stderr is framed as progress; terminal echo
and canonical input are disabled, and a reply over 6,000 characters survives unchanged.
EOF retains the pending question. Malformed JSON, empty replies and wrong question IDs
emit a rejection and repeat the same question without stopping its stage. None infer
consent. The skill validator passes. `git diff --check` passes.

`native-probe.json` records two actual independent Codex 0.166.0 threads using
gpt-6.1-sol / high, each with a dynamic-tool question round trip. These first replies
were synthetic fixture responses, not owner authority. `chat_probe.py` separately
exercises the real exec/write-stdin handle across an actual user question, with one
fresh native test thread before and after the reply. Its host handle is saved under
the fixture's ignored supporting/temp evidence. That interactive probe is pending the
user's answer; do not count it as passed yet. Forced context compaction and indefinite
host process retention are not tested; recovery documentation does not promise either.

## Retained failures

- `private/pbbm-tests-first.log`: question event used `kind` both positionally and
  as the question type. Fixed by naming the event type separately. The first actual
  chat-probe attempt reproduced it; all its streams/manifest remain in
  `private/chat-probe/`. No user question or answer completed in that attempt.
- `private/pbbm-tests-second.log`: all 17 initial targeted tests pass after that fix.
- `private/full-suite-first.log`: recovery state test failed. The new typed question
  replaced the prior interrupted marker; the fix persists `recovery_required` and
  the original stage question across EOF, with a regression test. The old test now
  checks the new representation and still requires another real confirmation.
- `private/full-suite-second.log`: all 155 tests pass before implementation review.
- `private/entry-point-tests.log`: 19 targeted tests pass, including the complete chat
  adapter entry point with framed startup diagnostics and all four stages.
- `private/full-suite-third.log`: the committed-spec guard correctly rejected an
  uncommitted approval; the new test expected a later error message. Corrected its
  assertion to the existing `approved_spec` error. No guard was weakened.
- `private/full-suite-fourth.log`: all 157 tests pass, including the new spec guard.
  The boundary now calls `approved_spec` before dirty recovery can defer mode choice.
- `private/full-suite-fifth.log`: all 161 tests pass after implementation review fixes:
  bad wrappers can be corrected in place; old guided/one-shot chains do not consume a
  new invocation; a saved guided chain reuses newer valid one-shot authority.
- `private/full-suite-sixth.log`: all 162 tests pass after lap 2's additional fix. A
  newer phase-1 grant replaces a saved older two-phase chain without being widened or
  requiring another setup question.

Full suite command (the same for these runs, with a unique output log):

```sh
TMPDIR=~/Projects/amc/docs/supporting/codex-plugin/pbbm-continuation/private/tmp PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest discover -s codex/tests
```

`preservation.json` records all before/after SHA-256 values, not only counts: 74 installed
Codex 0.1.1 files and 51 original Claude-edition baseline files match exactly. Baselines
are the earlier `../run5-fixes/reviewed-package.json` and
`../run5-fixes/claude-baseline-hashes.json`, also named in that verification record.

Fixtures and raw model logs stay under this work's ignored `private/` directory.
No files, model sessions, settings or installed package were changed in project-t.
This validates the controller and transport in isolation; it is not acceptance of a
full product build or of a running demo using the old installed package.

## Live reply still outstanding

The native question reached this session through execution handle `76972`; its
question/options are preserved in the fixture's `events.jsonl` and `pending.json`:

> Continue the synthetic PBBM chat-connection test? This only tests returning your reply to a running process and starting a fresh test thread; it does not build project-t.

Options, verbatim: `Continue synthetic test`; `Stop test`. No answer received yet.
The matching pending ID is `031da1ac-7f43-4455-bba3-2191f889fb0b`; the saved host-session
file is under `private/chat-probe-80739132/docs/supporting/temp/amc/`.
Polling the tool handle and checking PID 454688 in its original host namespace confirmed
that the probe was still waiting after 18 minutes. A PID check inside the restricted
sandbox could not see it; that was not process termination. Check the saved tool handle
before assuming a process ended. This does not prove indefinite host lifetime.

This probe was launched before the follow-up retry/grant-state corrections. It tests the
real question/reply transport, not a full product stage or the final source's entire
workflow. The final controller/entry-point behavior is covered by the 162-test suite;
the refreshed-package demonstration remains the integration acceptance step.
