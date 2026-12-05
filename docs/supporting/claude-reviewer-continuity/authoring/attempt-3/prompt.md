Continue as the SAME Claude author in plan mode. Independent Codex RC2-plan lap 2 resolved all six original findings and returned exactly four new blocking findings, supplied verbatim below. Correct those four in your current plan: preserve12000 reserve across actual cumulative requests; bind the common split review_scope/source_revision before dispatch and at recording; adapt isolated-session usage attribution in the bounded Claude host; and durable recording transaction recovery under the shared lock. This is plan correction only; no product implementation is authorized. Keep the changes narrowly tied to these findings and synchronize every affected overview, inventory, test, qualification, estimate and completion claim. No unrelated redesign, inventory expansion, extra lap or ceiling increase. The 600000 complete-packet ceiling remains, including12000 reserve. Our next findings-and-fix review estimate is562388 plus25000 growth allowance. Keep this a targeted correction.

Return only the strict JSON patch schema. base_sha256 must match the supplied current plan. Each edit.old must occur exactly once and is replaced by edit.new in order. Preserve the verbatim interview and all independently resolved design invariants. Do not fabricate owner decisions; separate exact plan approval remains pending. Native reviewer continuation stays unavailable. All implementation remains Claude-owned with no common or Codex edits. Current shared review/admission and Claude usage code and tests are supplied completely below for precise interface use. Include meaningful interruption tests between every recording write and mixed legacy/isolated attribution; avoid requiring third-party changes or weakening evidence binding.

CURRENT PLAN SHA256: 48dc47dcdef28fe5b7f80f6ac79dcdb29535f7da47bddd22ace022bad76388d6


FILE docs/supporting/claude-reviewer-continuity/plan.md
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
- **This revision** corrects the six blocking findings of RC2-plan lap 1 (L1-1 to L1-6):
  - L1-1, start controls and isolation: §3, §6.5;
  - L1-2, context admission: §6.4;
  - L1-3, dispatch binding: §6.6, §6.7;
  - L1-4, recovery: §6.8;
  - L1-5, the qualification binding: §6.9;
  - L1-6, the full-cycle forecast: §11, §12.

  Lap 1's prompt and reply are kept under `reviews/rc2-plan-lap-1/`. RC2-plan has used 1 of its 5 laps.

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
   - **Admission (§6.4).** Every native request is checked against the aggregate byte ceiling, the qualified context window and its reserves, and the Codex usage window.
   - **Binding (§6.6).** Every acknowledgement and the final turn are bound to an immutable dispatch manifest.
   - **Recovery (§6.8).** Intent and native identity are persisted before each step. Recovery waits for running work, imports a validated result once, and replaces an attempt only after proving it can neither run nor supply a usable result. A failed attempt never consumes a lap.
   - **An exact qualification receipt (§6.9),** validated before any app-server is started for a lap. Any bound change requires requalification.
   - **Recording rechecks everything (§6.7).** The host wraps the common `review` command. The wrapper verifies the attempt, calls the common command, then writes a committed metadata sidecar.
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
| `claude/scripts/amc_codex_review.py` (new) | The evidence packet, admission, fresh transport, dispatch manifest, recording check, attempts and recovery, and qualification (§6.3–§6.9). |
| `claude/scripts/amc_host.py` | `register` adds `codex-review` and `codex-qualify`, and returns `review` as the wrapper (§6.7). Remove `codex_lap_meta`, `cmd_codex_meta` and `codex-meta`, which only the retired exec lap called. Update the docstring. |
| `claude/tests/test_codex_review.py` (new) | The transport, admission, binding, recovery, qualification and wrapper tests, against a scripted fake app-server the test writes to a temporary folder (§9). |
| `claude/tests/test_usage.py` | Remove `CodexMeta` together with `codex-meta`. Add the multi-turn lap usage test (§9). |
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
  - Output under `docs/supporting/reviews/` still goes through `review_admission`, which enforces splits.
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
  - Common names used through the live `core` view: `validate_reply`, `validate_meta`, `cmd_review`, `parse_frontmatter`, `CheckError`, `Reported`, `TEMP`, `_require_common`, `_git_run` and `load_settings`.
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
   - `import <attempt>`: a validated result for this subject and lap that was never recorded. No model call was made. Record it (step 6).
   - `unqualified: <why>`: no app-server was started. Run `<check> budget --codex-laps 7`, then `<check> codex-qualify`. Commit the receipt alone as `<stage>[ phase <N>]: qualify Codex reviewer` (RULE-15), then dispatch again.
   - `running <attempt>`: an earlier attempt's processes are still alive. Never start a second one. Tell the user, and dispatch again once it has stopped.
   - `recovery-needed <attempt>: <why>`: ask the user (a blocker) with that line. Never resend.
   - `stop: <why>`: a packet, context or usage limit refused the attempt, before or during dispatch. Nothing is recorded and no lap is used. For a usage limit, stop as `stage-common.md` → "Stopping" says. For a packet that does not fit, ask the user (a blocker).
   - `FAIL <why>`: the attempt failed. It is kept, and no lap is used. Ask the user (a blocker) with that line. A retry dispatches again, and recovery first proves the old attempt has finished.
6. **Record:** `<check> review <attempt>/reply.json --prompt <attempt>/instructions.md --meta <attempt>/meta.json --out <lap file> --lap <n> [--previous <lap file>] --reviewer codex --reviewer-session <thread id> --summary <text>`.
   - The host's wrapper rechecks the binding, writes the lap and its `.meta.json` sidecar, and marks the attempt recorded.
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

- **Aggregate bytes.**
  - S is the bytes of the complete logical packet serialized as one turn: developer instructions, input text, output schema and JSON escaping.
  - S + 12,000 (the transport reserve) ≤ 600,000 is checked before any app-server starts.
  - During dispatch, the cumulative wire bytes of all turns must stay ≤ 600,000. That includes every acknowledgement chunk, label and ack schema, and the final control message.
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
  - A chunk is at most min(160,000, W - 256,000 - P) serialized bytes, split only at Unicode code-point boundaries.
  - A chunk of fewer than 1,024 characters while evidence remains stops the attempt. Evidence is never dropped.
- **Usage, before every turn after the gated first one.** A read-only check of the Codex weekly window, with `budget`'s readings, maximum and reserve but no usage-log record. Reaching the maximum stops the attempt. An unknown reading carries on with a warning, as the gate does.

### 6.5 The fresh transport

Everything runs under an exclusive non-blocking lock on `<git common dir>/amc-review-dispatch.lock`. Steps 1–9 finish before any evidence is sent.

1. **Qualification.** Recompute the pre-launch binding: the sha256 of `amc_codex_rpc.py` and `amc_codex_review.py`, `codex --version`, the review schema's sha256, and the controls and constants. A valid receipt must match it (§6.9). Otherwise print `unqualified:` and start nothing.
2. **The packet.** Build it (§6.3) and run the aggregate check (§6.4).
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
  - the attempt id, subject and lap;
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
  - `native: {turns: [{label, turn_id, wire_sha256, echo_sha256, reply_sha256, last, window}], aggregate_wire_bytes, final_context_tokens, controls_verified, item_types}`;
  - `qualification: {receipt, sha256, binding_sha256}`;
  - `admission`, one record per turn;
  - `revisions: {base, head}`;
  - `bundle_hash`, the packet's sha256.
- **What it never holds:** an absolute path, a `review_session` block or a `selection` block.

### 6.7 The recording wrapper

`register` returns `review` → `cmd_review_bound(args)`.

- **Provider check.** When the metadata's provider is `codex` but it lacks `transport: claude-app-server-v1`, it fails with "new Claude-edition Codex laps come from codex-review". It checks only the lap being written, so legacy laps stay readable as `--previous`.
- **Checks before recording:**
  - `--out` is `docs/supporting/reviews/<subject>/lap-<lap>.md` for the dispatch's subject and lap, and does not exist yet. The common command would overwrite it.
  - The attempt, found by id under the owner checkout's `docs/supporting/temp/amc-claude/`, is `validated`, and its `meta.json` equals `--meta`.
  - The `dispatch` sha256 matches.
  - `--prompt` has the bytes of the attempt's `instructions.md`, which equal the bytes between the packet's instruction markers.
  - The packet's sha256 matches.
  - The reply equals the attempt's reply and the final native turn's agent message.
  - The acknowledgements are exactly `{"received": 1..n}`, in order.
  - The receipt is still committed, unchanged and binding-equal.
- **Recording.**
  - It calls `core.cmd_review(args)`.
  - On success it atomically writes `lap-<n>.meta.json` (the safe metadata) and marks the attempt `recorded` with the lap's sha256.
  - If any step fails, it removes what it wrote.
  - A second recording of an attempt is refused.

### 6.8 Attempts, interruption and recovery

- **States.** `prepared`, `launched` (PIDs), `thread-started`, `turn-<k>-sent`, `turn-<k>-completed`, `validated` and `recorded`; or `failed`, `stopped`, `interrupted`, `replaceable` and `recovery-needed`. Each is written atomically.
- **Before any launch,** `codex-review` inspects every attempt for the same subject and lap, under the lock:
  - The lap file exists, or an attempt is `recorded`: refuse, "lap already recorded".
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
- **The receipt.** It is written at `docs/supporting/review-profiles/claude-edition-codex-<binding sha256>.json`, with state `qualified` only when Q1 and Q2 both pass. It holds every probe's thread and turn ids, counters and result, and the sha256 of its private evidence files.
- **Validation before every dispatch.** The receipt must be committed and unchanged at HEAD, equal to the recomputed binding, and backed by private evidence files with matching hashes.
- **Requalification.** A fresh clone, a change of CLI, model or effort, an adapter edit or a protocol schema change all require it. It runs only after an `unqualified:` line, behind the usage gate, never automatically.

### 6.10 Fallback

- **This edition has no Claude-reviewer route.** When the Codex usage gate prints `stop:`, the configured RULE-3 fallback finds no admitted reviewer. The run saves its work and stops (`stage-common.md` → "Stopping").
- **This only writes down existing behaviour.** RC2 changes none of it.

### 6.11 Usage and status

- **Laps.** A lap's thread, acknowledgements and final turn included, is one Codex session. Its total is counted once in `usage`, through the lap's `codex_session` frontmatter.
- **Other threads.** Qualification and failed-attempt threads stay under `unattributed`.
- **Rollout files.** Step 1 confirms that app-server threads write rollout files that `usage` reads. If they do not, RC2 stops for a reviewed plan correction.
- **Progress page.** Status and the progress page read the lap files as before.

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
6. **Aggregate.** A serialized packet of 588,000 bytes passes, and 588,001 bytes stops before launch. Cumulative wire bytes over 600,000 stop before the next turn.
7. **Context.**
   - P + B + 256,000 > W stops before that `turn/start`.
   - Missing, inconsistent, foreign-thread, foreign-turn or decreasing counters, or a changed window, stop.
   - Several updates in one turn use the last bound one.
8. **Items.** A tool, command, file-change or web-search item fails, as does a compaction notification. A server-initiated request is refused and fails.
9. **Usage.** A weekly window over its maximum mid-dispatch stops. An unknown reading warns and carries on. No usage-log record is appended.
10. **Receipt.**
    - Each of these prints `unqualified:` and launches nothing: a missing, uncommitted or edited receipt; any changed binding component; a private evidence hash mismatch.
    - Q1 and Q2 fail on host overhead over 64,000, on native input over P + B, and on a missed defect.
11. **Wrapper.**
    - A validated attempt records once and writes its sidecar.
    - Each of these fails and writes nothing: a changed prompt, reply, packet or dispatch block; a wrong subject, lap or `--out`; an existing `--out`; a missing or unvalidated attempt; codex metadata without `transport`; a second recording.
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

### `claude/tests/test_usage.py`

16. `CodexMeta` is removed together with `codex-meta`. A multi-turn lap thread's rollout is counted once under `laps`, and qualification and failed-attempt threads under `unattributed`. Every other existing test is unchanged.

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
- **N2.** A lap 1 of a synthetic subject of about 200,000 bytes, so that production chunking gives at least two evidence turns, through `codex-review` and the wrapper. The admission records are checked against the native counters.
- **N3.** After a synthetic fix, a lap 2 with `--previous`: a new directory and thread, the findings carried, and a sidecar written.
- **N4.** The helper gets SIGTERM after the first acknowledgement.
  - Rerunning `codex-review` prints `running` while the processes live, then makes the attempt `replaceable` with no native call (no new rollout file).
  - A fresh attempt then records the same lap number once.
- **N5.** The helper is stopped after `validated`. `codex-review` prints `import` with no native call. Recording succeeds once, and a second recording is refused.
- **N6.** One bound component is changed in a copy of the plugin root. Dispatch prints `unqualified:` and starts no app-server.
- **N7.** `usage --json` counts the N2 and N3 lap threads once each under `laps`, and the qualification, interrupted and observation threads under `unattributed`.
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
5. **Update the host module.** `amc_host.py` (registration, the wrapper, the `codex-meta` removal) and `test_usage.py`.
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
6. **New files, sent once as complete bodies and not again as diff.** Allowances: `amc_codex_rpc.py` ≤ 10,000; `amc_codex_review.py` ≤ 48,000; `test_codex_review.py` ≤ 60,000. `probes/observe_app_server.py` is measured.
7. **Net growth of the modified files and records** (table below).
8. **A bound on the modified files' diff:**
   - twice their planned growth;
   - plus the measured bytes of the regions replaced or removed: `codex_lap_meta`, `cmd_codex_meta` and its `register` lines, "Review lap", `CodexMeta`, and line 10 of the addendum;
   - plus 15,000 bytes for hunk headers and context.
9. **Check results:** the suites, plugin validation and the inventory check, ≤ 10,000.
10. **The transport reserve:** 12,000 bytes.

Planned net growth (allowances, not measurements):

| Item | Allowance |
|---|---|
| `claude/CHARTER.md` | the diff's net change, computed mechanically |
| `host-claude.md` | ≤ 7,000 |
| `amc_host.py` | ≤ 4,000, net of the `codex-meta` removal |
| `test_usage.py` | ≤ 2,000, net of the `CodexMeta` removal |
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


FILE docs/supporting/claude-reviewer-continuity/reviews/rc2-plan-lap-2/reply.json
{
  "verdict": "not ready",
  "resolved": [
    {
      "finding": 1,
      "status": "RESOLVED",
      "evidence": "docs/supporting/claude-reviewer-continuity/plan.md:314 replaces checkout-based exec with an isolated fresh transport and explicit native start controls."
    },
    {
      "finding": 2,
      "status": "RESOLVED",
      "evidence": "docs/supporting/claude-reviewer-continuity/plan.md:290 defines per-turn context admission with native counters and output, host and safety reserves, backed by Q1 qualification."
    },
    {
      "finding": 3,
      "status": "RESOLVED",
      "evidence": "docs/supporting/claude-reviewer-continuity/plan.md:359 introduces an immutable dispatch manifest, native request echoes and recording-time prompt/reply verification."
    },
    {
      "finding": 4,
      "status": "RESOLVED",
      "evidence": "docs/supporting/claude-reviewer-continuity/plan.md:401 requires inspection of existing attempts, waiting for live processes and importing persisted completed results before replacement."
    },
    {
      "finding": 5,
      "status": "RESOLVED",
      "evidence": "docs/supporting/claude-reviewer-continuity/plan.md:422 specifies the exact qualification binding and requires its committed receipt and private evidence to validate before dispatch."
    },
    {
      "finding": 6,
      "status": "RESOLVED",
      "evidence": "docs/supporting/claude-reviewer-continuity/plan.md:733 requires a separate pre-code full-cycle forecast while retaining measurement gates before repairs and dispatch."
    }
  ],
  "findings": [
    {
      "severity": "BLOCKING",
      "file": "docs/supporting/claude-reviewer-continuity/plan.md",
      "line": 289,
      "problem": "The runtime aggregate guard permits 600,000 wire bytes without preserving the additional 12,000-byte transport reserve. Chunk framing and repeated schemas can therefore consume the reserve despite the logical-packet precheck, violating the approved complete-lap ceiling.",
      "fix": "Require cumulative serialized request bytes plus 12,000 to remain at most 600,000 before every turn, including the final control turn."
    },
    {
      "severity": "BLOCKING",
      "file": "docs/supporting/claude-reviewer-continuity/plan.md",
      "line": 367,
      "problem": "The metadata inventory omits review_scope, including the admitted split identity and source_revision. Common cmd_review explicitly requires that scope for split children, so the proposed adapter can spend a review call and then fail to record every declared split review.",
      "fix": "Obtain review_admission before dispatch, bind its returned review_scope in the dispatch manifest and metadata, and revalidate it when recording."
    },
    {
      "severity": "BLOCKING",
      "file": "docs/supporting/claude-reviewer-continuity/plan.md",
      "line": 442,
      "problem": "Existing select_codex_sessions excludes every session whose native cwd is outside the project, before lap attribution occurs. The new isolated reviewer directories therefore prevent successful laps, failed attempts and qualification threads from appearing in the claimed usage totals.",
      "fix": "Plan the bounded amc_host.py usage-selector adaptation that admits verified attempt thread IDs and their matching isolated native directories while preserving legacy attribution."
    },
    {
      "severity": "BLOCKING",
      "file": "docs/supporting/claude-reviewer-continuity/plan.md",
      "line": 393,
      "problem": "Recording writes the canonical lap before its sidecar and recorded attempt state, but recovery treats any existing lap as already recorded. An interruption between those writes leaves an incomplete canonical record that cannot be reconciled through the proposed import path.",
      "fix": "Record under the shared lock with durable transaction intent and recovery that verifies and completes matching lap, sidecar and attempt-state writes exactly once."
    }
  ]
}


FILE common/scripts/amc_check.py
#!/usr/bin/env python3
"""AMC's deterministic checks (RULE-21). Python standard library only.

  frontmatter FILE...                  required fields per document type (RULE-2, RULE-8, RULE-34)
  caps [DOCS_DIR]                      line caps per document type (RULE-19)
  diff BRIEF --base REF                a change stays within its brief's files (RULE-9)
  snapshot --out FILE                  the content hash of every changed or untracked file (RULE-2, RULE-11)
  stray --since FILE --allow PATH...   paths changed since the snapshot, outside the allowed ones (RULE-2)
  review REPLY --prompt F --meta F --out F ...
                                       validate the reviewer's JSON reply and the lap's metadata (the
                                       reviewer's provider, model, effort and session), write the lap
                                       file (RULE-12, RULE-18, RULE-31)
  temp --label NAME                    a new scratch folder under docs/supporting/temp/, which ignores
                                       itself in git (RULE-18)
  decision --body-file F --label NAME  save a commit body's question, options and answer as a decision
                                       record in docs/supporting/decisions/, and print its path (RULE-18)
  issues [--base main]                 each line added to docs/KNOWN-ISSUES.md since BASE is a six-part
                                       accepted issue linking a committed decision record that names
                                       its issue and place and holds the user's answer (RULE-36)
  status [--activity TEXT] [--compact] the project's state as JSON, for its progress page (RULE-28);
                                       --compact: the current work only, for the orchestrator (RULE-2)
  settings [--raw]                     the merged, validated settings as JSON (RULE-11, RULE-12, RULE-13, RULE-19, RULE-31);
                                       --raw: without the host's effective_settings hook, for writing amc.json
  approve DOC... --message MSG         set `status: approved` on draft specs, plans and briefs, then commit
                                       (RULE-13, RULE-15, RULE-21). Every DOC is validated before any is
                                       changed. The commit takes everything the caller has staged, not only
                                       the DOCs (e.g. a risk report staged first).
  mark PHASE SLUG STATE                record a brief's run state (building, gate, lap-K, fixing, merged)
                                       under the git common dir (RULE-33)
  stage NAME [--phase N]               print where a stage starts, so the session transcript carries the marker
                                       (usage reads it to attribute the orchestrator's own turns, RULE-32)
  lock take --what TEXT | release | show
                                       the one-run-at-a-time lock in the git common dir (RULE-33)

Run state lives in the git *common* dir, so the main checkout and every builder worktree share it.

`--host <plugin root>`, before the command, names the edition that runs it (RULE-21). Settings come
from common/defaults.json, then the host's defaults.json, then the project's amc.json, the settings
file (RULE-11, RULE-12, RULE-19); commands that read settings need it. The host's
scripts/amc_host.py, when present, adds hooks: COMMAND_PREFIX (`next`'s prefix), register(sub)
(its own commands, such as usage and budget), usage_status(root) (status's usage block),
effective_settings(root, settings) and git(repo, argv, text=...) (every Git call here).
A name register returns that is already a command here replaces that command's handler: the
host's handler wraps the common one and must call it, so a change here still applies (the
Codex host wraps `review` to check its reviewer's bundle, then calls cmd_review).
Exit 0 = pass, 1 = check failed, 2 = usage error.
"""
import argparse
import datetime
import fnmatch
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

