EXCERPT docs/supporting/claude-reviewer-continuity/astra-model-amendment/lap-7/candidate.md at ef7094d7e19096a617dedae0861316272d0d2713; full source sha256 b6ee785a30eded42e19deea71cc4096d6a8a89ddc37e005c05e70a71cebb737d; 1151 lines. Verbatim quoted lines; original numbering.
QUOTED LINES 1-12
---
type: plan
summary: RC2, the Claude edition's reviewer-continuity adapter - a Claude-owned fresh Codex app-server transport with the parent's explicit start controls and a fixed, explicitly bound reviewer profile; complete evidence by message, sent only after a seal binds the thread's exact observed native tool declarations and confirms no environment, with any tool activity failing closed and a complete recheck before a verdict is accepted; byte and context admission, bound turns, durable recovery and an exact qualification receipt; continuation reported unavailable; the approved addendum wording, tests, native qualification and review gates.
status: draft
---

# RC2: the Claude edition's reviewer-continuity adapter

Draft dated 2026-11-14. Claude is the author, because this edition is Claude-owned work (RULE-37). This plan is **not approved**. It goes first to an independent fresh Codex review (RC2-plan) and then to the maintainer. No source changes until both gates pass. Codex never edits `claude/`. Claude does the implementation.

The parent plan is approved: `docs/supporting/codex-usage-feedback/reviewer-continuity/plan.md` (sha256 `c11274f855a0c5a11d5e09f07aff25d8f73806918596b13854685e208e114cb3`). It comes with `claude-handoff.md` (`9f31c581c958d8586cbfd070025838b0b88eaa1a45d2a6b89d2e49c6eb9d3658`) and `claude-protected-wording.diff` (`75441e90e5a0d4e4a6edcfc6e709bdd4b44fb740c9c3fd20bd15f98c990560bc`). That work's `approval.json` binds all three by digest.

QUOTED LINES 143-292
## 3. Resolved design: a fresh-only app-server adapter

1. **No continuation code.** No resume call of any form (`thread/resume`, `codex exec resume`, `--last` or a saved thread id) and no disabled stub exists in `claude/`.
   - Codex continuation cannot be qualified (§1), and unqualified code would be untestable surface (RULE-20).
   - Every lap, retry and replacement starts a new thread with complete scoped evidence: everything the lap's RULE-12 scope needs. From lap 3 the scope narrows as RULE-12 says, but delivery stays complete for that scope.
2. **The legacy `codex exec` lap is retired.**
   - It passes none of `dynamicTools`, `selectedCapabilityRoots` or `allowProviderModelFallback`, runs in the checkout, and reports no per-turn identities or context counters.
   - Step 1's observation (§10) records the exec surface. If it turns out to expose every required control and counter, the plan is corrected through review, not changed silently.
3. **A Claude-owned fresh transport over `codex app-server`.**
   - **Before any evidence is sent (§6.5).** It sets and natively verifies every start control, `environments: []`, the fixed reviewer profile (§3.8) and an empty working directory outside every Git checkout. A fixed preflight turn follows, carrying no project evidence. Then a seal reads the rollout, which must show exactly the declared tool set the receipt binds.
   - **Evidence by message, under an accepted-record guarantee (§6.3).** It delivers the complete evidence as numbered acknowledgement chunks, then one final review turn.
     - **The boundary.** At codex-cli 0.167.2, step 1 observed 10 declared native tools that no start control removed (B1). The plan claims no removal. Under option B, the guarantee covers accepted review records, not what the thread could do:
       - the read-only sandbox, no network, approval never, `environments: []`, no MCP, every start control and role isolation all stay;
       - before any project evidence, the seal binds the exact declared set observed at the binding (§6.5 step 9, §6.9);
       - any attempted or executed tool activity, a refused server request included, fails the attempt and stops the process group;
       - a verdict is accepted only after a complete recheck of the native events and rollout, which waits at most 10 seconds for every dispatched turn's durable history, the final `task_complete` included. Lagging, incomplete, altered or unknown history fails it (§6.5 step 11).
       - `environments: []` was the one candidate control. At codex-cli 0.167.2 it is echoed as `[]`, yet all 10 declarations remain (§1, Model amendment). No known control removes them.
     - **The tradeoff, plainly.** The 10 declared tools stay visible to the model, and the sandbox can read the filesystem. Detection follows the event. It keeps a rejected thread out of the record, but it does not prove that no out-of-packet access happened before the rejection, and it is never counted as prevention. This guarantee is weaker than option A's structural absence.
     - **Unknown facts keep the route unqualified, in two gates, in this order:**
       - **Before step 2 and any code.** O2 must observe the sealed set, `environments: []` and the recheck at the exact binding (§10, §11 step 1b). Otherwise RC2 writes no code.
       - **Before a `qualified` receipt or any production review.** Every one of the 7 qualification threads must observe them again at that binding (§6.9). Otherwise no receipt is `qualified` and no lap starts. Every dispatch's seal and recheck still apply as well (§6.5 steps 9 and 11).
   - **Admission (§6.4).** Every native request is checked against the aggregate byte ceiling, with the 12,000-byte transport reserve kept across all requests, the qualified context window and its reserves, and the Codex usage window.
   - **Binding (§6.6).** Every acknowledgement and the final turn are bound to an immutable dispatch manifest.
   - **Recovery (§6.8).** Intent and native identity are persisted before each step. Recovery waits for running work, imports a validated result once, and replaces an attempt only after proving it can neither run nor supply a usable result. A failed attempt never consumes a lap.
   - **An exact qualification receipt (§6.9),** validated before any app-server is started for a lap. Any bound change requires requalification.
   - **Recording rechecks everything (§6.7).** The host wraps the common `review` command. Under the shared dispatch lock, the wrapper verifies the attempt and its admitted review scope. It then records the lap, a committed metadata sidecar and the attempt's `recorded` state as one durable transaction, which recovery completes exactly once.
   - **Usage (§6.11).** The host's usage reader also counts the isolated attempt threads it can verify, alongside legacy in-project sessions.
4. **Laps carry no `review_session` block.**
   - The common validator requires chain fields only for `continued` laps.
   - A `baseline` block from this edition would have no consumer.
   - Its digests (`binding_sha256`, `history_sha256`, `checkpoint_sha256`, `repository_id`) get their meaning from Codex-owned RC1 runtime, which this edition must not import.
   - Legacy standalone metadata stays valid (parent: "common adoption does not retroactively require identity fields the current host cannot emit").
5. **The approved addendum wording is applied exactly.** It already says "Unavailable continuation retains the qualified fresh-review route; existing standalone metadata remains valid".
6. **No Claude same-vendor reviewer route is added.** That would be a new offering outside the handoff. §6.10 documents existing behaviour when the Codex usage gate stops a lap.
7. **Independent implementation.** Claude writes the transport in `claude/scripts/`, with Python's standard library only (RULE-21).
   - The Codex-edition sources supplied with lap 1 (`amc_review_codex.py`, `amc_rpc.py`, `amc_review.py`, `amc_review_budget.py`, `amc_review_session.py`, `amc_evidence.py`) are a protocol and interface reference only. They are never imported, named by path or copied.
   - Native method and field names come from the CLI's generated app-server schema, whose hash the receipt binds. Rollout record names (`session_meta`, `turn_context`, `additional_tools` and the others in §6.5 step 9) are not in that schema. They come from step 1's observation, and the receipt binds them too.
   - The RC1 qualification of those sources qualifies nothing here.
8. **A fixed reviewer profile; settings stay unchanged.**
   - **The profile** is a code constant in `amc_codex_review.py`:
     - model `gpt-6-astra`, effort `xhigh`, provider `openai`;
     - a requested window `model_context_window=500000`, passed only as a process-local `-c` flag and never written to a configuration file, and an expected effective window of 475,000;
     - reserves: output 128,000, host 64,000 and safety 64,000.
   - **Set on every launch, thread and turn** (§6.5 steps 5–10). Each value is checked only at a native source that exposes it; no source is asked for a value it does not carry.
     - **Model.**
       - Before `thread/start`: `config/read`'s `model` (from the session flag), and `model/list`.
       - Before the preflight: the `thread/start` response's `model`.
       - After each turn, before the next request: that turn's rollout `turn_context.model`.
     - **Effort.** At the same points:
       - `config/read`'s `model_reasoning_effort`, and the model's `supportedReasoningEfforts` in `model/list`;
       - the response's `reasoningEffort`;
       - each turn's `turn_context.effort`.
     - **Provider.**
       - Before the preflight: the response's `modelProvider`.
       - At the seal: the rollout's `session_meta.model_provider`.
     - **Requested window.** Before `thread/start`: `config/read`'s `model_context_window`, which must be 500,000, from the session flag. It shows the request only.
     - **Effective window.** Only the `modelContextWindow` of each `thread/tokenUsage/updated` bound to this thread and turn, checked after that turn and before the next request. It must be 475,000. The preflight's update gives the first reading, before any evidence. Counters show what this client reports for the thread, not the backend's maximum capacity.
     - **Not used as checks,** because they do not carry the value:
       - `model/list` and `thread/start` for the window;
       - counters for model or effort;
       - `config/read`'s `model_provider`, null at O1, and its `model_context_window` for the effective window;
       - `thread.model` and `thread.reasoningEffort`, which the schema calls "not per-turn execution telemetry".
     - Every `turn/start` sends the profile's `model` and `effort`. A `model/rerouted` notification fails the attempt.
     - The transport never switches model, never falls back and never lowers a reserve.
     - **Compaction.** How the larger window interacts with automatic compaction is unobserved. The plan sets no compaction control and assumes no threshold. Any compaction item or notification fails the attempt (§6.5 step 10).
   - **A departure from the exec lap,** which inherited the user's Codex model and effort.
     - Step 1 resolved the user's configuration to `gpt-6-astra` at `xhigh` with a window of 258,400. That left W − 256,000 = 2,400 tokens, so a 581-byte synthetic packet failed before its second turn (B2).
     - The profile keeps that model and effort, but sets them itself, with the process-local 500,000 request. That was observed as an effective 475,000, which leaves 219,000. A change to `~/.codex/config.toml` does not change the reviewer.
     - The host file and every lap's metadata state the profile, and that it does not come from `~/.codex/config.toml`.
     - That file is read, never written.
   - **Nothing transfers.** The effective window and reserves equal the RC1-qualified Codex-edition profile's (§1), but the model differs. Neither that qualification nor the Astra observation, which used the Codex-edition adapter, transfers. O2 (§10) and this edition's own receipt (§6.9) must observe the values for this transport.
     - If `model/list` lacks the model or effort, the attempt fails before any thread starts and names the reason.
     - If a counter reports another window, the attempt stops before the next request.
   - **Sol is an explicit alternative only.** `gpt-6.1-sol` at `xhigh` is used only after a separate recorded owner choice, with its own reviewed correction and receipt. The transport never switches to it, and no model-selection setting or interface is added.
   - **The addendum.** Step 3 checks that the addendum, once the approved diff is applied, names no other Codex reviewer model. If it does, RC2 stops for the maintainer's decision, because RC2 changes the addendum only by that diff.
   - **No setting changes.** No setting, default or global configuration is added or changed. Reserves, ceilings and chunk size are code constants, not settings.

