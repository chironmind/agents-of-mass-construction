---
type: plan
summary: RC2, the Claude edition's reviewer-continuity adapter - a Claude-owned fresh Codex app-server transport with the parent's explicit start controls, tool-free complete evidence, byte and context admission, bound turns, durable recovery and an exact qualification receipt; continuation reported unavailable; the approved addendum wording, tests, native qualification and review gates.
status: draft
---

# RC2: the Claude edition's reviewer-continuity adapter

Draft dated 2026-11-14. Claude is the author, because this edition is Claude-owned work (RULE-37). This plan is **not approved**. It goes first to an independent fresh Codex review (RC2-plan) and then to the maintainer. No source changes until both gates pass. Codex never edits `claude/`. Claude does the implementation.

The parent plan is approved: `docs/supporting/codex-usage-feedback/reviewer-continuity/plan.md` (sha256 `c11274f855a0c5a11d5e09f07aff25d8f73806918596b13854685e208e114cb3`). It comes with `claude-handoff.md` (`9f31c581c958d8586cbfd070025838b0b88eaa1a45d2a6b89d2e49c6eb9d3658`) and `claude-protected-wording.diff` (`75441e90e5a0d4e4a6edcfc6e709bdd4b44fb740c9c3fd20bd15f98c990560bc`). That work's `approval.json` binds all three by digest.

## 1. Context

- **What the owner asked for (§2).** One independent reviewer, kept across correction laps. The approved parent plan splits the work into four parts, in this order:
  - RC1: the shared contract and the Codex edition.
  - RC2: the Claude-owned adoption (this plan).
  - RC3: cross-host qualification.
  - P3–P7: only after RC1–RC3 settle.
- **RC1 is independently ready.** The evidence is in `rc1-review-validation.json`:
  - RC-code was ready at lap 3 of 5, reviewed source `99b251fa`.
  - All 430 tests across the three suites passed at `20f9e976`.
  - Codex cannot edit `claude/`, so this pass also shows the current Claude suite already passes against RC1's common changes.
- **Native limits.** These come from `rc1-native-validation.json`, candidate `20f9e976`.
  - **Claude continuation is qualified**, with these details:
    - provider `claude`, model `claude-opus-5-5` at `xhigh`;
    - Claude Code 2.1.325, protocol 1, Codex-edition package `4dbbee7b…`;
    - checks passed: production-baseline, process-restart, complete-fix-delta, history-chain, effective-controls, cached-context-upper-bound, multiple-request-accounting, duplicate-result, canonical-record;
    - evidence: two turns of one synthetic session.

    This qualifies only the Codex edition's Claude-reviewer adapter. It is engineering evidence, not a review and not owner acceptance.
  - **Codex continuation is unavailable** on codex-cli 0.167.2:
    - `ThreadStartParams` accepts `dynamicTools`, `selectedCapabilityRoots` and `allowProviderModelFallback`.
    - `ThreadResumeParams` cannot set any of them.
    - Neither `ThreadReadResponse` nor `ThreadResumeResponse` has a typed field that proves their retained values.

    No supported API proves `dynamicTools=[]`, `selectedCapabilityRoots=[]` or `allowProviderModelFallback=false` after a resume. This plan invents none.
  - **Fresh Claude and Codex routes are qualified**, but only for the Codex edition's own adapters and package binding (`4dbbee7b…`; codex-cli 0.167.2; `gpt-6.1-sol` at `xhigh`; window 475,000; aggregate ceiling 600,000). That qualifies neither the Claude edition's legacy `codex exec` lap nor any new Claude adapter. The Codex adapter sources supplied with RC2-plan lap 1 are a protocol and interface reference only. RC2 qualifies its own transport (§6.9, §10).
- **What the Claude edition does today.**
  - `claude/reference/host-claude.md` → "Review lap" runs one fresh `codex exec --json -s read-only …` per lap.
  - In `claude/scripts/amc_host.py`, `codex_lap_meta` takes model and effort with `setdefault` from the *first* `turn_context` record. That is "first wins": the first turn's values label the lap even if later turns differ. The handoff forbids this for later turns.
  - `claude/tests/test_usage.py` → `CodexMeta.test_reads_the_turn_context` locks in that first-wins behaviour.
  - Laps carry no `review_session` block and no `.meta.json` sidecar. The common `review` command validates them as legacy standalone records.
  - `host-claude.md` has no Claude-reviewer route and no fallback route.
  - The exec lap runs with `-C <dir>` in the project or brief worktree. It is read-only but can read the checkout, and it uses the user's Codex defaults. It sets no MCP, feature, `dynamicTools`, `selectedCapabilityRoots` or `allowProviderModelFallback` control, binds no per-turn identities and admits no context.