COMMON_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(COMMON_ROOT / 'scripts'))
import amc_review_policy as review_policy
HOST_ROOT = None    # the edition's plugin root, from --host
HOST_MODULE = None  # its scripts/amc_host.py, when present

# RULE-8: brief fields. Q7 (docs/supporting/v1-build/plan.md): every document has type + summary.
REQUIRED = {
    "agents": [],  # a project's AGENTS.md, written from AMC's own template (E2, run 6)
    "reference": [],  # a project's README and source/reference documents (E2, run 6)
    "intake": [],
    "glossary": [],
    "spec": ["status", "phases", "checks", "merge"],
    "plan": ["phase", "status", "ui"],  # ui: RULE-34
    "brief": ["phase", "wave", "model", "effort", "depends_on", "files", "test", "status"],
    "closeout": ["phase"],
    "review": ["lap", "verdict"],
    "risks": ["questions_for", "checked_with", "high", "medium", "low"],  # RULE-29, RULE-30
    "proposals": [],  # RULE-24
    "known-issues": [],  # RULE-36
    "log": [],  # records the orchestrator writes to docs/supporting/ (handoff note, maintainer notes)
}
STATUS = {"spec": {"draft", "approved"}, "plan": {"draft", "approved"},
          "brief": {"draft", "approved", "merged"}}
LISTS = {"phases", "checks", "depends_on", "files", "doc_checks"}
NONEMPTY_LISTS = {"phases", "checks", "files"}
INTS = {"phase", "wave", "lap", "high", "medium", "low"}
VERDICTS = {"ready", "ready with edits", "not ready"}


class CheckError(Exception):
    pass


class _Core:
    """A live view of this module for the host module: its hooks see the current names."""

    def __getattr__(self, name):
        try:
            return globals()[name]
        except KeyError:
            raise AttributeError(name) from None


def set_host(path):
    """Use the edition at PATH: its defaults.json over common/defaults.json, and the hooks in its
    scripts/amc_host.py when present (RULE-21). Loading the same root again keeps its module."""
    global HOST_ROOT, HOST_MODULE
    root = Path(path).expanduser().resolve()
    if root == HOST_ROOT:
        return HOST_MODULE
    if not (root / "defaults.json").is_file():
        raise CheckError(f"--host {path}: no defaults.json there")
    module = None
    script = root / "scripts" / "amc_host.py"
    if script.is_file():
        spec = importlib.util.spec_from_file_location("amc_host", script)
        module = importlib.util.module_from_spec(spec)
        module.core = _Core()
        spec.loader.exec_module(module)
    HOST_ROOT, HOST_MODULE = root, module
    return module


def _hook(name):
    return getattr(HOST_MODULE, name, None)


def _git_run(repo, argv, text=True):
    """Every Git call of the common checks goes through the host's `git` hook when it has one."""
    hook = _hook("git")
    if hook:
        return hook(repo, list(argv), text=text)
    return subprocess.run(["git", "-C", str(repo), *argv], capture_output=True, text=text)


def _merge(base, override):
    """Recursive for dicts; lists and scalars in `override` replace."""
    merged = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def _is_int(v, minimum):
    return isinstance(v, int) and not isinstance(v, bool) and v >= minimum


def _is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _closed_dict(value, allowed, where):
    if not isinstance(value, dict):
        raise CheckError(f"amc.json: `{where}` must be an object")
    for key in value:
        if key not in allowed:
            raise CheckError(f"amc.json: unknown key `{where}.{key}` (allowed: {sorted(allowed)})")


def _name_list(value, where):
    if not (isinstance(value, list) and value and all(isinstance(x, str) and x for x in value)):
        raise CheckError(f"amc.json: `{where}` must be a non-empty list of non-empty strings")


def validate_settings(s):
    """Closed list of settings keys and their values (RULE-11, RULE-12, RULE-13, RULE-19, RULE-31)."""
    top = {"send_backs", "review_laps", "caps", "models", "efforts", "stops", "risk_check",
           "design", "usage", "roles", "progress_url", "review_fallback"}
    for key in s:
        if key not in top:
            raise CheckError(f"amc.json: unknown key `{key}` (allowed: {sorted(top)})")
    for key, minimum in (("send_backs", 0), ("review_laps", 1)):
        if not _is_int(s.get(key), minimum):
            raise CheckError(f"amc.json: `{key}` must be a whole number >= {minimum}")
    _closed_dict(s["caps"], {"spec", "plan", "brief", "closeout", "risks"}, "caps")
    for key, value in s["caps"].items():
        if not _is_int(value, 1):
            raise CheckError(f"amc.json: `caps.{key}` must be a whole number >= 1")
    _name_list(s["models"], "models")
    _name_list(s["efforts"], "efforts")
    stops = s["stops"]
    if not isinstance(stops, list) or any(x not in ("plan", "briefs", "wave", "merge") for x in stops):
        raise CheckError("amc.json: `stops` must be a list of plan, briefs, wave, merge")
    if len(set(stops)) != len(stops):
        raise CheckError("amc.json: `stops` has a duplicate")
    for key, allowed in (("risk_check", ("spec-and-plans", "spec", "off")), ("design", ("ask", "off")),
                         ("review_fallback", ("usage-only", "never"))):
        if s[key] not in allowed:
            raise CheckError(f"amc.json: `{key}` must be one of {list(allowed)}")
    usage = s["usage"]
    _closed_dict(usage, {"claude_five_hour_max", "claude_weekly_max", "codex_weekly_max",
                         "default_spawn_pct", "default_lap_pct", "save_reserve_pct"}, "usage")
    for key, value in usage.items():
        low_ok = key.endswith("_pct")
        if not _is_num(value) or not (0 <= value <= 100 if low_ok else 0 < value <= 100):
            raise CheckError(f"amc.json: `usage.{key}` must be a number in "
                             f"{'[0, 100]' if low_ok else '(0, 100]'}")
    _closed_dict(s["roles"], {"design_writer", "writer", "checker", "scout"}, "roles")
    for role, value in s["roles"].items():
        if not isinstance(value, dict) or set(value) != {"model", "effort"}:
            raise CheckError(f"amc.json: `roles.{role}` must have exactly `model` and `effort`")
        if value["model"] not in s["models"]:
            raise CheckError(f"amc.json: `roles.{role}.model` must be one of {s['models']}")
        if value["effort"] not in s["efforts"]:
            raise CheckError(f"amc.json: `roles.{role}.effort` must be one of {s['efforts']}")
    if "progress_url" in s and not (s["progress_url"] is None or isinstance(s["progress_url"], str)):
        raise CheckError("amc.json: `progress_url` must be text or null")


def load_settings(root, raw=False):
    """The merged, validated settings; the host's effective_settings hook applies unless `raw`."""
    if HOST_ROOT is None:
        raise CheckError("settings need the host: run with --host <plugin root> before the command")
    settings = _merge(json.loads((COMMON_ROOT / "defaults.json").read_text()),
                      json.loads((HOST_ROOT / "defaults.json").read_text()))
    override = Path(root) / "amc.json"
    if override.exists():
        try:
            data = json.loads(override.read_text())
        except json.JSONDecodeError as e:
            raise CheckError(f"{override}: not valid JSON: {e}")
        if not isinstance(data, dict):
            raise CheckError(f"{override}: must be a JSON object")
        settings = _merge(settings, data)
    validate_settings(settings)
    hook = None if raw else _hook("effective_settings")
    if hook:
        settings = hook(Path(root), settings)
        validate_settings(settings)
    return settings


def _parse_list(text, where):
    inner = text[1:-1].strip()
    items, i = [], 0
    while i < len(inner):
        if inner[i] in " ,":
            i += 1
        elif inner[i] in "\"'":
            end = inner.find(inner[i], i + 1)
            if end < 0:
                raise CheckError(f"{where}: unclosed quote in list")
            items.append(inner[i + 1:end])
            i = end + 1
        else:
            end = inner.find(",", i)
            end = len(inner) if end < 0 else end
            items.append(inner[i:end].strip())
            i = end
    return items


def parse_frontmatter(path):
    """Strict subset: `key: value` and `key: [a, b]` lines between two `---` lines."""
    return parse_frontmatter_text(Path(path).read_text(), path)


def parse_frontmatter_text(text, path):
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise CheckError(f"{path}: no frontmatter (first line must be ---)")
    try:
        end = lines.index("---", 1)
    except ValueError:
        raise CheckError(f"{path}: frontmatter is not closed with ---")
    fields = {}
    for n, line in enumerate(lines[1:end], start=2):
        if not line.strip():
            continue
        m = re.fullmatch(r"([a-z_]+):\s*(.*)", line)
        if not m:
            raise CheckError(f"{path}:{n}: not a `key: value` line: {line!r}")
        key, value = m.group(1), m.group(2).strip()
        if value.startswith("[") and value.endswith("]"):
            value = _parse_list(value, f"{path}:{n}")
        elif len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        fields[key] = value
    return fields


def check_fields(path, fields, settings):
    problems = []
    doc_type = fields.get("type")
    if doc_type not in REQUIRED:
        return [f"{path}: type must be one of {sorted(REQUIRED)}, got {doc_type!r}"]
    for key in ["summary"] + REQUIRED[doc_type]:
        if key not in fields or (fields[key] in ("", []) and key in NONEMPTY_LISTS | {"summary", "test"}):
            problems.append(f"{path}: missing or empty `{key}`")
    for key, value in fields.items():
        if key in LISTS and not isinstance(value, list):
            problems.append(f"{path}: `{key}` must be a [list]")
        if key in INTS and not (isinstance(value, str) and value.isdigit()):
            problems.append(f"{path}: `{key}` must be a whole number")
    if doc_type in STATUS and "status" in fields and fields["status"] not in STATUS[doc_type]:
        problems.append(f"{path}: status must be one of {sorted(STATUS[doc_type])}")
    if doc_type == "spec" and "merge" in fields and fields["merge"] not in ("local", "pr"):
        problems.append(f"{path}: merge must be local or pr")
    if doc_type == "intake" and "status" in fields and fields["status"] not in ("open", "done"):
        problems.append(f"{path}: status must be open or done")
    if doc_type == "plan":  # RULE-34
        if "ui" in fields and fields["ui"] not in ("yes", "no"):
            problems.append(f"{path}: ui must be yes or no")
    if doc_type == "brief":
        if "model" in fields and fields["model"] not in settings["models"]:
            problems.append(f"{path}: model must be one of {settings['models']}")
        if "effort" in fields and fields["effort"] not in settings["efforts"]:
            problems.append(f"{path}: effort must be one of {settings['efforts']}")
    if doc_type == "review" and "verdict" in fields and fields["verdict"] not in VERDICTS:
        problems.append(f"{path}: verdict must be one of {sorted(VERDICTS)}")
    return problems


def cmd_frontmatter(args):
    settings, problems = load_settings(args.root), []
    for path in args.files:
        try:
            problems += check_fields(path, parse_frontmatter(path), settings)
        except CheckError as e:
            problems.append(str(e))
    return problems


def cmd_caps(args):
    caps, problems = load_settings(args.root)["caps"], []
    for path in sorted(Path(args.docs_dir).rglob("*.md")):
        try:
            doc_type = parse_frontmatter(path).get("type")
        except CheckError:
            continue  # the frontmatter check reports this
        count = len(path.read_text().splitlines())
        if doc_type in caps and count > caps[doc_type]:
            problems.append(f"{path}: {count} lines, over the {doc_type} cap of {caps[doc_type]}")
    return problems


def _git(repo, *argv):
    result = _git_run(repo, argv)
    if result.returncode != 0:
        raise CheckError(f"git {' '.join(argv)}: {result.stderr.strip()}")
    return [line for line in result.stdout.splitlines() if line]


def cmd_diff(args):
    fields = parse_frontmatter(args.brief)
    allowed = fields.get("files")
    if not isinstance(allowed, list) or not allowed:
        return [f"{args.brief}: `files` must be a non-empty [list]"]
    problems = [f"uncommitted change: {line[3:]}"
                for line in _git(args.repo, "status", "--porcelain")]
    for changed in _git(args.repo, "diff", "--name-only", f"{args.base}...{args.head}"):
        if not _allowed(changed, allowed):
            problems.append(f"outside the brief's files: {changed}")
    return problems


def _allowed(path, patterns):
    """A brief's or task's file list: a `dir/` entry matches everything under it."""
    return any(path.startswith(pattern) if pattern.endswith("/") else fnmatch.fnmatchcase(path, pattern)
               for pattern in patterns)


def _dirty(root):
    """Every changed or untracked path in the checkout, with its content hash (None: deleted)."""
    result = _git_run(root, ["status", "--porcelain", "-z", "--untracked-files=all"], text=False)
    if result.returncode != 0:
        raise CheckError(f"git status: {result.stderr.decode().strip()}")
    entries = result.stdout.decode().split("\0")
    paths, i = [], 0
    while i < len(entries):
        entry = entries[i]
        i += 1
        if not entry:
            continue
        paths.append(entry[3:])
        if entry[0] in "RC" and i < len(entries):  # a rename or copy: its source path follows
            paths.append(entries[i])
            i += 1
    hashes = {}
    for path in paths:
        file = Path(root) / path
        hashes[path] = hashlib.sha256(file.read_bytes()).hexdigest() if file.is_file() else None
    return hashes


def cmd_snapshot(args):
    Path(args.out).write_text(json.dumps(_dirty(args.root), sort_keys=True) + "\n")
    return []


def cmd_stray(args):
    try:
        before = json.loads(Path(args.since).read_text())
    except (OSError, ValueError) as e:
        raise CheckError(f"{args.since}: not a snapshot ({e})")
    now = _dirty(args.root)
    changed = sorted({path for path in now if before.get(path, "absent") != now[path]}
                     | {path for path in before if path not in now})
    return [f"outside the task's files: {path}" for path in changed if not _allowed(path, args.allow)]


TEMP = Path("docs") / "supporting" / "temp"
DECISIONS = Path("docs") / "supporting" / "decisions"
KNOWN_ISSUES = "docs/KNOWN-ISSUES.md"


def cmd_decision(args):
    """The decision record of one answer (RULE-1, RULE-18): the body file's `Question:`,
    `Options:` and `Answer:` (the commit-body format, "Commits"), word for word."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", args.label):
        raise CheckError(f"--label must be letters, digits, '.', '_' or '-', got {args.label!r}")
    try:
        body = Path(args.body_file).read_text()
    except OSError as e:
        raise CheckError(f"{args.body_file}: cannot read: {e.strerror}")
    m = re.fullmatch(r"Question: (.+?)\nOptions: (.*?)\nAnswer: (.*?)\n?", body, re.S)
    if not m or not m.group(1).strip() or not m.group(3).strip():
        raise CheckError(f"{args.body_file}: expected `Question: …`, `Options: …` and `Answer: …` lines")
    question, options, answer = (g.strip() for g in m.groups())
    folder = Path(args.root).resolve() / DECISIONS
    folder.mkdir(parents=True, exist_ok=True)
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    text = (f"---\ntype: log\nsummary: {args.label}: the user's answer, word for word (RULE-1, RULE-18).\n---\n\n"
            f"**Asked:** {question}\n\n**Options:** {options}\n\n**Answer:** {answer}\n")
    for n in range(1, 1000):
        path = folder / f"{stamp}-{args.label}{'' if n == 1 else f'-{n}'}.md"
        try:
            with open(path, "x") as f:
                f.write(text)
        except FileExistsError:
            continue
        print(path.relative_to(Path(args.root).resolve()))
        return []
    raise CheckError(f"{folder}: no free record name for {args.label}")


def issue_provenance(root, base="main"):
    """RULE-36: each line added to the known issues list since `base` is a six-part accepted issue
    whose last part links a committed, unchanged decision record in docs/supporting/ that names
    the issue and where it is and holds the user's answer. Mechanical only: the checker still
    reads the answer and confirms it defers this issue (from the Codex edition, run 6)."""
    root = Path(root).resolve()
    path = root / KNOWN_ISSUES
    if not path.exists():
        return []
    previous = _git_run(root, ["show", f"{base}:{KNOWN_ISSUES}"])
    if previous.returncode:
        _git(root, "rev-parse", "--verify", base + "^{commit}")  # a bad base is not an empty list
    prior = set(previous.stdout.splitlines()) if previous.returncode == 0 else set()
    template = set((COMMON_ROOT / "templates" / "known-issues.md").read_text().splitlines())
    normalize = lambda text: re.sub(r"\s+", " ", text.replace("`", "").casefold()).strip()

    def mentions(value, content):
        return bool(value.strip()) and re.search(r"(?<!\w)" + re.escape(normalize(value)) + r"(?!\w)",
                                                 content) is not None
    lines = path.read_text().splitlines()
    header_end = lines.index("---", 1) if lines and lines[0] == "---" and "---" in lines[1:] else 0
    problems = []
    for n, line in enumerate(lines, 1):
        if not line.strip() or line in prior or line in template:
            continue
        if n <= header_end + 1 and re.fullmatch(r"summary: \S.*", line):
            continue
        if re.fullmatch(r"# .+ known issues", line):
            continue
        where = f"{KNOWN_ISSUES}:{n}"
        parts = line[2:].split(" — ")
        if (not line.startswith("- ") or len(parts) != 6 or not parts[-1].startswith("decision: ")
                or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", parts[0]) or not all(x.strip() for x in parts)):
            problems.append(f"{where}: new content must be a six-part accepted issue with a decision path")
            continue
        issue, location = parts[1:3]
        record = parts[-1][len("decision: "):].strip().strip("`")
        target = (root / record).resolve()
        if not record.startswith("docs/supporting/") or not target.is_relative_to(root) or not target.is_file():
            problems.append(f"{where}: decision must be an existing project supporting record")
            continue
        saved = _git_run(root, ["show", f"HEAD:{record}"])
        text = target.read_text()
        if saved.returncode or saved.stdout != text:
            problems.append(f"{where}: the decision record must be committed and unchanged")
            continue
        content = normalize(text)
        if (not mentions(issue, content) or not mentions(location, content)
                or not ("**answer:**" in content or "## user decision" in content)):
            problems.append(f"{where}: the decision must name this issue and where it is, and hold the user's answer")
    return problems


def cmd_issues(args):
    return issue_provenance(args.root, args.base)


def cmd_temp(args):
    """A new scratch folder in the project (RULE-18): docs/supporting/temp/<label>-<UTC time>-<n>/.
    The temp folder ignores itself (its own .gitignore is `*`), so no tracked file changes and it
    holds in any project, set up before it existed or not; a project's own ignore rule also works."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", args.label):
        raise CheckError(f"--label must be letters, digits, '.', '_' or '-', got {args.label!r}")
    base = Path(args.root).resolve() / TEMP
    base.mkdir(parents=True, exist_ok=True)
    ignore = base / ".gitignore"
    if not ignore.exists():
        ignore.write_text("*\n")
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    for n in range(1, 1000):
        folder = base / f"{args.label}-{stamp}-{n}"
        try:
            folder.mkdir()
        except FileExistsError:
            continue
        print(folder)
        return []
    raise CheckError(f"{base}: no free scratch folder name for {args.label}")


