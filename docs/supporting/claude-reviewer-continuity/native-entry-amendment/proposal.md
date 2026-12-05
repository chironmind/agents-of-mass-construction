---
type: plan-correction
summary: RC2 step-1 correction, revised after RC2-plan lap 4. B1 - evidence only behind an enforced boundary, a thread that declares no native tool and selects no environment, observed at the exact binding and re-proved by every dispatch; otherwise the route stays unqualified and RC2 stops before code. B2 - a fixed reviewer profile, gpt-6.1-sol at xhigh with a 475,000 window and unchanged reserves, each fact checked at a source that exposes it. C1 - the feature set's source is native. Continuation stays unavailable.
plan: docs/supporting/claude-reviewer-continuity/plan.md
base_plan_sha256: cb678794ccc8cefe92b6cb60c42cf19f66e3f4af62426330f476fc440d97f758
evidence_revision: f90943fa
review_state: RC2-plan lap 4 of 5 not ready (L4-1 to L4-6); this revision is for lap 5, the last
status: proposed, not approved
---

# RC2 plan correction after step 1 (B1, B2, C1), revised after lap 4

## 1. Why this exists

- **The stop rule.** Plan §10 says that a required control or fact that cannot be set or observed stops RC2 for a reviewed plan correction, and that no check is weakened. Step 1, signed at `f90943fa`, stopped on B1, B2 and C1.
- **Lap 4.** It found the first correction not ready, with six blocking findings.
  - This revision corrects L4-1, L4-2, L4-3, L4-4 and L4-6.
  - L4-5 is in the work's review driver. Codex owns that driver and supplies its own repair and verification to lap 5. It is not changed or verified here.
- **How it is applied.** As exact edits to the candidate plan. The approved plan `cb678794…` stays unchanged on disk.
- **What is not done here.** No native probe ran. No product code, permission, setting or global configuration changed. No reviewer was dispatched, and nothing was committed, installed or published.

## 2. Evidence

Taken from committed records.

| Fact | Observed | Source |
|---|---|---|
| Entry | Base `c6850ffc…`; 107, 69 and 254 tests, 430 in total, all OK | `rc2-entry-validation.json` |
| Binding | codex-cli 0.167.2; Claude Code 2.1.325 | `rc2-protocol-observation.json` → `identities` |
| Declarations | One developer-role `additional_tools` record with 10 tools (`functions` exec, wait, request_user_input, request_user_input_async; `collaboration` followup_task, interrupt_agent, list_agents, send_message, spawn_agent, wait_agent). This was with all 19 controls effective, `dynamicTools` and `selectedCapabilityRoots` set to `[]`, and MCP showing 0 tools | → `o1.rollout.additional_tools`, `o1.config_read` |
| Activity | Only `userMessage`, `agentMessage` and `reasoning` items; 0 server requests; 0 compactions | → `o1` |
| Sandbox reach | `world_state`: a local bash environment, and read access on `:root` | → `o1.rollout.world_state` |
| Candidate control | `ThreadStartParams.environments`: "Empty disables environment access for turns that do not provide a turn override." `TurnStartParams.environments`: "Empty disables environment access for this turn." `Thread.environments`: "An empty list means no environments are selected." These are descriptions; their effect on declarations is unobserved | → `o0.excerpts` |
| Model and window | Inherited `gpt-6-astra` at `xhigh`; window 258,400; the check before turn 2 is 266,114 > 258,400 | → `identities`, `o1.turns` |
| Where facts appear | Model and effort in `config/read`, the `thread/start` response and `turn_context`. Window only in the counters and the rollout's `token_count`. `config/read`'s `model_context_window` and `model_provider` were null. `model/list` and `thread/start` carry no window | → `o0.excerpts`, `o1` |
| Config schema | No feature key in the 470 generated files; `--strict-config` rejects unknown keys | → `o0.feature_set` |

## 3. B1: declared tools and the boundary

### 3.1 Terms

- **Declared tool:** a native tool declaration the model can see, as recorded in the rollout's `additional_tools` record.
- **Tool activity:** an attempted or executed call. That is any non-allowlisted item, any tool-call record, or any server request, refused or answered.
- **Boundary:** a structural absence. The thread declares no native tool and selects no environment.
- **Detection:** failing the attempt once activity is seen. It follows the event, so it does not prevent access.

### 3.2 What lap 4 established

- **L4-1: sampled calls cannot prove containment.** A sampled harmless call per tool cannot prove universal containment. A tool can return metadata or agent state without touching a canary.
- **Detection is not prevention.** Detecting a call afterwards does not prevent out-of-packet access.
- **L4-2: the probes were not bounded.** O3 and Q0 relied on asking the model for one call, with no enforceable ceiling on calls or child threads.