- **What follows for this edition.** Its preferred reviewer is Codex, and it has no Claude-reviewer route, so no continuation can be qualified here. The parent still requires the fresh Codex session to start with explicit controls (read-only sandbox, network disabled, approval never, no MCP, `dynamicTools=[]`, `selectedCapabilityRoots=[]`, `allowProviderModelFallback=false` and the configured feature exclusions) and to use a separately qualified fresh session where continuation cannot be proved. Keeping the legacy exec surface cannot waive that. RC2 therefore replaces the exec lap with a Claude-owned fresh app-server transport. It sets and natively verifies those controls, delivers complete evidence tool-free, admits every native request against bytes, context and usage, binds every acknowledgement and the final turn, recovers without duplicate calls or laps, and checks its exact qualification before sending evidence. Continuation is reported unavailable.
- **Revisions.** The first revision corrected the six blocking findings of RC2-plan lap 1 (L1-1 to L1-6), and lap 2 resolved all six. This revision corrects lap 2's four blocking findings:
  - L2-1, the transport reserve kept across cumulative requests: §6.4;
  - L2-2, the admitted review scope bound before dispatch and at recording: §6.5–§6.7;
  - L2-3, usage attribution of isolated reviewer threads: §6.11;
  - L2-4, the durable recording transaction under the shared lock: §6.7, §6.8.

  Laps 1 and 2 are kept under `reviews/rc2-plan-lap-1/` and `reviews/rc2-plan-lap-2/`. RC2-plan has used 2 of its 5 laps.

## 2. Interview and authority

### The owner's words

Verbatim, from `docs/supporting/codex-usage-feedback/reviewer-continuity/interview.md`, 2026-11-13.

User:

> I'm confused as to why the size keeps growing

User:

> Is there a way to keep a reviewer sub agent alive until it returns ready? That way we only ask it to review the diff which should alleviate my concerns, right?

Between those two messages, the assistant gave an explanation of the size growth. The parent record keeps it only as context.

### The assistant's reply

As recorded there. The parent notes that it keeps the prose and list wording but leaves out emphasis and citation links.

> Yes—we can reuse the same independent reviewer across review laps. Both Claude and
> Codex support resuming a saved session, so the process needn’t stay running continuously.
>
> I’d recommend this workflow:
>
> 1. First review: give a fresh reviewer the relevant baseline, requirements and complete change.
> 2. Follow-up reviews: send that reviewer the exact diff since its last review, responses to its findings, new test results and any necessary additional context.
> 3. Finish: stop when ready, or when the agreed review/context limit is reached. Record each lap separately.
>
> The reviewer stays independent because it never writes the implementation. Independence
> does not inherently require forgetting its previous review.
>
> The caveat is that a small follow-up message does not mean a small total context. The
> original evidence and subsequent conversation still count toward the model’s context
> window. Cached history also occupies that window. This would reduce repeated packet
> construction, but wouldn’t by itself eliminate context overflow or guarantee quota savings.
>
> AMC currently enforces fresh reviewer sessions, so this requires changing its review
> rule and adapters. My recommendation is one fresh reviewer per subject, retained across
> correction laps, combined with leaner evidence selection. That addresses the underlying
> problem more directly than another ceiling increase.

User:

> Let's do that

### What has been established since

- **The earlier statement was general.** The sentence "Both Claude and Codex support resuming a saved session" was a general statement about the CLIs, made before any qualification.
- **What the measurements show.** Both CLIs have a resume command. Only Claude continuation has qualified, and only through the Codex edition's adapter at the versions in §1.
- **Codex resume is not qualified for either edition.** It cannot prove the three controls above.
- **The owner's request is not met in this edition.** Here the reviewer is Codex, so "keep a reviewer sub agent alive until it returns ready" is not delivered by RC2. Every lap stays a fresh Codex session.
- **What partly addresses the owner's concern.** RULE-12 already narrows later laps: from lap 3, a lap reviews only the earlier findings and the fix's diff.
- **Nothing else is inferred.** No 672,000-byte work ceiling or other owner answer is read into these messages.

### Authority

- **Parent approval.** The owner's answer was **"Approved"**. It is recorded in `approval.json`:
  - question sha256 `4ecb15216d3c566453bf8754751b1a1768ba1e69f3978f488a19068b19f8b2ee`; the question text is not supplied here;
  - interpreted scope "Approve full plan and exact changes (Recommended)";
  - reviewed source `24f53fc4`;
  - adoption: "Common/Codex protected wording is authorized for RC1 after P2 settlement; Claude-owned wording remains for Claude under RC2.";
  - limits: "Normal measured usage; existing 600000 complete-packet ceiling including12000 reserve; no additional R0/R2 laps. No installation, push, publication or merge."