def validate_reply(reply):
    """Mirror of schemas/review.schema.json (all keys required, no extra keys)."""
    def exact_keys(obj, keys, where):
        if not isinstance(obj, dict) or set(obj) != set(keys):
            raise CheckError(f"{where}: expected exactly the keys {sorted(keys)}")
    exact_keys(reply, ["verdict", "resolved", "findings"], "reply")
    if reply["verdict"] not in VERDICTS:
        raise CheckError(f"reply: verdict must be one of {sorted(VERDICTS)}")
    if not isinstance(reply["resolved"], list) or not isinstance(reply["findings"], list):
        raise CheckError("reply: resolved and findings must be lists")
    for i, item in enumerate(reply["resolved"], 1):
        exact_keys(item, ["finding", "status", "evidence"], f"resolved[{i}]")
        if type(item["finding"]) is not int or item["status"] not in ("RESOLVED", "NOT RESOLVED") \
                or not isinstance(item["evidence"], str):
            raise CheckError(f"resolved[{i}]: bad finding number, status or evidence")
    for i, item in enumerate(reply["findings"], 1):
        exact_keys(item, ["severity", "file", "line", "problem", "fix"], f"findings[{i}]")
        if item["severity"] not in ("BLOCKING", "MINOR"):
            raise CheckError(f"findings[{i}]: severity must be BLOCKING or MINOR")
        if not (item["line"] is None or type(item["line"]) is int):
            raise CheckError(f"findings[{i}]: line must be a whole number or null")
        if not all(isinstance(item[k], str) and item[k] for k in ("file", "problem", "fix")):
            raise CheckError(f"findings[{i}]: file, problem and fix must be non-empty text")


OPEN_LINE = re.compile(r"(\d+)\. \*\*(L\d+-\d+)\*\* \*\*(BLOCKING|MINOR)\*\* — (.*)")


def immutable_review_text(path):
    """Read the reviewer-owned bytes; owner appendices cannot redefine a review."""
    path = Path(path)
    data = path.read_bytes()
    sidecar = path.with_suffix('.meta.json')
    meta = json.loads(sidecar.read_text()) if sidecar.exists() else {}
    return _immutable_review_data(data, meta)


def _immutable_review_data(data, meta):
    if 'selection' not in meta:
        return data.decode()
    length = meta.get('record_bytes')
    if (type(length) is not int or not 0 < length <= len(data)
            or meta.get('record_sha256') != hashlib.sha256(data[:length]).hexdigest()):
        raise CheckError('Completed review record changed after validation')
    appendix = data[length:].decode()
    allowed = ('## Outcome', '## User decision')
    if appendix and (not appendix.startswith(tuple('\n' + h + '\n' for h in allowed))
            or any(line.startswith('# ') or (line.startswith('## ') and line not in allowed)
                   for line in appendix.splitlines())):
        raise CheckError('Review appendix redefines a reviewer-owned section')
    return data[:length].decode()


def review_limit(folder, base, through=None):
    """Extra laps require a subject-specific receipt bound to the owner's recorded answer."""
    folder = Path(folder).resolve()
    subject = folder.as_posix().split('/docs/supporting/reviews/', 1)[-1]
    limit, receipts = base, []
    while through is None or limit < through:
        lap = limit + 1
        path = folder / f'extra-lap-{lap}.json'
        if not path.exists() and through is None:
            break
        try:
            raw = path.read_bytes(); decision = json.loads(raw)
            previous = (folder / f'lap-{lap - 1}.md').read_bytes()
            length = decision.get('decision_bytes')
            if (set(decision) != {'subject','lap','approved','question','answer','decision_bytes','decision_sha256'}
                    or decision['subject'] != subject or type(decision['lap']) is not int or decision['lap'] != lap
                    or decision['approved'] is not True or type(length) is not int or not 0 < length <= len(previous)
                    or decision['decision_sha256'] != hashlib.sha256(previous[:length]).hexdigest()
                    or not all(isinstance(decision[k], str) and decision[k].strip() for k in ('question','answer'))):
                raise ValueError('Invalid extra-lap decision')
            sections = previous[:length].decode().split('\n## User decision\n')[1:]
            if not any(all(decision[k] in section.split('\n## ', 1)[0] for k in ('question','answer')) for section in sections):
                raise ValueError('Extra lap lacks its verbatim owner decision')
        except (OSError, ValueError, TypeError) as error:
            raise CheckError('Invalid subject-specific extra-lap authority: ' + str(path)) from error
        receipts.append({'lap': lap, 'sha256': hashlib.sha256(raw).hexdigest()})
        limit = lap
    if type(through) is int and through < base:
        raise CheckError('Review limit is below its configured base')
    return limit, receipts


def validate_review_scope(meta, path, lap):
    scope = meta['review_scope']
    if (not isinstance(scope, dict) or not {'subject','lap','limit'} <= set(scope)
            or set(scope) - {'subject','lap','limit','authorizations','split','source_revision'}
            or not isinstance(scope['subject'], str)
            or not re.fullmatch(r'[a-zA-Z0-9_-]+(?:/[a-zA-Z0-9_-]+)*', scope['subject'])
            or not _is_int(scope['lap'], 1) or not _is_int(scope['limit'], 1)
            or scope['lap'] != lap or lap > scope['limit']):
        raise CheckError('Invalid shared review subject/lap budget')
    suffix = Path('docs/supporting/reviews') / scope['subject'] / f'lap-{lap}.md'
    if not Path(path).resolve().as_posix().endswith('/' + suffix.as_posix()):
        raise CheckError('Review output must stay in the shared subject ledger')
    if 'split' in scope:
        root = Path(path).resolve().as_posix()[:-len('/' + suffix.as_posix())]
        _, members = _split_declarations(Source(root))
        member = members.get(scope['subject'])
        if not member or not isinstance(scope['split'], dict):
            raise CheckError('Review metadata names an undeclared split child')
        source_revision = scope.get('source_revision')
        if (not isinstance(source_revision, str) or not re.fullmatch(r'[0-9a-f]{40,64}', source_revision)
                or not _git_ok(root, 'cat-file', '-e', source_revision + '^{commit}')):
            raise CheckError('Every split review type needs its admitted source revision')
        declaration = SPLIT_ROOT + member['parent'] + '.json'
        for revision in _git(root, 'log', '--format=%H', 'HEAD', '--', declaration):
            old, sha = _saved_review_json(Source(root, revision), declaration)
            child = next((c for c in old['children'] if c['subject'] == scope['subject']), None)
            if (child and scope == {'subject':scope['subject'], 'lap':lap,
                    'limit':child['starting_lap'] + child['allocation'] - 1,
                    'split':{'parent':member['parent'], 'sha256':sha}, 'source_revision':source_revision}
                    and child['starting_lap'] <= lap <= scope['limit']):
                return  # An extension preserves valid earlier reviewed scopes.
        raise CheckError('Review scope does not bind a committed split allocation')
    if 'selection' in meta:
        base = meta['policy_config'].get('review_laps')
        if not _is_int(base, 1):
            raise CheckError('Review policy lacks its base lap budget')
        limit, receipts = review_limit(Path(path).parent, base, scope['limit'])
        if limit != scope['limit'] or receipts != scope.get('authorizations', []):
            raise CheckError('Review extra-lap authority differs from its recorded scope')


def read_open_findings(path):
    """The `## Open findings` of a lap file as [(id, severity, text)] in file order."""
    return _open_findings_text(immutable_review_text(path), path)


def _open_findings_text(text, path):
    lines = text.splitlines()
    starts = [i for i, line in enumerate(lines) if line == "## Open findings"]
    if not starts:
        raise CheckError(f"{path}: no `## Open findings` section")
    found = []
    for line in lines[starts[-1] + 1:]:
        if line.startswith("#"):
            break  # a later section, such as `## User decision` (RULE-12)
        if not line.strip() or line == "None.":
            continue
        m = OPEN_LINE.fullmatch(line)
        if not m or int(m.group(1)) != len(found) + 1:
            raise CheckError(f"{path}: cannot read open finding line: {line}")
        found.append((m.group(2), m.group(3), m.group(4)))
    return found


def open_after_lap(reply, lap, carried):
    """Carried findings not RESOLVED (PREV order), then this reply's new findings."""
    resolved = {}
    for r in reply["resolved"]:
        n = r["finding"]
        if not 1 <= n <= len(carried):
            raise CheckError(f"resolved: finding {n} is not among the {len(carried)} open findings")
        if n in resolved:
            raise CheckError(f"resolved: finding {n} appears twice")
        resolved[n] = r["status"]
    still = [c for n, c in enumerate(carried, 1) if resolved.get(n) != "RESOLVED"]
    for i, f in enumerate(reply["findings"], 1):
        where = f["file"] if f["line"] is None else f"{f['file']}:{f['line']}"
        text = f"`{where}` — {f['problem']} **Fix:** {f['fix']}"
        still.append((f"L{lap}-{i}", f["severity"], " ".join(text.split())))
    return still


REVIEWERS = ("codex", "claude")


def validate_review_session(meta, previous=None, out=None):
    """Versioned host evidence; legacy standalone laps remain readable (RULE-3/12)."""
    block = meta.get('review_session')
    if block is None: return
    required = {'version', 'segment_id', 'repository_id', 'subject', 'mode', 'native_turns',
                'packet_sha256', 'reply_sha256', 'head', 'baseline_head', 'binding_sha256',
                'history_sha256', 'retained_context', 'previous_record_sha256',
                'previous_packet_sha256', 'previous_reply_sha256', 'checkpoint_sha256'}
    if not isinstance(block, dict) or set(block) != required or type(block['version']) is not int or block['version'] != 1:
        raise CheckError('meta: unsupported review session checkpoint')
    digests = ('repository_id', 'packet_sha256', 'reply_sha256', 'binding_sha256',
               'history_sha256', 'checkpoint_sha256')
    if any(not isinstance(block[k], str) or not re.fullmatch(r'[0-9a-f]{64}', block[k]) for k in digests):
        raise CheckError('meta: invalid review session evidence digest')
    turns = block['native_turns']
    if (not isinstance(turns, list) or not turns
            or any(not isinstance(t, str) or not re.fullmatch(r'[0-9a-f-]{36}', t) for t in turns)
            or len(set(turns)) != len(turns)
            or not isinstance(block['segment_id'], str) or not re.fullmatch(r'[0-9a-f-]{36}', block['segment_id'])
            or type(block['retained_context']) is not int or block['retained_context'] < 0
            or block['subject'] != (meta.get('review_scope') or {}).get('subject')
            or block['head'] != (meta.get('revisions') or {}).get('head')
            or block['mode'] not in ('baseline', 'continued')):
        raise CheckError('meta: invalid review session identity/scope')
    if previous is not None:
        path = Path(previous); prior = json.loads(path.with_suffix('.meta.json').read_text())
        old = prior.get('review_session')
        if block['mode'] == 'continued':
            if (not old or any(meta[k] != prior[k] for k in ('provider', 'session_id', 'model', 'effort'))
                    or any(block[k] != old[k] for k in ('segment_id', 'repository_id', 'subject', 'baseline_head', 'binding_sha256'))
                    or block['previous_record_sha256'] != hashlib.sha256(immutable_review_text(path).encode()).hexdigest()
                    or block['previous_packet_sha256'] != old['packet_sha256']
                    or block['previous_reply_sha256'] != old['reply_sha256']):
                raise CheckError('meta: continued review does not extend the previous validated lap')
        # Reject a reused result anywhere in this canonical subject, not just in the last lap.
        for candidate in path.parent.glob('lap-*.meta.json'):
            if out and candidate.resolve() == Path(out).with_suffix('.meta.json').resolve(): continue
            saved = json.loads(candidate.read_text())
            if saved.get('session_id') == meta['session_id']:
                if set(turns) & set((saved.get('review_session') or {}).get('native_turns', [])):
                    raise CheckError('meta: native review result was already recorded')
                if block['mode'] == 'baseline':
                    raise CheckError('meta: replacement baseline must start a fresh native session')


def validate_meta(meta):
    """A lap's metadata, as the host's review lap writes it: the reviewer that actually ran
    (RULE-3) and its model and effort as the host reports them (RULE-31)."""
    if not isinstance(meta, dict):
        raise CheckError("meta: must be a JSON object")
    if meta.get("provider") not in REVIEWERS:
        raise CheckError(f"meta: provider must be one of {list(REVIEWERS)}")
    for key in ("model", "effort", "session_id"):
        if not isinstance(meta.get(key), str) or not meta[key].strip():
            raise CheckError(f"meta: `{key}` must be non-empty text")
    revisions = meta.get("revisions")
    if revisions is not None and not (isinstance(revisions, dict) and set(revisions) <= {"base", "head"}):
        raise CheckError("meta: `revisions` must be an object with base and head")
    if 'selection' in meta:
        try:
            review_policy.validate_receipt(meta['selection'], meta['provider'])
        except (ValueError, TypeError, KeyError) as error:
            raise CheckError('meta: invalid review selection receipt') from error
        binding = meta.get('requested_binding')
        if binding != {'model': meta['model'], 'effort': meta['effort']}:
            raise CheckError('meta: actual reviewer does not match its requested binding')
        if not isinstance(meta.get('forbidden_sessions'), list) or meta['session_id'] in meta['forbidden_sessions']:
            raise CheckError('meta: reviewer independence is not established')
        config = meta.get('policy_config')
        if (not isinstance(config, dict) or meta.get('policy_config_hash') != review_policy.policy_hash(config)
                or config.get('review_fallback') != meta['selection']['basis']['policy']
                or config.get('reviewer' if meta['selection']['route']=='preferred' else 'reviewer_fallback') != binding
                or not isinstance(meta.get('usage_snapshot'), dict)):
            raise CheckError('meta: review policy configuration or usage evidence is missing/inconsistent')
    validate_review_session(meta)


def render_lap(reply, prompt, summary, lap, phase, open_findings, meta=None, reviewed=None):
    """The lap file. `meta` is None only for a lap file written before lap metadata existed."""
    reviewer = meta["provider"] if meta else "codex"
    head = ["---", "type: review", f"summary: {summary}"]
    head += [f"phase: {phase}"] if phase else []
    head += [f"lap: {lap}", f"verdict: {reply['verdict']}"]
    if meta:
        head += [f"reviewer: {reviewer}", f"{reviewer}_session: {meta['session_id']}",
                 f"reviewer_model: {meta['model']}", f"reviewer_effort: {meta['effort']}"]
        head += [f"bundle_hash: {meta['bundle_hash']}"] if meta.get("bundle_hash") else []
        revisions = meta.get("revisions") or {}
        head += [f"reviewed_base: {revisions['base']}"] if revisions.get("base") else []
        head += [f"reviewed_head: {revisions['head']}"] if revisions.get("head") else []
        if meta.get('review_scope'):
            head += [f"review_subject: {meta['review_scope']['subject']}",
                     f"review_lap_limit: {meta['review_scope']['limit']}"]
            if meta['review_scope'].get('source_revision'):
                head += [f"review_source: {meta['review_scope']['source_revision']}"]
        if meta.get('selection'):
            head += [f"preferred_reviewer: {meta['selection']['basis']['preferred']}",
                     f"review_route: {meta['selection']['route']}"]
    head += [f"reviewed: {reviewed}"] if reviewed else []
    head += ["---", "", f"# {reviewer.title()} lap {lap}", "", "## Prompt", "", prompt.strip(), "", "## Reply", ""]
    body = []
    if reply["resolved"]:
        body += ["### Earlier findings", ""]
        body += [f"{r['finding']}. **{r['status']}** — {r['evidence']}" for r in reply["resolved"]]
        body += [""]
    body += ["### Findings", ""]
    for i, f in enumerate(reply["findings"], 1):
        where = f["file"] if f["line"] is None else f"{f['file']}:{f['line']}"
        body.append(f"{i}. **{f['severity']}** — `{where}` — {f['problem']} **Fix:** {f['fix']}")
    if not reply["findings"]:
        body.append("None.")
    body += ["", f"**Verdict:** {reply['verdict']}", "", "## Open findings", ""]
    body += [f"{i}. **{fid}** **{sev}** — {text}" for i, (fid, sev, text) in enumerate(open_findings, 1)]
    if not open_findings:
        body.append("None.")
    return "\n".join(head + body) + "\n"


def cmd_review(args):
    split = None
    output = Path(args.out).resolve().as_posix()
    if '/docs/supporting/reviews/' in output:
        root, tail = output.rsplit('/docs/supporting/reviews/', 1)
        subject = str(Path(tail).parent)
        admission = review_admission(root, subject, args.lap)
        split = admission.get('split')
    try:
        reply = json.loads(Path(args.reply).read_text())
    except json.JSONDecodeError as e:
        return [f"{args.reply}: not valid JSON: {e}"]
    validate_reply(reply)
    if args.lap > 1 and not args.previous:
        return ["--previous is required when --lap is greater than 1"]
    if args.lap == 1 and args.previous:
        return ["--previous must not be given for lap 1"]
    try:
        meta = json.loads(Path(args.meta).read_text())
    except (OSError, json.JSONDecodeError) as e:
        return [f"{args.meta}: not a lap's metadata: {e}"]
    validate_meta(meta)
    if meta.get('review_session', {}).get('mode') == 'continued' and not args.previous:
        return ['Continued review requires the previous canonical lap']
    if meta.get('review_session'):
        validate_review_session(meta, args.previous, args.out)
    if split:
        scope = meta.get('review_scope') or {};expected = dict(admission['review_scope'])
        expected['source_revision'] = scope.get('source_revision')
        if scope != expected:
            return ['Review metadata must bind its approved split admission']
        declaration = _split_declarations(Source(root))[0][split['parent']]
        _split_source_revision(Source(root), declaration, scope.get('source_revision'))
        if (meta.get('revisions') or {}).get('head') not in (None, scope['source_revision']):
            return ['Native reviewed head differs from the admitted source revision']
    if 'review_scope' in meta:
        scope = meta['review_scope']
        validate_review_scope(meta, args.out, args.lap)
        if args.previous and not split:
            previous = Path(args.previous)
            fields = parse_frontmatter(previous)
            if (previous.resolve().parent != Path(args.out).resolve().parent
                    or previous.name != f'lap-{args.lap - 1}.md'
                    or str(fields.get('lap')) != str(args.lap - 1)
                    or fields.get('review_subject', scope['subject']) != scope['subject']):
                return ['Previous lap must be the immediately preceding lap of this subject']
    if args.reviewer and args.reviewer != meta["provider"]:
        return [f"--reviewer {args.reviewer} does not match the metadata's provider {meta['provider']}"]
    session = args.reviewer_session or args.codex_session
    if session and session != meta["session_id"]:
        return [f"the session {session} does not match the metadata's {meta['session_id']}"]
    if args.reviewed and (meta.get("revisions") or {}).get("head") not in (None, args.reviewed):
        return [f"--reviewed {args.reviewed} does not match the metadata's reviewed head"]
    carried = read_open_findings(args.previous) if args.previous else []
    if split:
        expected = admission['previous']
        if (str(Path(args.previous).resolve()) if args.previous else None) != expected:
            return ['Split review must carry its immediately preceding child or parent lap']
        if admission['completed_child_laps'] == 0:
            carried = [f for f in carried if f[0] in split['child']['owned_finding_ids']]
    still_open = open_after_lap(reply, args.lap, carried)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    text = render_lap(reply, Path(args.prompt).read_text(), args.summary, args.lap,
                      args.phase, still_open, meta, args.reviewed)
    if split:
        try:
            with open(args.out, 'x') as handle:
                handle.write(text)
        except FileExistsError:
            return ['Split review lap already exists; do not overwrite its history']
    else:
        Path(args.out).write_text(text)
    count = lambda sev: sum(f[1] == sev for f in still_open)
    print(f"open_blocking={count('BLOCKING')} open_minor={count('MINOR')} "
          f"verdict={reply['verdict']} written={args.out}")
    return []


