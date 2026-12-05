# Response to the amendment's lap 1

| Finding | Disposition | Sections |
|---|---|---|
| L6-1 | Corrected | §1 (L6-1 repair), §3.3, §6.5 step 11, §6.6, §6.7, §6.8, §6.9, §9 tests 8, 10 and 12, §10 O2 and N2, §14 |

## L6-1: the final recheck can accept a partial rollout (BLOCKING)

**Accepted.** A `turn/completed` notification does not show that the rollout has been written in full.

**When a reply is accepted (§6.5 step 11):**
- The reply stays unaccepted until the recheck passes.
- The app-server keeps running while the transport re-reads the rollout for at most 10 seconds after the final `turn/completed`. It waits for the final turn's `task_complete`, and for complete history of every dispatched turn: the preflight, each acknowledgement and the final.
- Complete history means records in both sources:
  - in the event log: `turn/started`, the user-message echo, one agent message, the bound usage update, and a completed `turn/completed`;
  - in the rollout: `turn_context`, `task_started`, `token_usage_record` and `task_complete` by turn id, and a matching user-message record.
- Records for any other turn are not allowed.
- When the bound expires, or the history is lagging, incomplete, altered or foreign, the attempt fails and no reply is kept.
- Only after the wait ends is the process group closed. A read after exit must equal the accepted bytes.

**Synchronized with the same rule:**
- recovery validation (§6.8);
- the lap metadata and the wrapper's check (§6.6, §6.7);
- all 7 qualification threads and the receipt's hashes (§6.9);
- the fake tests for delayed, missing and appended records (§9 tests 8, 10 and 12);
- O2's per-turn measurements and its pass rule (§10);
- N2 and the §14 claim.

**Unchanged:**
- The guarantee still covers accepted review records only.
- There are no tool provocations.
- The ceiling and the reserves are unchanged.
