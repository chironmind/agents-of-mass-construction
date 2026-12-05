# Responses to RC2-plan lap 4

| Finding | Disposition | Candidate sections |
|---|---|---|
| L4-1 | Corrected | §1 (Lap-4 repair), §3.3, §6.3, §6.5 steps 8–11, §7, §10 O2, §14, §15, §16 |
| L4-2 | Corrected, by removing the probes | §6.9 (Q0 removed), §10 (O3 removed), §12, §15 |
| L4-3 | Corrected | §6.1 step 5, §6.9 (binding, receipt, validation, requalification), §9 test 10, §10 N1 |
| L4-4 | Corrected | §3.8, §6.5 steps 9–10, §9 tests 2 and 7 |
| L4-5 | Not corrected here. Codex owns it, and it is unverified here | none; the work driver |
| L4-6 | Corrected | §14, RC3 needs |

## L4-1, containment claim (BLOCKING)

- **Accepted.** A sampled call per tool cannot prove universal containment. Detecting a call afterwards is not prevention.
- **Change.** O3 is removed, not relabelled. The route qualifies only on an enforced, structural boundary:
  - a thread that declares no native tool and selects no environment (`environments: []`, with the response showing `thread.environments` `[]`);
  - observed at the exact binding by O2 and by every qualification thread;
  - re-proved by every dispatch's seal before any evidence.
- **What it rests on.** One stated native property: the harness runs only the tools it declares. The rollout's declaration record is observed, not inferred.
- **What it does not assume.** No removal capability: `environments: []` is named as the only candidate, with its effect explicitly unobserved.
- **Detection.** It stays as a backstop and never qualifies the route.
- **If the boundary is not observed,** the route stays unqualified with no dispatch. §10 states the consequence plainly: RC2 stops before code, the existing lap is untouched, RC3 and P3–P7 stay blocked, and how to go on is an owner decision.
- **No weakened guarantee** is proposed or approved.

## L4-2, unbounded calls and child threads (BLOCKING)

- **Accepted.** Asking the model for one call enforces no ceiling. The local process group does not prove that native child threads have ended.
- **Change.** Every probe that provokes a native tool call or server request is removed: O3 and Q0.
  - O2 asks for no tool.
  - Tool-activity detection is tested only against the fake app-server.
  - "Not provoked natively" now lists tool calls and server requests.
- **Usage.** It falls to 1 O2 thread, `codex-qualify` at 7 threads, and about 13 per cycle.

## L4-3, receipt and binding lifecycle (BLOCKING)

- **Accepted.**
- **Change.** Every Q1 and Q2 thread runs the production seal and re-check. A receipt is `qualified` only with boundary evidence from its own threads at the exact binding. It binds `environments: []`, an empty declared set and the record-type allowlist.
  - **Validation:** a receipt without boundary evidence for every probe thread is refused with `unqualified:`.
  - **Requalification:** any binding change requires it, and it re-observes the boundary afresh; no receipt carries over.
  - **Each dispatch's seal** re-proves the boundary before evidence.
  - **On failure,** `codex-qualify` prints `FAIL boundary`, and the session saves its work and stops (RULE-3).

## L4-4, the source of each fact (BLOCKING)

- **Accepted.**
- **Change.** §3.8 now maps each fact to a source that exposes it:
  - model and effort: `config/read` and `model/list` before `thread/start`; the `thread/start` response before the preflight; each turn's rollout `turn_context` before the next request;
  - provider: the response's `modelProvider`, and `session_meta.model_provider`;
  - window: only the bound `thread/tokenUsage/updated.modelContextWindow`.
- **Named as not used, because they lack the value:**
  - `model/list` and `thread/start` for the window;
  - counters for model or effort;
  - the null `config/read` `model_context_window` and `model_provider`;
  - `thread.model` and `thread.reasoningEffort`.
- **Also,** a `model/rerouted` notification fails the attempt. Tests 2 and 7 cover the per-turn checks.

## L4-5, transport bytes in the work driver (BLOCKING)

- **Separately owned by Codex, which supplies the repair and its verification to lap 5.** Nothing is corrected or verified here; this session did not edit the driver or any product source.
- **For reference only.** The product plan's §6.4 already defines C as the exact serialized bytes of every model-visible request written to the app-server's stdin, `thread/start` and the preflight included. That is unchanged.

## L4-6, the scope of the RC3 audit (BLOCKING)

- **Accepted.**
- **Change.** Codex's audit reads each retained lap's native events and rollout, for its fresh route and for this work's own Codex review laps. It looks for attempted or executed tool activity:
  - any non-allowlisted item;
  - any tool-call record;
  - any server request, refused or answered.
- **What reopens a verdict.** Such activity reopens it; declarations alone never do.
- **Laps without retained records** are recorded as unknown for the owner, neither reopened nor cleared.
- **History** is never rewritten.

## Notes

- **The candidate digest is not computed here.** This session has no hashing tool, so the orchestrator must verify the edits against the digest bound in `native-entry-amendment/preflight.json`.
- **No status is claimed.** This is not a claim of independent readiness, implementation authority or owner acceptance.