class Source:
    """Project files from the working tree (ref None) or from a git ref."""

    def __init__(self, root, ref=None):
        self.root, self.ref = Path(root), ref

    def exists(self, path):
        if self.ref is None:
            return (self.root / path).is_file()
        return _git_ok(self.root, "cat-file", "-e", f"{self.ref}:{path}")

    def read(self, path):
        if self.ref is None:
            return (self.root / path).read_text()
        return "\n".join(_git(self.root, "show", f"{self.ref}:{path}")) + "\n"

    def list(self, prefix, suffix=".md"):
        if self.ref is None:
            base = self.root / prefix
            return sorted(str(p.relative_to(self.root)) for p in base.rglob("*" + suffix)) if base.is_dir() else []
        return sorted(f for f in _git(self.root, "ls-tree", "-r", "--name-only", self.ref, "--", prefix)
                      if f.endswith(suffix))

    def frontmatter(self, path):
        if not self.exists(path):
            return None
        try:
            return parse_frontmatter_text(self.read(path), path)
        except CheckError:
            return {}


def _git_ok(root, *argv):
    return _git_run(root, argv).returncode == 0


REVIEW_ROOT = 'docs/supporting/reviews/'
SPLIT_ROOT = REVIEW_ROOT + 'splits/'
SUBJECT_NAME = re.compile(r'[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*')


def _review_bytes(src, path):
    if not isinstance(path, str) or not path.startswith('docs/supporting/'):
        raise CheckError('Review evidence must be project supporting data')
    target = (src.root / path).resolve()
    if not target.is_relative_to(src.root.resolve()) or '..' in Path(path).parts:
        raise CheckError('Review evidence escapes its project')
    if src.ref is None:
        try:
            return target.read_bytes()
        except OSError as error:
            raise CheckError('Missing review evidence: ' + path) from error
    result = _git_run(src.root, ['show', f'{src.ref}:{path}'], text=False)
    if result.returncode:
        raise CheckError('Missing committed review evidence: ' + path)
    return result.stdout


def _saved_review_json(src, path):
    raw = _review_bytes(src, path)
    if src.ref is None and raw != _review_bytes(Source(src.root, 'HEAD'), path):
        raise CheckError('Review declaration/evidence must be committed and unchanged: ' + path)
    try:
        return json.loads(raw), hashlib.sha256(raw).hexdigest()
    except (ValueError, UnicodeError) as error:
        raise CheckError('Invalid review JSON: ' + path) from error


def _saved_review_text(src, path):
    sidecar = str(Path(path).with_suffix('.meta.json'))
    meta = json.loads(_review_bytes(src, sidecar)) if src.exists(sidecar) else {}
    return _immutable_review_data(_review_bytes(src, path), meta)


def _split_review_hash(src, path):
    text = _saved_review_text(src, path)
    start = text.rfind('\n## Open findings\n')
    if start < 0:
        raise CheckError('Split review lacks its final Open findings section')
    appendix = re.search(r'\n## (?:Outcome|User decision)\n', text[start:])
    if appendix:
        end = start + appendix.start();extra = text[end:]
        if any(line.startswith('# ') or (line.startswith('## ') and line not in ('## Outcome', '## User decision'))
               for line in extra.splitlines()):
            raise CheckError('Child review appendix redefines reviewer-owned content')
        text = text[:end]
    return hashlib.sha256(text.encode()).hexdigest()


def _split_child_laps(src, subject):
    rows = _subject_laps(src, subject);prefix = REVIEW_ROOT + subject + '/'
    history = {p for p in _git(src.root, 'log', '--format=', '--name-only', src.ref or 'HEAD', '--', prefix)
               if re.fullmatch(re.escape(prefix) + r'lap-[1-9][0-9]*\.md', p)}
    if history != {path for _,path in rows}:
        raise CheckError('Child review history is missing or uncommitted; consumed laps cannot be reset')
    for path in history:
        added = _git(src.root, 'log', '--diff-filter=A', '--format=%H', src.ref or 'HEAD', '--', path)
        if not added or _split_review_hash(src, path) != _split_review_hash(Source(src.root, added[-1]), path):
            raise CheckError('Completed child reviewer-owned content changed: ' + path)
    return rows


def _bound_review_record(src, ref):
    if not isinstance(ref, dict) or set(ref) != {'path', 'sha256'}:
        raise CheckError('Review evidence needs its path and SHA-256')
    raw = _review_bytes(src, ref['path'])
    if hashlib.sha256(raw).hexdigest() != ref['sha256']:
        raise CheckError('Review evidence hash changed: ' + ref['path'])
    if src.ref is None and raw != _review_bytes(Source(src.root, 'HEAD'), ref['path']):
        raise CheckError('Review evidence is not committed: ' + ref['path'])
    return raw.decode()


def _review_decision(src, decision, tag, payload):
    if (not isinstance(decision, dict) or set(decision) != {'record', 'question', 'answer'}
            or not all(isinstance(decision[k], str) and decision[k].strip() for k in ('question', 'answer'))):
        raise CheckError('Split/outcome needs an explicit owner decision')
    text = _bound_review_record(src, decision['record'])
    blocks = re.findall(r'```' + tag + r'\n(.*?)\n```', text, re.S)
    try:
        valid = len(blocks) == 1 and json.loads(blocks[0]) == payload
    except ValueError:
        valid = False
    exact = f"**Asked:** {decision['question']}\n**Answer:** {decision['answer']}\n\n```{tag}\n"
    if (not valid or text.count(exact) != 1
            or len(re.findall(r'^\*\*(?:Asked|Answer):\*\* ', text, re.M)) != 2):
        raise CheckError('Owner answer does not bind this exact review decision')


def _subject_laps(src, subject):
    rows = []
    for path in src.list(REVIEW_ROOT + subject):
        match = re.fullmatch(re.escape(REVIEW_ROOT + subject) + r'/lap-([1-9][0-9]*)\.md', path)
        if match:
            number = int(match[1])
            fields = src.frontmatter(path) or {}
            if str(fields.get('lap')) != str(number) or fields.get('verdict') not in VERDICTS:
                raise CheckError('Review lap filename and metadata differ: ' + path)
            rows.append((number, path))
    return sorted(rows)


def _split_declarations(src):
    """Committed, owner-bound partitions; amendments may extend allocations, not reset history."""
    parents, members = {}, {}
    paths = set(src.list(SPLIT_ROOT, '.json'))
    if _git_ok(src.root, 'rev-parse', '--verify', src.ref or 'HEAD'):
        history = {p for p in _git(src.root, 'log', '--format=', '--name-only', src.ref or 'HEAD', '--', SPLIT_ROOT)
                   if p.startswith(SPLIT_ROOT) and p.endswith('.json')}
        if history - paths:
            raise CheckError('Missing active split declaration; deleting it cannot restore unsplit admission')
    for path in sorted(paths):
        d, sha = _saved_review_json(src, path)
        keys = {'version', 'parent', 'type', 'completed_parent_laps', 'parent_limit',
                'history', 'children', 'decision', 'scope', 'acceptances'}
        if (not isinstance(d, dict) or set(d) != keys or type(d['version']) is not int or d['version'] != 1
                or not isinstance(d['parent'], str) or not SUBJECT_NAME.fullmatch(d['parent'])
                or d['parent'].split('/')[0] == 'splits' or path != SPLIT_ROOT + d['parent'] + '.json'
                or d['type'] not in ('change', 'document', 'brief set')
                or not _is_int(d['completed_parent_laps'], 0) or not _is_int(d['parent_limit'], 1)
                or not isinstance(d['children'], list) or len(d['children']) < 2):
            raise CheckError('Invalid review split declaration: ' + path)
        scope = d['scope']
        if (not isinstance(scope, dict) or set(scope) != {'base', 'source_ref'}
                or not isinstance(scope['base'], str) or not re.fullmatch(r'[0-9a-f]{40,64}', scope['base'])
                or (scope['source_ref'] is not None and (not isinstance(scope['source_ref'], str)
                    or not re.fullmatch(r'refs/heads/[A-Za-z0-9_/-]+', scope['source_ref'])))
                or not _git_ok(src.root, 'cat-file', '-e', scope['base'] + '^{commit}')):
            raise CheckError('Split needs its authoritative committed base and optional source branch')
        payload = {k:v for k,v in d.items() if k != 'decision'}
        _review_decision(src, d['decision'], 'amc-review-split', payload)
        laps = _subject_laps(src, d['parent'])
        if [n for n, _ in laps] != list(range(1, d['completed_parent_laps'] + 1)):
            raise CheckError('Split parent history changed or a direct parent lap was added')
        history = {name:hashlib.sha256(_review_bytes(src, name)).hexdigest() for _, name in laps}
        if d['history'] != history:
            raise CheckError('Split must preserve every parent lap and its exact history')
        carried = _open_findings_text(_saved_review_text(src, laps[-1][1]), laps[-1][1]) if laps else []
        if not isinstance(d['acceptances'], dict) or not set(d['acceptances']) <= {f[0] for f in carried}:
            raise CheckError('Invalid carried parent acceptances')
        for fid, decision in d['acceptances'].items():
            _review_decision(src, decision, 'amc-review-finding', {'subject':d['parent'], 'id':fid, 'action':'accept'})
        old_outcomes = REVIEW_ROOT + d['parent'] + '/settlements.json'
        if src.exists(old_outcomes):
            outcomes, _ = _saved_review_json(src, old_outcomes)
            accepted = {f['id']:f['decision'] for f in outcomes.get('findings', []) if f.get('status') == 'accepted'}
            if any(d['acceptances'].get(fid) != decision for fid,decision in accepted.items() if fid in {f[0] for f in carried}):
                raise CheckError('Split dropped an existing parent acceptance')
        owned, cross, total = [], 0, 0
        for c in d['children']:
            if (not isinstance(c, dict) or set(c) != {'subject', 'type', 'cross_part', 'starting_lap', 'allocation', 'owned_finding_ids'}
                    or not isinstance(c['subject'], str) or not SUBJECT_NAME.fullmatch(c['subject'])
                    or c['subject'].split('/')[0] == 'splits' or c['subject'] == d['parent']
                    or c['type'] != d['type'] or type(c['cross_part']) is not bool
                    or not _is_int(c['starting_lap'], 1) or c['starting_lap'] != d['completed_parent_laps'] + 1
                    or not _is_int(c['allocation'], 1) or not isinstance(c['owned_finding_ids'], list)
                    or any(not isinstance(fid, str) for fid in c['owned_finding_ids'])):
                raise CheckError('Invalid split child or effective starting lap')
            if c['subject'] in members:
                raise CheckError('Review child has more than one declaration/owner')
            members[c['subject']] = {'parent':d['parent'], 'child':c, 'sha256':sha}
            owned.extend(c['owned_finding_ids']);cross += c['cross_part'];total += c['allocation']
        if (cross != 1 or sorted(owned) != sorted(f[0] for f in carried)
                or len(set(owned)) != len(owned) or total > d['parent_limit'] - len(laps)):
            raise CheckError('Split needs one cross-part review, one owner per finding and bounded allocations')
        # Check all earlier declarations, so an intervening commit cannot hide a reset.
        versions = _git(src.root, 'log', '--format=%H', src.ref or 'HEAD', '--', path)
        for revision in versions[1:]:
            old, _ = _saved_review_json(Source(src.root, revision), path)
            topology = lambda x: ({k:v for k,v in x.items() if k not in ('decision', 'parent_limit', 'children')},
                                  [{k:v for k,v in c.items() if k != 'allocation'} for c in x['children']])
            if (topology(old) != topology(d) or d['parent_limit'] < old['parent_limit']
                    or any(n['allocation'] < o['allocation'] for o,n in zip(old['children'], d['children']))):
                raise CheckError('Split amendment cannot reset subjects, findings, history or allocations')
        parents[d['parent']] = d
    if set(parents) & set(members):
        raise CheckError('Nested review splits are unsupported; preserve the existing declared partition')
    return parents, members


def _split_file_bytes(src, name):
    if not isinstance(name, str) or Path(name).is_absolute() or '..' in Path(name).parts:
        raise CheckError('Invalid checked scope path')
    if not (src.root/name).resolve().is_relative_to(src.root.resolve()):
        raise CheckError('Checked scope escapes its project')
    if not src.exists(name):
        return None
    return (src.root/name).read_bytes() if src.ref is None else _git_run(src.root, ['show', f'{src.ref}:{name}'], text=False).stdout


def _split_requirements(src, declaration, extra_ref=None):
    """Derive checks and the entire affected scope from the original parent, not a receipt's subset."""
    scope = declaration['scope'];current = Source(src.root, scope['source_ref']) if scope['source_ref'] else src
    sources = [Source(src.root, scope['base']), current]
    if extra_ref:sources.append(Source(src.root, extra_ref))
    parent, kind = declaration['parent'], declaration['type']
    phase = re.fullmatch(r'phase-([1-9][0-9]*)/(.+)', parent)
    commands, paths, patterns, documents = set(), {'docs/spec.md'}, set(), set()
    for source in sources:
        if not source.exists('docs/spec.md'):
            raise CheckError('Missing authoritative spec; required checks are unknown')
        try:
            spec = parse_frontmatter_text(source.read('docs/spec.md'), 'docs/spec.md')
        except CheckError as error:
            raise CheckError('Malformed authoritative spec: ' + str(error)) from error
        if spec.get('type') != 'spec' or check_fields('docs/spec.md', spec, {}):
            raise CheckError('Invalid authoritative spec fields; required checks are unknown')
        checks = spec.get('checks' if kind == 'change' else 'doc_checks', [])
        if (not isinstance(checks, list) or (kind == 'change' and not checks)
                or any(not isinstance(c, str) or not c.strip() for c in checks)):
            raise CheckError('Invalid authoritative project checks')
        commands.update(checks)
        if kind == 'change':
            if not phase or not re.fullmatch(r'wave-[1-9][0-9]*/[A-Za-z0-9_-]+', phase[2]):
                raise CheckError('Change split requires its canonical phase/wave/brief parent')
            brief = 'docs/' + parent + '.md';fields = source.frontmatter(brief) or {}
            files, test = fields.get('files'), fields.get('test')
            if not isinstance(files, list) or not files or not isinstance(test, str) or not test.strip():
                raise CheckError('Change split is missing its authoritative brief/test/scope')
            if any(not isinstance(n, str) or Path(n).is_absolute() or '..' in Path(n).parts for n in files):
                raise CheckError('Invalid authoritative brief scope')
            patterns.update(files);paths.add(brief)
            commands.update([test, f"<check> diff {brief} --base {scope['base']}"])
        else:
            if kind == 'brief set' and phase and phase[2] == 'briefs':
                documents.update(n for n in source.list('docs/phase-' + phase[1])
                                 if re.fullmatch(r'docs/phase-' + phase[1] + r'/wave-[1-9][0-9]*/[^/]+\.md', n))
            elif kind == 'document' and parent in ('spec', 'spec/risks'):
                documents.add('docs/spec.md' if parent == 'spec' else 'docs/risks.md')
            elif kind == 'document' and phase and phase[2] in ('plan', 'risks', 'closeout', 'spec-change'):
                documents.add('docs/supporting/phase-' + phase[1] + '-spec-change.md'
                              if phase[2] == 'spec-change' else 'docs/' + parent + '.md')
            else:
                raise CheckError('Document split requires an authoritative canonical parent scope')
            if parent == 'spec' and source.exists('docs/GLOSSARY.md'):
                documents.add('docs/GLOSSARY.md')
            if phase and phase[2] == 'plan':
                proposal = 'docs/supporting/phase-' + phase[1] + '-spec-change.md'
                if source.exists(proposal):documents.add(proposal)
            paths.update(documents)
        if source.exists('docs/GLOSSARY.md'):paths.add('docs/GLOSSARY.md')
    if phase:paths.add('docs/phase-' + phase[1] + '/plan.md')
    if kind != 'change':
        if not documents:raise CheckError('Document/brief-set split has no reviewed documents')
        commands.update('<check> frontmatter ' + name for name in documents)
        commands.add('<check> caps docs')
    if patterns:
        names = set()
        for source in sources:
            names.update(_git(src.root, 'ls-tree', '-r', '--name-only', source.ref or 'HEAD'))
        if current.ref is None:
            entries = _git_run(src.root, ['status', '--porcelain', '-z', '--untracked-files=all'], text=False).stdout.decode().split('\0')
            i = 0
            while i < len(entries):
                entry = entries[i];i += 1
                if not entry:continue
                names.add(entry[3:])
                if entry[0] in 'RC' and i < len(entries):names.add(entries[i]);i += 1
        paths.update(n for n in names if _allowed(n, patterns))
        paths.update(n for n in patterns if not n.endswith('/') and not any(c in n for c in '*?['))
    # Keep explicit missing/deleted subject files; optional plan context is present when applicable.
    optional = {'docs/phase-' + phase[1] + '/plan.md'} if phase else set()
    if kind != 'change':optional -= documents
    paths -= {n for n in optional if not any(source.exists(n) for source in sources)}
    return current, paths, commands


def _split_source_revision(src, declaration, revision=None):
    if revision is not None and (not isinstance(revision, str) or not re.fullmatch(r'[0-9a-f]{40,64}', revision)
            or not _git_ok(src.root, 'cat-file', '-e', revision + '^{commit}')):
        raise CheckError('Invalid admitted review source revision')
    current, paths, _ = _split_requirements(src, declaration, revision)
    revision = revision or _git(src.root, 'rev-parse', '--verify', current.ref or 'HEAD')[0]
    if any(_split_file_bytes(current, n) != _split_file_bytes(Source(src.root, revision), n) for n in paths):
        raise CheckError('Review source changed or is uncommitted; prepare a new admitted snapshot')
    return revision


def _split_checked_fix(src, declaration, item):
    try:
        checks = json.loads(_bound_review_record(src, item['checks']))
    except ValueError as error:
        raise CheckError('Invalid checked-fix JSON') from error
    commit = item['fix_commit']
    if not isinstance(commit, str) or not re.fullmatch(r'[0-9a-f]{40,64}', commit):
        raise CheckError('Invalid checked fix commit')
    current, paths, required = _split_requirements(src, declaration, commit)
    if (not isinstance(checks, dict)
            or commit not in _git(src.root, 'log', '--format=%H', current.ref or 'HEAD')
            or checks.get('checked_commit') != commit or checks.get('result') != 'pass'
            or not isinstance(checks.get('commands'), list) or not checks['commands']
            or any(not isinstance(c, dict) or not isinstance(c.get('command'), str) or not c['command'].strip()
                   or type(c.get('exit_code')) is not int or c['exit_code'] != 0 for c in checks['commands'])
            or not isinstance(checks.get('files'), dict) or set(checks['files']) != paths):
        raise CheckError('Checked fix lacks passing checks and the complete authoritative affected scope')
    if not required <= {c['command'] for c in checks['commands']}:
        raise CheckError('Checked fix omitted required project/brief/document checks')
    for name, sha in checks['files'].items():
        for source in (current, Source(src.root, commit)):
            raw = _split_file_bytes(source, name)
            if (hashlib.sha256(raw).hexdigest() if raw is not None else None) != sha:
                raise CheckError('Checked fix evidence is stale')