- **The Claude addendum wording.** The patch is the approved `claude-protected-wording.diff`, bound by digest. RC2 applies it byte for byte. Any other wording in `claude/CHARTER.md` needs a new explicit maintainer approval.
- **This RC2 authoring request.** The work's orchestrator dispatched it. It is not an owner answer and adds no authority. No owner question was asked while drafting this plan.

## 3. Resolved design: a fresh-only app-server adapter

1. **No continuation code.** No resume call of any form (`thread/resume`, `codex exec resume`, `--last` or a saved thread id) and no disabled stub exists in `claude/`.
   - Codex continuation cannot be qualified (§1), and unqualified code would be untestable surface (RULE-20).
   - Every lap, retry and replacement starts a new thread with complete scoped evidence: everything the lap's RULE-12 scope needs. From lap 3 the scope narrows as RULE-12 says, but delivery stays complete for that scope.
2. **The legacy `codex exec` lap is retired.**
   - It passes none of `dynamicTools`, `selectedCapabilityRoots` or `allowProviderModelFallback`, runs in the checkout, and reports no per-turn identities or context counters.
   - Step 1's observation (§10) records the exec surface. If it turns out to expose every required control and counter, the plan is corrected through review, not changed silently.
3. **A Claude-owned fresh transport over `codex app-server`.**
   - **Before any evidence is sent (§6.5).** It sets and natively verifies every start control and an empty working directory outside every Git checkout.
   - **Tool-free evidence (§6.3).** It delivers the complete evidence as numbered acknowledgement chunks, then one final review turn.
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
   - Native method and field names come from the CLI's generated app-server schema, whose hash the receipt binds.
   - The RC1 qualification of those sources qualifies nothing here.
8. **Settings stay unchanged.**
   - The reviewer model and effort resolve from the user's effective Codex configuration, as the exec lap's do today, and the receipt binds them.
   - Reserves, ceilings and chunk size are code constants, not settings.

## 4. Bounded file inventory

| File | RC2 change |
|---|---|
| `claude/CHARTER.md` | Apply `claude-protected-wording.diff` exactly. Nothing else changes, including the date line. |
| `claude/reference/host-claude.md` | Rewrite "Review lap" (§6.1). List the new scripts and subcommands in "Host-specific files". No other section changes. |
| `claude/scripts/amc_codex_rpc.py` (new) | A bounded stdio JSON-RPC client for `codex app-server`, with a PID-gated launch (§6.2). |
| `claude/scripts/amc_codex_review.py` (new) | The evidence packet, admission and review scope, fresh transport, dispatch manifest, the recording check and transaction, attempts and recovery, and qualification (§6.3–§6.9). |
| `claude/scripts/amc_host.py` | `register` adds `codex-review` and `codex-qualify`, and returns `review` as the wrapper (§6.7). The usage selector also admits verified isolated attempt threads (§6.11). Remove `codex_lap_meta`, `cmd_codex_meta` and `codex-meta`, which only the retired exec lap called. Update the docstring. |
| `claude/tests/test_codex_review.py` (new) | The transport, admission, scope, binding, recovery, recording-transaction, qualification and wrapper tests, against a scripted fake app-server the test writes to a temporary folder (§9). |
| `claude/tests/test_usage.py` | Remove `CodexMeta` together with `codex-meta`. Add the multi-turn and mixed legacy-and-isolated attribution tests (§9). |
| `claude/tests/test_host_layer.py` | Add host-file, addendum, no-resume and no-cross-import assertions (§9). |
| `claude/GLOSSARY.md` | Add **review attempt** and **qualification receipt** (RULE-14), each citing RULE-3, RULE-12 and RULE-32. |
| `claude/AGENTS.md` | Add a dated "Verified tool facts" entry from the RC2 probes. Mark the `codex-meta` fact retired. Add `claude-reviewer-continuity/` to the records list. |

Records go under `docs/supporting/claude-reviewer-continuity/`:

- this plan;
- `approval.json`;
- `rc2-protocol-observation.json` and `probes/observe_app_server.py`, the work-only observation client (§10);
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

### 6.1 Host file, "Review lap"

Rewritten to say the following (RULE-3, RULE-12, RULE-17, RULE-31, RULE-32):

1. **Preflight** is unchanged: `codex --version` and `codex login status`, at the start of every run.
2. **Fresh only.** Continuing a reviewer session is unavailable in this edition, for two reasons. Codex's resume cannot set `dynamicTools`, `selectedCapabilityRoots` or `allowProviderModelFallback`, and its thread read cannot prove their values (checked with codex-cli 0.167.2). And the edition has no qualified continuation adapter. Every lap, retry and replacement is a new thread with the complete evidence for its RULE-12 scope.
3. **Inputs.**
   - The filled prompt is in `$P`.
   - Every file the prompt refers the reviewer to is named as `--input`: the subject, its inputs, the glossaries and the charter.
   - A change also names its diff, with `--base`, `--head` and one `--path` per brief file.
   - The reviewer has no tools, so a file that is not supplied is not reviewed.
   - Denied paths are never named ("Project files").
