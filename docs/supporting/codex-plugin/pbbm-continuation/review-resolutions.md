---
type: log
summary: Responses to Claude implementation lap 1, including additional regression checks.
status: all findings resolved; Claude ready
---

1. Malformed relay wrappers now produce `rejected` and repeat the same pending ID inside
   `Relay.question`; the native stage stays alive. EOF/oversize still stop safely.
   A regression sends four invalid lines followed by the actual answer in one call.
   Host guidance says to correct the wrapper without inventing another answer.
2. The controller counts dispatches in the current invocation. Stale guided chains whose
   phase was completed elsewhere are discarded at entry, and newer valid one-shot grants
   are reused. A completed one-shot subset saved by an earlier invocation also offers
   setup immediately. Three real-Git regressions cover those cases. A phase finishing
   during this invocation still ends guided scope or its explicit one-shot subset.
3. The PBBM skill now preserves invocation arguments and routes a requested spec revision
   through the existing session/spec procedure, finishing as a spec stage. It never
   launches against the old spec. Unclear arguments require clarification before work.
4. Validation now gives the exact command, pass counts and explicit before/after hashes
   for the installed package and original Claude baseline. Both remain unchanged.

Since the first implementation snapshot, two additional checks were added: the complete
chat adapter entry point through all four synthetic stages, and an approved-spec check
before dirty recovery can defer execution-mode setup. The latter rejects an uncommitted
approval on a spec still draft on main, preserving the dirty file and dispatching no stage.

The live chat probe is still waiting for a real user answer; no answer has been inferred.
Its pending ID and execution handle remain saved. Native independent-thread/dynamic-tool
checks and real PTY tests have passed. Forced host compaction remains untested.

## Implementation lap 2

All four lap-1 findings were resolved. One additional minor finding: a saved one-shot
chain could retain an old grant record and re-ask setup despite a newer valid grant.
At entry, the controller now discards that old chain on record mismatch, then reuses
the current grant. The regression first authorizes both phases, saves that old chain,
then authorizes only phase 1: a single PBBM invocation completes four phase-1 stages,
asks no setup question, and retains the newer exact approval record without widening it.

Implementation lap 3 returned **ready**, resolved that finding, and reported no new
findings. All review calls used verified `claude-opus-5-5` and `xhigh`; prompts, replies,
input hashes and native metadata remain under `reviews/` and ignored `private/reviews/`.