def _split_settlements(src, declaration, child, last, findings, exhausted):
    subject = child['subject']
    path = REVIEW_ROOT + subject + '/settlements.json'
    outcomes, revisions = {}, set()
    if src.exists(path):
        data, _ = _saved_review_json(src, path)
        if (not isinstance(data, dict) or set(data) not in ({'subject', 'findings'}, {'subject', 'findings', 'revisions'})
                or data['subject'] != subject or not isinstance(data['findings'], list)
                or not isinstance(data.get('revisions', []), list)):
            raise CheckError('Invalid split finding settlements')
        for item in data['findings']:
            if not isinstance(item, dict) or not isinstance(item.get('id'), str) or item['id'] in outcomes:
                raise CheckError('Duplicate or invalid finding settlement')
            outcomes[item['id']] = item
        for item in data.get('revisions', []):
            if (not isinstance(item, dict) or item.get('id') in outcomes
                    or not isinstance(item.get('id'), str) or not item['id'].startswith('checker-')
                    or item.get('status') != 'fixed'):
                raise CheckError('Invalid checker-note revision receipt')
            hashes = {_split_review_hash(src, path) for _,path in _subject_laps(src, subject)}
            if item.get('review_sha256') not in hashes:
                raise CheckError('Checker-note fix is not bound to this child review history')
            if item['review_sha256'] != _split_review_hash(src, last):
                fields = src.frontmatter(last) or {};reviewed = fields.get('review_source') or fields.get('reviewed_head') or fields.get('reviewed')
                if (isinstance(reviewed, str) and re.fullmatch(r'[0-9a-f]{40,64}', reviewed)
                        and item.get('fix_commit') in _git(src.root, 'log', '--format=%H', reviewed)):
                    continue  # A subsequent review actually covered this revision.
            outcomes[item['id']] = item;revisions.add(item['id'])
            findings = [*findings, (item['id'], 'MINOR', 'Checker-note-only revision')]
    pending, disclosures, accepted, due = [], [], [], False
    for fid, severity, text in findings:
        item = outcomes.get(fid)
        if fid in child['owned_finding_ids'] and fid in declaration['acceptances']:
            accepted.append(fid);continue  # Original parent decision was validated under its original subject.
        if item and item.get('status') == 'accepted':
            if set(item) != {'id', 'status', 'decision'}:
                raise CheckError('Invalid accepted finding receipt')
            _review_decision(src, item['decision'], 'amc-review-finding',
                             {'subject':subject, 'id':fid, 'action':'accept'})
            accepted.append(fid);continue
        if item and item.get('status') == 'fixed':
            if set(item) != {'id', 'status', 'review_sha256', 'fix_commit', 'checks', 'decision'}:
                raise CheckError('Invalid checked fix receipt')
            # A later NOT RESOLVED reply invalidates an older checked-fix assertion.
            if item['review_sha256'] == _split_review_hash(src, last) or fid in revisions:
                _split_checked_fix(src, declaration, item);commit = item['fix_commit']
                if severity == 'BLOCKING' and exhausted:
                    _review_decision(src, item['decision'], 'amc-review-finding',
                                     {'subject':subject, 'id':fid, 'action':'apply-fix', 'fix_commit':commit})
                disclosures.append({'id':fid, 'fix_commit':commit, 'checks':item['checks'],
                                    'coverage':'not re-reviewed: lap limit reached' if exhausted else 'not re-reviewed: follow-up due'})
                if exhausted:continue
                due = True
        pending.append({'id':fid, 'severity':severity, 'text':text})
    return pending, disclosures, accepted, due


def _split_status(src, parents, members):
    result = {}
    for parent, d in parents.items():
        rows = {c['subject']:_split_child_laps(src, c['subject']) for c in d['children']}
        shared = d['parent_limit'] - d['completed_parent_laps'] - sum(map(len, rows.values()))
        if shared < 0:
            raise CheckError('Split parent shared budget exceeded')
        children = {}
        for c in d['children']:
            subject = c['subject'];laps = rows[subject];remaining = c['allocation'] - len(laps)
            if remaining < 0 or [n for n,_ in laps] != list(range(c['starting_lap'], c['starting_lap'] + len(laps))):
                raise CheckError('Split child exceeded its allocation or reset/skipped effective laps')
            findings = _open_findings_text(_saved_review_text(src, laps[-1][1]), laps[-1][1]) if laps else []
            pending, disclosed, accepted, due = _split_settlements(src, d, c, laps[-1][1], findings,
                                                                 remaining == 0 or shared == 0) if laps else ([], [], [], False)
            verdict = (src.frontmatter(laps[-1][1]) or {}).get('verdict') if laps else None
            gate = bool(laps) and not pending and not due and (verdict == 'ready' or bool(disclosed or accepted))
            children[subject] = {'laps':laps[-1][0] if laps else None, 'last_effective_lap':laps[-1][0] if laps else None,
                'completed_child_laps':len(laps), 'allocation':c['allocation'], 'child_remaining':remaining,
                'shared_parent_remaining':shared, 'verdict':verdict,
                'review_sha256':_split_review_hash(src, laps[-1][1]) if laps else None,
                'gate_complete':gate, 'follow_up_due':due, 'open_findings':pending,
                'accepted_findings':accepted, 'not_re_reviewed':disclosed, 'cross_part':c['cross_part']}
        gate = all(c['gate_complete'] for c in children.values())
        minor_only = all((c['gate_complete'] or c['open_findings']) and not c['follow_up_due'] and
                         all(f['severity']=='MINOR' for f in c['open_findings']) for c in children.values())
        old = _subject_laps(src, parent)
        history = {'laps':len(old), 'verdict':(src.frontmatter(old[-1][1]) or {}).get('verdict') if old else None}
        result[parent] = {**history, 'status':'split', 'history':history, 'shared_parent_remaining':shared,
                          'children':children, 'gate_complete':gate,
                          'aggregate_verdict':'ready' if gate else ('ready with edits' if minor_only else 'not ready'),
                          'not_re_reviewed':[dict(item, subject=s) for s,c in children.items() for item in c['not_re_reviewed']]}
        result.update(children)
    return result


def review_admission(root, subject, lap):
    """Both hosts call this before dispatch; cmd_review calls it again before recording."""
    if not isinstance(subject, str) or not SUBJECT_NAME.fullmatch(subject) or not _is_int(lap, 1):
        raise CheckError('Invalid review subject/effective lap')
    src = Source(root);parents, members = _split_declarations(src)
    if subject in parents:
        raise CheckError('Split parent cannot dispatch or record another direct review lap')
    if subject not in members:
        return {'subject':subject, 'lap':lap}
    split = members[subject];c = split['child'];status = _split_status(src, parents, members)[subject]
    if (lap != c['starting_lap'] + status['completed_child_laps']
            or status['child_remaining'] <= 0 or status['shared_parent_remaining'] <= 0):
        raise CheckError('Split review is outside its next effective lap or remaining allocation')
    previous_subject = subject if status['completed_child_laps'] else split['parent']
    previous = str((Path(root)/REVIEW_ROOT/previous_subject/f'lap-{lap-1}.md').resolve()) if lap > 1 else None
    source_revision = _split_source_revision(src, parents[split['parent']])
    return {**status, 'subject':subject, 'lap':lap, 'split':split, 'previous':previous,
            'review_scope':{'subject':subject, 'lap':lap, 'limit':c['starting_lap']+c['allocation']-1,
                            'split':{'parent':split['parent'], 'sha256':split['sha256']},
                            'source_revision':source_revision}}


def cmd_review_admit(args):
    print(json.dumps(review_admission(args.root, args.subject, args.lap)))
    return []


def _reviews(src, prefix):
    """Lap count and last verdict per review subject under docs/supporting/reviews/."""
    subjects = {}
    for path in src.list(prefix):
        m = re.fullmatch(r"docs/supporting/reviews/(.+)/lap-(\d+)\.md", path)
        if m:
            subjects.setdefault(m.group(1), []).append((int(m.group(2)), path))
    result = {}
    for subject, laps in sorted(subjects.items()):
        last = max(laps)[1]
        result[subject] = {"laps": len(laps), "verdict": (src.frontmatter(last) or {}).get("verdict")}
    parents, members = _split_declarations(src)
    split_status = _split_status(src, parents, members)
    for parent, declaration in parents.items():
        if (REVIEW_ROOT + parent).startswith(prefix):
            for subject in [parent] + [c['subject'] for c in declaration['children']]:
                result[subject] = split_status[subject]
    return result


def _risks(fields):
    if not fields:
        return None
    return {k: int(fields[k]) if str(fields.get(k, "")).isdigit() else None
            for k in ("high", "medium", "low")}


def _common_dir(root):
    """The git common dir (shared by the main checkout and its worktrees), or None."""
    result = _git_run(root, ["rev-parse", "--git-common-dir"])
    if result.returncode != 0 or not result.stdout.strip():
        return None
    path = Path(result.stdout.strip())
    return (path if path.is_absolute() else Path(root) / path).resolve()


def _run_state(common, n, slug):
    if common is None:
        return None
    try:
        data = json.loads((common / "amc-runs" / f"phase-{n}" / f"{slug}.json").read_text())
        state = data.get("state")
        return state if isinstance(state, str) else None
    except (OSError, ValueError, AttributeError):
        return None


def _phase(root, n, name, current):
    branch = f"amc/phase-{n}"
    complete = _git_ok(root, "cat-file", "-e", f"main:docs/phase-{n}/closeout.md")
    has_branch = _git_ok(root, "rev-parse", "--verify", "--quiet", f"refs/heads/{branch}")
    phase = {"n": n, "name": name, "complete": complete, "branch": has_branch,
             "plan": None, "risks": None, "closeout": False, "reviews": {}, "waves": []}
    if current == branch:
        src = Source(root)
    elif has_branch:
        src = Source(root, branch)
    elif complete:
        src = Source(root, "main")
    else:
        return phase
    base = f"docs/phase-{n}"
    plan = src.frontmatter(f"{base}/plan.md")
    phase["plan"] = None if plan is None else {"status": plan.get("status"), "summary": plan.get("summary")}
    phase["risks"] = _risks(src.frontmatter(f"{base}/risks.md"))
    phase["closeout"] = src.exists(f"{base}/closeout.md")
    reviews = _reviews(src, f"docs/supporting/reviews/phase-{n}")
    phase["reviews"] = {s: r for s, r in reviews.items() if "/wave-" not in s or r.get('status') == 'split'}
    waves = {}
    common = _common_dir(root)
    for path in src.list(base):
        m = re.fullmatch(rf"{base}/wave-(\d+)/(.+)\.md", path)
        if not m:
            continue
        fields = src.frontmatter(path) or {}
        heading = re.search(r"^# (.+)$", src.read(path), re.M)
        lap = reviews.get(f"phase-{n}/wave-{m.group(1)}/{m.group(2)}", {})
        waves.setdefault(int(m.group(1)), []).append({
            "slug": m.group(2), "title": heading.group(1) if heading else m.group(2),
            "status": fields.get("status"), "model": fields.get("model"),
            "effort": fields.get("effort"), "laps": lap.get("laps", 0),
            "verdict": lap.get("verdict"), "run": _run_state(common, n, m.group(2))})
    phase["waves"] = [{"wave": w, "briefs": waves[w]} for w in sorted(waves)]
    return phase


def _stage(status):
    """Mirror of the skills' own entry checks: which stage comes next, and its command."""
    prefix = getattr(HOST_MODULE, "COMMAND_PREFIX", "amc:")
    intake = status["intake"]
    if not intake["committed"] or intake.get("status") not in (None, "done"):
        return "intake", prefix + "intake", None
    spec = status["spec"]
    if not spec or spec.get("status") != "approved":
        return "spec", prefix + "spec", None
    # A pre-split approval/verdict cannot bypass an unfinished required partition.
    reviews = dict(status['reviews'])
    for phase in status['phases']:
        reviews.update(phase['reviews'])
    for subject, review in sorted(reviews.items()):
        if review.get('status') != 'split' or review['gate_complete']:
            continue
        if subject in ('spec', 'spec/risks'):
            return 'spec', prefix + 'spec', None
        match = re.fullmatch(r'phase-(\d+)/(plan|risks|spec-change|closeout|briefs|wave-\d+/.+)', subject)
        if match:
            phase, kind = match.groups()
            stage = 'merge' if kind == 'closeout' else ('plan' if kind in ('plan', 'risks', 'spec-change')
                                                       else ('briefs' if kind == 'briefs' else 'build'))
            return stage, prefix + stage, int(phase)
    for phase in status["phases"]:
        if phase["complete"]:
            continue
        briefs = [b for wave in phase["waves"] for b in wave["briefs"]]
        if not phase["plan"] or phase["plan"].get("status") != "approved":
            return "plan", prefix + "plan", phase["n"]
        if not briefs or any(b["status"] == "draft" for b in briefs):
            return "briefs", prefix + "briefs", phase["n"]
        if any(b["status"] != "merged" for b in briefs):
            return "build", prefix + "build", phase["n"]
        return "merge", prefix + "merge", phase["n"]
    return "done", None, None


def _strip_frontmatter(text):
    lines = text.splitlines()
    if lines and lines[0] == "---" and "---" in lines[1:]:
        lines = lines[lines.index("---", 1) + 1:]
    return "\n".join(lines).lstrip("\n")


def _proposals(root):
    path = Path(root) / "docs" / "PROPOSALS.md"
    try:
        if not path.is_file():
            return []
        body = _strip_frontmatter(path.read_text())
    except Exception:  # a malformed or unreadable file must never break status
        return []
    items = []
    for line in body.splitlines():
        if line.startswith("- "):
            text = line[2:].strip()
            parts = text.split(" — ", 2)
            if len(parts) == 3 and re.fullmatch(r"\d{4}-\d{2}-\d{2}", parts[0]):
                items.append({"date": parts[0], "idea": parts[1].strip(), "why": parts[2].strip()})
            else:
                items.append({"date": None, "idea": text, "why": ""})
        elif items and line[:1] in (" ", "\t") and line.strip():
            key = "why" if items[-1]["why"] else "idea"
            items[-1][key] = (items[-1][key] + " " + line.strip()).strip()
    return items


def _known_issues(root):
    """docs/KNOWN-ISSUES.md: `- date — issue — where — why not now — worth fixing when` (RULE-36)."""
    path = Path(root) / "docs" / "KNOWN-ISSUES.md"
    try:
        if not path.is_file():
            return []
        body = _strip_frontmatter(path.read_text())
    except Exception:  # a malformed or unreadable file must never break status
        return []
    entries = []
    for line in body.splitlines():
        if line.startswith("- "):
            entries.append(line[2:].strip())
        elif entries and line[:1] in (" ", "\t") and line.strip():
            entries[-1] = (entries[-1] + " " + line.strip()).strip()
    items = []
    for text in entries:
        parts = text.split(" — ", 4)
        if len(parts) == 5 and re.fullmatch(r"\d{4}-\d{2}-\d{2}", parts[0]):
            items.append(dict(zip(("date", "issue", "where", "why", "when"), (x.strip() for x in parts))))
        else:
            items.append({"date": None, "issue": text, "where": "", "why": "", "when": ""})
    return items


def _awaiting(root, question, docs):
    if question is None:
        if docs:
            raise CheckError("--awaiting needs --question")
        return None
    out = []
    for d in docs:
        path = Path(root) / d
        try:
            text = path.read_text()
        except OSError as e:
            raise CheckError(f"{d}: cannot read: {e.strerror}")
        out.append({"path": d, "markdown": _strip_frontmatter(text)})
    return {"question": question, "documents": out}


def project_status(root, activity=""):
    root = Path(root).resolve()
    work = Source(root)
    current = "\n".join(_git(root, "branch", "--show-current")) if _git_ok(root, "rev-parse", "--git-dir") else ""
    intake_path = "docs/supporting/intake.md"
    intake = work.read(intake_path) if work.exists(intake_path) else ""
    spec = work.frontmatter("docs/spec.md")
    committed = _git_ok(root, "cat-file", "-e", f"HEAD:{intake_path}")
    intake_status = (Source(root, "HEAD").frontmatter(intake_path) or {}).get("status") if committed else None
    names = spec.get("phases") if spec and isinstance(spec.get("phases"), list) else []
    status = {
        "project": root.name,
        "generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "activity": activity,
        "branch": current,
        "intake": {"started": bool(intake), "questions": len(re.findall(r"^## Q\d+", intake, re.M)),
                   "committed": committed, "status": intake_status},
        "spec": None if spec is None else {"status": spec.get("status"), "summary": spec.get("summary")},
        "risks": _risks(work.frontmatter("docs/risks.md")),
        "reviews": _reviews(work, "docs/supporting/reviews/spec"),
        "phases": [_phase(root, n, name, current) for n, name in enumerate(names, 1)],
    }
    status["stage"], status["next"], status["active_phase"] = _stage(status)
    status["awaiting"] = None
    status["proposals"] = _proposals(root)
    status["known_issues"] = _known_issues(root)
    hook = _hook("usage_status")
    try:
        status["usage"] = hook(root) if hook else None
    except Exception:  # reading usage must never break status
        status["usage"] = None
    return status


def compact_status(status, root):
    """A context-sized index of the current work (RULE-2, RULE-19; from the Codex edition, D20);
    the full status stays available for the progress page and audits."""
    phase = next((p for p in status["phases"] if p["n"] == status["active_phase"]), None)
    waves = phase["waves"] if phase else []
    active = next((w for w in waves if any(b["status"] != "merged" for b in w["briefs"])), None)
    briefs = [b for w in waves for b in w["briefs"]]
    out = {k: status[k] for k in ("project", "generated_at", "branch", "stage", "next", "active_phase", "spec")}
    out.update({k: status[k] for k in ("scope",) if k in status})
    out.update({"current_wave": active, "briefs_merged": sum(b["status"] == "merged" for b in briefs),
                "briefs_total": len(briefs), "known_issues": "docs/KNOWN-ISSUES.md",
                "awaiting": status.get("awaiting")})
    if (Path(root) / "docs" / "supporting" / "handoff.md").is_file():
        out["handoff"] = "docs/supporting/handoff.md"
    return out


def cmd_status(args):
    awaiting = _awaiting(args.root, args.question, args.awaiting)
    status = project_status(args.root, args.activity)
    status["awaiting"] = awaiting
    if args.compact:
        status = compact_status(status, args.root)
    text = json.dumps(status, indent=1)
    if args.out:
        Path(args.out).write_text(text + "\n")
    else:
        print(text)
    return []


def cmd_settings(args):
    print(json.dumps(load_settings(args.root, raw=args.raw), indent=1))
    return []


class Reported(Exception):
    """The command already printed its own failure line; main() just exits 1."""


def cmd_approve(args):
    root = Path(args.root)
    paths = [(Path(d) if Path(d).is_absolute() else root / d).resolve() for d in args.docs]
    texts = []
    for path in paths:
        try:
            with open(path, newline="") as f:
                text = f.read()
        except OSError as e:
            raise CheckError(f"{path}: cannot read: {e.strerror}")
        fields = parse_frontmatter_text(text, path)
        if fields.get("type") not in STATUS:
            texts.append(None)  # no status to approve: staged and committed unchanged
            continue
        if fields.get("status") != "draft":
            state = "already approved" if fields.get("status") == "approved" else \
                f"status is {fields.get('status')!r}, not draft"
            raise CheckError(f"{path}: {state}")
        texts.append(text)
    if all(t is None for t in texts):
        raise CheckError(f"nothing to approve: none of the documents has a type with a status "
                         f"(expected one of {sorted(STATUS)})")
    body = args.body
    if args.body_file:
        try:
            body = Path(args.body_file).read_text()
        except OSError as e:
            raise CheckError(f"{args.body_file}: cannot read: {e.strerror}")
    for path, text in zip(paths, texts):
        if text is None:
            continue
        lines = text.splitlines(keepends=True)
        end = next(i for i in range(1, len(lines)) if lines[i].rstrip("\r\n") == "---")
        i = next(i for i in range(1, end) if re.match(r"status:", lines[i]))
        ending = lines[i][len(lines[i].rstrip("\r\n")):]
        lines[i] = "status: approved" + ending
        with open(path, "w", newline="") as f:
            f.write("".join(lines))
    _git(root, "add", "--", *[str(p) for p in paths])
    message = ["-m", args.message] + (["-m", body.strip()] if body and body.strip() else [])
    _git(root, "commit", "-q", *message)
    sha = _git(root, "rev-parse", "--short", "HEAD")[0]
    subject = _git(root, "log", "-1", "--format=%s")[0]
    print(f"ok {sha} {subject}")
    return []


RUN_STATE = re.compile(r"building|gate|lap-[1-9]\d*|fixing|merged")


def _now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def _require_common(root):
    common = _common_dir(root)
    if common is None:
        raise CheckError(f"{root}: not inside a git repository")
    return common


def cmd_mark(args):
    if not RUN_STATE.fullmatch(args.state):
        raise CheckError(f"state must be building, gate, lap-K (K >= 1), fixing or merged, got {args.state!r}")
    if args.phase < 1 or not re.fullmatch(r"[A-Za-z0-9._-]+", args.slug) or args.slug.startswith("."):
        raise CheckError(f"bad phase or slug: {args.phase} {args.slug!r}")
    folder = _require_common(args.root) / "amc-runs" / f"phase-{args.phase}"
    folder.mkdir(parents=True, exist_ok=True)
    data = {"phase": args.phase, "slug": args.slug, "state": args.state, "time": _now()}
    fd, tmp = tempfile.mkstemp(dir=folder, prefix=f".{args.slug}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w") as f:
            f.write(json.dumps(data) + "\n")
        os.replace(tmp, folder / f"{args.slug}.json")
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise
    print("ok")
    return []