## 4. Bounded file inventory

| File | RC2 change |
|---|---|
| `claude/CHARTER.md` | Apply `claude-protected-wording.diff` exactly. Nothing else changes, including the date line. |
| `claude/reference/host-claude.md` | Rewrite "Review lap" (§6.1). List the new scripts and subcommands in "Host-specific files". No other section changes. |
| `claude/scripts/amc_codex_rpc.py` (new) | A bounded stdio JSON-RPC client for `codex app-server`, with a PID-gated launch (§6.2). |
| `claude/scripts/amc_codex_review.py` (new) | The reviewer profile, the evidence packet, admission and review scope, the fresh transport with its declaration seal, the dispatch manifest, the recording check and transaction, attempts and recovery, and qualification (§3.8, §6.3–§6.9). |
| `claude/scripts/amc_host.py` | `register` adds `codex-review` and `codex-qualify`, and returns `review` as the wrapper (§6.7). The usage selector also admits verified isolated attempt threads (§6.11). Remove `codex_lap_meta`, `cmd_codex_meta` and `codex-meta`, which only the retired exec lap called. Update the docstring. |
| `claude/tests/test_codex_review.py` (new) | The transport, admission, scope, binding, recovery, recording-transaction, qualification and wrapper tests, against a scripted fake app-server the test writes to a temporary folder (§9). |
| `claude/tests/test_usage.py` | Remove `CodexMeta` together with `codex-meta`. Add the multi-turn and mixed legacy-and-isolated attribution tests (§9). |
| `claude/tests/test_host_layer.py` | Add host-file, addendum, no-resume and no-cross-import assertions (§9). |
| `claude/GLOSSARY.md` | Add **review attempt**, **qualification receipt** and **declared tool** (RULE-14), each citing RULE-3, RULE-12 and RULE-32. |
| `claude/AGENTS.md` | Add a dated "Verified tool facts" entry from the RC2 probes. Mark the `codex-meta` fact retired. Add `claude-reviewer-continuity/` to the records list. |

Records go under `docs/supporting/claude-reviewer-continuity/`:

- this plan;
- `approval.json`;
- `rc2-protocol-observation.json`, `rc2-protocol-observation-2.json` (O2) and `probes/observe_app_server.py`, the work-only observation client (§10);
- `astra-model-amendment/`: the owner's model direction and its synthetic observation (§1);
- `rc2-code-estimate.json` and `rc2-code-forecast.json` (§12);
- `rc2-native-qualification.json`;
- `reviews/rc2-plan-lap-<n>/` and `reviews/rc2-code-lap-<n>/`, each holding `prompt.md`, `reply.json`, `metadata.json` and `review.md`, with failed attempts under `attempts/`;
- `rc2-review-validation.json`;
- `rc2-review-closeout.md`;
- `rc3-handoff.md`.

Scratch paths are recorded as `<review-dir>` or `<probe-dir>`. Native session files stay in native storage and are never committed. No secret is recorded (RULE-17).

In a user's project, the product writes:

- attempt folders under `docs/supporting/temp/amc-claude/codex-review-<id>/`, ignored by the temp folder's own `.gitignore`, which is created as `cmd_temp` creates it;
- qualification receipts at `docs/supporting/review-profiles/claude-edition-codex-<binding sha256>.json`, committed;
- lap sidecars `docs/supporting/reviews/<subject>/lap-<n>.meta.json`, committed with their lap;
- reviewer directories under `~/.local/share/amc/claude-edition-reviewer-cwd/<attempt id>/`, outside every repository, and empty.

Everything else stays unchanged. That includes:

- `common/` and `codex/`;
- `claude/defaults.json`;
- skills, agents and templates;
- `amc_statusline.py`;
- `.claude/settings.json` and `.codex/config.toml`.

Any change outside this inventory needs a reviewed plan correction first.

## 5. Common interfaces used, unchanged

These are read from the RC branch that carries RC1. RC2 does not change them.

- **The review command.**
  - Form: `amc_check.py --host claude review REPLY --prompt --meta --out --summary --lap [--previous] [--reviewer codex] [--reviewer-session ID]`.
  - `validate_meta` requires `provider` in {codex, claude} and non-empty `model`, `effort` and `session_id`.
  - It tolerates extra keys. Its `selection` and `review_session` checks run only when those keys are present.
  - With no `review_session`, the lap is a standalone fresh record.
  - Output under `docs/supporting/reviews/` still goes through `review_admission`, which enforces splits. For a declared split child, `cmd_review` requires three things: the metadata's `review_scope` equals the admission's, `split` and `source_revision` included; the reviewed head is that `source_revision`; and `--previous` is the admission's `previous`. `validate_review_scope` then checks the scope against the committed split allocation (§6.5, §6.7).
- **`validate_review_session`.**
  - It validates version-1 blocks.
  - A `continued` lap needs the previous lap's `.meta.json`, with a matching block and the same provider, session, model and effort.
  - A `baseline` lap is rejected if its session id was already used in the subject.
  - Claude-edition laps never carry the block. So this edition never exercises that path, and no Claude-edition lap can be extended as a continued chain.
- **`read_open_findings` and `immutable_review_text`.** They carry findings from any previous lap. They are sidecar-aware: they read only the reviewer-owned bytes of a Codex-edition lap that has `selection`.
- **The reply format.** `validate_reply` and `common/schemas/review.schema.json` are unchanged.
- **Host hooks.**
  - Kept: `COMMAND_PREFIX`, `register` and `usage_status`.
  - `register` now also returns `review`. By the common script's contract, that handler replaces the common one and must call `core.cmd_review`, which it does (§6.7). The Codex edition wraps `review` the same way, and any change to the wrapper runs all three suites.
  - Common names used through the live `core` view: `validate_reply`, `validate_meta`, `cmd_review`, `review_admission`, `review_limit`, `read_open_findings`, `open_after_lap`, `render_lap`, `parse_frontmatter`, `CheckError`, `Reported`, `TEMP`, `_require_common`, `_git_run` and `load_settings`.
  - Not added: an `effective_settings` or `git` hook.
  - The settings schema and defaults are unchanged.

## 6. Adapter behaviour

QUOTED LINES 320-592
### 6.2 `amc_codex_rpc.py`