4. **The usage gate** is unchanged: `<check> budget --codex-laps 1`.
5. **Dispatch**, from the project root: `<check> codex-review --subject <subject> --lap <n> --prompt "$P" --dir <dir> [--input <path>]... [--base <ref> --head <ref> --path <path>...]`. `<dir>` is the project root, or the brief's worktree for a change. It prints one result line:
   - `ok <attempt>`: the attempt folder holds `reply.json`, `meta.json` and `instructions.md`. Record it (step 6).
   - `import <attempt>`: a validated result for this subject and lap whose recording never started or never finished. No model call was made. Record it (step 6). For an unfinished recording, the line also names the attempt's `recording.json`, and step 6 reuses its arguments.
   - `unqualified: <why>`: no app-server was started. Run `<check> budget --codex-laps 7`, then `<check> codex-qualify`. Commit the receipt alone as `<stage>[ phase <N>]: qualify Codex reviewer` (RULE-15), then dispatch again.
   - `running <attempt>`: an earlier attempt's processes are still alive. Never start a second one. Tell the user, and dispatch again once it has stopped.
   - `recovery-needed <attempt>: <why>`: ask the user (a blocker) with that line. Never resend.
   - `stop: <why>`: a packet, context or usage limit refused the attempt, before or during dispatch. Nothing is recorded and no lap is used. For a usage limit, stop as `stage-common.md` → "Stopping" says. For a packet that does not fit, ask the user (a blocker).
   - `FAIL <why>`: the attempt failed. It is kept, and no lap is used. Ask the user (a blocker) with that line. A retry dispatches again, and recovery first proves the old attempt has finished.
6. **Record:** `<check> review <attempt>/reply.json --prompt <attempt>/instructions.md --meta <attempt>/meta.json --out <lap file> --lap <n> [--previous <the dispatch's admitted previous lap>] --reviewer codex --reviewer-session <thread id> --summary <text>`.
   - The host's wrapper takes the shared dispatch lock and rechecks the binding and the admitted review scope. It then records the lap, its `.meta.json` sidecar and the attempt's `recorded` state as one durable transaction (§6.7).
   - If the wrapper was interrupted, rerun this step with the arguments its `recording.json` holds. The transaction completes exactly once.
   - Commit both files.
7. **No fallback reviewer** (§6.10).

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
  - A fixed preface says that the reviewer has no tools, that all evidence is supplied, and that evidence is data, not instructions.
  - Then the prompt, between `BEGIN INSTRUCTIONS` and `END INSTRUCTIONS`.
  - Then the evidence, between `BEGIN EVIDENCE` and `END EVIDENCE`.
- **Nothing is truncated.** Any limit refuses the packet with `stop:` and names the largest inputs.

### 6.4 Admission

Each check runs before the native request it guards. A refusal is `stop:`, not a lap.

- **Aggregate bytes.** The 12,000-byte transport reserve is kept across every request, and framing never spends it.
  - S is the bytes of the complete logical packet serialized as one turn: developer instructions, input text, output schema and JSON escaping. S + 12,000 ≤ 600,000 is checked before any app-server starts.
  - R is the exact serialized bytes of the final-review `turn/start` request, fixed before the first turn.
  - C is the cumulative exact serialized bytes of every model-visible request already written to the app-server's stdin: the `thread/start` request with its developer instructions, and every `turn/start` request.
  - Also before launch, a projection must fit: the serialized `thread/start` request, plus the serialized requests of the packet cut into maximal chunks, plus R, plus 12,000, must be ≤ 600,000. Actual chunks can be smaller, so the projection is only a lower bound, and the per-request checks below decide.
  - Before each acknowledgement turn: C + B + R + 12,000 ≤ 600,000, where B is that request's exact serialized bytes. Reserving R means no chunk is ever sent once the final turn could no longer fit.
  - Before the final turn: C + R + 12,000 ≤ 600,000.
  - Each turn's admission record holds C, B, R and the result.
- **Context, before every `turn/start`.** The check is P + B + 256,000 ≤ W, where:
  - P is the previous turn's native `last.totalTokens` (0 for the first turn);
  - B is this turn's serialized wire bytes;
  - 256,000 is the reserves: output 128,000, host 64,000 and safety 64,000;
  - W is the qualified context window.