STAGE_NAMES = ("intake", "spec", "plan", "briefs", "build", "merge")


def cmd_stage(args):
    if args.name not in STAGE_NAMES:
        raise CheckError(f"stage must be one of {list(STAGE_NAMES)}, got {args.name!r}")
    needs_phase = args.name not in ("intake", "spec")
    if needs_phase and args.phase is None:
        raise CheckError(f"stage {args.name} needs --phase N")
    if not needs_phase and args.phase is not None:
        raise CheckError(f"stage {args.name} takes no --phase")
    if args.phase is not None and args.phase < 1:
        raise CheckError("--phase must be a whole number >= 1")
    print(f"stage {args.name}" + (f" phase {args.phase}" if needs_phase else ""))
    return []


def cmd_lock(args):
    path = _require_common(args.root) / "amc-run.lock"
    if args.action == "take":
        if not args.what:
            raise CheckError("lock take needs --what TEXT")
        try:
            fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            print(f"held {path.read_text().strip()}")
            raise Reported
        with os.fdopen(fd, "w") as f:
            f.write(json.dumps({"time": _now(), "what": args.what}) + "\n")
        print("ok")
    elif args.action == "release":
        path.unlink(missing_ok=True)
        print("ok")
    else:
        print(path.read_text().strip() if path.exists() else "free")
    return []


def main(argv=None):
    pre = argparse.ArgumentParser(add_help=False)
    pre.add_argument("--host")
    known, _ = pre.parse_known_args(argv)
    if known.host:
        try:
            set_host(known.host)
        except CheckError as e:
            print(f"FAIL {e}")
            return 1
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--host", help="the edition's plugin root (before the command)")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("frontmatter")
    p.add_argument("files", nargs="+")
    p.add_argument("--root", default=".", help="project root holding amc.json")
    p = sub.add_parser("caps")
    p.add_argument("docs_dir", nargs="?", default="docs")
    p.add_argument("--root", default=".")
    p = sub.add_parser("diff")
    p.add_argument("brief")
    p.add_argument("--base", required=True)
    p.add_argument("--head", default="HEAD")
    p.add_argument("--repo", default=".")
    p = sub.add_parser("snapshot")
    p.add_argument("--out", required=True)
    p.add_argument("--root", default=".")
    p = sub.add_parser("stray")
    p.add_argument("--since", required=True, help="a file `snapshot` wrote")
    p.add_argument("--allow", nargs="*", default=[], metavar="PATH",
                   help="paths the task may change; a `dir/` entry covers everything under it")
    p.add_argument("--root", default=".")
    p = sub.add_parser("review")
    p.add_argument("reply")
    p.add_argument("--prompt", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--summary", required=True)
    p.add_argument("--lap", required=True, type=int)
    p.add_argument("--phase", type=int)
    p.add_argument("--previous", help="the previous lap file (required from lap 2)")
    p.add_argument("--meta", required=True,
                   help="the lap's metadata JSON: provider, model, effort, session_id (RULE-31)")
    p.add_argument("--reviewer", choices=REVIEWERS, help="checked against the metadata's provider")
    p.add_argument("--reviewer-session", help="checked against the metadata's session_id")
    p.add_argument("--codex-session", help="the same check, as earlier releases spelled it")
    p.add_argument("--reviewed", help="the commit reviewed")
    p = sub.add_parser('review-admit')
    p.add_argument('--subject', required=True)
    p.add_argument('--lap', required=True, type=int)
    p.add_argument('--root', default='.')
    p = sub.add_parser("status")
    p.add_argument("--root", default=".")
    p.add_argument("--activity", default="", help="what is happening now, in a few words")
    p.add_argument("--question", help="the question the user is being asked; shown with --awaiting documents")
    p.add_argument("--awaiting", action="append", default=[], metavar="PATH",
                   help="a document the question is about (repeatable; needs --question)")
    p.add_argument("--out", help="write the JSON here instead of printing it")
    p.add_argument("--compact", action="store_true", help="the current stage, wave and record paths only")
    p = sub.add_parser("settings")
    p.add_argument("--root", default=".")
    p.add_argument("--raw", action="store_true",
                   help="the defaults and amc.json only, without the host's effective_settings hook")
    p = sub.add_parser("approve")
    p.add_argument("docs", nargs="+", metavar="DOC")
    p.add_argument("--message", required=True)
    g = p.add_mutually_exclusive_group()
    g.add_argument("--body", help="text for the commit body, after the subject")
    g.add_argument("--body-file", help="a file whose text is the commit body")
    p.add_argument("--root", default=".")
    p = sub.add_parser("stage")
    p.add_argument("name")
    p.add_argument("--phase", type=int)
    p = sub.add_parser("mark")
    p.add_argument("phase", type=int)
    p.add_argument("slug")
    p.add_argument("state")
    p.add_argument("--root", default=".")
    p = sub.add_parser("temp")
    p.add_argument("--label", required=True)
    p.add_argument("--root", default=".")
    p = sub.add_parser("decision")
    p.add_argument("--body-file", required=True)
    p.add_argument("--label", required=True)
    p.add_argument("--root", default=".")
    p = sub.add_parser("issues")
    p.add_argument("--base", default="main")
    p.add_argument("--root", default=".")
    p = sub.add_parser("lock")
    p.add_argument("action", choices=["take", "release", "show"])
    p.add_argument("--what")
    p.add_argument("--root", default=".")
    host_commands = _hook("register")(sub) if _hook("register") else {}
    args = parser.parse_args(argv)
    commands = {"frontmatter": cmd_frontmatter, "caps": cmd_caps, "diff": cmd_diff,
                "review": cmd_review, "review-admit": cmd_review_admit, "status": cmd_status, "settings": cmd_settings,
                "approve": cmd_approve, "stage": cmd_stage, "mark": cmd_mark, "lock": cmd_lock,
                "snapshot": cmd_snapshot, "stray": cmd_stray, "temp": cmd_temp,
                "decision": cmd_decision, "issues": cmd_issues, **host_commands}
    try:
        problems = commands[args.command](args)
    except CheckError as e:
        problems = [str(e)]
    except Reported:
        return 1
    for problem in problems:
        print(f"FAIL {problem}")
    if not problems and args.command in ("frontmatter", "caps", "diff", "snapshot", "stray", "issues"):
        print("ok")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())


FILE claude/scripts/amc_host.py
#!/usr/bin/env python3
"""The Claude Code host's part of AMC's checks (RULE-21, RULE-32). Python standard library only.

Loaded by `common/scripts/amc_check.py --host <this plugin root>`, which sets `core` (a live view
of the common script) before this module runs. It supplies the host hooks the common script
looks for:

  COMMAND_PREFIX                        the commands' prefix in `status` (`next`): /amc:
  register(sub)                         this host's own subcommands:
    usage [--from T] [--to T] [--json]    Claude and Codex token use of one run, by stage, role,
                                          model and lap (RULE-32)
    budget --role R --count N | --codex-laps N
                                          the usage gate: ok, unknown ..., or stop: ... (exit 1)
                                          (RULE-32)
    codex-meta --session ID --out FILE    a Codex review lap's metadata for `review --meta`: the
                                          provider, session, and the model and effort Codex's
                                          session file records (RULE-3, RULE-31)
  usage_status(root)                    the usage block of `status` (RULE-28, RULE-32)

It has no `effective_settings` or `git` hook: the common defaults apply.
"""
import argparse
import datetime
import json
import os
import re
import subprocess
from pathlib import Path

# Set by amc_check.set_host before this module runs.
CheckError = core.CheckError  # noqa: F821
Reported = core.Reported  # noqa: F821
_is_num = core._is_num  # noqa: F821
_require_common = core._require_common  # noqa: F821
load_settings = core.load_settings  # noqa: F821
parse_frontmatter = core.parse_frontmatter  # noqa: F821

COMMAND_PREFIX = "/amc:"


# ---- usage and budget (RULE-32) ----

STAGE_DESCRIPTION = re.compile(r"amc (intake|spec|plan|briefs|build|merge)( phase \d+)?")
BUDGET_ROLES = ("design_writer", "writer", "checker", "scout", "builder")
WINDOWS = ("claude_five_hour", "claude_weekly", "codex_weekly")
SNAPSHOT_MAX_AGE = 600  # seconds: a status-line snapshot older than this is not trusted
WEEK_MINUTES = 10080
TOKEN_KINDS = ("input", "cache_write", "cache_read", "output")


def _usage_paths(args=None):
    """Where usage data lives. Tests point these at temp dirs (options, or AMC_* variables)."""
    def pick(name, env, default):
        value = getattr(args, name, None) if args is not None else None
        return Path(value or os.environ.get(env) or default).expanduser()
    return {"claude_projects": pick("claude_projects", "AMC_CLAUDE_PROJECTS", "~/.claude/projects"),
            "codex_sessions": pick("codex_sessions", "AMC_CODEX_SESSIONS", "~/.codex/sessions"),
            "claude_usage": pick("claude_usage", "AMC_CLAUDE_USAGE", "~/.claude/amc-usage.json")}


def _parse_time(text):
    """ISO 8601 to an aware datetime; a time without a zone is local time."""
    try:
        t = datetime.datetime.fromisoformat(str(text).strip().replace("Z", "+00:00"))
    except ValueError:
        raise CheckError(f"not an ISO 8601 time: {text!r}")
    return t.astimezone() if t.tzinfo is None else t


def _epoch(value):
    """Epoch seconds from epoch seconds or an ISO string; None when unreadable."""
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        try:
            return float(value)
        except ValueError:
            try:
                return _parse_time(value).timestamp()
            except CheckError:
                return None
    return None


def _iso(epoch):
    return datetime.datetime.fromtimestamp(epoch, datetime.timezone.utc).isoformat(timespec="seconds")


def _json_lines(path):
    try:
        with open(path, errors="replace") as f:
            for line in f:
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                if isinstance(d, dict):
                    yield d
    except OSError:
        return


def _line_time(d):
    try:
        return _parse_time(d["timestamp"])
    except (KeyError, CheckError, TypeError):
        return None


def claude_slug(root):
    return re.sub(r"[^A-Za-z0-9-]", "-", str(Path(root).resolve()))


# A call of this script in one Bash command: its path (quoted or not), optionally followed by
# `--host <path>` (from the vendor split on), or a shell variable that holds it in the same command
# (`C="python3 …/amc_check.py"; $C stage build --phase 1`, run 3). Only commands that name
# amc_check.py are read, so a variable from elsewhere never matches.
CHECK_CALL = (r"(?:amc_check\.py[\"']?(?:\s+--host(?:\s+|=)(?:\"[^\"]*\"|'[^']*'|[^\s;&|]+))?"
              r"|\$\{?[A-Za-z_]\w*\}?)\s+")
STAGE_CALL = re.compile(CHECK_CALL + r"stage (intake|spec|plan|briefs|build|merge)(?: --phase (\d+))?\b")
LOCK_TAKE = re.compile(CHECK_CALL + r"lock take\b")


def _session_stage(d, current):
    """The stage a main transcript is in after line `d`: moved by a Bash call of `amc_check.py
    stage ...` and reset by `amc_check.py lock take`; `lock release` leaves it (finishing turns)."""
    m = d.get("message")
    content = m.get("content") if d.get("type") == "assistant" and isinstance(m, dict) else None
    if not isinstance(content, list):
        return current
    for block in content:
        if not (isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") == "Bash"
                and isinstance(block.get("input"), dict)):
            continue
        command = block["input"].get("command")
        if not isinstance(command, str) or "amc_check.py" not in command:
            continue
        events = [(x.start(), "session") for x in LOCK_TAKE.finditer(command)]
        for x in STAGE_CALL.finditer(command):
            name, phase = x.group(1), x.group(2)
            events.append((x.start(), name if phase is None or name in ("intake", "spec")
                           else f"{name} phase {phase}"))
        for _, stage in sorted(events):
            current = stage
    return current


def claude_transcripts(projects, root):
    """The project's Claude transcripts in usage's file order (each main one, then its subagents),
    as dicts: path, session (the main file's stem), agent (id or None), role, and stage (a
    subagent's, from its description and parent chain; "session" for a main transcript)."""
    folder = Path(projects) / claude_slug(root)
    files = []  # (path, session, agent id or None)
    for main in sorted(folder.glob("*.jsonl")):
        files.append((main, main.stem, None))
        for sub in sorted((folder / main.stem / "subagents").glob("agent-*.jsonl")):
            files.append((sub, main.stem, sub.stem[len("agent-"):]))
    metas = {}
    for path, _, agent in files:
        if agent:
            try:
                meta = json.loads(path.with_name(f"agent-{agent}.meta.json").read_text())
            except (OSError, ValueError):
                meta = {}
            metas[(path.parent, agent)] = meta if isinstance(meta, dict) else {}

    def stage_of(folder_, agent):
        seen = set()
        while agent and agent not in seen:
            seen.add(agent)
            meta = metas.get((folder_, agent), {})
            m = STAGE_DESCRIPTION.fullmatch(str(meta.get("description", "")))
            if m:
                return m.group(0)[len("amc "):]
            agent = meta.get("parentAgentId")
        return "session"

    found = []
    for path, session, agent in files:
        if agent:
            agent_type = str(metas[(path.parent, agent)].get("agentType") or "?")
            role = agent_type[len("amc:amc-"):] if agent_type.startswith("amc:amc-") else agent_type
            stage = stage_of(path.parent, agent)
        else:
            role, stage = "session", "session"
        found.append({"path": path, "session": session, "agent": agent, "role": role, "stage": stage})
    return found


def read_claude_messages(projects, root):
    """Every assistant message of the project's sessions and their subagents, deduplicated by
    message id, as dicts: time, stage, role, model, and the four token counts."""
    messages, seen_ids = [], set()
    for tr in claude_transcripts(projects, root):
        agent, role, stage = tr["agent"], tr["role"], tr["stage"]
        current = "session"  # main transcripts: moved by the stage and lock markers in Bash calls
        for d in _json_lines(tr["path"]):
            m = d.get("message")
            if not agent:
                current = _session_stage(d, current)
                stage = current
            if d.get("type") != "assistant" or not isinstance(m, dict) or not isinstance(m.get("usage"), dict):
                continue
            if m.get("model") == "<synthetic>":
                continue
            key = m.get("id") or d.get("uuid")
            t = _line_time(d)
            if key is None or key in seen_ids or t is None:
                continue
            seen_ids.add(key)
            u = m["usage"]
            messages.append({"time": t, "stage": stage, "role": role, "model": m.get("model") or "?",
                             "input": u.get("input_tokens") or 0,
                             "cache_write": u.get("cache_creation_input_tokens") or 0,
                             "cache_read": u.get("cache_read_input_tokens") or 0,
                             "output": u.get("output_tokens") or 0})
    return messages


def _weekly_limit(rate_limits):
    if isinstance(rate_limits, dict):
        for key in ("primary", "secondary"):
            w = rate_limits.get(key)
            if isinstance(w, dict) and w.get("window_minutes") == WEEK_MINUTES \
                    and isinstance(w.get("used_percent"), (int, float)) and _epoch(w.get("resets_at")):
                return {"pct": w["used_percent"], "resets_at": _epoch(w["resets_at"])}
    return None


def _read_codex(path):
    """One Codex session file: id, cwd, start, token totals and its last weekly rate limit."""
    s = {"id": None, "cwd": None, "start": None, "total": None, "limit": None, "limit_time": None}
    for d in _json_lines(path):
        p = d.get("payload") if isinstance(d.get("payload"), dict) else {}
        if d.get("type") == "session_meta" and s["start"] is None:
            s["id"], s["cwd"], s["start"] = p.get("id"), p.get("cwd"), _line_time(d)
        elif p.get("type") == "token_count":
            info = p.get("info")
            if isinstance(info, dict) and isinstance(info.get("total_token_usage"), dict):
                s["total"] = info["total_token_usage"]
            limit = _weekly_limit(p.get("rate_limits"))
            if limit:
                s["limit"], s["limit_time"] = limit, _line_time(d)
    if not s["id"]:
        m = re.search(r"([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$", Path(path).stem)
        s["id"] = m.group(1) if m else Path(path).stem
    return s


def _codex_files(sessions):
    return sorted(Path(sessions).rglob("rollout-*.jsonl"))


def _codex_first_meta(path):
    for d in _json_lines(path):
        if d.get("type") == "session_meta":
            p = d.get("payload") if isinstance(d.get("payload"), dict) else {}
            return p.get("cwd"), _line_time(d)
    return None, None


def select_codex_sessions(sessions, root, frm, to):
    """The file paths of this project's Codex sessions (cwd under the root) that started inside the window."""
    root = Path(root).resolve()
    found = []
    for path in _codex_files(sessions):
        cwd, start = _codex_first_meta(path)
        if not cwd or start is None:
            continue
        try:
            Path(cwd).resolve().relative_to(root)
        except ValueError:
            continue
        if (frm and start < frm) or (to and start > to):
            continue
        found.append(path)
    return found


def read_codex_sessions(sessions, root, frm, to):
    """This project's Codex sessions (cwd under the root) that started inside the window."""
    return [_read_codex(path) for path in select_codex_sessions(sessions, root, frm, to)]


def latest_codex_weekly(sessions, scan=20):
    """The newest weekly rate limit in any Codex session, account-wide: {pct, resets_at} or None."""
    best = None
    for path in reversed(_codex_files(sessions)[-scan:]):
        s = _read_codex(path)
        if s["limit"] and s["limit_time"] and (best is None or s["limit_time"] > best[0]):
            best = (s["limit_time"], s["limit"])
    return best[1] if best else None


def _lap_sessions(root):
    """{codex session id: (subject, lap)} from the lap files' frontmatter."""
    base = Path(root) / "docs" / "supporting" / "reviews"
    found = {}
    for path in sorted(base.rglob("lap-*.md")) if base.is_dir() else []:
        m = re.fullmatch(r"lap-(\d+)\.md", path.name)
        try:
            fields = parse_frontmatter(path)
        except (CheckError, OSError, UnicodeDecodeError):
            continue
        if m and fields.get("codex_session"):
            found[fields["codex_session"]] = (path.parent.relative_to(base).as_posix(), int(m.group(1)))
    return found


def _main_root_time(root):
    result = subprocess.run(["git", "-C", str(root), "log", "main", "--max-parents=0", "--format=%ct"],
                            capture_output=True, text=True)
    times = [int(x) for x in result.stdout.split() if x.isdigit()] if result.returncode == 0 else []
    return datetime.datetime.fromtimestamp(min(times), datetime.timezone.utc) if times else None


