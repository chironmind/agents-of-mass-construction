---
type: plan
summary: Connect the PBBM skill to a fresh-thread phase chain with in-chat decisions and bounded one-shot authority.
status: source implementation reviewed ready; live user-reply probe pending
---

# PBBM continuation fix

## Owner direction

> why do I need to rerun amc:pbbm after the plan has run, the point of pbbm is to one shot, rerunning things makes no sense

After the defect was diagnosed but not fixed:

> why aren't you fixing it?

Earlier agreed behavior: approve the spec, then allow one-shot implementation; users
may instead choose stage approvals. Every stage needs its own fresh context and durable
handoff. Codex builds, Claude reviews. These directions authorize this source fix and
the necessary Codex RULE-27 clarification. No changes to the running demo, installed
package, original Claude edition, global configuration, or remote repository.

## Concrete approach

1. Keep existing single-stage commands single-stage. Add an explicit PBBM controller
   path that owns the chain across native `thread/start` calls. A stage still performs
   exactly one stage; it does not start a nested controller. After `done`, a guided
   chain advances automatically within the active phase, retaining configured approvals;
   a valid one-shot grant advances across its authorized phases. An actual paused or
   blocked outcome stops; a normal stage approval is answered in the same run and the
   stage returns done. Reuse approved plans/gates/reviews from saved state.
2. The PBBM skill launches the controller through a new small `amc_pbbm.py --chat`
   adapter in a persistent PTY, using the host's ordinary tool/permission route. The
   current chat is a thin relay: progress, real questions and answers only, with no
   product planning or building. Fresh native stage threads remain the orchestrators.
   The adapter uses JSON event records for progress/question/completion and accepts a
   matching question-ID plus real answer on stdin. Empty, stale, malformed or missing
   answers never count as approval. Keep the process alive across normal questions;
   EOF/interruption saves a recoverable checkpoint. No user terminal commands or
   repeated PBBM invocation at routine stage boundaries.
   Disable PTY echo/canonical input. Always supply the adapter callback, and frame
   controller stdout/stderr through one JSON writer. The relay forwards only the
   actual user's next reply verbatim with its pending question ID; it never supplies
   an answer of its own. Record relay session/question provenance with the decision.
3. Reuse existing valid one-shot authority. Otherwise expose the existing bounded
   execution choice in this chat before stage work: one-shot for the approved spec's
   remaining phases and local merges, configured approvals for the active phase chain,
   or stop. This is once per chain setup, not per stage. Record the exact choice,
   approved spec hash, phase bounds and local receipt through the existing grant
   format. Preserve the legacy standalone authorize command's active-agent guard;
   add a supported controller callback route outside an active stage, under the
   controller lock, instead of stripping environment variables or pretending stdin
   is a human terminal. Revalidate the approved spec after waiting for an answer.
   Unsupported PR one-shot stays unsupported; guided PR work retains its real approvals.
   Parse only explicit offered choices (documented unambiguous labels); preserve raw
   replies. Ambiguity asks again, without silently choosing guided or rewriting words.
4. Keep mode/authorization setup separate from stage pending questions so a recovered
   stage answer cannot be interpreted as a mode grant. Persist typed pending questions
   (stage, setup, permission, recovery) and IDs. Recovery re-asks stage questions and
   discards stale permissions/setup transport requests before re-evaluating the current
   boundary. With kept dirty work, defer a new execution choice until the recovered
   stage's clean checkpoint and retain configured approvals meanwhile. A stale/changed
   grant records its reason and offers a new in-chat choice at a clean boundary; it
   never silently broadens scope or sends the user to a terminal. Guided chain scope is
   the starting phase; one-shot scope is the recorded phase list. Revalidate mode,
   scope and spec at each boundary. Completion and mode/host/spec changes retain
   existing invalidation rules. A draft spec must be explicitly approved first.
   PBBM only dispatches plan, briefs, build and merge; return a saved outcome naming
   the required command when current state is intake/spec or otherwise outside scope.
5. Relay actual host permission requests with their precise request context, separately
   from ordinary workflow questions. Only forward a genuine user answer to that exact
   pending request; never satisfy host permission from a one-shot grant, reuse a stale
   permission answer, or change sandbox profiles. Unhandled protocol requests fail
   closed with preserved evidence.
6. Retain full adapter events and answers privately under the project's existing
   `docs/supporting/temp/amc/` layout, with a manifest and controller-state pointer;
   no scratch in /tmp. Human decisions use existing committed Markdown records.
   Buffer progress chunks so the relay sees useful bounded updates, not every token.
   Record the relay session's native identity when available, without inventing IDs.
   Retain the owner-required supporting/temp location: `amc_evidence.initialize`
   writes and commits its exact ignore rule before any logs; `require_layout` verifies
   it, and tests must prove the private logs never dirty Git. This is the existing
   reviewed run-5 evidence design, not a new committed log directory. Caller redaction
   and secret placeholders still apply. Receipts are audit records, not proof of a human.
   Use `Execution(public=False)` so no continuously changing tracked record is created.
   Verify the ignore rule is committed on main before logging, including when starting
   on an existing phase branch; fail before stage dispatch if an upgrade lacks it.
   Test clean Git while switching to main during merge with the adapter log still open.
7. Update the PBBM skill, host/session guidance, README, glossary and Codex RULE-27
   to distinguish one continuous invocation from an individual stage's fresh context.
   Preserve all earlier reviewed intake, review-loop and approval presentation fixes.

## Validation and review

- Meaningful deterministic tests: one controller invocation runs plan/briefs/build/merge
  in distinct threads; guided approvals return to the same chain; valid one-shot grants
  suppress routine stops and end at scope; single-stage behavior remains; stop, grant
  expiry, dirty recovery, unchanged-plan resume and outstanding workers are preserved.
- Adapter process tests: real stdin/stdout/PTY round trip, question IDs, explicit stop,
  EOF, and no permission acceptance without the exact answer. Preserve private fixtures.
  Prove every output line is framed despite stderr and long answers. Exercise the real
  Codex exec/write-stdin route across a real user question/reply and record the launch
  permissions. Save the returned tool session handle in the manifest so relay recovery
  can reattach; if the host loses the handle/process, use the saved boundary recovery
  rather than claiming the process survived. Record any unprobed compaction limit.
- Exercise native app-server fresh-thread and dynamic-question behavior in an isolated
  synthetic fixture. No project-t model sessions or product writes from this observer.
- Run Codex tests, skill validation and diff/reference checks. Verify installed 0.1.1
  and original Claude baseline hashes remain unchanged.
- Have Claude Opus 5.5 / xhigh review the plan and implementation through ready. Retain
  all prompts, results, model/effort identity and hashes here. Fix findings and recheck.

OpenAI's current [app-server approval documentation](https://learn.chatgpt.com/docs/app-server#approvals)
confirms server-initiated questions/permissions and client decision payloads; the existing
local client already uses those methods. Native behavior will be verified rather than
assuming a chat can clear itself. Skills guidance used: the local Skill Creator skill.

## Outcome

Implemented and reviewed through [READY](reviews/implementation-lap-3/reply.json).
See [result](result.md) for delivery state, tests and remaining demo qualification.
The real user-reply transport probe remains pending; no reply has been inferred.