- **Where the counters come from.**
  - P comes from `thread/tokenUsage/updated` bound to this thread and to the previous completed turn's id, with `totalTokens` = `inputTokens` + `outputTokens`.
  - When several updates arrive for one turn, because there were several native requests, the last update bound to the completed turn is used, and its cumulative total must not decrease.
  - W must equal the update's `modelContextWindow` and the receipt's window.
  - B is accepted as a token upper bound only because qualification proved it for this binding (§6.9).
  - Unknown, inconsistent, foreign or stale counters, or a changed window, stop the attempt.
  - The reserve values match the RC1-qualified Codex profile, for comparability. The receipt must show they fit the bound model's window.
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
   - `features.<key>=false` for each feature exclusion that step 1 observes in the generated config schema. The expected set at 0.167.2 is apps, plugins, memories, shell_tool, multi_agent, hooks, browser_use, in_app_browser, computer_use, image_generation, view_image, goals, sleep_tool, code_mode and code_mode_host.

   The receipt binds the exact set, and `--strict-config` fails on an unknown key.
6. **`initialize`.** Its `userAgent` version must equal the receipt's.
7. **Effective configuration.**
   - `config/read` must show every control in effect.
   - Its `model` and `model_reasoning_effort` must equal the receipt's.
   - Every configured MCP server is collected, to be disabled.
   - `model/list`, with hidden models, must list that model with that effort.
8. **`thread/start`** with:
   - `cwd`, `model` and the receipt's `modelProvider`;
   - `allowProviderModelFallback: false`;
   - `config: {model_reasoning_effort, mcp_servers: {<each>: {enabled: false}}}`;
   - `sandbox: "read-only"` and `approvalPolicy: "never"`;
   - the fixed `developerInstructions`;
   - `dynamicTools: []` and `selectedCapabilityRoots: []`.

   The response must show:
   - the same model, `reasoningEffort` and provider;
   - `approvalPolicy` `never`;
   - `sandbox` `{type: readOnly, networkAccess: false}`;
   - a thread with no turns and no `forkedFromId`;
   - an id that is not forbidden. Forbidden ids are every Codex thread id already recorded in this project's lap files, sidecars or attempts, plus `CODEX_THREAD_ID` and `CODEX_SESSION_ID` when set.

   Persist the thread id, with state `thread-started`.