- **Launch.** It starts `codex app-server --stdio --strict-config` in a new process group, with one `-c key=value` per control (§6.5).
  - The working directory is the attempt's reviewer directory.
  - The environment drops `GIT_DIR`, `GIT_WORK_TREE`, `GIT_COMMON_DIR` and `GIT_INDEX_FILE`, and sets `PWD`, `GIT_CEILING_DIRECTORIES` and `TMPDIR` (the attempt's private `runtime/`).
  - Stderr goes to a private file in the attempt folder.
- **The PID gate.** A standard-library launcher waits on a pipe until the helper has written the launcher's PID and process group to the attempt manifest. Only then does it exec Codex. If the helper dies first, the pipe closes and the launcher exits without starting Codex, so no provider process ever runs unrecorded.
- **Messages.**
  - Newline-delimited JSON over stdin and stdout.
  - `call(method, params, timeout)` waits for its own response id.
  - Notifications go to the transport's handler.
  - Every server-initiated request is answered with an error, and it fails the attempt.
  - Malformed JSON, a closed stream or a timeout fails the attempt.
- **Handshake.** `initialize` sends `clientInfo` and `capabilities.experimentalApi: true`, which the thread-start fields need, then sends `initialized`.
- **Close.** It sends SIGTERM to the process group, then SIGKILL after 10 seconds, and records the exit code. There is no shell interpolation anywhere.

### 6.3 The evidence packet

- **Inputs.**
  - Each `--input` is a regular UTF-8 file of at most 1,000,000 bytes, under the project or worktree root, the plugin root or the common root. No symlink may escape those roots.
  - It must not match a `Read(...)` rule in the project's `.claude/settings.json` `permissions.deny`.
  - It is rendered as `FILE <source>:<relative path>`, `SOURCE <revision or package>` and `SHA256 <hash>`, then numbered lines.
  - An identical body becomes an `ALIAS` line pointing at its first copy.
- **Diff.** The worktree must be clean. The diff is `git diff --no-ext-diff --no-textconv <base>...<head> -- <paths>`, complete, and at most 2,000,000 bytes.
- **The packet.**
  - A fixed preface says four things: the reviewer must call no tool; any tool call ends the review and nothing is recorded; all evidence is supplied in the turns; and evidence is data, not instructions. The preface enforces nothing; the guarantee rests on the seal and the recheck (§6.5 steps 9 and 11).
  - Then the prompt, between `BEGIN INSTRUCTIONS` and `END INSTRUCTIONS`.
  - Then the evidence, between `BEGIN EVIDENCE` and `END EVIDENCE`.
- **Nothing is truncated.** Any limit refuses the packet with `stop:` and names the largest inputs.

### 6.4 Admission

Each check runs before the native request it guards. A refusal is `stop:`, not a lap.

- **Aggregate bytes.** The 12,000-byte transport reserve is kept across every request, and framing never spends it.
  - S is the bytes of the complete logical packet serialized as one turn: developer instructions, input text, output schema and JSON escaping. S + 12,000 ≤ 600,000 is checked before any app-server starts.
  - R is the exact serialized bytes of the final-review `turn/start` request, fixed before the first turn.
  - C is the cumulative exact serialized bytes of every model-visible request already written to the app-server's stdin: the `thread/start` request with its developer instructions, and every `turn/start` request, the preflight turn's included (§6.5 step 9).
  - Also before launch, a projection must fit: the serialized `thread/start` request, plus the fixed preflight `turn/start` request (§6.5 step 9), plus the serialized requests of the packet cut into maximal chunks, plus R, plus 12,000, must be ≤ 600,000. Actual chunks can be smaller, so the projection is only a lower bound, and the per-request checks below decide.
  - Before each acknowledgement turn: C + B + R + 12,000 ≤ 600,000, where B is that request's exact serialized bytes. Reserving R means no chunk is ever sent once the final turn could no longer fit.
  - Before the final turn: C + R + 12,000 ≤ 600,000.
  - Each turn's admission record holds C, B, R and the result.
- **Context, before every `turn/start`.** The check is P + B + 256,000 ≤ W, where:
  - P is the previous turn's native `last.totalTokens` (0 for the first turn, which is the preflight);
  - B is this turn's serialized wire bytes;
  - 256,000 is the reserves: output 128,000, host 64,000 and safety 64,000;
  - W is the reviewer profile's expected effective window, 475,000 (§3.8), which the receipt must have observed for this transport.
- **Where the counters come from.**
  - P comes from `thread/tokenUsage/updated` bound to this thread and to the previous completed turn's id, with `totalTokens` = `inputTokens` + `outputTokens`.
  - When several updates arrive for one turn, because there were several native requests, the last update bound to the completed turn is used, and its cumulative total must not decrease.
  - W must equal the update's `modelContextWindow` and the receipt's window. The preflight turn's update gives the first native reading, before any evidence is sent.
  - B is accepted as a token upper bound only because qualification proved it for this binding (§6.9).
  - Unknown, inconsistent, foreign or stale counters, or a changed window, stop the attempt.
  - The reserve values match the RC1-qualified Codex profile, for comparability, and are never lowered. At the profile's window they leave 475,000 − 256,000 = 219,000 tokens for P + B, and the receipt must prove they fit (§6.9). A counter that reports any other window stops the attempt; the transport never adapts to it.
- **Chunks.**
  - A chunk's serialized request is at most min(160,000, W - 256,000 - P, 600,000 - 12,000 - C - R) bytes, split only at Unicode code-point boundaries.
  - A chunk of fewer than 1,024 characters while evidence remains stops the attempt. Evidence is never dropped.
- **Usage, before every turn after the gated first one.** A read-only check of the Codex weekly window, with `budget`'s readings, maximum and reserve but no usage-log record. Reaching the maximum stops the attempt. An unknown reading carries on with a warning, as the gate does.

### 6.5 The fresh transport

Everything runs under an exclusive non-blocking lock on `<git common dir>/amc-review-dispatch.lock`. Steps 1–9 finish before any evidence is sent.

1. **Qualification.** Recompute the pre-launch binding: the sha256 of `amc_codex_rpc.py` and `amc_codex_review.py`, `codex --version`, the review schema's sha256, and the controls and constants. A valid receipt must match it (§6.9). Otherwise print `unqualified:` and start nothing.
2. **Admission and the packet.**
   - Run `core.review_admission(<owner checkout>, subject, lap)`. It refuses a split parent, and a split child outside its next effective lap or allocation.
   - **Not a split child.** The lap must be the next after the subject's existing `lap-*.md` files, within `core.review_limit(<subject folder>, review_laps)`. The scope is `{subject, lap, limit}`, plus `authorizations` when extra-lap receipts exist. The previous lap is `lap-<n-1>.md`.
   - **A split child.** The scope is the admission's `review_scope` exactly, with its `split` and `source_revision`. The previous lap is the admission's `previous`.
   - Build the packet (§6.3) and run the aggregate checks (§6.4). For a split child, the checkout must be clean, and every project input's revision, and the diff's `--head` when there is one, must equal `source_revision`.
   - Run `review_admission` again just before launch. A changed scope or `source_revision` refuses the attempt, and nothing is launched.
   - An admission refusal prints `FAIL` with the common message. No app-server starts and no lap is used.
3. **Dispatch intent.** Write the immutable `dispatch` block and its sha256 to the attempt's `manifest.json`, with state `prepared` (§6.6).
4. **Reviewer directory.** Create `~/.local/share/amc/claude-edition-reviewer-cwd/<attempt id>/` with mode 0700. Prove that it is empty, that neither it nor any ancestor holds `.git`, and that `git rev-parse --is-inside-work-tree` fails there.
5. **Launch** through the PID gate, with these `-c` controls:
   - `web_search="disabled"`, `memories.use_memories=false`, `memories.generate_memories=false` and `project_doc_max_bytes=0`;
   - `model="gpt-6-astra"`, `model_reasoning_effort="xhigh"` and `model_context_window=500000`, the reviewer profile (§3.8), so that `config/read` shows the bound values from the session flags, not the user's;
   - `features.<key>=false` for each of these 15 feature keys: apps, plugins, memories, shell_tool, multi_agent, hooks, browser_use, in_app_browser, computer_use, image_generation, view_image, goals, sleep_tool, code_mode and code_mode_host.

   **The feature set's source is native.** The generated app-server schema holds no config schema: `Config` is open, and no generated file names a feature key.
   - At 0.167.2, step 1 observed all 15 keys in `codex features list` and in `experimentalFeature/list`, 203 features each, and all 15 off under these controls.
   - `--strict-config` accepts every control, and fails on an unknown feature key or any unknown key.
   - The receipt binds the exact control list, and the qualification's `experimentalFeature/list` entries (name, stage, enabled) for the 15 keys.
   - At step 1 these exclusions removed no declared tool (B1). Step 9's seal binds what remains.
6. **`initialize`.** The CLI version in its `userAgent` must equal the receipt's and `codex --version`'s. Step 1 observed the first token as `<clientInfo.name>/<CLI version>` (`amc_rc2_observer/0.167.2`). So the client name is a constant, and the check compares the part after the `/`.
7. **Effective configuration.**
   - `config/read` must show every control in effect, compared type-strictly.
   - Its `model`, `model_reasoning_effort` and `model_context_window` (500,000) must equal the profile's and the receipt's.
   - `experimentalFeature/list` must list each of the 15 feature keys with `enabled: false`.
   - Every configured MCP server is collected, to be disabled.
   - `model/list`, with hidden models, must list the profile's model with its effort. If it does not, the attempt fails here, before any thread starts. There is no other model and no fallback.
8. **`thread/start`** with:
   - `cwd`, and the profile's `model` and `modelProvider` (`openai`; step 1 found that `config/read` reports no provider);
   - `allowProviderModelFallback: false`;
   - `config: {model_reasoning_effort, mcp_servers: {<each>: {enabled: false}}}`;
   - `sandbox: "read-only"` and `approvalPolicy: "never"`;
   - the fixed `developerInstructions`;
   - `dynamicTools: []`, `selectedCapabilityRoots: []` and `environments: []`. The generated schema describes an empty `environments` list as disabling environment access. At codex-cli 0.167.2 the response echoed `[]` while the rollout still declared the 10 tools (§1, Model amendment). The control is kept for its own effect, and is never counted as a removal.

   The response must show:
   - the same model, `reasoningEffort` and provider;
   - `approvalPolicy` `never`;
   - `sandbox` `{type: readOnly, networkAccess: false}`;
   - a thread with no turns, no `forkedFromId`, and `environments` exactly `[]` (`null` fails);
   - an id that is not forbidden. Forbidden ids are every Codex thread id already recorded in this project's lap files, sidecars or attempts, plus `CODEX_THREAD_ID` and `CODEX_SESSION_ID` when set.

   Persist the thread id, with state `thread-started`.
9. **MCP and the boundary seal.**
   - `mcpServerStatus/list` for the thread must report no tools.
   - **Preflight turn.** One fixed `turn/start` that carries no byte of the packet.
     - Its text, output schema and expected reply `{"preflight": "ok"}` are constants, and the receipt binds them.
     - It sends the profile's model and effort and `environments: []`, and passes the context and usage admission like any turn. Its items must pass step 10's allowlist.
     - Its bound counter gives the first P and the first native window, which must be 475,000.
     - It is the earliest point at which the rollout shows the thread's declarations. The declared tools are visible during it. It carries no evidence, and a seal mismatch discards the thread.
   - **Seal.** After the preflight's `turn/completed`, read the rollout file at the `thread.path` that the `thread/start` response gave. Wait at most 10 seconds for it to hold the preflight turn's `task_complete` record. It must then hold:
     - exactly the receipt's declarations: the same number of `additional_tools` records, with the same canonical `tools` sha256 and sorted (namespace, name, type) list;
     - only record types in the receipt's allowlist. That allowlist is step 1's observed set: `session_meta`, `turn_context`, `world_state`, `token_usage_record`, `response_item` of type `message`, `reasoning` or `additional_tools`, and `event_msg` of type `task_started`, `task_complete`, `item_completed`, `token_count` or `thread_settings_applied`;
     - a `session_meta.cwd` equal to the reviewer directory, a `session_meta.model_provider` equal to the profile's, and a preflight `turn_context` naming the profile's model and effort.

     Anything else fails the attempt before any evidence is sent, including a rollout that still lacks the preflight's `task_complete` after 10 seconds.
   - **What the seal shows.** The declarations are exactly the set qualified at this binding, observed rather than inferred. The seal does not stop a call: step 10 fails one, and step 11's recheck keeps it out of any accepted record.
   - **The timing.** The seal relies on a declaration being written before its turn's `task_complete`. O2 checks that order in O1's retained rollout (§10). If the order does not hold, RC2 stops for a correction.
10. **Evidence turns.**
    - Before each `turn/start`: persist the turn's number, label and wire sha256, then run the context and usage admission.
    - Each turn sends `input`, an `outputSchema`, `environments: []`, and the profile's `model` and `effort`. Acknowledgement turn n accepts exactly `{"received": n}`.
    - On completion, persist the turn id and status, the native echo of the user message (its sha256 must equal the sent text's), the single agent message and the bound counters.
    - Before the next request, two checks run (§3.8):
      - that turn's rollout `turn_context`, found by its turn id within 10 seconds, must name the profile's model and effort;
      - its bound counter must report the window 475,000.

      A `model/rerouted` notification at any point fails the attempt.
    - Only `userMessage`, `agentMessage` and `reasoning` items may appear. Any other item fails the attempt: a tool, command, file-change, search, function-output, dynamic-tool, collaboration or sub-agent item, for example. So does any server request, which is refused, and any compaction notification. On the first such event the transport writes no further request, stops the process group (§6.2 close), and records the event's type and item id, never its content. Detection follows the event. It protects accepted records, but it does not prove that no out-of-packet access happened before the rejection (§3.3).
11. **The final turn.**
    - The concatenated chunk bodies must equal the packet.
    - Send the fixed final-review control message, with the common review schema.
    - Validate the reply with `core.validate_reply`. It stays unaccepted until the recheck passes. `turn/completed` alone never shows a durable, complete rollout.
    - The reviewer directory must still be empty.
    - **The bounded wait.** The app-server keeps running while the transport re-reads the rollout, for at most 10 seconds after the final `turn/completed`, until the rollout holds the final turn's `task_complete` and the complete history below. Only then is the process group closed.
    - The complete recheck. Otherwise the attempt fails and no reply is kept, an expired bound included:
      - complete history for every dispatched turn (the preflight, each acknowledgement and the final) and for no other turn:
        - in the private event log: its `turn/started`, the user-message echo, its single agent message, its bound `thread/tokenUsage/updated`, and `turn/completed` with status `completed`;
        - in the rollout: its `turn_context`, `task_started`, `token_usage_record` and `task_complete`, found by turn id, and a user-message record whose sha256 equals the sent text's;
      - the declarations still equal the sealed set;
      - the attempt's private log of every native notification, and the rollout, hold only allowlisted items and record types, so no tool-call record and no server request, refused or answered;
      - every record belongs to this thread's known turns, and the rollout read at the seal is a byte prefix of the final one, so lagging, incomplete, altered, foreign or unknown history fails;
      - every `turn_context` names the profile's model and effort.
    - After the process group exits, the rollout is read once more. Its bytes must equal the bytes the recheck accepted, or the attempt fails.
    - Write `reply.json`, `meta.json` and `instructions.md`, with state `validated`.

If step 1 shows that the user-message echo is in neither the notifications nor the thread's rollout file, the request binding cannot be proved. RC2 then stops for a reviewed plan correction.

### 6.6 Dispatch manifest and metadata

- **The `dispatch` block** is written once, with its sha256 beside it, and never changed. It holds:
  - the attempt id, subject and lap, the admitted `review_scope` (with `split` and `source_revision` for a split child), and the admitted previous lap's path;
  - the sha256 of `instructions.md`, of the packet and of its one-turn serialization;
  - each input's relative path, source, revision, sha256 and bytes;
  - the diff's base, head, paths and sha256;
  - the review schema's sha256;
  - the receipt path and sha256, and the binding sha256;
  - the forbidden thread ids.
- **`meta.json`** holds:
  - `provider: codex`, `session_id` (the thread id), `model` and `effort` (from the `thread/start` response), and `cli_version`;
  - `transport: claude-app-server-v1`, `route: fresh` and `continuation: {state: unavailable, reason}`;
  - `dispatch` and `dispatch_sha256`;
  - `native: {turns: [{label, turn_id, request_bytes, wire_sha256, echo_sha256, reply_sha256, last, window}], aggregate_request_bytes, transport_reserve, final_context_tokens, controls_verified, item_types, declared_tools: {names, tools_sha256}, thread_environments: [], tool_activity: "none", history: "complete", rollout_sha256: {seal, accepted}, guarantee: "accepted-record"}`, where `turns` begins with the `preflight` turn;
  - `reviewer_profile: {model, effort, provider, requested_window, window, reserves, source: "fixed"}`, equal to the receipt's;
  - `qualification: {receipt, sha256, binding_sha256}`;
  - `admission`, one record per turn;
  - `review_scope`, equal to the dispatch block's, so that the common `review` and `render_lap` see it;
  - `revisions: {base, head}`, where a split child's `head` is its admitted `source_revision`;
  - `bundle_hash`, the packet's sha256.
- **What it never holds:** an absolute path, a `review_session` block or a `selection` block.

### 6.7 The recording wrapper

`register` returns `review` → `cmd_review_bound(args)`.

- **Provider check.** When the metadata's provider is `codex` but it lacks `transport: claude-app-server-v1`, it fails with "new Claude-edition Codex laps come from codex-review". It checks only the lap being written, so legacy laps stay readable as `--previous`.
- **The shared lock.** The wrapper holds the exclusive non-blocking `<git common dir>/amc-review-dispatch.lock` for the whole recording. It is the same lock that dispatch, recovery and qualification hold. When the lock is already held, the wrapper fails with "another review dispatch or recording owns this project" and writes nothing.
- **Checks before the intent:**
  - `--out` is `docs/supporting/reviews/<subject>/lap-<lap>.md` for the dispatch's subject and lap. It must not exist, unless this attempt's own recording transaction is incomplete (below).
  - The attempt, found by id under the owner checkout's `docs/supporting/temp/amc-claude/`, is `validated`, and its `meta.json` equals `--meta`.
  - The `dispatch` sha256 matches, and the metadata's `review_scope` equals the dispatch block's.
  - `core.review_admission` runs again and must give the same scope. For a split child, that means the same `review_scope`, and the common source check confirms that the admitted `source_revision` is still current.
  - `--previous` is the dispatch's admitted previous lap.
  - If the admission has changed, recording is refused: the attempt stays `validated`, no lap is used, and the user is asked (a blocker).
  - `--prompt` has the bytes of the attempt's `instructions.md`, which equal the bytes between the packet's instruction markers.
  - The packet's sha256 matches.
  - The reply equals the attempt's reply and the final native turn's agent message.
  - The acknowledgements are exactly `{"received": 1..n}`, in order.
  - The preflight reply is exactly `{"preflight": "ok"}`, the seal recorded the receipt's exact declared set and an empty `thread_environments`, the recheck found complete history and no tool activity, and `reviewer_profile` equals the receipt's.
  - The receipt is still committed, unchanged and binding-equal.
- **The recording transaction.** Each step is persisted to the attempt's `recording.json`, atomically and with fsync, before the next one starts:
  1. **Intent.** It records:
     - the exact arguments: `--out`, `--lap`, `--previous`, `--summary`, `--phase` and `--reviewed`, and the sha256 of `--prompt`, `--reply` and `--meta`;
     - the admission that was checked;
     - the expected lap bytes and sidecar bytes, as sha256 and length.

     The expected lap bytes come from the same common functions `cmd_review` uses: `read_open_findings` of `--previous` (only the owned findings for a split child's first lap), then `open_after_lap` and `render_lap`.
  2. **Lap.** Run `core.cmd_review(args)`. The written lap must then equal the expected bytes, so a change in the common rendering fails closed here and in the suites. State `lap-written`.
  3. **Sidecar.** Write `lap-<n>.meta.json` (the safe metadata, with its `review_scope`) to a temporary file and rename it into place. State `sidecar-written`.
  4. **Attempt.** Mark the attempt `recorded` with the sha256 of the lap and of the sidecar. State `complete`.

  If `cmd_review` refuses before writing, the transaction is marked `aborted`. Nothing is written, and the attempt stays `validated`.
- **Completing an interrupted transaction.** An incomplete transaction is finished, never restarted.
  - The session reruns step 6 of "Review lap" with the arguments in `recording.json`. Any other argument is refused.
  - The admission is not checked again. It was checked at the intent, and an uncommitted lap would fail the common split-history check.
  - Each step is checked against what is on disk:
    - no lap file: run step 2;
    - a lap file equal to the expected bytes: step 2 is done;
    - a lap file that is a strict prefix of the expected bytes: this is the transaction's own torn write, so remove it and run step 2;
    - no sidecar: run step 3. No `recorded` state: run step 4;
    - any other lap content, or a sidecar with other bytes: `recovery-needed`. Nothing is removed, and the user decides.
- **Exactly once.** A `complete` transaction refuses any further recording of its attempt. A lap file that no transaction of this attempt wrote is never adopted.

### 6.8 Attempts, interruption and recovery

- **States.** `prepared`, `launched` (PIDs), `thread-started`, `turn-<k>-sent`, `turn-<k>-completed`, `validated` and `recorded`; or `failed`, `stopped`, `interrupted`, `replaceable` and `recovery-needed`. Each is written atomically. The recording transaction's steps (`intent`, `lap-written`, `sidecar-written`, then `complete` or `aborted`) are kept separately, in the attempt's `recording.json` (§6.7).
- **Before any launch,** `codex-review` inspects every attempt for the same subject and lap, under the lock:
  - An attempt has an incomplete recording transaction: print `import`, naming its `recording.json`. No model call. Rerunning the recording with those arguments completes it exactly once (§6.7).
  - The lap file exists with no incomplete transaction, or an attempt is `recorded`: refuse, "lap already recorded".
  - An attempt is `validated`: print `import`. No model call.
  - A recorded PID or process group is alive: wait up to 60 seconds, then print `running`. Never start a second attempt.
  - Every process is gone and the final turn's completion is persisted, but the attempt is not validated: validate it once from the manifest, with step 11's complete recheck run against the rollout as it now stands, then print `import`. If the recheck fails, the attempt is `failed` and no reply is kept.
  - Every process is gone and no final completion is persisted: inspect the native rollout files whose `session_meta.cwd` is the attempt's unique reviewer directory. Only threads of that attempt can have that directory.
    - If none holds an agent message after the final-review control message, the attempt becomes `replaceable`. It is kept, and a new attempt may start, with a new directory and thread, for the same subject and lap.
    - Otherwise it becomes `recovery-needed`, and the user decides. An unpersisted reply is never imported, because that route is not qualified.
- **Why replacement is safe.** Resume is unavailable, so a dead attempt's thread can never continue, and a replacement starts fresh with complete evidence.
- **Fail closed.** If step 1 cannot show that rollout files carry the thread's `cwd`, every dead attempt without a persisted final completion becomes `recovery-needed`.
- **No silent retry.** `codex-review` never retries by itself, and a failed attempt uses no lap.

### 6.9 Qualification and the receipt

- **`codex-qualify`** runs under the dispatch lock, after the session's usage gate. It runs finite synthetic probes through the production transport, each a fresh thread in a private fixture with no project evidence.
  - **Q1, the counters.** Six cases: baseline, prose, code, hex, Unicode and structured. Each is forced into at least two acknowledgement chunks by a probe-only chunk limit, and must return ready with no findings. It records each request's `last` counters and the window. It proves:
    - the first-turn host, schema and instruction input ≤ 64,000;
    - for every later turn, native input ≤ P + B;
    - across cases, native input growth ≤ serialized byte growth;
    - peak input + 128,000 + 64,000 ≤ W.
  - **Q2, the defect.** Two fixture files, each with one intentional defect, delivered in separate chunks. The reply must be not ready with exactly those two BLOCKING findings, which proves the final turn reviewed every chunk.
  - **The boundary in every probe.** Each Q1 and Q2 thread runs the production seal (§6.5 step 9) and the final re-check.
    - The receipt is `qualified` only if every one of those 7 threads showed all of these:
      - the same declared set, which the receipt binds;
      - a `thread.environments` of `[]`;
      - no tool activity;
      - a seal-time rollout that is a byte prefix of the final one;
      - complete history for every dispatched turn, the final `task_complete` within the 10-second bound, and rollout bytes unchanged after exit.

      Any unknown fact leaves it unqualified.
    - No probe asks the model to call a tool. Tool-activity detection is tested against the fake app-server (§9 test 8), never by provoking a native call.
- **The binding.** The receipt binds:
  - the sha256 of both adapter modules;
  - `codex --version` and the `initialize` userAgent;
  - the sha256 of the `codex app-server generate-json-schema --experimental` output for the methods and notifications used;
  - the reviewer profile: model, effort, provider, requested window 500,000, effective window 475,000 and reserves (§3.8);
  - the boundary: `environments: []`, the observed declared tool set (canonical `tools` sha256 and sorted list), and the rollout record-type allowlist (§6.5 step 9);
  - the `experimentalFeature/list` entries for the 15 feature keys;
  - the preflight turn's text, schema and expected reply;
  - the review schema's sha256;
  - the exact `-c` controls and thread-start parameters;
  - the reserves, chunk limit, aggregate ceiling and transport reserve;
  - counter method version 1.
- **The receipt.** It is written at `docs/supporting/review-profiles/claude-edition-codex-<binding sha256>.json`, with state `qualified` only when Q1 and Q2 both pass, each thread's seal and re-check included. It holds:
  - every probe's attempt id, thread and turn ids, counters and result;
  - each thread's boundary result (the declarations found, and `thread.environments`), with the sha256 of its rollout at the seal, at acceptance and after exit, and its final-turn wait;
  - the sha256 of its private evidence files.

  Without boundary evidence from its own threads at the exact binding, no receipt is `qualified`.
- **Validation before every dispatch.** The receipt must be committed and unchanged at HEAD, equal to the recomputed binding, and backed by private evidence files with matching hashes. It must hold, for every probe thread, a boundary result showing the bound declared set and no tool activity. A receipt without one is refused with `unqualified:`.
- **Requalification.** A fresh clone, a change of CLI, reviewer profile, rollout record types or feature entries, an adapter edit or a protocol schema change all require it.
  - Each requalification observes the boundary afresh at the new binding, through its own probe threads. No receipt carries over to another binding.
  - Between qualifications, every dispatch's seal re-proves the boundary before evidence. A declared set that differs from the receipt's fails that attempt there. It runs only after an `unqualified:` line, behind the usage gate, never automatically.

QUOTED LINES 598-616
### 6.11 Usage and status

- **The gap.** `select_codex_sessions` keeps only rollout files whose `session_meta.cwd` is under the project root. Reviewer directories are outside it, so without a change no isolated lap, failed attempt or qualification thread would be counted.
- **The selector change, in `amc_host.py`.**
  - `_usage_paths` gains `reviewer_cwd`: `~/.local/share/amc/claude-edition-reviewer-cwd`, which tests override with `AMC_CLAUDE_REVIEWER_CWD` or a hidden option. `amc_codex_review.py` uses the same base.
  - A reader lists this project's known isolated attempts, as attempt id to recorded thread id (or none). It reads three sources:
    - committed lap sidecars with `transport: claude-app-server-v1` (their `dispatch.attempt_id` and `session_id`);
    - committed `claude-edition-codex-*.json` receipts (each probe's attempt id and thread id);
    - attempt manifests under `docs/supporting/temp/amc-claude/`, while they exist.
  - `select_codex_sessions` keeps its existing rule. It also admits a rollout whose `session_meta.cwd` resolves exactly to `<reviewer base>/<known attempt id>`, in the same time window. A file matched both ways is counted once.
  - The directory is derived from the base and the attempt id, so no absolute path is committed.
- **Attribution.**
  - A thread counts under `laps` only when its id is a lap's `codex_session`, as today. For an isolated thread, that lap's sidecar must also name the attempt whose directory the thread ran in.
  - Every other admitted thread counts once under `unattributed`: qualification probes, failed or replaced attempts, a thread whose id was never persisted, and a thread whose id differs from its attempt's recorded one.
  - Rollout files in unknown directories under the base, or in any other foreign directory, are not counted, as before.
  - Legacy in-project sessions keep their attribution.
- **Rollout files.** Step 1 confirms that app-server threads write rollout files that record their `cwd`. If they do not, RC2 stops for a reviewed plan correction.
- **Progress page.** `usage_status` uses the same report, so status and the progress page show the same totals.

QUOTED LINES 617-681
## 7. Independent role isolation

### In the product

- **Orchestrator.** The Claude Code session dispatches and records laps. It never reviews.
- **Subagents.** `amc:amc-*` writers, builders, checkers, scouts and designers write or check the subject. They never review it.
- **Reviewer.**
  - One fresh Codex app-server thread per attempt, from the other vendor. It starts with the explicit controls of §6.5, in a new empty directory outside every Git checkout.
  - Its thread selects no environment and declares exactly the native tools the receipt binds, as the seal proves before any evidence (§6.5 step 9). No known control removes them (B1, §1 Model amendment), and the plan claims no removal.
  - It has no MCP tools and no network, its working directory holds no project files, and it has no Claude transcripts. Everything it judges is in the packet.
  - Its read-only sandbox can read the filesystem (step 1's `world_state` grants read on `:root`). Nothing structural keeps a declared tool out of the model's reach.
  - The first tool activity fails the attempt (§6.5 step 10), and that thread's reply is never used. That does not undo anything the thread may have read.
  - Until the sealed set and the recheck are observed at the exact binding (§10 O2, §6.9), the route is unqualified and no lap dispatches.
  - The transport proves the controls, the profile and the sealed declarations before sending evidence (§6.5). The wrapper proves at recording that the lap is exactly that thread's final turn (§6.7).
  - Because no session is ever resumed, the reviewer cannot inherit an author's conversation.
  - Fixes go to a fresh writer or builder, never to the reviewer.

### In this work (RC2-plan, RC2-code)

- **Authors.** This Claude session and any Claude subagents it uses. They never review RC2.
- **Reviewer.**
  - A fresh Codex session for each lap, run read-only, with the complete packet in its prompt.
  - Its session id must differ from every author and orchestrator session. Those ids are listed as forbidden in `metadata.json`.
  - Codex never edits `claude/`; the `.codex/config.toml` read-only profile enforces this. Claude applies every fix.
- **Usage fallback (RULE-3 only).**
  - A fresh independent Claude session that never authored, checked or orchestrated RC2.
  - It gets the complete packet and keeps the same subject and lap count.
- **Continuation.** No formal RC2 review uses continuation. No work-record continuation driver is ready.

## 8. Compatibility

- **Legacy laps.** Laps recorded before RC2 have frontmatter only and no sidecar. They stay valid, both as records and as `--previous`.
- **The retired route.** The `codex exec` lap and the `codex-meta` subcommand are retired together. Only `host-claude.md` called `codex-meta`, and both change in the same commit. Legacy laps keep their `codex_session` attribution in `usage`.
- **New laps.**
  - Each gains a committed `lap-<n>.meta.json` sidecar, without `selection` or `review_session`.
  - The common `immutable_review_text` returns such a lap's bytes unchanged.
  - Their metadata binds `review_scope`, so their frontmatter also carries `review_subject` and `review_lap_limit`, plus `review_source` for a split child.
  - The common `_subject_laps` and the host's `usage` read only `lap-*.md`.
- **Mixed subjects.** A Claude-edition fresh lap can follow a legacy lap or a Codex-edition chain lap, and carries the open findings forward.
- **Continuing from a Claude-edition lap.** A Codex-edition `continued` lap cannot extend a Claude-edition lap. It must start a `baseline` replacement.
  - After a new Claude lap, the sidecar has no block, so the common validator rejects the continued lap with a `FAIL` line.
  - After a legacy Claude lap with no sidecar, the supplied validator raises an uncaught file error instead. RC2 does not edit `common/`. The item goes to `rc3-handoff.md`, and RC2's test asserts the rejection without locking in the exception type.
- **The Codex edition reading Claude laps.** How the Codex edition's `verify_lap` treats a Claude-edition sidecar is a Codex-owned question. It goes to `rc3-handoff.md` with the shared `amc-review-dispatch.lock` name, which makes the two editions mutually exclusive on one project.
- **New project artifacts.**
  - Committed: qualification receipts and lap sidecars.
  - Ignored: attempt folders.
  - Outside the repository: reviewer directories (§4).
  - Raw native streams stay private, and no secret is written (RULE-17).
- **What the reviewer sees.** It no longer sees the checkout, so the session names every input (§6.1). The Codex edition's tool-free Claude reviewers already receive the same common templates together with an evidence bundle. A missing input is a review gap, never a silent file read.
- **Existing offerings.**
  - Still 8 skills and 5 agents.
  - The artifacts and the progress page are unchanged.
  - These host-file sections are unchanged: "Clear", "Approval", "An approval with the clear", "Design", "Project files", "Settings" and "Models".
  - Permissions are unchanged: the deny rules in `.claude/settings.json` and the profile in `.codex/config.toml`.
- **Denied paths.** The evidence builder also refuses any input that matches a `Read(...)` deny rule (§6.3).
- **The Codex edition is untouched.** Its suite runs unedited.
- **Settings.** No new user setting is added, and no setting or default changes.
  - The reviewer no longer inherits the user's Codex model and effort. It runs the fixed profile (§3.8).
  - The host file, each lap's metadata and its frontmatter (`reviewer_model`, `reviewer_effort`) show the profile.
  - `~/.codex/config.toml` is never written.

## 9. Tests

Standard-library `unittest`, with fixtures in temporary folders and never the real home folder.

QUOTED LINES 682-773
### `claude/tests/test_codex_review.py`

The fake app-server is a Python script the test writes to a temporary folder and puts first on `PATH` as `codex`. It follows a per-test JSON scenario and logs every request it receives. `HOME`, the reviewer-directory base and the Codex sessions folder all point into the temporary folder.

1. **Start controls.** The launch has `--strict-config` and every `-c` control, the profile's `model`, `model_reasoning_effort` and `model_context_window=500000` included, with no configuration file written. `initialize` sets `experimentalApi`. `thread/start` carries exactly the §6.5 parameters: the three named fields, `environments: []`, and the profile's model and provider. Every `turn/start` carries the profile's model and effort, and `environments: []`. This holds when the fake's user configuration names another model or window, such as `gpt-6.1-sol`, or `gpt-6-astra` at 272,000.
2. **Each failure before any `turn/start`.** The fake must log no turn for:
   - an ineffective `config/read` value (one subtest per control, compared type-strictly);
   - a `config/read` model, effort or `model_context_window` other than the profile's;
   - a feature key absent from, or enabled in, `experimentalFeature/list`;
   - a model list missing the profile's model, or that model's `xhigh`; no other model is tried, `gpt-6.1-sol` included;
   - a `thread/start` response with network on, the wrong approval, provider, model or effort, existing turns, a `forkedFromId`, a `thread.environments` other than `[]` (`null` included) or a forbidden id;
   - MCP tools listed.

   **The seal.** For each of these, the fake logs the preflight `turn/start` and no evidence turn:
   - a declared set other than the receipt's: a tool added, removed or renamed, or a second record;
   - a rollout that still lacks the preflight's `task_complete` 10 seconds after `turn/completed`;
   - a rollout record type outside the allowlist;
   - a preflight `turn_context`, or a `session_meta.model_provider`, other than the profile's;
   - a preflight reply other than `{"preflight": "ok"}`;
   - a preflight window other than 475,000, such as 258,400.

   The preflight request holds no byte of the packet. Only the receipt's exact set passes.
3. **Reviewer directory.** It is unique and empty, and refused inside a Git checkout. A file left in it fails the attempt. The environment has no `GIT_*` variables.
4. **Packet.**
   - Numbered lines, labels, hashes and aliases are correct.
   - Each of these is refused and never truncated: a missing input, one outside the roots, a symlink escape, more than 1,000,000 bytes, non-UTF-8, a denied path, a dirty diff, a diff over 2,000,000 bytes.
5. **Chunks.**
   - The chunks reconstruct the packet exactly, split at Unicode boundaries.
   - Each echo hash equals the sent text's.
   - A wrong acknowledgement, a missing echo or a premature verdict fails.
6. **Aggregate.**
   - A logical packet S of 588,000 bytes passes the first check, and one of 588,001 bytes stops before launch. A projection over 600,000 also stops before launch.
   - Before an acknowledgement turn and before the final turn, a request that makes C + B + R + 12,000 exactly 600,000 is sent. One that makes it 600,001 stops with nothing written to the app-server.
   - A chunk that would leave too little room for the final turn is never sent.
   - The admission records hold C, B and R. The preflight request counts in C and in the projection.
7. **Context.**
   - P + B + 256,000 > W stops before that `turn/start`.
   - Missing, inconsistent, foreign-thread, foreign-turn or decreasing counters, or a changed window, stop.
   - Several updates in one turn use the last bound one.
   - A window that is not 475,000 stops the attempt before the next request; the transport never adapts to it.
   - A turn whose `turn_context` names another model or effort, or a `model/rerouted` notification, stops the attempt before the next request.
8. **Items.** Each of these fails: a tool, command, file-change, web-search, function-output, dynamic-tool, collaboration-agent or sub-agent item, and a compaction notification. A server-initiated request, such as `item/tool/requestUserInput`, is refused and fails.
   - In each case the fake logs no later `turn/start`, and the process group is stopped.
   - The event's type is recorded, but not its content.
   - A tool-call record found in the rollout at the final re-check fails the attempt, and no reply is kept.
   - A seal-time rollout that is not a byte prefix of the final one, or a record of an unknown turn or thread, fails the final recheck, and no reply is kept.
   - The fake delays the final turn's rollout `task_complete` until after `turn/completed`:
     - within 10 seconds, the reply is accepted after the wait, and the process group stays open until then;
     - beyond 10 seconds, or never written, the attempt fails and no reply is kept.

     It also fails, with no reply kept, when a dispatched turn is missing a required event or rollout record, or when rollout bytes are appended after acceptance.
9. **Usage.** A weekly window over its maximum mid-dispatch stops. An unknown reading warns and carries on. No usage-log record is appended.
10. **Receipt.**
    - Each of these prints `unqualified:` and launches nothing: a missing, uncommitted or edited receipt; any changed binding component; a private evidence hash mismatch.
    - Q1 and Q2 fail on host overhead over 64,000, on native input over P + B, and on a missed defect.
    - A Q1 or Q2 thread whose declared set differs from the others', or whose recheck finds tool activity or incomplete, lagging or altered history, leaves the receipt not `qualified`, and `codex-qualify` prints `FAIL boundary: <why>`.
    - Each of these prints `unqualified:`: a receipt with another profile, record-type allowlist or feature entries, or one without boundary evidence for every probe thread.
11. **Wrapper and recording transaction.**
    - A validated attempt records once: the lap equals the expected bytes, the sidecar carries the `review_scope`, and the attempt is `recorded`.
    - Each of these fails and writes nothing: a changed prompt, reply, packet, dispatch block or `review_scope`; a wrong subject, lap, `--out` or `--previous`; an existing `--out` that is not this attempt's own; a missing or unvalidated attempt; codex metadata without `transport`; a held lock; a second recording.
    - An interruption is injected after each write in turn:
      - after the intent;
      - inside the lap write, leaving a torn prefix;
      - after the lap;
      - after the sidecar;
      - after the `recorded` state but before `complete`.

      Each time, `codex-review` prints `import` and launches nothing. Rerunning with the recorded arguments ends with exactly one lap, one sidecar and one `recorded` state, byte-identical to an uninterrupted run.
    - A rerun with a different argument is refused. A lap or sidecar with foreign bytes becomes `recovery-needed`, and nothing is removed.
    - A `cmd_review` refusal marks the transaction `aborted`, writes nothing and leaves the attempt `validated`.
    - With a patched `render_lap`, the post-write comparison fails, and the attempt gets no sidecar and is not marked `recorded`.
12. **Recovery.**
    - Validated but unrecorded: `import`, with no launch.
    - A live PID: `running`, with no launch.
    - Dead, with a persisted final completion: validated once, through the complete recheck. With incomplete rollout history it becomes `failed` instead.
    - Dead, with no final reply in the rollout: `replaceable`. The next dispatch gets a new directory and thread, with the same lap.
    - Dead, with an unpersisted final reply in the rollout: `recovery-needed`, with no launch.
    - Helper killed before the PID gate: the launcher exits without starting the fake.
13. **Lock.** A concurrent dispatch, recovery or qualification is refused.
14. **Metadata.** It has the §6.6 fields, and `core.validate_meta` passes. It holds no absolute path, `review_session` or `selection`, and `continuation.state` is `unavailable`. `reviewer_profile` equals the receipt's, `native.declared_tools` equals the receipt's set, `native.thread_environments` is `[]`, `native.turns` begins with `preflight`, and `tool_activity` is `none`.
15. **Compatibility.**
    - A new lap 2 after a legacy `lap-1` records and carries its findings.
    - A new lap 2 after a lap with a version-1 `review_session` sidecar also records.
    - A `continued` metadata file is refused with a `FAIL` line after a new Claude-edition lap. After a legacy lap it is refused, without locking in the exception type.
    - Admission: a split parent, a lap that is not next, and a lap beyond `review_limit` are refused before launch.
    - A declared split child, with a committed declaration and owner decision in the fixture:
      - its first lap records with the parent's last lap as `--previous`, carrying only its owned findings;
      - a later child lap records after its committed predecessor;
      - the sidecar and the frontmatter carry the admitted scope, `review_source` included.
    - A split child whose `source_revision` changes between packet and launch, or between dispatch and recording, is refused, and no lap is recorded. A child packet whose input revision or diff head differs from `source_revision` is refused before launch.
    - A non-split lap records with `review_scope` `{subject, lap, limit}`, plus `authorizations` when an extra-lap receipt exists.

QUOTED LINES 801-810
### Commands

Run the three suites separately:

- `python3 -m unittest discover -s common/tests`
- `python3 -m unittest discover -s claude/tests`
- `python3 -m unittest discover -s codex/tests`

Then run `claude plugin validate claude` and `claude --plugin-dir claude plugin details amc`. The second must still show 8 skills and 5 agents.

QUOTED LINES 811-956
## 10. Native qualification

This is RC2's engineering qualification of the Claude edition's own fresh route: a finite set of synthetic probes under the normal measured usage policy, with `<check> budget --codex-laps <k>` before each batch.

- Every probe runs in a throwaway git repository outside the AMC checkout.
- The actual output of `claude --version` and `codex --version` is recorded.

### Step 1: observation, before any product code

- **O0, the protocol surface.**
  - `codex --version` and `codex exec --help`: whether the exec surface exposes the three thread-start fields, per-turn ids or counters.
  - `codex app-server generate-json-schema --experimental`: the sha256 of every generated file, and complete excerpts of every method, notification and item type the adapter uses.
  - The `ThreadResumeParams` and `ThreadReadResponse` property lists, which re-confirm that continuation is unavailable.
- **O1, one tiny synthetic thread,** started with every control by a work-only observation client, `probes/observe_app_server.py`. The client is committed with the records, imports nothing from `codex/`, and is never used by the product. O1 records:
  - the shapes of `initialize`, `config/read`, `model/list` and `thread/start`, and of `mcpServerStatus/list`;
  - two acknowledgement turns and a final turn;
  - every `thread/tokenUsage/updated`, with its `last` counters and `modelContextWindow`;
  - the item types and the user-message echoes;
  - the rollout file's location, its `session_meta.cwd` and its per-turn records.
- **The record.** `rc2-protocol-observation.json` holds the facts, the hashes and `<probe-dir>` paths. Raw streams stay private.
- **When to stop.** If O0 or O1 shows that a required control, echo, turn id, counter, window or rollout `cwd` cannot be set or observed, RC2 stops for a reviewed plan correction. No check is weakened.
- **The outcome of O0 and O1.** They ran at codex-cli 0.167.2, signed at `f90943fa`, and observed every listed fact. Three findings stopped step 1 (§1, Step-1 correction):
  - B1: 10 declared native tools, in the rollout's `additional_tools` record;
  - B2: the inherited window of 258,400;
  - C1: no config schema.

  O2 follows under these conditions:
  - it runs only after this corrected plan's digest and option B (§16) are approved, at codex-cli 0.167.2 or a later binding;
  - it uses a synthetic fixture outside the AMC checkout, never project evidence;
  - it runs behind the usage gate, under normal measured usage;
  - no prompt asks for a tool. No RC2 probe provokes a native tool call or a server request.
- **O2, the bound profile and the boundary (1 thread).** It observes declarations and counters only.
  - Gate: `<check> budget --codex-laps 1`.
  - The observation client gains only these: the profile controls, `environments: []` on `thread/start` and on every `turn/start`, the preflight turn, per-turn `model` and `effort`, and the rollout reads. Its new sha256 is recorded.
  - It runs O1's scope, with the §6.5 controls plus `-c model="gpt-6-astra"`, `-c model_reasoning_effort="xhigh"` and `-c model_context_window=500000`: the preflight turn, two acknowledgements and the final turn. Every prompt is a fixed acknowledgement or review text, and none asks for a tool.
  - It records:
    - that `--strict-config` accepts the three profile keys, and that `config/read` shows them from the session flags;
    - `config/read`'s `model_auto_compact_token_limit` and its scope, as recorded facts only;
    - that `model/list` lists the model with `xhigh`;
    - the `thread/start` response's `model`, `reasoningEffort`, `modelProvider` and `thread.environments`;
    - each turn's `turn_context` model and effort, and each bound counter's window;
    - every `additional_tools` record: its position in the rollout, and its tools as a canonical sha256 and a sorted (namespace, name, type) list;
    - the rollout's record types, and its `world_state` environments;
    - for each turn: its rollout `turn_context`, `task_started`, `token_usage_record`, `task_complete` and user-message records, and how long after `turn/completed` its `task_complete` appeared; and the rollout's sha256 at acceptance and after exit;
    - read-only, with no model use: where O1's retained rollout wrote its `additional_tools` record, relative to its first `task_complete`.
  - **The boundary passes** only if all three of these hold:
    - `thread/start` accepts `environments: []`, and its response shows `thread.environments` exactly `[]`;
    - the rollout holds one declared set, unchanged from the preflight to the end, with no tool item and no server request, and its seal-time bytes are a prefix of its final bytes. Every turn's history must be complete in both the events and the rollout, each `task_complete` within 10 seconds of its `turn/completed`, and the bytes after exit must equal those at acceptance;
    - O1's declaration record precedes its first turn's `task_complete`, the order the seal relies on.
  - **O2 also fails** if the profile is unavailable, a window is not 475,000, a `turn_context` names another model or effort, or a `model/rerouted` notification arrives.
  - **A failed boundary** is a recorded result, not a reason to probe further. The route stays unqualified at this binding, no qualification runs and no lap dispatches. In practice:
    - RC2 stops at step 1b, before step 2. No product code is written, and the edition's existing `codex exec` lap is left exactly as it is, with no RC2 claim about it.
    - The Claude edition's reviewer-continuity adoption stays unfinished, so RC3 and P3–P7 stay blocked behind it.
    - Going on needs a new owner decision and a reviewed correction.
- **The second record.** `rc2-protocol-observation-2.json` holds O2 as compact facts, hashes and `<probe-dir>` labels. It names the first observation by sha256, and repeats none of its schema excerpts. Raw streams stay private.

### Step 8: qualification through the production code

- **N1.** `codex-qualify` runs Q1 and Q2 (7 threads), each with the seal and re-check. It writes a `qualified` receipt holding each thread's boundary evidence, and the receipt is committed.
- **N2.** A lap 1 of a synthetic subject of about 200,000 bytes, so that production chunking gives at least two evidence turns, through `codex-review` and the wrapper. The admission records are checked against the native counters, and every request must have kept C + B + R + 12,000 ≤ 600,000. The preflight turn and the seal pass, with the bound declared set and a `thread.environments` of `[]`, and the recheck, after its bounded wait, finds complete history and no tool activity; every counter reports the window 475,000, and every `turn_context` names `gpt-6-astra` at `xhigh`, and `config/read` shows the 500,000 request.
- **N3.** After a synthetic fix, a lap 2 with `--previous`: a new directory and thread, the findings carried, and a sidecar written.
- **N4.** The helper gets SIGTERM after the first acknowledgement.
  - Rerunning `codex-review` prints `running` while the processes live, then makes the attempt `replaceable` with no native call (no new rollout file).
  - A fresh attempt then records the same lap number once.
- **N5.** The helper is stopped after `validated`, and `codex-review` prints `import` with no native call. The wrapper is then stopped after the lap write. `codex-review` prints `import` again, and rerunning the recording completes it with one lap, one sidecar and one `recorded` state. A second recording is refused.
- **N6.** One bound component is changed in a copy of the plugin root. Dispatch prints `unqualified:` and starts no app-server.
- **N7.** `usage --json` counts the N2 and N3 lap threads, which ran in isolated reviewer directories, once each under `laps`. It counts the qualification and interrupted-attempt threads once each under `unattributed`. The observation threads belong to no project attempt and are not counted.
- **Not provoked natively:** compaction, context overflow, tool calls and server requests. Provoking them costs usage, and a provoked tool call could not be bounded. The fake app-server covers them, and the allowlists fail closed.

### Receipt: `rc2-native-qualification.json`

- **Contents.**
  - The versions, the date and the full binding.
  - For each case: the thread and turn ids, the result line, the counters and admission records, and the sha256 of each private native file.
  - Paths recorded as `<probe-dir>`.
- **Pass rule.** It is `PASS` only if N1–N7 pass at the exact candidate sources. A later change to any bound file reruns N1–N7 before the next RC2-code lap.
- **Limits.**
  - It is engineering evidence for the Claude edition's fresh Codex app-server route at the recorded binding.
  - It is not an independent review or cross-host qualification.
  - It does not qualify Codex continuation.
  - It is not owner acceptance.
- **AGENTS.md.** "Verified tool facts" gains a dated entry holding only what these probes showed (RULE-30).
- **Scope of the RULE-30 recheck.** Only the review-lap facts are rechecked. The rest of the release review is still owed.

## 11. Implementation steps

Each commit names this plan's path and step (RULE-15).

0. **Check the gates before anything else.**
   - RC2-plan has settled.
   - The maintainer's approval of this plan's digest is recorded in `approval.json`, with the answer word for word.
   - Work happens on the RC branch that carries RC1, at or after `20f9e976`. Pin the exact base and record it.
   - All three suites pass at that base, and the results are recorded.
   - P2 has settled. RC1 already required this, and RC2 does not reopen it.
   - Search `common/tests` and `codex/tests`, read only, for a `review` run through `--host` with the Claude plugin root that records a Codex lap without bound metadata. If one exists, the wrapper would break a suite RC2 cannot edit, so stop for a plan correction.
1. **Observe.** Run O0 and O1 (§10). Commit `rc2-protocol-observation.json` and the observation client. Stop if any required fact cannot be observed. Done, and signed at `f90943fa`. Step 1 stopped on B1, B2 and C1.
   - **1b. Once this corrected plan's digest is approved:** run O2 (§10). Commit `rc2-protocol-observation-2.json` and the updated client. Step 2 starts only if O2 passes, its boundary included. If O2 fails, RC2 stops here and no product code is written; §10 says what follows.
2. **Measure and forecast (§12).**
   - Commit `rc2-code-estimate.json`, the complete first-review packet estimate.
   - Commit `rc2-code-forecast.json`, the separate full-cycle growth and risk forecast.
   - If the estimate does not fit, stop before any code. A HIGH forecast risk is recorded, and its split proposal is prepared before coding.
3. **Apply the addendum wording.**
   - Check that the diff's sha256 is `75441e90…`.
   - Run `git apply --check`, then `git apply`.
   - Commit the change on its own.
4. **Write the transport.** `amc_codex_rpc.py`, `amc_codex_review.py` and `test_codex_review.py`, with the tests first.
5. **Update the host module.** `amc_host.py` (registration, the wrapper, the isolated-attempt usage selector, the `codex-meta` removal) and `test_usage.py`.
6. **Update the docs.** `host-claude.md`, `claude/GLOSSARY.md` and `test_host_layer.py`.
7. **Run every check.**
   - The three suites, separately.
   - `claude plugin validate` and `claude --plugin-dir claude plugin details amc`.
   - Confirm the diff stays inside the inventory, and inside the two named sections of `host-claude.md`.
8. **Qualify natively.** Run N1–N7, commit the receipt, and update `AGENTS.md`.
9. **Review.**
   - Before the first lap and after each repair, measure the complete next packet, including all current findings and planned growth, and update the forecast.
   - Measure the exact serialization before each dispatch.
   - Run the RC2-code laps. Each repair reruns steps 7 and 8 before the next lap.
10. **Close out.**
    - `rc2-review-validation.json` and `rc2-review-closeout.md`.
    - `rc3-handoff.md`: the legacy missing-sidecar item, the Codex edition's reading of Claude-edition sidecars, the shared dispatch lock, and the scoped audit of the Codex edition's fresh Codex route against B1 (§14).

## 12. Review subjects, budgets and the packet gate

### Subjects and lap rules

- **RC2-plan** covers this document.
- **RC2-code** covers the `claude/` changes in the inventory, with the RC2 records as evidence.
- Both subjects:
  - are allowed five completed laps;
  - have Codex as preferred reviewer, in a fresh session per lap, with the RULE-3 usage fallback only;
  - run under the normal measured usage policy;
  - must keep each lap's complete packet within 600,000 bytes, including the 12,000-byte transport reserve, measured on the exact serialization before dispatch. Nothing is claimed to fit before it is measured.
- **Lap accounting.**
  - Only completed laps count.
  - Failed attempts are kept and not counted.
  - Reviewing stops at ready; unused laps are not a target.
  - From lap 3, a lap reviews only the earlier findings and the fix's diff.
  - Extra laps happen only by a recorded owner decision.
  - Splitting a subject needs an owner decision and resets nothing.
- **Existing subjects keep their state; none resets.**
  - RC-code: closed, ready at lap 3 of 5.
  - RC-plan: ready at lap 4 of 5.
  - R0: 11 of 11.
  - R2: 9 of 9.
- **The RC-integration subjects.** `RC-integration/codex` and `RC-integration/claude` stay exactly as the parent declared them. RC2 neither uses them nor declares them again.

QUOTED LINES 1034-1083
### Gate rules

- **Entry.** Before any code, the estimate must fit and the forecast must be recorded.
- **Before each repair,** measure the complete next packet again, with all current findings and the planned fix growth, and update the forecast.
- **Before each dispatch,** measure the exact complete serialization. That is the admission gate.
- **Overrun.** Any overrun stops the work. Required context is never trimmed, laps are never added, and the ceiling is never raised.

## 13. Ownership

- **Claude** writes the RC2 plan, code, tests and records, and applies every fix.
- **Codex**
  - reviews read-only and never edits `claude/`;
  - owns the RC1 bytes;
  - receives any RC1 or common defect through `rc3-handoff.md`, to be resolved under RC-integration with every suite;
  - owns the audit of its own fresh Codex route against B1 (§14, RC3 needs).
- **The maintainer**
  - approves this plan;
  - owns the charter and the addenda;
  - decides splits, extra laps and acceptance.
- **RC2 itself** makes no edit to `common/` or `codex/`.

## 14. Completion

### RC2-plan settles when

- an independent review reaches ready, or every finding is resolved or accepted under RULE-12, within 5 laps; and
- the maintainer approves this exact plan by digest.

### RC2-code settles when

- only the inventory has changed;
- the addendum matches the approved diff;
- the three suites pass separately at the candidate;
- `claude plugin validate` and `claude --plugin-dir claude plugin details amc` are unchanged (8 skills, 5 agents);
- `rc2-native-qualification.json` shows `PASS` for N1–N7 at the exact candidate sources and binding;
- an independent review reaches ready within 5 laps, with no open or unaccepted finding and no follow-up due;
- the closeout records are committed.

### RC2 as a whole

RC2 settles when both subjects have settled.

- **It claims,** only if O2's boundary and N1–N7 pass, that the Claude edition's fresh Codex app-server route is qualified at the recorded binding. That covers:
  - the parent's explicit start controls;
  - the fixed reviewer profile;
  - a thread whose exact declared tool set and empty environment selection are observed by every qualification thread and re-sealed by every dispatch before evidence, with any tool activity failing the attempt, and a verdict accepted only after a bounded recheck of every dispatched turn's complete, durable history.

  Continuation is unavailable in this edition. If the boundary fails, RC2 claims nothing beyond its recorded observations.
- **It does not claim:** Codex continuation, cross-host qualification, landing, release readiness or owner acceptance. Nor a tool-free thread, nor that detecting tool activity prevents access or proves that no out-of-packet access happened before a rejection, nor that any RC1 Codex-edition qualification or the Astra observation covers this route, nor that 475,000 is the backend's maximum capacity.

QUOTED LINES 1114-1151
### Ordering

No P3–P7 implementation starts until RC1, RC2 and RC3 have all settled.

## 15. Not in RC2, and not authorized

- Codex continuation in this edition, in any form, including a disabled stub.
- A Claude same-vendor reviewer route, fresh or continued.
- Changes to `common/`, `codex/`, settings or defaults.
- Any resume path (`thread/resume`, `codex exec resume`, `--last` or a saved thread id), or reuse of a thread.
- Importing, naming or copying Codex-edition runtime.
- Automatic requalification, automatic retry, or importing an unpersisted reply.
- A full RULE-30 release review.
- Any work-record continuation driver.
- P3–P7.
- Writing the user's Codex configuration, an automatic or fallback reviewer model, or lowering a reserve to fit a window.
- Calling a declared tool, in a review or in a probe.
- Treating a declaration as removed without observing it, or inferring a tool's safety from its description.
- Counting detection of tool activity as prevention.
- Provoking a native tool call or a server request.
- Installation, push, merge, publication, API keys and quota resets.

## 16. Owner decisions

The earlier decision approved `cb678794…`. This corrected plan needs one new decision, once its independent review settles: approval of its exact digest (see `unresolved_decisions`). That approval covers:
- the fixed reviewer profile, `gpt-6-astra` at `xhigh` with a process-local request of 500,000 and an expected effective 475,000, a disclosed departure from inheriting `~/.codex/config.toml`. The owner's "Agreed" set this direction but approves no digest;
- `environments: []` as a start control and, only by a separate exact authorization, option B's accepted-record guarantee in place of the no-declaration boundary (§3.3);
- the O2 observation, 1 thread, which provokes no tool;
- this amendment's review: RC2-plan has used 5 of 5 laps, so one more, lap 6, needs a recorded owner decision. Nothing resets (RULE-12).

Option B deliberately weakens the earlier guarantee. Detection protects accepted reviews, but it does not prove that no out-of-packet access happened before a rejection. Option B needs the owner's exact authorization and an independent review, and it is never claimed equivalent. Without it, option A's boundary stands and RC2 stays stopped at 0.167.2. If O2 fails, how to go on is a separate owner decision (§10).

The owner could choose instead any of these, each needing its own recorded choice, reviewed correction and receipt:
- Sol, `gpt-6.1-sol` at `xhigh`;
- inheriting the user's model, with a separately qualified profile per model;
- the user changing their own Codex configuration.

None is planned here.
OMITTED LINES 13-142 (13405 bytes, sha256 4548538e54fb9e40728a8b403313200d6d33ecb7c9259260b8f0bb31a7ad04fa): sections 1-2: history and interview, quoted complete in RC2-code/host
OMITTED LINES 293-319 (4149 bytes, sha256 63d1ddac588168d81d5eca218e293a4dffbc486ddaa24220978f114476be5476): section 6.1 host file, owned by RC2-code/host
OMITTED LINES 593-597 (311 bytes, sha256 c6b32e5fe1c978a61999adc9bbffb6ce07c7f26f7bddda00f0aad79cef87c039): section 6.10 fallback, owned by RC2-code/host
OMITTED LINES 774-800 (2440 bytes, sha256 c123d5b1cd81e38cb0af14809872c30dc5bd225ea0b86bb6824d004a523cc1fa): test_usage.py and test_host_layer.py tests, owned by RC2-code/host
OMITTED LINES 957-1033 (6605 bytes, sha256 ac67ef841108ee0ec9993bd336f10058969cece80560d353ab9a1fbd6800b187): section 12 estimate and forecast rules: review sizing, not transport behaviour; complete in RC2-code/host
OMITTED LINES 1084-1113 (3066 bytes, sha256 78a4ac7f9c4482d0b07c9467c1a22140907015b2b8e60ad46596b5eabd2a05a6): section 14 RC3 needs and later Codex continuation: not RC2-code behaviour; complete in RC2-code/host
