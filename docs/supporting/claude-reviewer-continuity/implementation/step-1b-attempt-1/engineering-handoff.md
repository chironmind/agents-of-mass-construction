---
type: handoff
summary: RC2 step 1b (O2) passed at codex-cli 0.167.2, its boundary included - one synthetic Codex app-server thread, four turns, the fixed gpt-6-astra/xhigh profile with the process-local 500,000 request and an effective 475,000 on every turn, environments [] echoed exactly, one sealed declared set of the same 10 tools as O1, a complete bounded recheck and identical bytes after exit; step 2 sizing and forecast is next, not started.
status: ready
---

# RC2 step 1b, attempt 1: engineering handoff

Plan: `astra-model-amendment/lap-7/candidate.md` (sha256 `b6ee785a…cebb737d`), section 10 O2, section 6.5 steps 5–11, section 11 step 1b. Authority: `astra-model-amendment/adoption.json` (`80f9032d…`). Review gate: `astra-model-amendment/plan-review-validation.json` (`1b1554d0…`). Engineering evidence only: not a review, qualification, receipt or owner acceptance.

## Result

**O2 PASS, its boundary included.** Section 11 step 1b lets step 2 start.

- Boundary condition 1: `thread/start` accepted `environments: []`; the response's `thread.environments` is exactly `[]`.
- Boundary condition 2:
  - one `additional_tools` record, unchanged from the seal to the end;
  - no tool item and no server request;
  - the seal-time rollout is a byte prefix of the final one;
  - complete history for all four turns, in both the events and the rollout;
  - every `task_complete` within 10 s of its `turn/completed`;
  - the rollout bytes after exit equal the accepted bytes.
- Boundary condition 3: O1's retained rollout (sha256 `15f4d778…`, unchanged) has its declaration at record 2, before its first `task_complete` at record 17.
- No O2 failure condition occurred:
  - the profile was available;
  - every counter reported window 475,000;
  - every `turn_context` named `gpt-6-astra`/`xhigh`;
  - no `model/rerouted` notification arrived.

## Durable changes (exactly these three)

| File | sha256 | Bytes |
|---|---|---|
| `docs/supporting/claude-reviewer-continuity/probes/observe_app_server.py` (updated) | `b5e891180b590a3a4a6a2c24012e48162dfa88c8879132af6f20ea89490e35e2` | 73,571 |
| `docs/supporting/claude-reviewer-continuity/rc2-protocol-observation-2.json` (new) | `b75cd8d3b22fef8ecf672c3356397c144ba8da2c201a150f9a225f41c3f02a41` | 42,230 |
| `docs/supporting/claude-reviewer-continuity/implementation/step-1b-attempt-1/engineering-handoff.md` (new) | this file | |

- The observer's sha256 at the native run equals the file above. The previous sha256 was `b504d859…`, the O1 client.
- The O2 additions are listed in the record's `observer.o2_additions`. The observer is standard library only, imports nothing from `codex/` or the plugin, and is not used by the product.
- Nothing else was edited: no `common/`, `claude/` or `codex/` file, no plan, approval or review record, and no configuration or Git setting.
- The owner's `docs/supporting/claude-usage-feedback/` files were not read.
- Nothing was committed.

## What ran, in order

1. **Reads.** The governing files, the complete active plan, adoption, validation, and the needed fields of `rc2-protocol-observation.json` (`d135a829…`). Of step 01's private evidence, only the O1 run markers were read, to locate O1's exact rollout.
2. **No model use.**
   - `codex app-server generate-json-schema --experimental`, written privately. Its manifest `23849d82…` (470 files) equals O1's.
   - A read-only check of O1's single retained rollout. No other native session was read.
3. **Dry runs (no model).**
   - The history checker over O1's rollout found no fatal or pending item. Altered copies failed.
   - Eight runs of the observer against a private fake app-server:
     - passed: the normal run, and a final `task_complete` 3 s late (accepted after the wait);
     - failed as required: 12 s late, a tool item, a server request, bytes appended on exit, `environments: null`, and a 258,400 window.