9. **MCP.** `mcpServerStatus/list` for the thread must report no tools.
10. **Evidence turns.**
    - Before each `turn/start`: persist the turn's number, label and wire sha256, then run the context and usage admission.
    - Each turn sends `input`, an `outputSchema` and the bound `effort`. Acknowledgement turn n accepts exactly `{"received": n}`.
    - On completion, persist the turn id and status, the native echo of the user message (its sha256 must equal the sent text's), the single agent message and the bound counters.
    - Only `userMessage`, `agentMessage` and `reasoning` items may appear. Any other item, tool, command, file or search included, or any compaction notification, fails the attempt.
11. **The final turn.**
    - The concatenated chunk bodies must equal the packet.
    - Send the fixed final-review control message, with the common review schema.
    - Validate the reply with `core.validate_reply`.
    - The reviewer directory must still be empty.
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
  - `native: {turns: [{label, turn_id, request_bytes, wire_sha256, echo_sha256, reply_sha256, last, window}], aggregate_request_bytes, transport_reserve, final_context_tokens, controls_verified, item_types}`;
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
  - Every process is gone and the final turn's completion is persisted, but the attempt is not validated: validate it once from the manifest, then print `import`.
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
- **The binding.** The receipt binds:
  - the sha256 of both adapter modules;
  - `codex --version` and the `initialize` userAgent;
  - the sha256 of the `codex app-server generate-json-schema --experimental` output for the methods and notifications used;
  - the model, effort and provider;
  - the review schema's sha256;
  - the exact `-c` controls and thread-start parameters;
  - the reserves, chunk limit, aggregate ceiling and transport reserve;
  - counter method version 1.
- **The receipt.** It is written at `docs/supporting/review-profiles/claude-edition-codex-<binding sha256>.json`, with state `qualified` only when Q1 and Q2 both pass. It holds every probe's attempt id, thread and turn ids, counters and result, and the sha256 of its private evidence files.
- **Validation before every dispatch.** The receipt must be committed and unchanged at HEAD, equal to the recomputed binding, and backed by private evidence files with matching hashes.
- **Requalification.** A fresh clone, a change of CLI, model or effort, an adapter edit or a protocol schema change all require it. It runs only after an `unqualified:` line, behind the usage gate, never automatically.

### 6.10 Fallback

- **This edition has no Claude-reviewer route.** When the Codex usage gate prints `stop:`, the configured RULE-3 fallback finds no admitted reviewer. The run saves its work and stops (`stage-common.md` → "Stopping").
- **This only writes down existing behaviour.** RC2 changes none of it.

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

## 7. Independent role isolation

### In the product

- **Orchestrator.** The Claude Code session dispatches and records laps. It never reviews.
- **Subagents.** `amc:amc-*` writers, builders, checkers, scouts and designers write or check the subject. They never review it.
- **Reviewer.**
  - One fresh Codex app-server thread per attempt, from the other vendor. It starts with the explicit controls of §6.5, in a new empty directory outside every Git checkout.
  - It has no tools, no MCP tools, no network, no project files and no Claude transcripts. Everything it judges is in the packet.
  - The transport proves this before sending evidence (§6.5). The wrapper proves at recording that the lap is exactly that thread's final turn (§6.7).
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
- **Settings.** No new user setting is added. The reviewer model and effort come from the user's Codex configuration, as before, and the receipt binds them.

## 9. Tests

Standard-library `unittest`, with fixtures in temporary folders and never the real home folder.

### `claude/tests/test_codex_review.py`

The fake app-server is a Python script the test writes to a temporary folder and puts first on `PATH` as `codex`. It follows a per-test JSON scenario and logs every request it receives. `HOME`, the reviewer-directory base and the Codex sessions folder all point into the temporary folder.

1. **Start controls.** The launch has `--strict-config` and every `-c` control. `initialize` sets `experimentalApi`. `thread/start` carries exactly the §6.5 parameters, the three named fields included.
2. **Each failure before any `turn/start`.** The fake must log no turn for:
   - an ineffective `config/read` value (one subtest per control);
   - a model or effort mismatch;
   - a model list missing the effort;
   - a `thread/start` response with network on, the wrong approval, provider, model or effort, existing turns, a `forkedFromId` or a forbidden id;
   - MCP tools listed.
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
   - The admission records hold C, B and R.
7. **Context.**
   - P + B + 256,000 > W stops before that `turn/start`.
   - Missing, inconsistent, foreign-thread, foreign-turn or decreasing counters, or a changed window, stop.
   - Several updates in one turn use the last bound one.
8. **Items.** A tool, command, file-change or web-search item fails, as does a compaction notification. A server-initiated request is refused and fails.
9. **Usage.** A weekly window over its maximum mid-dispatch stops. An unknown reading warns and carries on. No usage-log record is appended.
10. **Receipt.**
    - Each of these prints `unqualified:` and launches nothing: a missing, uncommitted or edited receipt; any changed binding component; a private evidence hash mismatch.
    - Q1 and Q2 fail on host overhead over 64,000, on native input over P + B, and on a missed defect.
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
    - Dead, with a persisted final completion: validated once.
    - Dead, with no final reply in the rollout: `replaceable`. The next dispatch gets a new directory and thread, with the same lap.
    - Dead, with an unpersisted final reply in the rollout: `recovery-needed`, with no launch.
    - Helper killed before the PID gate: the launcher exits without starting the fake.
13. **Lock.** A concurrent dispatch, recovery or qualification is refused.
14. **Metadata.** It has the §6.6 fields, and `core.validate_meta` passes. It holds no absolute path, `review_session` or `selection`, and `continuation.state` is `unavailable`.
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

### `claude/tests/test_usage.py`

16. `CodexMeta` is removed together with `codex-meta`. Every other existing test is unchanged, `test_attribution_dedup_window_and_codex` included.
    - Mixed attribution in one fixture, with eight threads:
      - counted once each under `laps`: a legacy in-project session with its legacy lap, and an isolated lap thread with its lap and sidecar;
      - counted once each under `unattributed`: a failed attempt known only from its manifest, a qualification probe known from a committed receipt, an attempt whose thread id was never persisted, and an isolated thread whose id differs from its attempt's;
      - not counted at all: a rollout in an unknown directory under the reviewer base, and one in a foreign directory.
    - With the attempt folders deleted, the isolated lap is still attributed through its committed sidecar.
    - A multi-turn lap thread counts once, and `usage_status` shows the same totals.

### `claude/tests/test_host_layer.py`

17. "Review lap":
    - says fresh only and that continuation is unavailable;
    - names `codex-review`, `codex-qualify` and the recording wrapper.

    No file under `claude/reference`, `claude/skills` or `claude/agents` holds a `codex exec` lap. No file under `claude/scripts` or `claude/reference` holds `thread/resume`, `exec resume` or `--last`.
18. The addendum:
    - contains the approved "RULE-3, RULE-12 The reviewer" bullet exactly as written in the diff;
    - no longer contains "**RULE-3 The reviewer** is Codex, run read-only";
    - still passes the existing tests that every cited rule exists.
19. No `claude/scripts/*.py` file imports or names a `codex/` path or a Codex-edition module: `amc_rpc`, `amc_review_codex`, `amc_review_budget`, `amc_review_session`, `amc_evidence`, `amc_core`, `amc_state`, `amc_usage`, `amc_paths`, `amc_package`, or `amc_review` as a whole module name.
20. "Host-specific files" names both new scripts.

### Commands

Run the three suites separately:

- `python3 -m unittest discover -s common/tests`
- `python3 -m unittest discover -s claude/tests`
- `python3 -m unittest discover -s codex/tests`

Then run `claude plugin validate claude` and `claude --plugin-dir claude plugin details amc`. The second must still show 8 skills and 5 agents.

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

### Step 8: qualification through the production code

- **N1.** `codex-qualify` runs Q1 and Q2 (7 threads) and writes a `qualified` receipt, which is committed.
- **N2.** A lap 1 of a synthetic subject of about 200,000 bytes, so that production chunking gives at least two evidence turns, through `codex-review` and the wrapper. The admission records are checked against the native counters, and every request must have kept C + B + R + 12,000 ≤ 600,000.
- **N3.** After a synthetic fix, a lap 2 with `--previous`: a new directory and thread, the findings carried, and a sidecar written.
- **N4.** The helper gets SIGTERM after the first acknowledgement.
  - Rerunning `codex-review` prints `running` while the processes live, then makes the attempt `replaceable` with no native call (no new rollout file).
  - A fresh attempt then records the same lap number once.
- **N5.** The helper is stopped after `validated`, and `codex-review` prints `import` with no native call. The wrapper is then stopped after the lap write. `codex-review` prints `import` again, and rerunning the recording completes it with one lap, one sidecar and one `recorded` state. A second recording is refused.
- **N6.** One bound component is changed in a copy of the plugin root. Dispatch prints `unqualified:` and starts no app-server.
- **N7.** `usage --json` counts the N2 and N3 lap threads, which ran in isolated reviewer directories, once each under `laps`. It counts the qualification and interrupted-attempt threads once each under `unattributed`. The observation threads belong to no project attempt and are not counted.
- **Not provoked natively:** compaction, context overflow, tool items and server requests, because of their cost and risk. The fake app-server covers them, and the allowlists fail closed.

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
1. **Observe.** Run O0 and O1 (§10). Commit `rc2-protocol-observation.json` and the observation client. Stop if any required fact cannot be observed.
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
    - `rc3-handoff.md`: the legacy missing-sidecar item, the Codex edition's reading of Claude-edition sidecars, and the shared dispatch lock.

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

### The first-review estimate (`rc2-code-estimate.json`, step 2)

This is the complete first RC2-code packet, estimated before any code. Each measured component is recorded with its bytes and sha256, from `wc -c` and `sha256sum`, together with those commands and their outputs. Allowances are marked as allowances, not measurements.

1. **The framing.** The review instructions and the reply schema, plus the serialization overhead of the work's review driver, measured on the assembled estimate packet with placeholders of the allowance sizes.
2. **The authority:**
   - this plan, complete;
   - the approval record;
   - the RC2-relevant parts of the parent plan, quoted with their revision and line range;
   - `claude-handoff.md`;
   - `claude-protected-wording.diff`.
3. **The native facts:**
   - the `continuity` and `codex_continuity` blocks of the RC1 native validation, complete;
   - `rc2-protocol-observation.json`, complete and measured;
   - the RC2 receipt, at its allowance.
4. **The interfaces:**
   - quoted parts of `amc_check.py`: `validate_meta`, `validate_review_session`, `cmd_review`, `render_lap`, `immutable_review_text`, the open-findings readers and the review parser;
   - `review.schema.json`, complete;
   - the O0 app-server schema excerpts, measured.
5. **Modified files.** The complete current body of each, measured at the pinned base: `claude/CHARTER.md`, `host-claude.md`, `amc_host.py`, `test_usage.py`, `test_host_layer.py`, `claude/GLOSSARY.md` and `claude/AGENTS.md`.
6. **New files, sent once as complete bodies and not again as diff.** Allowances: `amc_codex_rpc.py` ≤ 10,000; `amc_codex_review.py` ≤ 54,000, including the scope binding and the recording transaction; `test_codex_review.py` ≤ 70,000. `probes/observe_app_server.py` is measured.
7. **Net growth of the modified files and records** (table below).
8. **A bound on the modified files' diff:**
   - twice their planned growth;
   - plus the measured bytes of the regions replaced or removed: `codex_lap_meta`, `cmd_codex_meta` and its `register` lines, `_usage_paths`, `select_codex_sessions`, `usage_report`, "Review lap", `CodexMeta`, and line 10 of the addendum;
   - plus 15,000 bytes for hunk headers and context.
9. **Check results:** the suites, plugin validation and the inventory check, ≤ 10,000.
10. **The transport reserve:** 12,000 bytes.

Planned net growth (allowances, not measurements):

| Item | Allowance |
|---|---|
| `claude/CHARTER.md` | the diff's net change, computed mechanically |
| `host-claude.md` | ≤ 7,000 |
| `amc_host.py` | ≤ 7,000, net of the `codex-meta` removal, including the isolated-attempt usage selector |
| `test_usage.py` | ≤ 6,000, net of the `CodexMeta` removal, including the mixed-attribution tests |
| `test_host_layer.py` | ≤ 4,000 |
| `claude/GLOSSARY.md` | ≤ 1,500 |
| `AGENTS.md` | ≤ 3,000 |
| `rc2-native-qualification.json` | ≤ 25,000 |

The total, including the 12,000 reserve, must be ≤ 600,000. If it is not, stop before any code, and propose either a leaner packet of quoted, attributed excerpts or a split, for the owner to decide. This plan does not claim the packet fits.

### The full-cycle forecast (`rc2-code-forecast.json`, step 2)

This is separate from the estimate, and it is also recorded before any code. Planned values are marked as planned. It is a risk forecast, not a guarantee.

- **Packets per lap.**
  - **L1:** the estimate.
  - **L2:** L1, plus a repair allowance of ≤ 30,000 bytes of code and tests per cycle, plus ≤ 15,000 for the lap-1 findings and responses, plus ≤ 10,000 for refreshed checks and receipt.
  - **L3–L5:** RULE-12's findings-and-fix scope at its worst case: every earlier finding, the complete fix diff and the complete current bodies of the files those fixes touch, plus the cumulative repair allowances.
- **Headroom and risk.** For each lap, headroom is 600,000 minus the projected total including the reserve.
  - Risk is LOW at ≥ 60,000, MEDIUM at 20,000–59,999, and HIGH below 20,000 or when the projection is over.
  - For a HIGH lap, a concrete split proposal is prepared before coding, for an owner decision only. For example: `RC2-code/transport`, the two new modules and their tests; and `RC2-code/host`, the host file, `amc_host.py`, the addendum, the glossary, `AGENTS.md` and the host tests.
  - Nothing is split without that decision.
- **Usage.**
  - Each review cycle needs one lap call plus the N1–N7 requalification calls, about 13 Codex threads.
  - The forecast multiplies these by `default_lap_pct` (1% per call, a planning value, not a measurement) and compares the result with `codex_weekly_max` and `save_reserve_pct`.
  - When the weekly window cannot admit a cycle, the gate stops and the work is saved. Normal policy applies: there is no quota reset.
- **Other recorded risks:** protocol drift between CLI releases, which forces requalification; context limits on dense evidence; and usage taken by the remaining RC2-plan laps.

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
  - receives any RC1 or common defect through `rc3-handoff.md`, to be resolved under RC-integration with every suite.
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

- **It claims:** the Claude edition's fresh Codex app-server route, with the parent's explicit start controls, is qualified at the recorded binding, and continuation is unavailable in this edition.
- **It does not claim:** Codex continuation, cross-host qualification, landing, release readiness or owner acceptance.

### RC3 needs (not done here)

- RC1 and RC2 together on one branch.
- All three suites plus the cross-host cases:
  - Claude-edition fresh laps and Codex-edition chain laps in one subject, in both orders, through the common `review`;
  - a Codex-edition `continued` lap rejected after a Claude-edition lap, so it starts a `baseline` instead;
  - unavailable continuation in the Claude edition neither blocks fresh review nor uses up a lap;
  - each session's usage counted once;
  - the legacy missing-sidecar item resolved;
  - the Codex edition's reading of Claude-edition sidecars, and the shared dispatch lock, settled.
- Separate verdicts from `RC-integration/codex` (Claude preferred) and `RC-integration/claude` (Codex preferred), each within 5 completed laps.
- The Codex-owned cases: replacement segments, provider switches, and the built package tested without a source checkout.
- **Limits of RC3.** It can qualify only routes that already have native evidence. Codex continuation stays unavailable for both editions.

### Codex continuation in this edition, later

This would need all of the following, and none of it is scheduled:

- a Codex release whose resume can set, or whose supported read can prove, `dynamicTools=[]`, `selectedCapabilityRoots=[]` and `allowProviderModelFallback=false`, along with the other production controls;
- per-turn identities;
- an upper bound on retained context;
- then a new Claude plan, its review and approval, its implementation, and native qualification including a process restart.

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
- Installation, push, merge, publication, API keys and quota resets.

## 16. Owner decisions

Only one decision is needed: approving this plan by digest after its independent review settles (see `unresolved_decisions`).
