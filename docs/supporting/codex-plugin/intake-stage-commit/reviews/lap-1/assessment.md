---
type: log
summary: Address six intake timing findings; preserve actual controller interruption behavior rather than promise an unreachable commit.
status: addressed; independent verification pending
---

1. Corrected blocker semantics: a non-interview question commits known work first but
   does not itself end intake. Only stop answers/usage stops invoke Stopping.
2. Investigated the proposed post-Ask checkpoint. Controller.question raises Pending
   directly when no terminal or answer exists; AppServer.pump rethrows request-handler
   errors, and Controller.run saves state then rethrows. The model does not regain control
   to execute a post-Ask commit, so the suggested guarantee cannot be implemented by prose.
   The patch instead distinguishes ordinary chat-turn waiting from an actual context end:
   a planned handoff saves a checkpoint before ending; a host-forced/pending-answer exit
   preserves working Markdown and pending decisions and uses the explicit intake recovery
   path on rerun. The actual controller source is supplied for review. Its existing keep
   decision after a forced interruption is retained; normal live questions incur none.
3. Intake recovery now checkpoints preserved records unchanged after keep/resume authority,
   with no fresh writer or nonexistent intake gate and no duplicate continue/stop question.
   A saved answer to the pending question is reused. Shared Setup points to this exception.
4. Final intake commit includes allowed side notes/proposals/known issues/glossary or other
   explicitly authorized intake files, without sweeping unrelated changes.
5. Finish again invokes the full session finishing procedure, including native outcome,
   fresh-session continuation, clean checkpoint and lock release, with no second handoff commit.
6. Restored the original generic commit bullet and scoped the deferred-commit rule explicitly
   to intake. Other-stage, review, preflight and approval commit boundaries remain unchanged.

This remains a three-file documentation change. There is no new controller behavior,
automatic recovery approval, charter change, cache update or live-demo mutation.
