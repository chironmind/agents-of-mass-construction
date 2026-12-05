---
type: plan
summary: Concrete Codex host design selected by native probes, with exact edition rules in codex/CHARTER.md.
status: draft
---

# Codex implementation design (RULE-21, RULE-27, RULE-30)

The maintainer's latest instruction authorizes implementation and Claude review. The
original reviewed plan remains an immutable record; execution.md records this authority.
The exact separate-edition rules are codex/CHARTER.md. Original Claude files remain intact.

- Install a self-contained portable plugin with explicit-only amc-* skills through the
  native local marketplace/cache. Role Markdown is explicit hand-in, not assumed native
  agent registration. Resolve all resources from the installed skill path.
- Use stdlib Python around `codex app-server --stdio`, native stdio JSON-RPC. Each stage
  uses `thread/start`, never resume/fork; bounded stage instructions point to the same
  session and phase procedures the skills use. The controller does not plan/build.
- Surface model questions through an experimental dynamic tool, `amc_ask_user`. Forward
  native permission requests to the connected terminal. Persist pending questions before
  waiting. Noninteractive invocation stops with a resume command; no assumed answer.
  Resume starts a fresh stage from documents plus any durable answer. Use normal host
  sandbox/approval configuration; unsupported requests stop closed.
- Maintain a controller OS lock separately from the existing stage run lock. Persist
  thread/worker ids and checkpoint before launch and after completion. A stage may
  advance only after no workers remain, locks are released, changes committed, and
  deterministic status advances. Interrupted work stays intact; stale worker/lock state
  requires explicit recovery, never silent reset. Native app-server owns subprocesses.
- One-shot approval is a verbatim durable decision record covering the approved spec
  hash, all named phases, local merge and no routine stops. Grant creation checks the
  committed approved spec and decision content. Overlay only the effective stop list;
  changing spec/mode/host or completing phases invalidates it. No remote publication.
- A deterministic takeover command acquires the common stage lock and controller lock,
  checks clean state and unsupported worktrees/markers, selects explicit target role and
  brief bindings, preserves historical allowlist names, and updates only AMC guidance.
  Save previous target bindings for the reverse direction. Commit the handoff and shared
  settings. Failure leaves a recovery record and never launches a model. No discarded work.
- Claude review uses pinned model and effort, a subscription-compatible tool-free
  `claude -p` subprocess with strict empty MCP config and an inline evidence bundle.
  Validate effective effort, actual model, tools, result/session/schema; metadata belongs
  in the Markdown record, not the strict finding reply. Review transport failure never
  becomes a pass. Preserve exact sanitized prompt, reply and findings between laps.
- Native usage records keep latest cumulative totals per thread, provider/role/stage/model,
  separate reviewer metadata, and timestamped account windows. Use only windows actually
  supplied. Unknown/stale windows warn once and continue; known budget failures save/stop.
  Detailed Claude context-source estimates are not claimed for Codex.

## Probe evidence

Codex 0.166.0 / Claude Code 2.1.318, 2026-11-04. Private raw artifacts were retained under
`<review-dir>`; no authentication or account identifiers are included here.

- Local marketplace add + plugin add installed amc-probe into the native cache. Moving
  its source away did not prevent skill discovery or reading its reference from cache.
- Experimental initialize, skills/extraRoots/set, thread/start, turn/start and dynamic
  item/tool/call completed. The fixed synthetic answer reached the model. This is a
  transport test, not an actual user approval.
- Independent threads 01a1a700-9495-7aa1-9de4-c33c60df55d1 and
  01a1a702-cfc6-7133-8d40-333667628975 completed. Full second-thread history contained no
  first-stage private sentinel or first-stage messages.
- An explicit fresh child on gpt-6.1-sol/low ran in the specified phase-based worktree,
  returned CHILD_OK, then the same completed child accepted follow-up and returned
  FOLLOWUP_OK. Native subAgentActivity supplied its id/path/model/effort and completion.
- Preserved failures: quoted dotted config keys produced invalid transport config;
  history cannot be listed before the first turn materializes; one over-restrictive probe
  prompt prohibited the intended read. Only unfinished checks were rerun after correction.
- Native account readings supplied a seven-day window by windowDurationMins, no five-hour
  window in that response. No assumption is made that primary always means five hours.
- Previous plan reviews proved exact claude-opus-5-5/xhigh, tool-free StructuredOutput,
  session identity and token/limit metadata. Existing Claude settings/status accepted
  provider-tagged Markdown and historical model values once explicitly allowlisted.

## Qualification boundary

Tests cover transport, approval/grant expiry, usage, interruption, package relocation and
bidirectional handoffs. A small disposable phase qualifies the integrated workflow.
The maintainer's separate project-t demos remain acceptance work. No demo reset, commit
in this source repository, publication, or shared refactor is authorized by this change.