4. **Gate.** `python3 common/scripts/amc_check.py --host claude budget --codex-laps 1` at 2026-11-14T23:11:07Z printed `ok` (exit 0).
   - Readings: codex_weekly 22.0%, claude_weekly 6%. The Claude five-hour window had no reading; the gate does not check it for a Codex lap.
   - Native `account/rateLimits/read` before model use: weekly 23%.
5. **One native thread.** `01a1dc54-8739-78d3-9428-7716057b1da4`, rollout `<codex-sessions>/2026/11/14/rollout-2026-11-14T23-11-29-01a1dc54-8739-78d3-9428-7716057b1da4.jsonl` (126,975 bytes, `e4365944…`), kept in native storage only.
   - Turns: preflight, ack-1, ack-2, final, in 22.5 s, about 37,800 tokens. The final verdict was `ready` with 0 findings.
   - No retry and no extra thread.

## Facts the next steps rely on

- **Profile sources.**
  - `config/read` showed `model` `gpt-6-astra`, `model_reasoning_effort` `xhigh` and `model_context_window` 500,000, each with origin `sessionFlags`, and all 22 controls in effect.
  - `model_auto_compact_token_limit` and its scope are both null, recorded only.
  - `model/list` lists the model with `xhigh`.
  - The `thread/start` response showed `gpt-6-astra`, `xhigh` and `openai`.
  - The rollout's `session_meta.model_provider` is `openai`.
- **The declared set.**
  - The 10 tools are `functions.{exec (custom), wait, request_user_input, request_user_input_async}` and `collaboration.{followup_task, interrupt_agent, list_agents, send_message, spawn_agent, wait_agent}`.
  - The canonical tools sha256 (sorted keys, compact, UTF-8) is `f6aebfc1994c2973ead214100cb9e82a44aa547c63ee77e64d638274c1d941b0`, the same as O1's.
  - The O1-form record hash includes the per-thread record id and so differs between threads (O1 `fc131120…`, O2 `ca55aff6…`). A receipt should bind the canonical tools hash and the sorted list, not the record hash.
- **The environment.**
  - With `environments: []`, `world_state` has no environment and no filesystem block (O1: a local bash environment with read on `:root`).
  - The response shows `runtimeWorkspaceRoots: []` and `activePermissionProfile: null`.
  - The tools stay declared. Whether a declared tool could act without an environment was not observed and is not claimed; the guarantee stays accepted-record only.
- **Origins.** `features.code_mode` and `features.sleep_tool` are in effect (false) but have no `origins` entry. A binding over origins must allow for this.
- **The 10-second waits.** Every `task_complete` and `turn_context` was already present at the first poll, about 0.002 s after `turn/completed`. The waits were exercised only against the fake.
- **Admission at this size.** The largest aggregate check was 16,321 of 600,000 bytes, and the largest context check 267,080 of 475,000. Native input stayed at or below P + B on every later turn. Cached input was 0.
- **Request ids.** Fixed ids 9000–9004 made B and R exact before sending.

## Next action: step 2, not started here

Section 12 asks for `rc2-code-estimate.json` (the complete first RC2-code packet) and `rc2-code-forecast.json`, measured before any code.

The step-2 inputs now include:
- this record, 42,230 bytes;
- the observer, 73,571 bytes, up from 38,861.

The plan's rough tally was already near or above 600,000. A packet that does not fit goes to the existing leaner-packet or split decision for the owner. Product code waits for every plan gate.

## Evidence

- **Private** (git-ignored): `docs/supporting/codex-usage-feedback/dump/rc2-implementation/step-1b-attempt-1/work/`:
  - `o2/` holds the gate, login, versions and the run, with `run-1/` holding the facts, protocol log, seal, intents and sent texts;
  - `o0/` holds the schema dump and its manifest;
  - `dry/` holds the fake runs;
  - `fake/`, `checks/` and `build_public.py` are the private scripts;
  - `private-manifest.txt` lists every hash.
- **Not touched:** the orchestrator's capture files at the top of that folder.
- **The synthetic fixture:** `/tmp/amc-rc2-o2-20261114T231128Z`, plus the dry-run folders under `/tmp`.
- **Concurrent commits.** The orchestrator committed `a1ad0da7` and `bafadd12` during this session. Both touch records only; the plan, the observer and the product were unchanged. The record names `bafadd12` as its source revision; the observer change is uncommitted and bound by its sha256.