def usage_report(root, paths, frm=None, to=None, now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    frm = frm if frm is not None else _main_root_time(root)
    to = to if to is not None else now
    groups = {}
    for m in read_claude_messages(paths["claude_projects"], root):
        if (frm and m["time"] < frm) or m["time"] > to:
            continue
        g = groups.setdefault((m["stage"], m["role"], m["model"]),
                              {"stage": m["stage"], "role": m["role"], "model": m["model"], "calls": 0,
                               **{k: 0 for k in TOKEN_KINDS}})
        g["calls"] += 1
        for k in TOKEN_KINDS:
            g[k] += m[k]
    rows = [groups[k] for k in sorted(groups)]
    for r in rows:
        r["total"] = sum(r[k] for k in TOKEN_KINDS)
    laps_by_session = _lap_sessions(root)
    laps, unattributed = [], []
    for s in read_codex_sessions(paths["codex_sessions"], root, frm, to):
        t = s["total"] or {}
        entry = {"session": s["id"], "start": s["start"].isoformat(timespec="seconds"),
                 "input": t.get("input_tokens", 0), "cached": t.get("cached_input_tokens", 0),
                 "output": t.get("output_tokens", 0), "total": t.get("total_tokens", 0)}
        if s["id"] in laps_by_session:
            entry["subject"], entry["lap"] = laps_by_session[s["id"]]
            laps.append(entry)
        else:
            unattributed.append(entry)
    laps.sort(key=lambda e: (e["subject"], e["lap"]))
    weekly = latest_codex_weekly(paths["codex_sessions"])
    return {"window": {"from": frm.isoformat(timespec="seconds") if frm else None,
                       "to": to.isoformat(timespec="seconds")},
            "claude": rows, "codex": {"laps": laps, "unattributed": unattributed},
            "codex_weekly": None if not weekly else {"pct": weekly["pct"], "resets_at": _iso(weekly["resets_at"])}}


def format_usage(report):
    w = report["window"]
    out = [f"window: {w['from'] or 'the beginning'} to {w['to']}", ""]
    cols = ("calls",) + TOKEN_KINDS + ("total",)
    head = f"{'stage':<16}{'role':<10}{'model':<24}" + "".join(f"{c:>14}" for c in cols)
    out.append(head)
    line = lambda a, b, c, r: a.ljust(16) + b.ljust(10) + c.ljust(24) + "".join(f"{r[k]:>14,}" for k in cols)
    for r in report["claude"]:
        out.append(line(r["stage"], r["role"], r["model"], r))
    sums = {}
    for r in report["claude"]:
        s = sums.setdefault(r["role"], dict.fromkeys(cols, 0))
        for k in cols:
            s[k] += r[k]
    out.append("")
    for role in sorted(sums):
        out.append(line("total", role, "", sums[role]))
    out.append(line("TOTAL", "", "", {k: sum(s[k] for s in sums.values()) for k in cols}))
    out += ["", "codex laps (subject, lap, session, input, cached, output, total):"]
    for e in report["codex"]["laps"]:
        out.append(f"  {e['subject']}  lap-{e['lap']}  {e['session']}  {e['input']:,}  {e['cached']:,}  "
                   f"{e['output']:,}  {e['total']:,}")
    if not report["codex"]["laps"]:
        out.append("  none")
    out.append("codex unattributed (session, start, total):")
    for e in report["codex"]["unattributed"]:
        out.append(f"  {e['session']}  {e['start']}  {e['total']:,}")
    if not report["codex"]["unattributed"]:
        out.append("  none")
    cw = report["codex_weekly"]
    out += ["", "codex weekly: " + (f"{cw['pct']:g}% resets {cw['resets_at']}" if cw else "unknown")]
    return "\n".join(out)


def cmd_usage(args):
    frm = _parse_time(args.from_) if args.from_ else None
    to = _parse_time(args.to) if args.to else None
    report = usage_report(Path(args.root).resolve(), _usage_paths(args), frm, to)
    print(json.dumps(report, indent=1) if args.json else format_usage(report))
    return []


def read_windows(paths, now):
    """{window: ({pct, resets_at (epoch)}, None) or (None, why)} for the three windows."""
    result = {}
    snap, why = None, "no status-line snapshot"
    try:
        snap = json.loads(Path(paths["claude_usage"]).read_text())
        if not isinstance(snap, dict):
            snap, why = None, "snapshot is not an object"
    except (OSError, ValueError):
        snap = None
    taken = _epoch(snap.get("time")) if snap is not None else None
    limits = snap.get("rate_limits") if isinstance(snap, dict) else None
    for name, key in (("claude_five_hour", "five_hour"), ("claude_weekly", "seven_day")):
        w = limits.get(key) if isinstance(limits, dict) else None
        pct = w.get("used_percentage") if isinstance(w, dict) else None
        reset = _epoch(w.get("resets_at")) if isinstance(w, dict) else None
        # each window ages on its own `observed`; old snapshots only have the snapshot's `time`
        seen = _epoch(w.get("observed")) if isinstance(w, dict) else None
        seen = taken if seen is None else seen
        if snap is None:
            result[name] = (None, why)
        elif not _is_num(pct) or reset is None:
            result[name] = (None, "window absent from the snapshot")
        elif seen is None:
            result[name] = (None, "window has no observation time")
        elif now.timestamp() - seen >= SNAPSHOT_MAX_AGE:
            result[name] = (None, "window reading is stale")
        elif reset <= now.timestamp():
            result[name] = (None, "snapshot expired: the window has reset")
        else:
            result[name] = ({"pct": pct, "resets_at": reset}, None)
    cw = latest_codex_weekly(paths["codex_sessions"])
    if cw is None:
        result["codex_weekly"] = (None, "no Codex rate limits")
    elif cw["resets_at"] <= now.timestamp():
        result["codex_weekly"] = (None, "Codex snapshot expired: the window has reset")
    else:
        result["codex_weekly"] = (cw, None)
    return result


def _read_log(path):
    return [d for d in _json_lines(path) if isinstance(d.get("readings"), dict)] if path.exists() else []


def _estimate(records, kind, role, window, default):
    """Ratio of sums: all the % change over this kind and role's earlier admitted batches, divided
    by all their spawns or laps. A pair crossing a reset, or going down, is ignored."""
    change = spawns = 0
    for r, nxt in zip(records, records[1:]):
        if r.get("kind") != kind or r.get("role") != role or not r.get("admitted"):
            continue
        a, b = r["readings"].get(window), nxt["readings"].get(window)
        if not (isinstance(a, dict) and isinstance(b, dict)):
            continue
        if not (_is_num(a.get("pct")) and _is_num(b.get("pct")) and _is_num(r.get("count"))):
            continue
        if _epoch(a.get("resets_at")) != _epoch(b.get("resets_at")) or b["pct"] < a["pct"]:
            continue
        change += b["pct"] - a["pct"]
        spawns += r["count"]
    return change / spawns if spawns else default


def cmd_budget(args):
    codex = args.codex_laps is not None
    if codex == (args.role is not None or args.count is not None):
        raise CheckError("budget takes either --role R --count N or --codex-laps N")
    if codex:
        kind, role, count = "codex", "codex", args.codex_laps
    else:
        if args.role not in BUDGET_ROLES or args.count is None:
            raise CheckError(f"--role must be one of {list(BUDGET_ROLES)} and needs --count")
        kind, role, count = "claude", args.role, args.count
    if count < 1:
        raise CheckError("the count must be at least 1")
    root = Path(args.root).resolve()
    usage = load_settings(root)["usage"]
    now = _parse_time(args.now) if args.now else datetime.datetime.now(datetime.timezone.utc)
    readings = read_windows(_usage_paths(args), now)
    checked = ("codex_weekly",) if codex else ("claude_five_hour", "claude_weekly")
    maxima = {"claude_five_hour": usage["claude_five_hour_max"], "claude_weekly": usage["claude_weekly_max"],
              "codex_weekly": usage["codex_weekly_max"]}
    default = usage["default_lap_pct"] if codex else usage["default_spawn_pct"]
    common = _require_common(root)
    log = common / "amc-usage-log.jsonl"
    records = _read_log(log)
    reserve = usage["save_reserve_pct"]
    failed, unknown = None, []
    for window in checked:
        reading, why = readings[window]
        if reading is None:
            unknown.append(f"{window} ({why})")
            continue
        est = _estimate(records, kind, role, window, default)
        if reading["pct"] + est * count + reserve >= maxima[window] and failed is None:
            failed = (window, reading, est)
    record = {"time": now.isoformat(timespec="seconds"), "kind": kind, "role": role, "count": count,
              "admitted": failed is None,
              "readings": {w: {"pct": r["pct"], "resets_at": _iso(r["resets_at"])}
                           for w, (r, _) in readings.items() if r is not None}}
    with open(log, "a") as f:
        f.write(json.dumps(record) + "\n")
    if failed:
        window, reading, est = failed
        print(f"stop: {window} {reading['pct']:g}% resets {_iso(reading['resets_at'])} "
              f"(needs {est * count:g}% + reserve {reserve:g}%, max {maxima[window]:g}%)")
        raise Reported
    print("ok" if not unknown else "unknown: " + "; ".join(unknown))
    return []


def usage_status(root, paths=None):
    paths = paths or _usage_paths()
    now = datetime.datetime.now(datetime.timezone.utc)
    windows = {w: (None if r is None else {"pct": r["pct"], "resets_at": _iso(r["resets_at"])})
               for w, (r, _) in read_windows(paths, now).items()}
    report = usage_report(root, paths, now=now)
    return {"windows": windows,
            "tokens": [{k: r[k] for k in ("stage", "role", "model") + TOKEN_KINDS} for r in report["claude"]],
            "codex": {"laps": [{k: e[k] for k in ("subject", "lap", "session", "total")}
                               for e in report["codex"]["laps"]],
                      "unattributed": sum(e["total"] for e in report["codex"]["unattributed"])}}


def codex_lap_meta(sessions, session_id):
    """The model and effort a Codex lap actually ran with, from its session file: the first
    `turn_context` records them (checked 2026-11-06, Codex CLI 0.166.0). Never guessed."""
    if not re.fullmatch(r"[0-9a-f-]{8,}", session_id or ""):
        raise CheckError(f"--session must be a Codex thread id, got {session_id!r}")
    files = sorted(Path(sessions).rglob(f"rollout-*-{session_id}.jsonl"))
    if not files:
        raise CheckError(f"no Codex session file for {session_id} under {sessions}")
    meta = {"provider": "codex", "session_id": session_id}
    for d in _json_lines(files[-1]):
        payload = d.get("payload") if isinstance(d.get("payload"), dict) else {}
        if d.get("type") == "session_meta" and isinstance(payload.get("cli_version"), str):
            meta.setdefault("cli_version", payload["cli_version"])
        if d.get("type") == "turn_context":
            for key in ("model", "effort"):
                if isinstance(payload.get(key), str) and payload[key]:
                    meta.setdefault(key, payload[key])
        if "model" in meta and "effort" in meta and "cli_version" in meta:
            break
    missing = [k for k in ("model", "effort") if k not in meta]
    if missing:
        raise CheckError(f"{files[-1]}: the session file records no {' or '.join(missing)}")
    return meta


def cmd_codex_meta(args):
    meta = codex_lap_meta(_usage_paths(args)["codex_sessions"], args.session)
    Path(args.out).write_text(json.dumps(meta, indent=1) + "\n")
    print(args.out)
    return []


def register(sub):
    """This host's subcommands, added to the common script's parser; returns name -> function."""
    p = sub.add_parser("usage")
    p.add_argument("--root", default=".")
    p.add_argument("--from", dest="from_", help="ISO 8601; default: main's root commit")
    p.add_argument("--to", help="ISO 8601; default: now")
    p.add_argument("--json", action="store_true")
    p.add_argument("--claude-projects", help=argparse.SUPPRESS)
    p.add_argument("--codex-sessions", help=argparse.SUPPRESS)
    p = sub.add_parser("budget")
    p.add_argument("--root", default=".")
    p.add_argument("--role")
    p.add_argument("--count", type=int)
    p.add_argument("--codex-laps", type=int)
    p.add_argument("--claude-projects", help=argparse.SUPPRESS)
    p.add_argument("--codex-sessions", help=argparse.SUPPRESS)
    p.add_argument("--claude-usage", help=argparse.SUPPRESS)
    p.add_argument("--now", help=argparse.SUPPRESS)
    p = sub.add_parser("codex-meta")
    p.add_argument("--session", required=True, help="the lap's Codex thread id")
    p.add_argument("--out", required=True)
    p.add_argument("--codex-sessions", help=argparse.SUPPRESS)
    return {"usage": cmd_usage, "budget": cmd_budget, "codex-meta": cmd_codex_meta}


FILE claude/tests/test_usage.py
"""Tests for the Claude host module, claude/scripts/amc_host.py: usage and the usage gate
(RULE-32), and status's usage block (RULE-28). Standard library only.

Run: python3 -m unittest discover -s claude/tests
"""
import contextlib
import importlib.util
import io
import json
import os
import subprocess
import tempfile
import unittest
from unittest import mock
from pathlib import Path

CLAUDE = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("amc_check", CLAUDE.parent / "common" / "scripts" / "amc_check.py")
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)
amc = core.set_host(CLAUDE)  # the host module: usage, budget and the transcript readers


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = core.main(["--host", str(CLAUDE)] + [str(a) for a in argv])
    return code, out.getvalue()


class TempDir(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        # usage paths never reach the real home (status reads them without options)
        self._env = mock.patch.dict(os.environ, {
            "AMC_CLAUDE_PROJECTS": str(self.dir / ".empty-claude"),
            "AMC_CODEX_SESSIONS": str(self.dir / ".empty-codex"),
            "AMC_CLAUDE_USAGE": str(self.dir / ".empty-claude-usage.json")})
        self._env.start()

    def tearDown(self):
        self._env.stop()
        self._tmp.cleanup()

    def write(self, name, text):
        path = self.dir / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path


class GitRepo(TempDir):
    def setUp(self):
        super().setUp()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "t")
        self.git("config", "user.email", "t@t")
        self.git("config", "commit.gpgsign", "false")
        self.write("README.md", "x\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "base")

    def git(self, *argv, cwd=None):
        r = subprocess.run(["git", "-C", cwd or self.dir, *argv], check=True, capture_output=True, text=True)
        return r.stdout.strip()


class StatusUsage(TempDir):
    def test_status_has_usage(self):
        subprocess.run(["git", "-C", self.dir, "init", "-q", "-b", "main"], check=True, capture_output=True)
        status = core.project_status(self.dir, "testing")
        usage = status["usage"]
        self.assertEqual(usage["windows"], {"claude_five_hour": None, "claude_weekly": None,
                                            "codex_weekly": None})
        self.assertEqual((usage["tokens"], usage["codex"]), ([], {"laps": [], "unattributed": 0}))
        self.assertEqual(status["next"], "/amc:intake")


NOW = "2026-11-02T12:00:00+00:00"
RESET = "2026-11-02T15:00:00+00:00"
NEXT_WEEK = "2026-11-09T03:00:00+00:00"


class UsageFixture(GitRepo):
    """A fake ~/.claude and ~/.codex in the temp dir, and a project root inside it."""

    def setUp(self):
        super().setUp()
        self.root = self.dir / "proj"
        self.root.mkdir()
        subprocess.run(["git", "init", "-q", "-b", "main", self.root], check=True)
        self.git("config", "user.name", "t", cwd=self.root)
        self.git("config", "user.email", "t@t", cwd=self.root)
        self.git("config", "commit.gpgsign", "false", cwd=self.root)
        (self.root / "a").write_text("x")
        self.git("add", "-A", cwd=self.root)
        self.git("-c", "commit.gpgsign=false", "commit", "-q", "-m", "root", cwd=self.root)
        self.claude = self.dir / "claude"
        self.codex = self.dir / "codex"
        self.snap = self.dir / "snap.json"
        self.folder = self.claude / amc.claude_slug(self.root)

    def jl(self, path, rows):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(json.dumps(r) + "\n" for r in rows))

    def msg(self, mid, ts, model="claude-opus-5-5", inp=1, cw=10, cr=100, out=5):
        return {"type": "assistant", "timestamp": ts, "uuid": "u" + mid,
                "message": {"id": mid, "model": model, "usage": {
                    "input_tokens": inp, "cache_creation_input_tokens": cw,
                    "cache_read_input_tokens": cr, "output_tokens": out}}}

    def agent(self, session, agent_id, agent_type, description, rows, parent=None):
        base = self.folder / session / "subagents"
        meta = {"agentType": agent_type, "description": description}
        if parent:
            meta["parentAgentId"] = parent
        base.mkdir(parents=True, exist_ok=True)
        (base / f"agent-{agent_id}.meta.json").write_text(json.dumps(meta))
        self.jl(base / f"agent-{agent_id}.jsonl", rows)

    def codex_session(self, tid, cwd, start, total, weekly=None, last_ts=None):
        events = [{"timestamp": start, "type": "session_meta", "payload": {"id": tid, "cwd": str(cwd)}}]
        if total:
            rl = None if weekly is None else {"primary": {"used_percent": 1, "window_minutes": 300,
                                                          "resets_at": 1},
                                              "secondary": {"used_percent": weekly[0], "window_minutes": 10080,
                                                            "resets_at": weekly[1]}}
            events.append({"timestamp": last_ts or start, "type": "event_msg", "payload": {
                "type": "token_count", "rate_limits": rl, "info": {"total_token_usage": {
                    "input_tokens": total, "cached_input_tokens": 0, "output_tokens": 0,
                    "total_tokens": total}}}})
        day = start[:10].replace("-", "/")
        self.jl(self.codex / day / f"rollout-{start}-{tid}.jsonl", events)

    def snapshot(self, five=50, week=40, time=NOW, reset=RESET):
        self.snap.write_text(json.dumps({"time": time, "rate_limits": {
            "five_hour": {"used_percentage": five, "resets_at": reset},
            "seven_day": {"used_percentage": week, "resets_at": NEXT_WEEK}}}))

    def paths(self):
        return ["--claude-projects", self.claude, "--codex-sessions", self.codex,
                "--claude-usage", self.snap]

    def budget(self, *argv, now=NOW):
        return run("budget", "--root", self.root, *argv, *self.paths(), "--now", now)

    def log(self):
        path = self.root / ".git" / "amc-usage-log.jsonl"
        return [json.loads(x) for x in path.read_text().splitlines()] if path.exists() else []