Both probes are therefore **removed, not relabelled**. No RC2 probe provokes a native tool call or a server request.

### 3.3 Proposed product behaviour

1. **Every existing control stays:**
   - the 19 `-c` controls, `dynamicTools: []`, `selectedCapabilityRoots: []` and `allowProviderModelFallback: false`;
   - a read-only sandbox, network off and approval never;
   - an empty reviewer directory outside every Git checkout, and no MCP tools;
   - role isolation and complete evidence;
   - strict rejection of non-allowlisted items and server requests, and no silent compaction.
2. **`environments: []`** on `thread/start` and on every `turn/start`. The response must show `thread.environments` exactly `[]`; `null` fails.
3. **The preflight turn, then the seal, before any evidence.**
   - The preflight is one fixed turn with no packet bytes. It expects `{"preflight": "ok"}`, and its counter gives the first window.
   - The seal then waits at most 10 seconds for the rollout to hold the preflight's `task_complete`. At that point the rollout must hold:
     - no tool declaration, meaning no `additional_tools` record or only ones with an empty `tools` list;
     - only allowlisted record types;
     - the reviewer directory as `session_meta.cwd`, and the profile's provider, model and effort.
   - Anything else fails the attempt with no evidence sent.
4. **Per-turn checks (§4.2), and a final rollout re-check.**
5. **Detection is kept, as a backstop only.** The first tool activity stops the process group and fails the attempt. It never qualifies the route.
6. **Wording.** The prompts say "must call no tool". The preface enforces nothing; the seal does.

### 3.4 What the boundary rests on

- **One native property.** The harness runs only the tools it declares, and the rollout's declaration record is the harness's own record of that list. The plan observes the record; it does not infer it. Any item that contradicts the property still fails closed.
- **Timing.**
  - The seal assumes a declaration is written before its turn's `task_complete`. O2 checks that order in O1's retained rollout.
  - If binding drift brought tools back, the preflight turn ran with them visible. That turn carries no evidence, and the thread is discarded.

### 3.5 O2: planned, not run

- **Scope.** One thread, behind `budget --codex-laps 1`, after this correction's digest is approved.
- **What it runs.** O1's scope plus the profile flags and `environments: []`. It uses fixed acknowledgement and review texts only, and no tool is requested.
- **What it records:**
  - the profile facts;
  - `thread.environments`;
  - every declaration record, with its position;
  - the record types and the `world_state` environments;
  - read-only, with no model use, where O1's retained declaration record sits.
- **The boundary passes only if all three hold:**
  - `environments: []` is accepted, and `thread.environments` is `[]`;
  - no tool is declared, from the preflight to the end;
  - O1's declaration record precedes its first `task_complete`.
- **O2 also fails** on an unavailable profile, a window other than 475,000, another model or effort in a `turn_context`, or a `model/rerouted` notification.

### 3.6 If the boundary is unavailable

The plain consequence:

- The route stays unqualified at that binding: no qualification and no dispatch.
- RC2 stops at step 1b, before step 2, and no product code is written.
- The edition's existing `codex exec` lap is left exactly as it is, with no RC2 claim about it.
- The Claude edition's reviewer-continuity adoption stays unfinished, and RC3 and P3–P7 stay blocked behind it.
- Going on needs an owner decision:
  - wait for a Codex release whose declarations can be removed, rechecked under RULE-30; or
  - a separate, explicit decision to change the isolation guarantee, which this correction neither proposes nor approves.

### 3.7 The RC3 audit of the Codex edition (L4-6)

This audit is Codex-owned, recorded in `rc3-handoff.md`.

- **Declarations.** Codex re-observes its own declarations at its own binding, and takes no sampled call as proof.
- **Activity.** For each retained lap of its fresh route, and this work's own Codex review laps, Codex reads the lap's native events and rollout for attempted or executed tool activity:
  - any non-allowlisted item;
  - any tool-call record;
  - any server request, refused or answered.
- **What reopens a verdict.**
  - Such activity found in the lap's thread reopens it; declarations alone never do.
  - Laps whose native records are gone are recorded as unknown, for the owner. The audit neither reopens nor clears them.
- **History.** Historical receipts, laps and validations are never rewritten. A reopened verdict is recorded beside them.

## 4. B2: the reviewer profile

### 4.1 Recommendation

This is unchanged from the first correction.

- The profile: `gpt-6.1-sol`, `xhigh`, `openai`, window 475,000, with reserves of 128,000, 64,000 and 64,000. That leaves 219,000 tokens for P + B.
- It is a disclosed departure from inheriting `~/.codex/config.toml`, which AMC never writes.
- There is no automatic switch, no fallback and no lowered reserve, and no profile transfers from elsewhere.