class UsageCommand(UsageFixture):
    def test_attribution_dedup_window_and_codex(self):
        t = "2026-11-02T10:00:00Z"
        self.jl(self.folder / "s1.jsonl", [
            self.msg("m1", t), self.msg("m2", "2026-11-02T10:01:00Z"),
            self.msg("old", "2000-01-01T00:00:00Z"),
            {"type": "assistant", "timestamp": t, "message": {"id": "syn", "model": "<synthetic>",
                                                               "usage": {"output_tokens": 9}}}])
        # a v1.2 stage agent (removed in v1.3): archived runs' transcripts still attribute by it
        self.agent("s1", "A", "amc:amc-stage", "amc plan phase 1",
                   [self.msg("m3", t, out=7), self.msg("m1", t)])  # m1 repeats the main session's
        self.agent("s1", "B", "amc:amc-writer", "Brief: runner", [self.msg("m4", t, out=3)], parent="A")
        self.agent("s1", "C", "amc:amc-scout", "Hurdles", [self.msg("m5", t)])
        (self.root / "docs/supporting/reviews/phase-1/wave-1/x").mkdir(parents=True)
        (self.root / "docs/supporting/reviews/phase-1/wave-1/x/lap-2.md").write_text(
            "---\ntype: review\nsummary: r\nlap: 2\nverdict: ready\ncodex_session: T1\n---\n")
        inside = self.root / ".git" / "amc-worktrees" / "w"
        self.codex_session("T1", inside, "2026-11-02T10:05:00Z", 1000, weekly=(12, 1794000000), last_ts=t)
        self.codex_session("T2", self.root, "2026-11-02T10:06:00Z", 250,
                           weekly=(15, 1794000000), last_ts="2026-11-02T10:30:00Z")
        self.codex_session("T3", self.dir / "elsewhere", "2026-11-02T10:07:00Z", 999)
        self.codex_session("T4", self.root, "2000-01-01T00:00:00Z", 77)
        code, out = run("usage", "--root", self.root, "--json", "--from", "2026-01-01T00:00:00Z",
                        "--to", "2026-12-01T00:00:00Z", "--claude-projects", self.claude,
                        "--codex-sessions", self.codex)
        self.assertEqual(code, 0)
        d = json.loads(out)
        rows = {(r["stage"], r["role"]): r for r in d["claude"]}
        self.assertEqual(set(rows), {("session", "session"), ("plan phase 1", "stage"),
                                     ("plan phase 1", "writer"), ("session", "scout")})
        self.assertEqual((rows[("session", "session")]["calls"], rows[("session", "session")]["output"]), (2, 10))
        self.assertEqual(rows[("plan phase 1", "stage")]["output"], 7)
        self.assertEqual(rows[("plan phase 1", "writer")]["output"], 3)
        laps = d["codex"]["laps"]
        self.assertEqual([(e["subject"], e["lap"], e["session"], e["total"]) for e in laps],
                         [("phase-1/wave-1/x", 2, "T1", 1000)])
        self.assertEqual([(e["session"], e["total"]) for e in d["codex"]["unattributed"]], [("T2", 250)])
        self.assertEqual(d["codex_weekly"]["pct"], 15)  # newest rate limit, any project
        code, text = run("usage", "--root", self.root, "--from", "2026-01-01T00:00:00Z",
                         "--claude-projects", self.claude, "--codex-sessions", self.codex)
        self.assertIn("plan phase 1", text)
        self.assertIn("codex weekly: 15%", text)

    def bash(self, mid, ts, command, split=False):
        """An assistant line with a Bash tool_use; with split, a text line precedes it (same id)."""
        use = {"type": "assistant", "timestamp": ts, "uuid": "u" + mid + "b",
               "message": {"id": mid, "model": "claude-opus-5-5", "usage": {"output_tokens": 5},
                           "content": [{"type": "tool_use", "name": "Bash", "input": {"command": command}}]}}
        if not split:
            return [use]
        first = self.msg(mid, ts)
        first["message"]["content"] = [{"type": "text", "text": "x"}]
        return [first, use]

    def test_session_turns_follow_stage_markers(self):
        mark = "python3 /p/scripts/amc_check.py stage "
        rows = (self.bash("a", "2026-11-02T10:00:00Z", "python3 /p/scripts/amc_check.py lock take --what x")
                + self.bash("b", "2026-11-02T10:01:00Z", mark + "plan --phase 1")
                + [self.msg("c", "2026-11-02T10:02:00Z")]
                + self.bash("d", "2026-11-02T10:03:00Z", mark + "build --phase 1", split=True)
                + [self.msg("e", "2026-11-02T10:04:00Z")]  # the stage call above was split: its message began under plan
                + self.bash("f", "2026-11-02T10:05:00Z", "cd x && python3 /p/scripts/amc_check.py lock release")
                + [self.msg("g", "2026-11-02T10:06:00Z")]  # finishing turn stays with the stage
                + self.bash("h", "2026-11-02T10:07:00Z", "python3 /p/scripts/amc_check.py lock take --what y")
                + [self.msg("i", "2026-11-02T10:08:00Z")]  # after /clear, a new run
                + self.bash("j", "2026-11-02T10:09:00Z", mark + "spec")
                + [self.msg("k", "2026-11-02T10:10:00Z")])
        self.jl(self.folder / "s1.jsonl", rows)
        self.jl(self.folder / "s2.jsonl", [self.msg("n", "2026-11-02T11:00:00Z")])  # a new transcript
        self.jl(self.folder / "s3.jsonl", [self.msg("p", "2026-11-02T12:00:00Z"),
                                           *self.bash("q", "2026-11-02T12:01:00Z", "ls")])  # no stage call
        self.agent("s1", "A", "amc:amc-designer", "amc intake", [self.msg("m", "2026-11-02T10:11:00Z")])
        by_id = {m["time"].strftime("%H:%M"): m["stage"]
                 for m in amc.read_claude_messages(self.claude, self.root)}
        self.assertEqual(by_id, {
            "10:00": "session", "10:01": "plan phase 1", "10:02": "plan phase 1",
            "10:03": "plan phase 1", "10:04": "build phase 1", "10:05": "build phase 1",
            "10:06": "build phase 1", "10:07": "session", "10:08": "session", "10:09": "spec",
            "10:10": "spec", "10:11": "intake", "11:00": "session", "12:00": "session",
            "12:01": "session"})

    def test_markers_through_a_shell_variable_or_a_quoted_path(self):
        """Run 3's session ran the script through a variable for 4 of 6 markers (RULE-32)."""
        c = 'C="python3 /p/scripts/amc_check.py"'
        rows = (self.bash("a", "2026-11-02T10:00:00Z", c + '; $C lock take --what x')
                + self.bash("b", "2026-11-02T10:01:00Z", c + "; $C stage briefs --phase 1; $C budget --role writer")
                + [self.msg("c", "2026-11-02T10:02:00Z")]
                + self.bash("d", "2026-11-02T10:03:00Z", c + " && $C stage merge --phase 2 && git branch")
                + [self.msg("e", "2026-11-02T10:04:00Z")]
                + self.bash("f", "2026-11-02T10:05:00Z", 'python3 "/p/scripts/amc_check.py" stage build --phase 3')
                + [self.msg("g", "2026-11-02T10:06:00Z")]
                + self.bash("h", "2026-11-02T10:07:00Z", "$C stage spec")  # names no amc_check.py
                + [self.msg("i", "2026-11-02T10:08:00Z")]
                + self.bash("j", "2026-11-02T10:09:00Z", "C=x; ${C} lock take --what y; echo amc_check.py")
                + [self.msg("k", "2026-11-02T10:10:00Z")])
        self.jl(self.folder / "s1.jsonl", rows)
        by_id = {m["time"].strftime("%H:%M"): m["stage"]
                 for m in amc.read_claude_messages(self.claude, self.root)}
        self.assertEqual(by_id, {
            "10:00": "session", "10:01": "briefs phase 1", "10:02": "briefs phase 1",
            "10:03": "merge phase 2", "10:04": "merge phase 2", "10:05": "build phase 3",
            "10:06": "build phase 3", "10:07": "build phase 3", "10:08": "build phase 3",
            "10:09": "session", "10:10": "session"})

    def test_markers_with_the_host_argument(self):
        """From the vendor split, `<check>` is `python3 <common>/scripts/amc_check.py --host <claude>`:
        the markers are read through it, quoted or not, and through a variable (RULE-32)."""
        check = "python3 /a/common/scripts/amc_check.py --host /a/claude"
        c = f'C="{check}"'
        rows = (self.bash("a", "2026-11-02T10:00:00Z", check + " lock take --what x")
                + self.bash("b", "2026-11-02T10:01:00Z", check + " stage plan --phase 1")
                + [self.msg("c", "2026-11-02T10:02:00Z")]
                + self.bash("d", "2026-11-02T10:03:00Z",
                            'python3 "/a b/common/scripts/amc_check.py" --host "/a b/claude" stage build --phase 1')
                + [self.msg("e", "2026-11-02T10:04:00Z")]
                + self.bash("f", "2026-11-02T10:05:00Z", c + "; $C stage merge --phase 2")
                + [self.msg("g", "2026-11-02T10:06:00Z")]
                + self.bash("h", "2026-11-02T10:07:00Z", "python3 /a/common/scripts/amc_check.py --host=/a/claude stage spec")
                + [self.msg("i", "2026-11-02T10:08:00Z")])
        self.jl(self.folder / "s1.jsonl", rows)
        by_id = {m["time"].strftime("%H:%M"): m["stage"]
                 for m in amc.read_claude_messages(self.claude, self.root)}
        self.assertEqual(by_id, {
            "10:00": "session", "10:01": "plan phase 1", "10:02": "plan phase 1",
            "10:03": "build phase 1", "10:04": "build phase 1", "10:05": "merge phase 2",
            "10:06": "merge phase 2", "10:07": "spec", "10:08": "spec"})

    def test_default_window_starts_at_mains_root_commit(self):
        self.jl(self.folder / "s1.jsonl", [self.msg("old", "2000-01-01T00:00:00Z"),
                                           self.msg("new", "2099-01-01T00:00:00Z")])
        code, out = run("usage", "--root", self.root, "--json", "--to", "2100-01-01T00:00:00Z",
                        "--claude-projects", self.claude, "--codex-sessions", self.codex)
        self.assertEqual(sum(r["calls"] for r in json.loads(out)["claude"]), 1)


class BudgetCommand(UsageFixture):
    def test_ok_and_each_call_appends_a_record(self):
        self.snapshot(five=50, week=40)
        code, out = self.budget("--codex-laps", "1")  # no Codex data yet
        self.assertEqual((code, out.split()[0]), (0, "unknown:"))
        self.assertIn("codex_weekly (no Codex rate limits)", out)
        self.codex_session("T1", self.root, "2026-11-02T10:00:00Z", 5, weekly=(10, 1794000000))
        code, out = self.budget("--role", "writer", "--count", "2")
        self.assertEqual((code, out.strip()), (0, "ok"))
        log = self.log()
        self.assertEqual(len(log), 2)
        self.assertEqual((log[1]["kind"], log[1]["role"], log[1]["count"], log[1]["admitted"]),
                         ("claude", "writer", 2, True))
        self.assertEqual(log[1]["readings"]["claude_five_hour"]["pct"], 50)
        self.assertIn("codex_weekly", log[1]["readings"])
        self.assertEqual(self.budget("--codex-laps", "1")[1].strip(), "ok")
        self.assertEqual(self.log()[-1]["kind"], "codex")

    def test_stop_over_the_max(self):
        self.snapshot(five=95)
        code, out = self.budget("--role", "writer", "--count", "1")
        self.assertEqual(code, 1)
        self.assertTrue(out.startswith("stop: claude_five_hour 95% resets 2026-11-02T15:00:00+00:00"), out)
        self.assertFalse(self.log()[0]["admitted"])

    def test_stop_when_the_batch_does_not_fit(self):
        self.snapshot(five=85)  # below the 90 max; 85 + 0.75*2 + 3 = 89.5 fits, 85 + 0.75*3 + 3 = 90.25 does not
        self.assertEqual(self.budget("--role", "writer", "--count", "2")[0], 0)
        code, out = self.budget("--role", "writer", "--count", "3")
        self.assertEqual(code, 1)
        self.assertIn("needs 2.25% + reserve 3%, max 90%", out)

    def test_expired_snapshot_is_unknown(self):
        self.snapshot(five=99, reset="2026-11-02T11:00:00+00:00")
        code, out = self.budget("--role", "writer", "--count", "1")
        self.assertEqual(code, 0)
        self.assertIn("claude_five_hour (snapshot expired", out)

    def test_stale_snapshot_is_unknown(self):
        self.snapshot(five=99, time="2026-11-02T11:49:00+00:00")  # 11 minutes old
        code, out = self.budget("--role", "writer", "--count", "1")
        self.assertEqual(code, 0)
        self.assertTrue(out.startswith("unknown:"))
        self.assertIn("stale", out)

    def test_each_window_ages_on_its_own_observed_time(self):
        self.snap.write_text(json.dumps({"time": NOW, "rate_limits": {
            "five_hour": {"used_percentage": 99, "resets_at": RESET, "observed": "2026-11-02T11:00:00+00:00"},
            "seven_day": {"used_percentage": 40, "resets_at": NEXT_WEEK, "observed": NOW}}}))
        code, out = self.budget("--role", "writer", "--count", "1")
        self.assertEqual(code, 0)  # the stale 99% is not trusted
        self.assertIn("claude_five_hour (window reading is stale)", out)
        self.assertNotIn("claude_weekly", out)
        windows = amc.read_windows({"claude_usage": self.snap, "codex_sessions": self.codex},
                                   amc._parse_time(NOW))
        self.assertEqual(windows["claude_weekly"][0]["pct"], 40)

    def test_no_data_is_unknown(self):
        code, out = self.budget("--role", "scout", "--count", "1")
        self.assertEqual(code, 0)
        self.assertIn("claude_five_hour (no status-line snapshot)", out)
        self.assertEqual(len(self.log()), 1)

    def test_bad_arguments(self):
        self.assertEqual(self.budget("--role", "writer")[0], 1)
        self.assertEqual(self.budget("--role", "nope", "--count", "1")[0], 1)
        self.assertEqual(self.budget("--codex-laps", "1", "--role", "writer", "--count", "1")[0], 1)

    def test_estimate_is_a_ratio_of_sums_and_ignores_resets(self):
        def rec(role, count, five, reset=RESET, admitted=True, kind="claude"):
            return {"time": NOW, "kind": kind, "role": role, "count": count, "admitted": admitted,
                    "readings": {"claude_five_hour": {"pct": five, "resets_at": reset}}}
        other = "2026-11-02T20:00:00+00:00"
        # writer batches: 10 -> 13 over 1 spawn (+3), 13 -> 20 over 3 spawns (+7); then a pair across a reset
        # (30 -> 2, different resets_at) and an unrelated role's pair, all ignored.
        records = [rec("writer", 1, 10), rec("writer", 3, 13), rec("writer", 2, 20),
                   rec("scout", 5, 21), rec("writer", 1, 30), rec("writer", 1, 2, reset=other),
                   rec("checker", 1, 3, reset=other)]
        path = self.root / ".git" / "amc-usage-log.jsonl"
        path.write_text("".join(json.dumps(r) + "\n" for r in records))
        est = amc._estimate(amc._read_log(path), "claude", "writer", "claude_five_hour", 2)
        # pairs: 10->13 (n=1), 13->20 (n=3), 20->21 (n=2), 2->3 after the reset (n=1);
        # 30->2 crosses a reset and is ignored; the last record has no successor.
        self.assertAlmostEqual(est, (3 + 7 + 1 + 1) / (1 + 3 + 2 + 1))
        self.assertEqual(amc._estimate(amc._read_log(path), "claude", "checker", "claude_five_hour", 2), 2)



class CodexMeta(TempDir):
    """D25 (RULE-31): a Codex lap's model and effort come from its session file, never a guess."""

    def session(self, tid, rows):
        path = self.dir / "codex" / "2026" / "11" / "06" / f"rollout-2026-11-06T10-00-00-{tid}.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(json.dumps(r) + "\n" for r in rows))

    def meta(self, tid):
        out = self.dir / "meta.json"
        code, text = run("codex-meta", "--session", tid, "--out", out, "--codex-sessions", self.dir / "codex")
        return code, text, (json.loads(out.read_text()) if out.exists() else None)

    def test_reads_the_turn_context(self):
        tid = "01a1b14f-cf80-7993-b5d2-2256a71cb214"
        self.session(tid, [{"type": "session_meta", "payload": {"id": tid, "cli_version": "0.166.0"}},
                           {"type": "turn_context", "payload": {"model": "gpt-x", "effort": "xhigh"}},
                           {"type": "turn_context", "payload": {"model": "later", "effort": "low"}}])
        code, _, meta = self.meta(tid)
        self.assertEqual(code, 0)
        self.assertEqual(meta, {"provider": "codex", "session_id": tid, "cli_version": "0.166.0",
                                "model": "gpt-x", "effort": "xhigh"})
        core.validate_meta(meta)

    def test_no_file_or_no_model_fails(self):
        tid = "01a1b14f-0000-7993-b5d2-2256a71cb214"
        self.assertEqual(self.meta(tid)[0], 1)
        self.session(tid, [{"type": "turn_context", "payload": {"effort": "xhigh"}}])
        code, text, meta = self.meta(tid)
        self.assertEqual((code, meta), (1, None))
        self.assertIn("records no model", text)

if __name__ == "__main__":
    unittest.main()


FILE claude/tests/test_host_layer.py
"""The Claude host layer (v1.4 step 1, vendor split step 1): the common procedures name host
actions, this edition's host file says how.

Every cross-file section reference in the Claude edition and in common/ resolves, the `<host>`
actions the common procedures name included; every entry point names its plugin root, the
common root and its host file, and the commands that take an argument keep `$ARGUMENTS` in the
entry point, the only place it is substituted. The common files' own host-neutral rules are
tested in common/tests/test_common_layer.py.
"""

import re
import unittest
from pathlib import Path

CLAUDE = Path(__file__).resolve().parent.parent
COMMON = CLAUDE.parent / "common"
HOST = CLAUDE / "reference" / "host-claude.md"
REFERENCE = re.compile(r"`([^`\s]+\.md|<host>)`\s*→\s*\"([^\"]+)\"")
PREFIXES = ("${CLAUDE_PLUGIN_ROOT}/../common/", "${CLAUDE_PLUGIN_ROOT}/", "<plugin-root>/", "<common-root>/")


def shared_files():
    return sorted((COMMON / "reference").rglob("*.md"))


def headings(path):
    return {re.sub(r"\s*\(RULE[^)]*\)\s*$", "", line.lstrip("#").strip())
            for line in path.read_text().splitlines() if re.match(r"#{1,6} ", line)}


def resolve(name):
    if name == "<host>":
        return HOST
    for prefix in PREFIXES:
        if name.startswith(prefix):
            name = name[len(prefix):]
            break
    for candidate in (CLAUDE / name, CLAUDE / "reference" / name, COMMON / name, COMMON / "reference" / name):
        if candidate.exists():
            return candidate
    return None


class HostFile(unittest.TestCase):
    def test_the_host_file_has_every_action(self):
        names = headings(HOST)
        for action in ["Plugin root", "Ask", "Approval", "Subagent", "Continue a subagent", "Review lap",
                       "Versions", "Progress page", "Usage", "Clear", "Design",
                       "Project files", "Models", "Host-specific files"]:
            self.assertIn(action, names)


class References(unittest.TestCase):
    def test_every_section_reference_resolves(self):
        seen = 0
        folders = [(CLAUDE, f) for f in ["reference", "skills", "agents", "templates"]] + \
                  [(COMMON, f) for f in ["reference", "templates"]]
        for base, folder in folders:
            for path in sorted((base / folder).rglob("*.md")):
                text = re.sub(r"\s+", " ", path.read_text())
                for name, section in REFERENCE.findall(text):
                    if section.startswith("<"):
                        continue  # the placeholder in a definition, `<host>` → "<action>"
                    target = resolve(name)
                    where = f"{path.relative_to(CLAUDE.parent)}: `{name}` → \"{section}\""
                    self.assertIsNotNone(target, f"{where}: no such file")
                    self.assertIn(section, headings(target), f"{where}: no such heading")
                    seen += 1
        self.assertGreater(seen, 40)

    def test_resolution_catches_a_missing_heading(self):
        self.assertNotIn("No such action", headings(HOST))
        self.assertIsNone(resolve("stages/no-such-stage.md"))


class EntryPoints(unittest.TestCase):
    def test_every_entry_point_names_its_roots_and_host_file(self):
        skills = sorted((CLAUDE / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(skills), 8)
        for path in skills:
            text = path.read_text()
            self.assertIn("Plugin root: ${CLAUDE_PLUGIN_ROOT}\n", text, path)
            self.assertIn("Common root: ${CLAUDE_PLUGIN_ROOT}/../common\n", text, path)
            self.assertIn("Host file: ${CLAUDE_PLUGIN_ROOT}/reference/host-claude.md\n", text, path)

    def test_arguments_stay_in_the_entry_point(self):
        for name in ["intake", "spec"]:
            self.assertIn("$ARGUMENTS", (CLAUDE / "skills" / name / "SKILL.md").read_text(), name)
        for path in shared_files():
            self.assertNotIn("$ARGUMENTS", path.read_text(), path)


class CharterCitations(unittest.TestCase):
    """Charter preamble: every rule in the plugin names the charter rule it serves."""

    def test_claude_files_cite_existing_rules(self):
        defined = set(re.findall(r"\*\*(RULE-\d+) ", (COMMON / "CHARTER.md").read_text()))
        self.assertTrue(defined)
        for folder in ["skills", "agents", "reference", "templates"]:
            for path in (CLAUDE / folder).rglob("*.md"):
                cited = set(re.findall(r"RULE-\d+", path.read_text()))
                self.assertTrue(cited, f"{path} cites no charter rule")
                self.assertFalse(cited - defined, f"{path} cites unknown rules")

    def test_the_addendum_and_glossary_key_existing_rules(self):
        """The addendum adds no rule: it and this edition's glossary name only common rules."""
        defined = set(re.findall(r"\*\*(RULE-\d+) ", (COMMON / "CHARTER.md").read_text()))
        for name in ["CHARTER.md", "GLOSSARY.md"]:
            text = (CLAUDE / name).read_text()
            cited = set(re.findall(r"RULE-\d+", text))
            self.assertTrue(cited, name)
            self.assertFalse(cited - defined, f"claude/{name} names unknown rules")

    def test_the_v12_rules_are_each_cited(self):
        """RULE-31 to RULE-34 (Draft 5) each have a procedure that serves them, in this edition
        or in common."""
        text = "".join(p.read_text() for base, folders in ((CLAUDE, ["skills", "agents", "reference", "templates"]),
                                                            (COMMON, ["reference", "templates"]))
                       for folder in folders for p in (base / folder).rglob("*.md"))
        for rule in ["RULE-31", "RULE-32", "RULE-33", "RULE-34"]:
            self.assertRegex(text, rule + r"\b", f"no plugin file cites {rule}")


if __name__ == "__main__":
    unittest.main()