### 4.2 The source of each fact (L4-4)

| Fact | Checked at | When |
|---|---|---|
| model | `config/read` `model`, `model/list`; `thread/start` response `model`; each turn's rollout `turn_context.model` | before `thread/start`; before the preflight; after each turn, before the next request |
| effort | `config/read` `model_reasoning_effort`, `model/list` `supportedReasoningEfforts`; response `reasoningEffort`; each `turn_context.effort` | the same |
| provider | response `modelProvider`; rollout `session_meta.model_provider` | before the preflight; at the seal |
| window | `modelContextWindow` of each `thread/tokenUsage/updated` bound to this thread and turn | after each turn, before the next request |

- **Not used as checks,** because they lack the value:
  - `model/list` and `thread/start` for the window;
  - counters for model or effort;
  - `config/read`'s null `model_context_window` and `model_provider`;
  - `thread.model` and `thread.reasoningEffort`, which the schema calls "not per-turn execution telemetry".
- Every `turn/start` sends the profile's `model` and `effort`.
- A `model/rerouted` notification fails the attempt.

### 4.3 Alternatives, not planned

Each would need its own reviewed correction.

- Model-specific qualified profiles, with measured reserves.
- The user changing their own Codex configuration.

## 5. C1

- The feature set's source is the native listings: `codex features list` and `experimentalFeature/list`, 203 features each.
- All 15 exclusion keys are present, and all are off under the controls.
- The receipt binds the entries for those 15 keys.
- At step 1, these exclusions removed no declared tool.

## 6. Receipt and binding lifecycle (L4-3)

- **Qualification threads.** Every Q1 and Q2 thread (7 in all) runs the production seal and the final re-check.
- **When a receipt qualifies.** Only when every one of its own threads observed the boundary. It binds:
  - `environments: []`;
  - an empty declared set;
  - the record-type allowlist;
  - each thread's boundary result, with its rollout hashes.
- **Validation.** A receipt without boundary evidence for every probe thread is refused with `unqualified:`.
- **Requalification.** A change of CLI, profile, adapter, schema, record types or feature entries invalidates the receipt. Requalification re-observes the boundary at the new binding, and no receipt carries over.
- **Between qualifications,** every dispatch's seal re-proves the boundary before evidence.
- **On failure,** `codex-qualify` prints `FAIL boundary: <why>`. No reviewer is admitted, and the session saves its work and stops (RULE-3).

## 7. Preserved

- Continuation stays unavailable, with no resume code.
- The 600,000-byte cap, including the 12,000 reserve, and the C/B/R and context admission rules.
- These are unchanged:
  - the split and review-scope binding;
  - the recording transaction and recovery;
  - usage attribution and the dispatch lock;
  - legacy compatibility.
- No setting, default, permission or global configuration changes.
- The interview text is untouched, and nothing is imported from `codex/`.
- Ownership: Claude owns `claude/`; Codex owns `codex/`, its driver and its RC3 audit.

## 8. Laps, size and usage

- **Laps.**
  - RC2-plan: lap 4 was completed and not ready. Lap 5 is the last, and its scope follows RULE-12 from lap 3.
  - A blocking finding still open after lap 5 goes to the owner as one plain question.
  - Nothing resets. RC2-code is 0 of 5; R0, R2, RC-code and RC-plan are unchanged.
- **Size.**
  - Removing O3 and Q0 shrinks the candidate. The lap-5 packet is measured on its exact serialization by the orchestrator.
  - The step-2 first-code estimate must still fit before any code, and no budget is raised. `rc2-native-qualification.json` returns to ≤ 25,000.
- **Usage.**
  - O2: 1 thread. `codex-qualify`: 7 threads. A review cycle: about 13.
  - All under normal measured usage, with no quota exception.

## 9. Decisions (all pending)

1. Approve the corrected plan's exact digest after lap 5. That covers:
   - the profile departure;
   - `environments: []` and the boundary rule;
   - O2;
   - the observation-map packet rule.

   It approves no weakened guarantee.
2. Only if O2's boundary fails: the owner chooses how to go on (§3.6).
3. Codex-owned:
   - the RC3 audit (§3.7);
   - L4-5's driver repair and its verification for lap 5.

## 10. Limits

- This is a correction, not approval, review, qualification or owner acceptance. It claims no passed observation.
- No route is qualified until O2's boundary, N1–N7 and RC2-code's gates pass.
- It does not include installation, push, merge, publication, unrelated feedback, or any quota, permission or configuration change.
