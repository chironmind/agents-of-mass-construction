Continue as the same Claude author, now in PLAN MODE with no tools. Your steps0-1 handoff is signed at f90943fa. Baseline430 passes; B1 and B2 plus C1 require the reviewed plan correction explicitly prescribed by section10. Prepare a concrete bounded amendment and exact edits, not product code. Preserve the existing approved plan on disk; the orchestrator will apply your returned edits only to a separate candidate document for independent review and an exact owner decision. No further native probe is authorized by this invocation.

B1: distinguish model-visible tool declarations from actual executed tools. Do not claim the controls remove tool schemas. Preserve every existing native control, empty outside-Git cwd, no MCP tools, role isolation, complete evidence, strict item/server-request rejection and no silent compaction. Do not casually weaken isolation or assert offered tools are inert without native evidence. If a further bounded synthetic observation is necessary to qualify safety, describe its exact scope, allowed effects, counter/usage accounting, pass/fail evidence and explicit stop before project evidence; never infer capability from descriptions. The product must not claim a route qualified until its safety assumptions are proven. A reviewed amendment can propose a precise qualification-only gate and any remaining owner choice; it cannot fabricate a passed probe. Explain whether the existing Codex-edition fresh route needs a separately scoped RC3 audit of the same claim, preserving its actual historical evidence.

B2: current user configuration resolves to gpt-6-astra/xhigh at258400, whereas the separately qualified work-review route explicitly selects gpt-6.1-sol/xhigh at475000. Recommend a concrete model/profile strategy that works and can be explained to the owner, binding actual model/window/effort and reserves before every request. Do not change global configuration, automatically switch a reviewer model, assume a profile transfers, or silently reduce reserves. If proposing explicit per-review binding to gpt-6.1-sol, disclose the departure from inherited defaults and synchronize config/read comparisons, invocation flags, model guidance, inventory and qualification. If recommending model-specific reserves, explain their justified bounds and exact qualification requirement. Supply the alternative tradeoffs briefly; do not leave an ambiguous implementation contract.

C1: replace generated-config-schema claims with actual native feature listings and their bound evidence. Keep continuation unavailable. Preserve the600000-byte work cap including12000 reserve, existing subject/lap counts, and all resolved invariants. RC2-code0/5. Original RC2-plan review completed3/5; a necessary correction may use only remaining approved scope, never reset it. No unrelated user feedback, product implementation, native tool-execution test, further review, installation, publication or permission/global settings change is performed by you here.

Return strict JSON. base_sha256 matches the original plan below. Every edit.old occurs exactly once; edits apply in order to form the candidate. Prefer targeted edits, synchronize affected tests, native qualification, receipt bindings, cost/size forecasts and owner consequences. Preserve the interview verbatim. proposal_markdown is a complete reviewable amendment with frontmatter, evidence, exact proposed behavior, decisions and limits. It is not approval. Keep the proposal and correction focused: observation is174KB already; the complete review packet must still fit. No historical raw prompts/transcripts need recursive attachment. All user decisions in unresolved_decisions are pending, never invented.

CURRENT PLAN SHA256: cb678794ccc8cefe92b6cb60c42cf19f66e3f4af62426330f476fc440d97f758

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


FILE docs/supporting/claude-reviewer-continuity/approval.json
{
  "status": "approved",
  "answer": "It's fine, I've asked to stand down, please launch the Claude session yourself",
  "interpreted_scope": "Authorize the orchestrator to launch Claude and carry out the previously presented, independently ready RC2 adapter plan",
  "basis": "Direct instruction to launch the Claude implementation session after the exact plan, remaining work and ownership were explained; no additional confirmation needed",
  "question_sha256": "9f0936a2f5f9c3cec1a89a22f8bd8b14f5c38bceb846c0eea814851ad4e009d6",
  "bindings": {
    "plan_sha256": "cb678794ccc8cefe92b6cb60c42cf19f66e3f4af62426330f476fc440d97f758",
    "reviewed_source": "97289be9e55f2643bf391299281dcd9388727f41",
    "plan_review_validation_sha256": "1d35c1c4f90f7801363744c4de340ddb7ad997bad959473d0e8af92f1759d74a",
    "ready_review_sha256": "849aa29b295cac7763245a3b5fbe35e847418a39b5ca5a8ad220fdab1faebb4e",
    "parent_approval_sha256": "151e3d675787368007fa8f05eb1982ce79909a4df12931d4300c5788262cfc8c"
  },
  "review_verdict": "ready",
  "reviewed_source": "97289be9e55f2643bf391299281dcd9388727f41",
  "implementation_sequence": "Plan steps0-2 first: gates, actual native protocol observation, complete first-review estimate and separate full-cycle risk forecast. Product implementation follows only if those entry gates pass.",
  "limits": "Claude-owned bounded inventory only; unchanged600000 complete-packet cap including12000 reserve; normal measured usage; RC2-code5 completed laps. No extra R0/R2/RC-code laps, split, unrelated feedback changes, installation, push, merge or publication.",
  "coordination": "Owner reports the other Claude session has been asked to stand down. Preserve docs/supporting/claude-usage-feedback/ unchanged."
}


FILE docs/supporting/claude-reviewer-continuity/rc2-protocol-observation.json
{
 "type": "rc2-protocol-observation",
 "summary": "RC2 plan step 1 (O0, O1) at codex-cli 0.167.2: every required control, turn id, echo, counter, window and rollout cwd was observed; blocked because the thread is still offered 10 native tools (B1) and the effective reviewer window 258,400 leaves no room under the fixed 256,000 reserves (B2); one wording correction (C1).",
 "plan": "docs/supporting/claude-reviewer-continuity/plan.md",
 "plan_sha256": "cb678794ccc8cefe92b6cb60c42cf19f66e3f4af62426330f476fc440d97f758",
 "plan_step": "1 (section 10: O0 and O1)",
 "source_revision": "c6850ffcdde580b245ccc26cd62403fb6dfdafbd",
 "state": "BLOCKED",
 "observer": {
  "path": "docs/supporting/claude-reviewer-continuity/probes/observe_app_server.py",
  "sha256": "b504d8598dfe491d56ff320fb0d50ac8ad2d219d758681c5b3d243beaf1250b4",
  "sha256_at_run": "b504d8598dfe491d56ff320fb0d50ac8ad2d219d758681c5b3d243beaf1250b4",
  "stdlib_only": true,
  "imports_from_codex_or_plugin": false,
  "used_by_product": false,
  "dry_run": "run first against a private fake app-server (no model use); passed with no blockers"
 },
 "identities": {
  "claude_code": "2.1.325 (Claude Code)",
  "codex_cli": "codex-cli 0.167.2",
  "codex_package": "@openai/codex 0.167.2 (npm, linux-x64 optional dependency)",
  "app_server_version": "appServerVersion 0.167.2 (--print-startup-config)",
  "initialize_userAgent_first_token": "amc_rc2_observer/0.167.2",
  "initialize_userAgent_sha256": "01ad76cb2ee57b11a039e941b757d256a75920c942bc82ee78a45bdd3733c4cf",
  "thread_cliVersion": "0.167.2",
  "rollout_cli_version": "0.167.2",
  "bound_model": "gpt-6-astra",
  "bound_effort": "xhigh",
  "bound_provider": "openai",
  "model_context_window": 258400,
  "model_effort_origin": "config/read origins: user layer (the user's Codex config.toml)",
  "controls_origin": "config/read origins: sessionFlags (the -c overrides)",
  "review_schema_sha256": "8d9c7263285738d8adc54716ee408d0ad892132116f22b7482afe0b61f5a8d9f"
 },
 "o0": {
  "commands": [
   "codex --version",
   "claude --version",
   "codex exec --help",
   "codex app-server --help",
   "codex app-server generate-json-schema --experimental --out <private>/work/o0/schema",
   "codex features list [-c <each control>]",
   "codex app-server --strict-config --print-startup-config -c <each control>",
   "codex app-server --strict-config --print-startup-config -c features.no_such_feature_rc2=false",
   "codex app-server --strict-config --print-startup-config -c no_such_key_rc2=1"
  ],
  "exec_surface": {
   "help_sha256": "df0d864ca2076f7654288c6a1e3394e3eaa2ea8f15021df2524efdd90c70986c",
   "result": "codex exec has no flag or option for dynamicTools, selectedCapabilityRoots or allowProviderModelFallback, runs one prompt per process with no per-turn ids, and reports usage only as --json events; it also offers resume. Section 3.2 retirement stands; no plan correction from O0."
  },
  "app_server_help_sha256": "d2854a3ad9c9733f8be8034feb198ba017ddce07d539d8e777167fc96dffbd10",
  "schema": {"files":470,"bytes":4654630,"manifest_sha256":"23849d8249c26ef0dd3443205538002a0b5abd833b410bc24644f207bc270791","manifest_format":"<sha256>  <relative path>\\n, sorted by path","kept_private":"<private>/work/o0/schema"},
  "matches_rc1_schema_facts": {
   "ThreadStartParams": {
    "rc1": "80a40a7fac15b4bf70efb7f893fb353acc0a0d30c68f54aee4f01923deca85de",
    "observed": "80a40a7fac15b4bf70efb7f893fb353acc0a0d30c68f54aee4f01923deca85de",
    "equal": true
   },
   "ThreadResumeParams": {
    "rc1": "9642460eb42e9a6e8fa8e12b4381e8ed939d10b1ad8690e694d84467ea76d41a",
    "observed": "9642460eb42e9a6e8fa8e12b4381e8ed939d10b1ad8690e694d84467ea76d41a",
    "equal": true
   },
   "ThreadReadResponse": {
    "rc1": "4ee5071cf8c7245189e5bd0819e459b9d974d5949708372fee68b6fc5329f90d",
    "observed": "4ee5071cf8c7245189e5bd0819e459b9d974d5949708372fee68b6fc5329f90d",
    "equal": true
   },
   "ThreadResumeResponse": {
    "rc1": "9ab25f81ec27b83042c469fd031127c8eaf1a3ac8e2cdc53e76cb24f8e03ce28",
    "observed": "9ab25f81ec27b83042c469fd031127c8eaf1a3ac8e2cdc53e76cb24f8e03ce28",
    "equal": true
   }
  },
  "methods": {
   "client_requests_total": 180,
   "server_notifications_total": 86,
   "server_requests_all_refused": [
    "account/chatgptAuthTokens/refresh",
    "applyPatchApproval",
    "attestation/generate",
    "currentTime/read",
    "execCommandApproval",
    "item/commandExecution/requestApproval",
    "item/fileChange/requestApproval",
    "item/permissions/requestApproval",
    "item/tool/call",
    "item/tool/requestUserInput",
    "mcpServer/elicitation/request"
   ],
   "used_client_requests": {
    "account/rateLimits/read": {
     "params": {"anyOf": [{"$ref": "#/definitions/GetAccountRateLimitsParams"}, {"type": "null"}]},
     "response": "GetAccountRateLimitsResponse",
     "variant_sha256": "9da7f648f425ddb9a835bc8f81f1e8cdf075353ef4f83171baaef30c690a5485"
    },
    "config/read": {
     "params": {"$ref": "#/definitions/ConfigReadParams"},
     "response": "ConfigReadResponse",
     "variant_sha256": "35eb6fa17684f94f102f30fda9dafff51c0d058b4943baf7a78752c19b8916de"
    },
    "experimentalFeature/list": {
     "params": {"$ref": "#/definitions/ExperimentalFeatureListParams"},
     "response": "ExperimentalFeatureListResponse",
     "variant_sha256": "33943c84f87dcbc99a987d6692e72592f23be91d736c49753522e34b5f52265d"
    },
    "initialize": {
     "params": {"$ref": "#/definitions/InitializeParams"},
     "response": "InitializeResponse",
     "variant_sha256": "87adbea45606ade6cad94e740685fefb534ce8533c32981a1963aeca7760249b"
    },
    "mcpServerStatus/list": {
     "params": {"$ref": "#/definitions/ListMcpServerStatusParams"},
     "response": "ListMcpServerStatusResponse",
     "variant_sha256": "cb441f967f915ca990fbdd640faaef46e095f8ea6a8cd002aa05847854468524"
    },
    "model/list": {
     "params": {"$ref": "#/definitions/ModelListParams"},
     "response": "ModelListResponse",
     "variant_sha256": "f9f3784b24c435274f45ffb5a3fa18ccd20cabcc31b0f49e1f474b54a663187d"
    },
    "thread/start": {
     "params": {"$ref": "#/definitions/ThreadStartParams"},
     "response": "ThreadStartResponse",
     "variant_sha256": "3005494f71ae8a6d2fb73f06b7cdf203a6425152f60506342e14587805126159"
    },
    "turn/start": {
     "params": {"$ref": "#/definitions/TurnStartParams"},
     "response": "TurnStartResponse",
     "variant_sha256": "3489b15e701a29c54c661fba537cac2a3cc502203b92df327547d2d37d6da1ed"
    }
   },
   "used_client_notifications": {"initialized": {"variant_sha256": "6c197cf1e3760a55e933b98eaaeea9baa9aea7fb871eaa59dc1a856a826d46d8"}},
   "used_notifications": {
    "account/rateLimits/updated": {
     "params": {"$ref": "#/definitions/AccountRateLimitsUpdatedNotification"},
     "variant_sha256": "fd5b05b6393ccc5d9f1ca3d20ae137bf9c50b0ab737091a7922561ee085e71a8"
    },
    "error": {
     "params": {"$ref": "#/definitions/ErrorNotification"},
     "variant_sha256": "5a4364233710e6e0a11604a16521d7de7c8683e77ce623a41afbde4cd95dde80"
    },
    "item/completed": {
     "params": {"$ref": "#/definitions/ItemCompletedNotification"},
     "variant_sha256": "7dd1730f1946a5abafa994474db338a298e7d4dabcc1c7fafe24f9049f8c4ac5"
    },
    "item/started": {
     "params": {"$ref": "#/definitions/ItemStartedNotification"},
     "variant_sha256": "c667796f2f077d750c8f75cb18d080371c4e2a5e6da17a4eddfd8b4f43f46c40"
    },
    "thread/compacted": {
     "params": {"$ref": "#/definitions/ContextCompactedNotification"},
     "variant_sha256": "a3d1546d419e09ee04f3c1caa6a09e13fa4d7d432fe281c03500be3762b8136a"
    },
    "thread/started": {
     "params": {"$ref": "#/definitions/ThreadStartedNotification"},
     "variant_sha256": "3b07255b9ef6de3d1ec13e268309e38a59a4f79b64335d5519d3cfb39d39f2e0"
    },
    "thread/tokenUsage/updated": {
     "params": {"$ref": "#/definitions/ThreadTokenUsageUpdatedNotification"},
     "variant_sha256": "efc4fa134853a1c957bcb2efd627a15ee1ddce79f3ad1c228cae50a479b330e9"
    },
    "turn/completed": {
     "params": {"$ref": "#/definitions/TurnCompletedNotification"},
     "variant_sha256": "7286732f500dad3613a0cec1520e3d0da49e29f2c16b9fff7a7c2b9b402d16d1"
    },
    "turn/started": {
     "params": {"$ref": "#/definitions/TurnStartedNotification"},
     "variant_sha256": "408024addb43523ba0ed68e676af048420495ee8dfe6e9718adead311908a0f6"
    }
   }
  },
  "thread_item_types": {
   "agentMessage": ["delivery", "id", "memoryCitation", "phase", "questions", "text", "type"],
   "collabAgentToolCall": [
    "agentsStates",
    "id",
    "model",
    "prompt",
    "reasoningEffort",
    "receiverThreadIds",
    "senderThreadId",
    "status",
    "tool",
    "type"
   ],
   "commandExecution": [
    "aggregatedOutput",
    "command",
    "commandActions",
    "cwd",
    "durationMs",
    "exitCode",
    "id",
    "pluginId",
    "processId",
    "scriptPath",
    "source",
    "status",
    "type"
   ],
   "contextCompaction": ["id", "type"],
   "dynamicToolCall": ["arguments", "contentItems", "durationMs", "id", "namespace", "status", "success", "tool", "type"],
   "enteredReviewMode": ["id", "review", "type"],
   "exitedReviewMode": ["id", "review", "type"],
   "fileChange": ["changes", "id", "status", "type"],
   "functionCallOutput": ["id", "name", "namespace", "output", "type"],
   "hookPrompt": ["fragments", "id", "type"],
   "imageGeneration": [
    "failure",
    "generationId",
    "id",
    "inputImages",
    "revisedPrompt",
    "savedPath",
    "status",
    "transparentBackground",
    "type"
   ],
   "imageView": ["id", "path", "type"],
   "mcpToolCall": [
    "appContext",
    "arguments",
    "durationMs",
    "error",
    "id",
    "mcpAppResourceUri",
    "mcpAppUi",
    "pluginId",
    "readOnlyHint",
    "result",
    "server",
    "status",
    "tool",
    "type"
   ],
   "plan": ["id", "text", "type"],
   "reasoning": ["content", "id", "summary", "type"],
   "sleep": ["durationMs", "id", "type"],
   "subAgentActivity": ["agentPath", "agentThreadId", "id", "kind", "model", "reasoningEffort", "type"],
   "userMessage": ["clientId", "content", "id", "type"],
   "webSearch": ["action", "id", "query", "results", "type"]
  },
  "continuation": {
   "ThreadResumeParams_properties": [
    "approvalPolicy",
    "approvalsReviewer",
    "baseInstructions",
    "config",
    "cwd",
    "developerInstructions",
    "excludeTurns",
    "history",
    "initialTurnsPage",
    "model",
    "modelProvider",
    "path",
    "permissions",
    "personality",
    "runtimeWorkspaceRoots",
    "sandbox",
    "serviceTier",
    "threadId"
   ],
   "ThreadReadResponse_properties": ["readState", "thread"],
   "ThreadReadResponse_thread_properties": [
    "agentNickname",
    "agentRole",
    "canAcceptDirectInput",
    "cliVersion",
    "createdAt",
    "cwd",
    "daybreakEnabled",
    "environments",
    "ephemeral",
    "extra",
    "forkedFromId",
    "gitInfo",
    "historyMode",
    "id",
    "model",
    "modelProvider",
    "name",
    "originator",
    "parentThreadId",
    "path",
    "preview",
    "projectId",
    "reasoningEffort",
    "recencyAt",
    "section",
    "sectionEnteredAt",
    "sessionId",
    "source",
    "status",
    "threadSource",
    "turns",
    "updatedAt"
   ],
   "ThreadResumeResponse_properties": [
    "activePermissionProfile",
    "approvalPolicy",
    "approvalsReviewer",
    "collaborationMode",
    "cwd",
    "disabledPluginIds",
    "initialTurnsPage",
    "instructionSources",
    "itemsBackwardsCursor",
    "model",
    "modelProvider",
    "multiAgentMode",
    "reasoningEffort",
    "runtimeWorkspaceRoots",
    "sandbox",
    "serviceTier",
    "thread",
    "turnsBackwardsCursor"
   ],
   "result": "unavailable, re-confirmed: resume cannot set dynamicTools, selectedCapabilityRoots or allowProviderModelFallback, and neither read nor resume returns a typed field proving them; the thread/start response did not echo them either. Nothing observed justifies a plan correction toward resume."
  },
  "config_schema": "Config is open (additionalProperties true); no generated file names a feature, memories, mcp_servers or project_doc_max_bytes key (see C1)",
  "feature_set": {
   "source": "native: codex features list and experimentalFeature/list (read-only)",
   "total_features": 203,
   "expected_exclusions": {
    "apps": {"defaultEnabled": true, "enabled": false, "stage": "stable"},
    "browser_use": {"defaultEnabled": true, "enabled": false, "stage": "stable"},
    "code_mode": {"defaultEnabled": false, "enabled": false, "stage": "underDevelopment"},
    "code_mode_host": {"defaultEnabled": true, "enabled": false, "stage": "stable"},
    "computer_use": {"defaultEnabled": true, "enabled": false, "stage": "stable"},
    "goals": {"defaultEnabled": true, "enabled": false, "stage": "stable"},
    "hooks": {"defaultEnabled": true, "enabled": false, "stage": "stable"},
    "image_generation": {"defaultEnabled": true, "enabled": false, "stage": "stable"},
    "in_app_browser": {"defaultEnabled": true, "enabled": false, "stage": "stable"},
    "memories": {"defaultEnabled": false, "enabled": false, "stage": "stable"},
    "multi_agent": {"defaultEnabled": true, "enabled": false, "stage": "stable"},
    "plugins": {"defaultEnabled": true, "enabled": false, "stage": "stable"},
    "shell_tool": {"defaultEnabled": true, "enabled": false, "stage": "stable"},
    "sleep_tool": {"defaultEnabled": true, "enabled": false, "stage": "stable"},
    "view_image": {"defaultEnabled": true, "enabled": false, "stage": "stable"}
   },
   "all_expected_present": true,
   "all_disabled_with_controls": true,
   "default_state": "14 of the 15 enabled by default; code_mode (under development) already off",
   "strict_config": "accepts all 19 controls (exit 0, appServerVersion 0.167.2); rejects features.no_such_feature_rc2 and no_such_key_rc2 (exit 1, -32600 configLoad unknown configuration field)",
   "still_enabled_after_controls": [
    "api_key_cyber_access_programs",
    "api_key_model_discovery",
    "auth_elicitation",
    "bedrock_setup_wizard",
    "browser_annotation_api",
    "browser_use_external",
    "browser_use_full_cdp_access",
    "cli_daybreak",
    "code_mode_interrupt",
    "compaction_image_budget",
    "content_item_kinds",
    "daemon_auto_start",
    "deferred_tool_world_state",
    "enable_request_compression",
    "fast_mode",
    "guardian_approval",
    "guardian_reuse_parent_compaction",
    "in_app_chat",
    "in_app_dictation",
    "in_app_local_automation",
    "in_app_updates",
    "in_app_voice",
    "incremental_tools",
    "incremental_tools_legacy_gcp",
    "instant_interrupt",
    "mcp_oauth_refresh_coordination",
    "mentions_v2",
    "plugin_discovery_prefetch",
    "plugin_sharing",
    "prediction_preserve_parent_tools",
    "reasoning_effort_override",
    "remote_plugin",
    "shell_snapshot",
    "skill_mcp_dependency_install",
    "skill_search",
    "system_proxy_fallback",
    "tool_call_mcp_elicitation",
    "tool_suggest",
    "ultrafast_mode",
    "unbounded_connection_retries",
    "unified_exec",
    "unified_exec_tty",
    "workspace_dependencies",
    "write_stdin_approval"
   ]
  },
  "excerpts_note": "complete generated definitions of every request, response, notification and nested type the adapter uses; resume types as property lists above",
  "excerpts": {
   "AccountRateLimitsUpdatedNotification": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","description":"Sparse rolling rate-limit update.\n\nClients should merge available values into the most recent `account/rateLimits/read` response or refetch that snapshot. Nullable account metadata may be unavailable in a rolling update and does not clear a previously observed value.","properties":{"rateLimits":{"$ref":"#/definitions/RateLimitSnapshot"}},"required":["rateLimits"],"title":"AccountRateLimitsUpdatedNotification","type":"object"},
    "sha256": "dc421475ee7c91053645a8e344cdd683d68ad92a783835203b7368c8bd1a8e3a"
   },
   "AskForApproval": {
    "schema": {"oneOf":[{"enum":["untrusted","on-request","never"],"type":"string"},{"additionalProperties":false,"properties":{"granular":{"properties":{"mcp_elicitations":{"type":"boolean"},"request_permissions":{"default":false,"type":"boolean"},"rules":{"type":"boolean"},"sandbox_approval":{"type":"boolean"},"skill_approval":{"default":false,"type":"boolean"}},"required":["mcp_elicitations","rules","sandbox_approval"],"type":"object"}},"required":["granular"],"title":"GranularAskForApproval","type":"object"}]},
    "sha256": "ef4537b1c7f7200cbf1082be18c66377eb6f883ee0f65741cab4983e4e27ca04"
   },
   "ClientInfo": {
    "schema": {"properties":{"name":{"type":"string"},"title":{"type":["string","null"]},"version":{"type":"string"}},"required":["name","version"],"type":"object"},
    "sha256": "fb8c1d3b688f80ca6018c94715eb0670dc09e6d908c5075f1ce1e1eb37bc15ea"
   },
   "Config": {
    "schema": {"additionalProperties":true,"properties":{"analytics":{"anyOf":[{"$ref":"#/definitions/AnalyticsConfig"},{"type":"null"}]},"approval_policy":{"anyOf":[{"$ref":"#/definitions/AskForApproval"},{"type":"null"}]},"approvals_reviewer":{"anyOf":[{"$ref":"#/definitions/ApprovalsReviewer"},{"type":"null"}],"description":"[UNSTABLE] Optional default for where approval requests are routed for review."},"apps":{"anyOf":[{"$ref":"#/definitions/AppsConfig"},{"type":"null"}],"default":null},"browser_use":{"anyOf":[{"$ref":"#/definitions/BrowserUseConfig"},{"type":"null"}]},"compact_prompt":{"type":["string","null"]},"computer_use":{"anyOf":[{"$ref":"#/definitions/ComputerUseConfig"},{"type":"null"}]},"desktop":{"additionalProperties":true,"type":["object","null"]},"developer_instructions":{"type":["string","null"]},"forced_chatgpt_workspace_id":{"anyOf":[{"$ref":"#/definitions/ForcedChatgptWorkspaceIds"},{"type":"null"}]},"forced_login_method":{"anyOf":[{"$ref":"#/definitions/ForcedLoginMethod"},{"type":"null"}]},"instructions":{"type":["string","null"]},"model":{"type":["string","null"]},"model_auto_compact_token_limit":{"format":"int64","type":["integer","null"]},"model_auto_compact_token_limit_scope":{"anyOf":[{"$ref":"#/definitions/AutoCompactTokenLimitScope"},{"type":"null"}]},"model_context_window":{"format":"int64","type":["integer","null"]},"model_provider":{"type":["string","null"]},"model_reasoning_effort":{"anyOf":[{"$ref":"#/definitions/ReasoningEffort"},{"type":"null"}]},"model_reasoning_summary":{"anyOf":[{"$ref":"#/definitions/ReasoningSummary"},{"type":"null"}]},"model_verbosity":{"anyOf":[{"$ref":"#/definitions/Verbosity"},{"type":"null"}]},"review_model":{"type":["string","null"]},"sandbox_mode":{"anyOf":[{"$ref":"#/definitions/SandboxMode"},{"type":"null"}]},"sandbox_workspace_write":{"anyOf":[{"$ref":"#/definitions/SandboxWorkspaceWrite"},{"type":"null"}]},"service_tier":{"type":["string","null"]},"tools":{"anyOf":[{"$ref":"#/definitions/ToolsV2"},{"type":"null"}]},"web_search":{"anyOf":[{"$ref":"#/definitions/WebSearchMode"},{"type":"null"}]}},"type":"object"},
    "sha256": "94704d673417ba0db7ce6a8a92c3b0b310c2fb6b4cfe1e17efdb531394b60e3a"
   },
   "ConfigReadParams": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"cwd":{"description":"Optional working directory to resolve project config layers. If specified, return the effective config as seen from that directory (i.e., including any project layers between `cwd` and the project/repo root).","type":["string","null"]},"includeLayers":{"type":"boolean"}},"title":"ConfigReadParams","type":"object"},
    "sha256": "30c0c8cf7aeba951a065e57291c07ff4c757089f918cb07ee7dcdf89a11cd6ff"
   },
   "ConfigReadResponse": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"config":{"$ref":"#/definitions/Config"},"layers":{"items":{"$ref":"#/definitions/ConfigLayer"},"type":["array","null"]},"origins":{"additionalProperties":{"$ref":"#/definitions/ConfigLayerMetadata"},"type":"object"}},"required":["config","origins"],"title":"ConfigReadResponse","type":"object"},
    "sha256": "029f95f54d1a41dd8bee7fb3cc4d23ecb38a6d07c112bb06c3c1df7174087c6b"
   },
   "ContextCompactedNotification": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","description":"Deprecated: Use `ContextCompaction` item type instead.","properties":{"threadId":{"type":"string"},"turnId":{"type":"string"}},"required":["threadId","turnId"],"title":"ContextCompactedNotification","type":"object"},
    "sha256": "42c45cf3e0e2548a23c32d5b1ff69fedac43df6c29e7b0665269914491cd2d22"
   },
   "ErrorNotification": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"error":{"$ref":"#/definitions/TurnError"},"threadId":{"type":"string"},"turnId":{"type":"string"},"willRetry":{"type":"boolean"}},"required":["error","threadId","turnId","willRetry"],"title":"ErrorNotification","type":"object"},
    "sha256": "6b56ada619755bf8522192bbe351db612fb7fd7853c239607874db9172e36e3a"
   },
   "ExperimentalFeature": {
    "schema": {"properties":{"announcement":{"description":"Announcement copy shown to users when the feature is introduced. Null when this feature is not in beta.","type":["string","null"]},"defaultEnabled":{"description":"Whether this feature is enabled by default.","type":"boolean"},"description":{"description":"Short summary describing what the feature does. Null when this feature is not in beta.","type":["string","null"]},"displayName":{"description":"User-facing display name shown in the experimental features UI. Null when this feature is not in beta.","type":["string","null"]},"enabled":{"description":"Whether this feature is currently enabled in the loaded config.","type":"boolean"},"name":{"description":"Stable key used in config.toml and CLI flag toggles.","type":"string"},"stage":{"allOf":[{"$ref":"#/definitions/ExperimentalFeatureStage"}],"description":"Lifecycle stage of this feature flag."}},"required":["defaultEnabled","enabled","name","stage"],"type":"object"},
    "sha256": "b62cfcde653ddb077beaa79a1e43b99debe5d6226b7368107b71e11ec26d38ba"
   },
   "ExperimentalFeatureListParams": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"cursor":{"description":"Opaque pagination cursor returned by a previous call.","type":["string","null"]},"limit":{"description":"Optional page size; defaults to a reasonable server-side value.","format":"uint32","minimum":0.0,"type":["integer","null"]},"threadId":{"description":"Optional loaded thread id. Pass this when showing feature state for an existing thread so enablement is computed from that thread's refreshed config, including project-local config for the thread's cwd.","type":["string","null"]}},"title":"ExperimentalFeatureListParams","type":"object"},
    "sha256": "dfd22e2b66c5cc628e3b1afe6516245bd7d650635257d201bce5f98a6aa12b77"
   },
   "ExperimentalFeatureListResponse": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"data":{"items":{"$ref":"#/definitions/ExperimentalFeature"},"type":"array"},"nextCursor":{"description":"Opaque cursor to pass to the next call to continue after the last item. If None, there are no more items to return.","type":["string","null"]}},"required":["data"],"title":"ExperimentalFeatureListResponse","type":"object"},
    "sha256": "b5b3bae8a289b2680ca9e1f66d48f4249c2bc0bf124794878008500b56aa8f4a"
   },
   "GetAccountRateLimitsParams": {
    "schema": {"description":"Usage-read capabilities of the requesting client, never inferred from its experiment arm.","properties":{"excludeResetCreditDetails":{"description":"Skip the separate reset-credit detail lookup for background usage polls. The usage response still includes the available count; omitted/false preserves detailed reads.","type":"boolean"},"supportsLunaReserve":{"description":"The client supports automatic Luna Reserve fallback. For eligible ChatGPT CLI users, allow the backend to record experiment exposure after ordinary usage is blocked.","type":"boolean"}},"type":"object"},
    "sha256": "e22f082de3dbcd39927de011dcb19dea04cc930e00af9792e9259f2745f8289e"
   },
   "GetAccountRateLimitsResponse": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"accountId":{"description":"Account associated with this usage snapshot, when supplied by the backend.","type":["string","null"]},"ordinaryUsageAllowed":{"description":"Backend permission for ordinary included usage, validated against the active account. Null means unavailable; clients must not infer recovery from percentages or reset times.","type":["boolean","null"]},"rateLimitResetCredits":{"anyOf":[{"$ref":"#/definitions/RateLimitResetCreditsSummary"},{"type":"null"}]},"rateLimitUpsell":{"description":"Optional backend-owned banner from the same usage read. Its nested keys retain the backend's snake_case contract; an absent banner leaves the client's existing UI unchanged."},"rateLimits":{"allOf":[{"$ref":"#/definitions/RateLimitSnapshot"}],"description":"Backward-compatible single-bucket view; mirrors the historical payload."},"rateLimitsByLimitId":{"additionalProperties":{"$ref":"#/definitions/RateLimitSnapshot"},"description":"Multi-bucket view keyed by metered `limit_id` (for example, `codex`).","type":["object","null"]}},"required":["rateLimits"],"title":"GetAccountRateLimitsResponse","type":"object"},
    "sha256": "8ff473d83102ebbc42dfe49ca98d2b5a015532b92ae91d3f1fa8840574892463"
   },
   "InitializeCapabilities": {
    "schema": {"description":"Client-declared capabilities negotiated during initialize.","properties":{"experimentalApi":{"default":false,"description":"Opt into receiving experimental API methods and fields.","type":"boolean"},"explicitGatewayOauth":{"description":"Use explicit gateway OAuth login instead of automatic browser authorization. Applies to this app-server's gateway runtime; later connections cannot undo it.","type":"boolean"},"extensions":{"additionalProperties":true,"description":"MCP extension settings declared by the app-server client.","type":["object","null"]},"mcpServerOpenaiFormElicitation":{"description":"Legacy opt-in for the `openai/form` MCP extension.\n\nNew clients should declare `openai/form` in [`Self::extensions`].","type":"boolean"},"optOutNotificationMethods":{"description":"Exact notification method names that should be suppressed for this connection (for example `thread/started`).","items":{"type":"string"},"type":["array","null"]},"requestAttestation":{"default":false,"description":"Opt into `attestation/generate` requests for upstream `x-oai-attestation`.","type":"boolean"},"requiredHumanApproval":{"description":"Present `humanCommand` approvals to a person and return only a one-time decision. Requires `experimentalApi`. Pending requests can be replayed to compatible clients.","type":"boolean"}},"type":"object"},
    "sha256": "fb9b5265befcc7f2117a409e374eed84232e4bcb82acdfe213f44bf6b7fb6b49"
   },
   "InitializeParams": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"capabilities":{"anyOf":[{"$ref":"#/definitions/InitializeCapabilities"},{"type":"null"}]},"clientInfo":{"$ref":"#/definitions/ClientInfo"}},"required":["clientInfo"],"title":"InitializeParams","type":"object"},
    "sha256": "be3df87e9dd841c4aa50c96c0988345f110fe4f065deea3b9215040fa4619c6e"
   },
   "InitializeResponse": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"codexHome":{"allOf":[{"$ref":"#/definitions/v2/AbsolutePathBuf"}],"description":"Absolute path to the server's $CODEX_HOME directory."},"platformFamily":{"description":"Platform family for the running app-server target, for example `\"unix\"` or `\"windows\"`.","type":"string"},"platformOs":{"description":"Operating system for the running app-server target, for example `\"macos\"`, `\"linux\"`, or `\"windows\"`.","type":"string"},"userAgent":{"type":"string"}},"required":["codexHome","platformFamily","platformOs","userAgent"],"title":"InitializeResponse","type":"object"},
    "sha256": "39483b05ceab221b3a7aefcaeb0bd729c08ebee7101d19aca022eb53f4a79955"
   },
   "ItemCompletedNotification": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"completedAtMs":{"description":"Unix timestamp (in milliseconds) when this item lifecycle completed.","format":"int64","type":"integer"},"item":{"$ref":"#/definitions/ThreadItem"},"threadId":{"type":"string"},"turnId":{"type":"string"}},"required":["completedAtMs","item","threadId","turnId"],"title":"ItemCompletedNotification","type":"object"},
    "sha256": "9a9ff4674892aef1e4c4ed91e5d12d12c70d0eaf128e7235a50cc47916a6a349"
   },
   "ItemStartedNotification": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"item":{"$ref":"#/definitions/ThreadItem"},"startedAtMs":{"description":"Unix timestamp (in milliseconds) when this item lifecycle started.","format":"int64","type":"integer"},"threadId":{"type":"string"},"turnId":{"type":"string"}},"required":["item","startedAtMs","threadId","turnId"],"title":"ItemStartedNotification","type":"object"},
    "sha256": "f38de520dc2ecac86a294f01bafad840df41de5a921994dd92a78216e5a913e9"
   },
   "ListMcpServerStatusParams": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"cursor":{"description":"Opaque pagination cursor returned by a previous call.","type":["string","null"]},"detail":{"anyOf":[{"$ref":"#/definitions/McpServerStatusDetail"},{"type":"null"}],"description":"Controls how much MCP inventory data to fetch for each server. Defaults to `Full` when omitted."},"limit":{"description":"Optional page size; defaults to a server-defined value.","format":"uint32","minimum":0.0,"type":["integer","null"]},"serverName":{"description":"Limit discovery to one server. With a thread ID, reuse that thread's MCP connection.","type":["string","null"]},"threadId":{"type":["string","null"]}},"title":"ListMcpServerStatusParams","type":"object"},
    "sha256": "972b12ae4aace593316f61d8e15ecab1ab25433e0ae0317fca126095449c6e0c"
   },
   "ListMcpServerStatusResponse": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"data":{"items":{"$ref":"#/definitions/McpServerStatus"},"type":"array"},"nextCursor":{"description":"Opaque cursor to pass to the next call to continue after the last item. If None, there are no more items to return.","type":["string","null"]}},"required":["data"],"title":"ListMcpServerStatusResponse","type":"object"},
    "sha256": "a05028124eb8f2ece2d1943e9a9d9bdada832d99bfb30ffabca7a03be4e35b3b"
   },
   "McpServerStatus": {
    "schema": {"properties":{"authStatus":{"$ref":"#/definitions/McpAuthStatus"},"httpOrigin":{"description":"HTTP origin of the effective configured endpoint, including plugin servers. Excludes credentials, path, query, and fragment; null for non-HTTP transports.","type":["string","null"]},"name":{"type":"string"},"pluginId":{"type":["string","null"]},"resourceTemplates":{"items":{"$ref":"#/definitions/ResourceTemplate"},"type":"array"},"resources":{"items":{"$ref":"#/definitions/Resource"},"type":"array"},"runtimeStatus":{"anyOf":[{"$ref":"#/definitions/McpServerConnectionStatus"},{"type":"null"}],"description":"Current thread-runtime connection state; null when unavailable or the configuration changed."},"serverCapabilities":{"description":"Capabilities advertised by the initialized MCP server; null when unavailable."},"serverInfo":{"anyOf":[{"$ref":"#/definitions/McpServerInfo"},{"type":"null"}]},"toolListMeta":{"description":"Opaque `_meta` from the first page of the corresponding MCP tool catalog. Null when unavailable."},"tools":{"additionalProperties":{"$ref":"#/definitions/Tool"},"type":"object"},"toolsError":{"description":"Tool discovery failed and no catalog was returned. Null when a catalog is returned, including cached or empty catalogs.","type":["string","null"]}},"required":["authStatus","name","resourceTemplates","resources","tools"],"type":"object"},
    "sha256": "7970d82692abbdd9ad90b749d1aba528e7d357ecf02fbe20eb87cf628a86129a"
   },
   "McpServerStatusDetail": {
    "schema": {"enum":["full","toolsAndAuthOnly"],"type":"string"},
    "sha256": "905c3a1d0094bbd2b368127b35ddda7857b82ff33222bac1894f024fb744565c"
   },
   "Model": {
    "schema": {"properties":{"additionalSpeedTiers":{"default":[],"description":"Deprecated: use `serviceTiers` instead.","items":{"type":"string"},"type":"array"},"availabilityNux":{"anyOf":[{"$ref":"#/definitions/ModelAvailabilityNux"},{"type":"null"}]},"availableAccessPrograms":{"anyOf":[{"$ref":"#/definitions/ModelAccessPrograms"},{"type":"null"}],"default":null,"description":"Null when the catalog does not provide access-program metadata."},"defaultReasoningEffort":{"$ref":"#/definitions/ReasoningEffort"},"defaultServiceTier":{"default":null,"description":"Catalog default service tier id for this model, when one is configured.","type":["string","null"]},"description":{"type":"string"},"displayName":{"type":"string"},"hidden":{"type":"boolean"},"id":{"type":"string"},"inputModalities":{"default":["text","image"],"items":{"$ref":"#/definitions/InputModality"},"type":"array"},"isDefault":{"type":"boolean"},"model":{"type":"string"},"modelSpecialty":{"default":null,"type":["string","null"]},"multiAgentVersion":{"anyOf":[{"$ref":"#/definitions/MultiAgentVersion"},{"type":"null"}],"description":"Multi-agent runtime declared by this model, when available."},"serviceTiers":{"default":[],"items":{"$ref":"#/definitions/ModelServiceTier"},"type":"array"},"supportedReasoningEfforts":{"items":{"$ref":"#/definitions/ReasoningEffortOption"},"type":"array"},"supportsPersonality":{"default":false,"description":"@deprecated Always false; models no longer support personality selection.","type":"boolean"},"upgrade":{"type":["string","null"]},"upgradeInfo":{"anyOf":[{"$ref":"#/definitions/ModelUpgradeInfo"},{"type":"null"}]}},"required":["defaultReasoningEffort","description","displayName","hidden","id","isDefault","model","supportedReasoningEfforts"],"type":"object"},
    "sha256": "3c44ddc0d04b8be99652cc5e0d2fcc198d09a29fc74293ec05064d916c9dcd02"
   },
   "ModelListParams": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"cursor":{"description":"Opaque pagination cursor returned by a previous call.","type":["string","null"]},"includeHidden":{"description":"When true, include models that are hidden from the default picker list.","type":["boolean","null"]},"limit":{"description":"Optional page size; defaults to a reasonable server-side value.","format":"uint32","minimum":0.0,"type":["integer","null"]}},"title":"ModelListParams","type":"object"},
    "sha256": "46a4463f6218045aa1e8fbcd4e67b93ffe25b2f9605419be4590a5b768206246"
   },
   "ModelListResponse": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"data":{"items":{"$ref":"#/definitions/Model"},"type":"array"},"nextCursor":{"description":"Opaque cursor to pass to the next call to continue after the last item. If None, there are no more items to return.","type":["string","null"]}},"required":["data"],"title":"ModelListResponse","type":"object"},
    "sha256": "ffb241c5e41dcd26235b966535f91a0f1a3026bf5d18e61cf2595d05172d1886"
   },
   "RateLimitSnapshot": {
    "schema": {"properties":{"credits":{"anyOf":[{"$ref":"#/definitions/CreditsSnapshot"},{"type":"null"}]},"individualLimit":{"anyOf":[{"$ref":"#/definitions/SpendControlLimitSnapshot"},{"type":"null"}]},"limitId":{"type":["string","null"]},"limitName":{"type":["string","null"]},"normalModelSlug":{"description":"Normal model whose display name and reasoning options describe this quota alias.","type":["string","null"]},"planType":{"anyOf":[{"$ref":"#/definitions/PlanType"},{"type":"null"}]},"primary":{"anyOf":[{"$ref":"#/definitions/RateLimitWindow"},{"type":"null"}]},"rateLimitReachedType":{"anyOf":[{"$ref":"#/definitions/RateLimitReachedType"},{"type":"null"}]},"secondary":{"anyOf":[{"$ref":"#/definitions/RateLimitWindow"},{"type":"null"}]},"spendControlReached":{"description":"Backend-reported spend-control state. `None` is unavailable, not a sparse-update recovery.","type":["boolean","null"]}},"type":"object"},
    "sha256": "1ce55e5166732cedb8e5b86951f480765c4a84eb741fa4038d3908fb71f221f1"
   },
   "RateLimitWindow": {
    "schema": {"properties":{"resetsAt":{"format":"int64","type":["integer","null"]},"usedPercent":{"format":"int32","type":"integer"},"windowDurationMins":{"format":"int64","type":["integer","null"]}},"required":["usedPercent"],"type":"object"},
    "sha256": "3d36041b1613f60e37d793429839f249d69b45b58b10379dc63581e605ccd51d"
   },
   "ReasoningEffort": {
    "schema": {"description":"A non-empty reasoning effort value advertised by the model.","minLength":1,"type":"string"},
    "sha256": "ef4a2f06613e927ccd6b309b4eeb4f267d8d59a49a192e419e0f425f9dd55360"
   },
   "ReasoningEffortOption": {
    "schema": {"properties":{"description":{"type":"string"},"reasoningEffort":{"$ref":"#/definitions/ReasoningEffort"}},"required":["description","reasoningEffort"],"type":"object"},
    "sha256": "8f39dd8ab994d7146c1430a4cd06552169887d9d6addd5fdb9ef84e0de027ef2"
   },
   "SandboxMode": {
    "schema": {"enum":["read-only","workspace-write","danger-full-access"],"type":"string"},
    "sha256": "640acba2b6bde486f5a7fbadd58ee01ea67506026a6a7bd93efb31ef0613db1d"
   },
   "SandboxPolicy": {
    "schema": {"oneOf":[{"properties":{"type":{"enum":["dangerFullAccess"],"title":"DangerFullAccessSandboxPolicyType","type":"string"}},"required":["type"],"title":"DangerFullAccessSandboxPolicy","type":"object"},{"properties":{"networkAccess":{"default":false,"type":"boolean"},"type":{"enum":["readOnly"],"title":"ReadOnlySandboxPolicyType","type":"string"}},"required":["type"],"title":"ReadOnlySandboxPolicy","type":"object"},{"properties":{"networkAccess":{"allOf":[{"$ref":"#/definitions/NetworkAccess"}],"default":"restricted"},"type":{"enum":["externalSandbox"],"title":"ExternalSandboxSandboxPolicyType","type":"string"}},"required":["type"],"title":"ExternalSandboxSandboxPolicy","type":"object"},{"properties":{"excludeSlashTmp":{"default":false,"type":"boolean"},"excludeTmpdirEnvVar":{"default":false,"type":"boolean"},"networkAccess":{"default":false,"type":"boolean"},"type":{"enum":["workspaceWrite"],"title":"WorkspaceWriteSandboxPolicyType","type":"string"},"writableRoots":{"default":[],"items":{"$ref":"#/definitions/AbsolutePathBuf"},"type":"array"}},"required":["type"],"title":"WorkspaceWriteSandboxPolicy","type":"object"}]},
    "sha256": "9cb9ad9af9bbb6b7f29152c0f9d6e8682c8dfd52283b70152efee7caeecfd2e5"
   },
   "Thread": {
    "schema": {"properties":{"agentNickname":{"description":"Optional random unique nickname assigned to an AgentControl-spawned sub-agent.","type":["string","null"]},"agentRole":{"description":"Optional role (agent_role) assigned to an AgentControl-spawned sub-agent.","type":["string","null"]},"canAcceptDirectInput":{"description":"Whether the app server accepts direct turn input for this loaded thread. `None` means the capability is unavailable, such as for an unloaded stored thread.","type":["boolean","null"]},"cliVersion":{"description":"Version of the CLI that created the thread.","type":"string"},"createdAt":{"description":"Unix timestamp (in seconds) when the thread was created.","format":"int64","type":"integer"},"cwd":{"allOf":[{"$ref":"#/definitions/AbsolutePathBuf"}],"description":"Working directory captured for the thread."},"daybreakEnabled":{"description":"Saved Daybreak choice, independent of turn execution. Null if unset.","type":["boolean","null"]},"environments":{"default":null,"description":"Current environments for a loaded thread, in priority order, primary first. `null` means the thread is not loaded or the server does not expose its selection. An empty list means no environments are selected. This does not report connection status.","items":{"$ref":"#/definitions/ThreadEnvironment"},"type":["array","null"]},"ephemeral":{"description":"Whether the thread is ephemeral and should not be materialized on disk.","type":"boolean"},"extra":{"anyOf":[{"$ref":"#/definitions/ThreadExtra"},{"type":"null"}],"description":"Optional implementation-specific thread data."},"forkedFromId":{"description":"Source thread id when this thread was created by forking another thread.","type":["string","null"]},"gitInfo":{"anyOf":[{"$ref":"#/definitions/GitInfo"},{"type":"null"}],"description":"Optional Git metadata captured when the thread was created."},"historyMode":{"allOf":[{"$ref":"#/definitions/ThreadHistoryMode"}],"default":"legacy","description":"Persisted thread history contract selected when this thread was created."},"id":{"description":"Identifier for this thread. Codex-generated thread IDs are UUIDv7.","type":"string"},"model":{"description":"Current configured model when loaded, otherwise the latest persisted model. Null when unavailable. This is not per-turn execution telemetry.","type":["string","null"]},"modelProvider":{"description":"Model provider used for this thread (for example, 'openai').","type":"string"},"name":{"description":"Optional user-facing thread title.","type":["string","null"]},"originator":{"description":"Originator recorded when the thread was created, independent of its current client or executor. Null when the recorded originator is unavailable.","type":["string","null"]},"parentThreadId":{"description":"The ID of the parent thread. This will only be set if this thread is a subagent.","type":["string","null"]},"path":{"description":"[UNSTABLE] Path to the thread on disk.","type":["string","null"]},"preview":{"description":"Usually the first user message in the thread, if available.","type":"string"},"projectId":{"description":"Canonical project assignment owned by app-server, if any.","type":["string","null"]},"reasoningEffort":{"anyOf":[{"$ref":"#/definitions/ReasoningEffort"},{"type":"null"}],"description":"Current configured reasoning effort when loaded, otherwise the latest persisted effort. Null when unset or unavailable. This is not per-turn execution telemetry."},"recencyAt":{"description":"Unix timestamp (in seconds) used for thread recency ordering.","format":"int64","type":["integer","null"]},"section":{"anyOf":[{"$ref":"#/definitions/ThreadSection"},{"type":"null"}],"default":null,"description":"The independently persisted section selected for this thread, if any."},"sectionEnteredAt":{"default":null,"description":"Unix timestamp in seconds when the thread entered its current section.","format":"int64","type":["integer","null"]},"sessionId":{"description":"Session id shared by threads that belong to the same session tree.","type":"string"},"source":{"allOf":[{"$ref":"#/definitions/SessionSource"}],"description":"Origin of the thread (CLI, VSCode, codex exec, codex app-server, etc.)."},"status":{"allOf":[{"$ref":"#/definitions/ThreadStatus"}],"description":"Current runtime status for the thread."},"threadSource":{"anyOf":[{"$ref":"#/definitions/ThreadSource"},{"type":"null"}],"description":"Optional analytics source classification for this thread."},"turns":{"description":"Only populated on `thread/resume`, `thread/fork`, and `thread/read` (when `includeTurns` is true) responses. For all other responses and notifications returning a Thread, the turns field will be an empty list.","items":{"$ref":"#/definitions/Turn"},"type":"array"},"updatedAt":{"description":"Unix timestamp (in seconds) when the thread was last updated.","format":"int64","type":"integer"}},"required":["cliVersion","createdAt","cwd","ephemeral","id","modelProvider","preview","projectId","sessionId","source","status","turns","updatedAt"],"type":"object"},
    "sha256": "27b49c35ce83976dc22bea28e6d0178b9eca4a82290325b175eb96108b02ed6e"
   },
   "ThreadItem": {
    "schema": {"description":"A thread item and its recorded lifecycle times. The payload stays flat on the wire.","oneOf":[{"properties":{"clientId":{"type":["string","null"]},"content":{"items":{"$ref":"#/definitions/UserInput"},"type":"array"},"id":{"type":"string"},"type":{"enum":["userMessage"],"title":"UserMessageThreadItemType","type":"string"}},"required":["content","id","type"],"title":"UserMessageThreadItem","type":"object"},{"properties":{"fragments":{"items":{"$ref":"#/definitions/HookPromptFragment"},"type":"array"},"id":{"type":"string"},"type":{"enum":["hookPrompt"],"title":"HookPromptThreadItemType","type":"string"}},"required":["fragments","id","type"],"title":"HookPromptThreadItem","type":"object"},{"properties":{"delivery":{"anyOf":[{"$ref":"#/definitions/AgentMessageDelivery"},{"type":"null"}],"default":null},"id":{"type":"string"},"memoryCitation":{"anyOf":[{"$ref":"#/definitions/MemoryCitation"},{"type":"null"}],"default":null},"phase":{"anyOf":[{"$ref":"#/definitions/MessagePhase"},{"type":"null"}],"default":null},"questions":{"default":null,"items":{"$ref":"#/definitions/AsyncUserInputQuestion"},"type":["array","null"]},"text":{"type":"string"},"type":{"enum":["agentMessage"],"title":"AgentMessageThreadItemType","type":"string"}},"required":["id","text","type"],"title":"AgentMessageThreadItem","type":"object"},{"properties":{"id":{"type":"string"},"name":{"type":"string"},"namespace":{"type":["string","null"]},"output":{"$ref":"#/definitions/FunctionCallOutputBody"},"type":{"enum":["functionCallOutput"],"title":"FunctionCallOutputThreadItemType","type":"string"}},"required":["id","name","output","type"],"title":"FunctionCallOutputThreadItem","type":"object"},{"description":"EXPERIMENTAL - proposed plan item content. The completed plan item is authoritative and may not match the concatenation of `PlanDelta` text.","properties":{"id":{"type":"string"},"text":{"type":"string"},"type":{"enum":["plan"],"title":"PlanThreadItemType","type":"string"}},"required":["id","text","type"],"title":"PlanThreadItem","type":"object"},{"properties":{"content":{"default":[],"items":{"type":"string"},"type":"array"},"id":{"type":"string"},"summary":{"default":[],"items":{"type":"string"},"type":"array"},"type":{"enum":["reasoning"],"title":"ReasoningThreadItemType","type":"string"}},"required":["id","type"],"title":"ReasoningThreadItem","type":"object"},{"properties":{"aggregatedOutput":{"description":"The command's output, aggregated from stdout and stderr.","type":["string","null"]},"command":{"description":"The command to be executed.","type":"string"},"commandActions":{"description":"A best-effort parsing of the command to understand the action(s) it will perform. This returns a list of CommandAction objects because a single shell command may be composed of many commands piped together.","items":{"$ref":"#/definitions/CommandAction"},"type":"array"},"cwd":{"allOf":[{"$ref":"#/definitions/LegacyAppPathString"}],"description":"The command's working directory."},"durationMs":{"description":"The duration of the command execution in milliseconds.","format":"int64","type":["integer","null"]},"exitCode":{"description":"The command's exit code.","format":"int32","type":["integer","null"]},"id":{"type":"string"},"pluginId":{"default":null,"description":"Trusted first-party plugin id when this command resolves to one plugin script.","type":["string","null"]},"processId":{"description":"Identifier for the underlying PTY process (when available).","type":["string","null"]},"scriptPath":{"default":null,"description":"Safe plugin-relative path when this command resolves to one plugin script.","type":["string","null"]},"source":{"allOf":[{"$ref":"#/definitions/CommandExecutionSource"}],"default":"agent"},"status":{"$ref":"#/definitions/CommandExecutionStatus"},"type":{"enum":["commandExecution"],"title":"CommandExecutionThreadItemType","type":"string"}},"required":["command","commandActions","cwd","id","status","type"],"title":"CommandExecutionThreadItem","type":"object"},{"properties":{"changes":{"items":{"$ref":"#/definitions/FileUpdateChange"},"type":"array"},"id":{"type":"string"},"status":{"$ref":"#/definitions/PatchApplyStatus"},"type":{"enum":["fileChange"],"title":"FileChangeThreadItemType","type":"string"}},"required":["changes","id","status","type"],"title":"FileChangeThreadItem","type":"object"},{"properties":{"appContext":{"anyOf":[{"$ref":"#/definitions/McpToolCallAppContext"},{"type":"null"}]},"arguments":true,"durationMs":{"description":"The duration of the MCP tool call in milliseconds.","format":"int64","type":["integer","null"]},"error":{"anyOf":[{"$ref":"#/definitions/McpToolCallError"},{"type":"null"}]},"id":{"type":"string"},"mcpAppResourceUri":{"description":"Legacy compatibility field; prefer `mcpAppUi.resourceUri` when available.","type":["string","null"]},"mcpAppUi":{"anyOf":[{"$ref":"#/definitions/McpAppUi"},{"type":"null"}],"description":"Presentation captured from the invoked descriptor; absent in older history."},"pluginId":{"type":["string","null"]},"readOnlyHint":{"type":["boolean","null"]},"result":{"anyOf":[{"$ref":"#/definitions/McpToolCallResult"},{"type":"null"}]},"server":{"type":"string"},"status":{"$ref":"#/definitions/McpToolCallStatus"},"tool":{"type":"string"},"type":{"enum":["mcpToolCall"],"title":"McpToolCallThreadItemType","type":"string"}},"required":["arguments","id","server","status","tool","type"],"title":"McpToolCallThreadItem","type":"object"},{"properties":{"arguments":true,"contentItems":{"items":{"$ref":"#/definitions/DynamicToolCallOutputContentItem"},"type":["array","null"]},"durationMs":{"description":"The duration of the dynamic tool call in milliseconds.","format":"int64","type":["integer","null"]},"id":{"type":"string"},"namespace":{"type":["string","null"]},"status":{"$ref":"#/definitions/DynamicToolCallStatus"},"success":{"type":["boolean","null"]},"tool":{"type":"string"},"type":{"enum":["dynamicToolCall"],"title":"DynamicToolCallThreadItemType","type":"string"}},"required":["arguments","id","status","tool","type"],"title":"DynamicToolCallThreadItem","type":"object"},{"properties":{"agentsStates":{"additionalProperties":{"$ref":"#/definitions/CollabAgentState"},"description":"Last known status of the target agents, when available.","type":"object"},"id":{"description":"Unique identifier for this collab tool call.","type":"string"},"model":{"description":"Model requested for the spawned agent, when applicable.","type":["string","null"]},"prompt":{"description":"Prompt text sent as part of the collab tool call, when available.","type":["string","null"]},"reasoningEffort":{"anyOf":[{"$ref":"#/definitions/ReasoningEffort"},{"type":"null"}],"description":"Reasoning effort requested for the spawned agent, when applicable."},"receiverThreadIds":{"description":"Thread ID of the receiving agent, when applicable. In case of spawn operation, this corresponds to the newly spawned agent.","items":{"type":"string"},"type":"array"},"senderThreadId":{"description":"Thread ID of the agent issuing the collab request.","type":"string"},"status":{"allOf":[{"$ref":"#/definitions/CollabAgentToolCallStatus"}],"description":"Current status of the collab tool call."},"tool":{"allOf":[{"$ref":"#/definitions/CollabAgentTool"}],"description":"Name of the collab tool that was invoked."},"type":{"enum":["collabAgentToolCall"],"title":"CollabAgentToolCallThreadItemType","type":"string"}},"required":["agentsStates","id","receiverThreadIds","senderThreadId","status","tool","type"],"title":"CollabAgentToolCallThreadItem","type":"object"},{"properties":{"agentPath":{"type":"string"},"agentThreadId":{"type":"string"},"id":{"type":"string"},"kind":{"$ref":"#/definitions/SubAgentActivityKind"},"model":{"description":"Resolved model at sub-agent creation; absent from older records and other activities.","type":["string","null"]},"reasoningEffort":{"anyOf":[{"$ref":"#/definitions/ReasoningEffort"},{"type":"null"}],"description":"Resolved reasoning effort at sub-agent creation, when known."},"type":{"enum":["subAgentActivity"],"title":"SubAgentActivityThreadItemType","type":"string"}},"required":["agentPath","agentThreadId","id","kind","type"],"title":"SubAgentActivityThreadItem","type":"object"},{"properties":{"action":{"anyOf":[{"$ref":"#/definitions/WebSearchAction"},{"type":"null"}]},"id":{"type":"string"},"query":{"type":"string"},"results":{"default":null,"description":"Structured search results returned out-of-band by standalone web search.\n\nThese stay as opaque JSON at the extension/app-server boundary so new result fields and result types can pass through without a Codex release.","items":true,"type":["array","null"]},"type":{"enum":["webSearch"],"title":"WebSearchThreadItemType","type":"string"}},"required":["id","query","type"],"title":"WebSearchThreadItem","type":"object"},{"properties":{"id":{"type":"string"},"path":{"$ref":"#/definitions/LegacyAppPathString"},"type":{"enum":["imageView"],"title":"ImageViewThreadItemType","type":"string"}},"required":["id","path","type"],"title":"ImageViewThreadItem","type":"object"},{"description":"Display item emitted by the interruptible `clock.sleep` tool.","properties":{"durationMs":{"format":"uint64","minimum":0.0,"type":"integer"},"id":{"type":"string"},"type":{"enum":["sleep"],"title":"SleepThreadItemType","type":"string"}},"required":["durationMs","id","type"],"title":"SleepThreadItem","type":"object"},{"anyOf":[{"properties":{"fileId":{"type":"string"}},"required":["fileId"],"title":"FileIdThreadItem","type":"object"},{"properties":{"result":{"type":"string"}},"required":["result"],"title":"ResultThreadItem","type":"object"}],"description":"Either inline generated-image data or its durable attachment-store identity.\n\n`File` must remain first so rollouts written during the migration, which contain both an empty `result` and a `fileId`, retain the file reference when deserialized.","properties":{"failure":{"anyOf":[{"$ref":"#/definitions/ImageGenerationFailure"},{"type":"null"}],"default":null},"generationId":{"default":null,"description":"Image generation identifier for the generated image, when provided by the image backend.","type":["string","null"]},"id":{"type":"string"},"inputImages":{"description":"Observed local inputs for a completed generation, absent on older items.","items":{"$ref":"#/definitions/ImageGenerationInputImage"},"type":"array"},"revisedPrompt":{"type":["string","null"]},"savedPath":{"anyOf":[{"$ref":"#/definitions/AbsolutePathBuf"},{"type":"null"}]},"status":{"type":"string"},"transparentBackground":{"default":null,"type":["boolean","null"]},"type":{"enum":["imageGeneration"],"title":"ImageGenerationThreadItemType","type":"string"}},"required":["id","status","type"],"title":"ImageGenerationThreadItem","type":"object"},{"properties":{"id":{"type":"string"},"review":{"type":"string"},"type":{"enum":["enteredReviewMode"],"title":"EnteredReviewModeThreadItemType","type":"string"}},"required":["id","review","type"],"title":"EnteredReviewModeThreadItem","type":"object"},{"properties":{"id":{"type":"string"},"review":{"type":"string"},"type":{"enum":["exitedReviewMode"],"title":"ExitedReviewModeThreadItemType","type":"string"}},"required":["id","review","type"],"title":"ExitedReviewModeThreadItem","type":"object"},{"properties":{"id":{"type":"string"},"type":{"enum":["contextCompaction"],"title":"ContextCompactionThreadItemType","type":"string"}},"required":["id","type"],"title":"ContextCompactionThreadItem","type":"object"}],"properties":{"completedAtMs":{"default":null,"description":"Unix timestamp in milliseconds when the item completed, if recorded.","format":"int64","type":["integer","null"]},"startedAtMs":{"default":null,"description":"Unix timestamp in milliseconds when the item started, if recorded.","format":"int64","type":["integer","null"]}},"type":"object"},
    "sha256": "97e715c5db152ebe660b66f6975bf7d6105675051dba439ce27f469e0f520bc0"
   },
   "ThreadStartParams": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"allowProviderModelFallback":{"description":"Allow a provider with an authoritative static model catalog to replace an unavailable requested model with its default.","type":"boolean"},"approvalPolicy":{"anyOf":[{"$ref":"#/definitions/AskForApproval"},{"type":"null"}]},"approvalsReviewer":{"anyOf":[{"$ref":"#/definitions/ApprovalsReviewer"},{"type":"null"}],"description":"Override where approval requests are routed for review on this thread and subsequent turns."},"baseInstructions":{"type":["string","null"]},"config":{"additionalProperties":true,"type":["object","null"]},"cwd":{"type":["string","null"]},"daybreakEnabled":{"description":"Initial Daybreak choice for this persistent thread. Omitted or null leaves it unset. This does not select a turn's `cyberAccessProgram` or grant access. Not supported for ephemeral threads.","type":["boolean","null"]},"developerInstructions":{"type":["string","null"]},"dynamicTools":{"default":null,"items":{"$ref":"#/definitions/DynamicToolSpec"},"type":["array","null"]},"environments":{"description":"Optional sticky environments for this thread.\n\nOmitted selects the default environment when environment access is enabled. Empty disables environment access for turns that do not provide a turn override. Non-empty selects the first environment as the current turn environment.","items":{"$ref":"#/definitions/TurnEnvironmentParams"},"type":["array","null"]},"ephemeral":{"type":["boolean","null"]},"experimentalRawEvents":{"description":"If true, opt into emitting raw Responses API items on the event stream. This is for internal use only (e.g. Codex Cloud).","type":"boolean"},"historyMode":{"anyOf":[{"$ref":"#/definitions/ThreadHistoryMode"},{"type":"null"}],"description":"Persisted thread history contract to use for this new thread."},"mockExperimentalField":{"description":"Test-only experimental field used to validate experimental gating and schema filtering behavior in a stable way.","type":["string","null"]},"model":{"type":["string","null"]},"modelProvider":{"type":["string","null"]},"multiAgentMode":{"anyOf":[{"$ref":"#/definitions/MultiAgentMode"},{"type":"null"}],"description":"@deprecated Ignored. Use Ultra reasoning effort for proactive multi-agent behavior."},"permissions":{"description":"Named profile id for this thread. Cannot be combined with `sandbox`.","type":["string","null"]},"personality":{"anyOf":[{"$ref":"#/definitions/Personality"},{"type":"null"}],"description":"@deprecated `friendly` and `pragmatic` no longer select a style."},"projectId":{"description":"Optional project identity for this new thread. Durable threads persist the assignment; ephemeral threads expose it only in live responses.","type":["string","null"]},"runtimeWorkspaceRoots":{"description":"Replace the thread's runtime workspace roots. Paths must be absolute.","items":{"$ref":"#/definitions/AbsolutePathBuf"},"type":["array","null"]},"sandbox":{"anyOf":[{"$ref":"#/definitions/SandboxMode"},{"type":"null"}]},"selectedCapabilityRoots":{"description":"Capability roots selected for this thread by the hosting platform.","items":{"$ref":"#/definitions/SelectedCapabilityRoot"},"type":["array","null"]},"serviceName":{"type":["string","null"]},"serviceTier":{"type":["string","null"]},"sessionStartSource":{"anyOf":[{"$ref":"#/definitions/ThreadStartSource"},{"type":"null"}]},"threadSource":{"anyOf":[{"$ref":"#/definitions/ThreadSource"},{"type":"null"}],"description":"Optional client-supplied analytics source classification for this thread."}},"title":"ThreadStartParams","type":"object"},
    "sha256": "2ff45fcd25776cc6e7d32dee1fa1c8daa53365250b76308dfa0f989c7b420ba0"
   },
   "ThreadStartResponse": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"activePermissionProfile":{"anyOf":[{"$ref":"#/definitions/ActivePermissionProfile"},{"type":"null"}],"default":null,"description":"Named or implicit built-in profile that produced the active permissions, when known."},"approvalPolicy":{"$ref":"#/definitions/AskForApproval"},"approvalsReviewer":{"allOf":[{"$ref":"#/definitions/ApprovalsReviewer"}],"description":"Reviewer currently used for approval requests on this thread."},"cwd":{"$ref":"#/definitions/AbsolutePathBuf"},"disabledPluginIds":{"default":[],"description":"Saved list of disabled plugin IDs. Does not yet filter plugin capabilities.","items":{"type":"string"},"type":"array"},"instructionSources":{"default":[],"description":"Environment-native paths to instruction source files currently loaded for this thread.","items":{"$ref":"#/definitions/LegacyAppPathString"},"type":"array"},"model":{"type":"string"},"modelProvider":{"type":"string"},"multiAgentMode":{"allOf":[{"$ref":"#/definitions/MultiAgentMode"}],"default":"explicitRequestOnly","description":"@deprecated Always `explicitRequestOnly`. Use `reasoningEffort` for Ultra behavior."},"reasoningEffort":{"anyOf":[{"$ref":"#/definitions/ReasoningEffort"},{"type":"null"}]},"runtimeWorkspaceRoots":{"default":[],"description":"Thread-scoped runtime workspace roots used to materialize `:workspace_roots`.","items":{"$ref":"#/definitions/AbsolutePathBuf"},"type":"array"},"sandbox":{"allOf":[{"$ref":"#/definitions/SandboxPolicy"}],"description":"Legacy sandbox policy retained for compatibility. Experimental clients should prefer `activePermissionProfile` for profile provenance."},"serviceTier":{"type":["string","null"]},"thread":{"$ref":"#/definitions/Thread"}},"required":["approvalPolicy","approvalsReviewer","cwd","model","modelProvider","sandbox","thread"],"title":"ThreadStartResponse","type":"object"},
    "sha256": "577b24c64abf172d86319eff89bd91c57f2006e1c200e2bd6e87a650b1312bf3"
   },
   "ThreadStartedNotification": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"thread":{"$ref":"#/definitions/Thread"}},"required":["thread"],"title":"ThreadStartedNotification","type":"object"},
    "sha256": "a90ae5a8d6947c9646d1a04d164268012bb313eb2e36a9986406f84adb87b626"
   },
   "ThreadTokenUsage": {
    "schema": {"properties":{"last":{"$ref":"#/definitions/TokenUsageBreakdown"},"modelContextWindow":{"format":"int64","type":["integer","null"]},"total":{"$ref":"#/definitions/TokenUsageBreakdown"}},"required":["last","total"],"type":"object"},
    "sha256": "80218bcdd0faa09d865c4febcd67eaf0dcaec91a7920ffd475402b53851b8e2c"
   },
   "ThreadTokenUsageUpdatedNotification": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"threadId":{"type":"string"},"tokenUsage":{"$ref":"#/definitions/ThreadTokenUsage"},"turnId":{"type":"string"}},"required":["threadId","tokenUsage","turnId"],"title":"ThreadTokenUsageUpdatedNotification","type":"object"},
    "sha256": "b813211310ee3e1dba1bc391e9967852680dc2ae7da10972a5998d6b755fc39f"
   },
   "TokenUsageBreakdown": {
    "schema": {"properties":{"cacheWriteInputTokens":{"default":0,"format":"int64","type":"integer"},"cachedInputTokens":{"format":"int64","type":"integer"},"inputTokens":{"format":"int64","type":"integer"},"outputTokens":{"format":"int64","type":"integer"},"reasoningOutputTokens":{"format":"int64","type":"integer"},"totalTokens":{"format":"int64","type":"integer"}},"required":["cachedInputTokens","inputTokens","outputTokens","reasoningOutputTokens","totalTokens"],"type":"object"},
    "sha256": "df2fcd5f3bd2ad1ee8e42a5540862971b92a4bd4e2c787679d9baf27f17bf28c"
   },
   "Turn": {
    "schema": {"properties":{"completedAt":{"description":"Unix timestamp (in seconds) when the turn completed.","format":"int64","type":["integer","null"]},"durationMs":{"description":"Duration between turn start and completion in milliseconds, if known.","format":"int64","type":["integer","null"]},"error":{"anyOf":[{"$ref":"#/definitions/TurnError"},{"type":"null"}],"description":"Error associated with a failed or interrupted turn."},"id":{"description":"Identifier for this turn. Codex-generated turn IDs are UUIDv7.","type":"string"},"items":{"description":"Thread items currently included in this turn payload.","items":{"$ref":"#/definitions/ThreadItem"},"type":"array"},"itemsView":{"allOf":[{"$ref":"#/definitions/TurnItemsView"}],"default":"full","description":"Describes how much of `items` has been loaded for this turn."},"rootTurnId":{"description":"ID of the first turn in the chain of work that led to this turn. Pass this as `rootTurnId` when starting work on behalf of this turn. May be null in older history or a `review/start` response.","type":["string","null"]},"startedAt":{"description":"Unix timestamp (in seconds) when the turn started.","format":"int64","type":["integer","null"]},"status":{"$ref":"#/definitions/TurnStatus"}},"required":["id","items","status"],"type":"object"},
    "sha256": "7d43c56f92505d528bfdf39162a8136ae97f101c66e05a0e80c712fa79f2199f"
   },
   "TurnCompletedNotification": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"threadId":{"type":"string"},"turn":{"$ref":"#/definitions/Turn"}},"required":["threadId","turn"],"title":"TurnCompletedNotification","type":"object"},
    "sha256": "8ef06bbe10d65f5b2ba418284154074202fbd817dd0f3e3f3856b66fafda263e"
   },
   "TurnError": {
    "schema": {"properties":{"additionalDetails":{"default":null,"type":["string","null"]},"codexErrorInfo":{"anyOf":[{"$ref":"#/definitions/CodexErrorInfo"},{"type":"null"}]},"message":{"type":"string"},"misalignment":{"anyOf":[{"$ref":"#/definitions/MisalignmentErrorDetails"},{"type":"null"}],"default":null,"description":"Optional public explanation and continuation instruction for a misalignment block."}},"required":["message"],"type":"object"},
    "sha256": "294eed90068be0318736925c489341f348c2524d3a0de9290264f6e8db24cb75"
   },
   "TurnStartParams": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"additionalContext":{"additionalProperties":{"$ref":"#/definitions/AdditionalContextEntry"},"description":"Optional client-provided context fragments keyed by an opaque source identifier.","type":["object","null"]},"approvalPolicy":{"anyOf":[{"$ref":"#/definitions/AskForApproval"},{"type":"null"}],"description":"Override the approval policy for this turn and subsequent turns."},"approvalsReviewer":{"anyOf":[{"$ref":"#/definitions/ApprovalsReviewer"},{"type":"null"}],"description":"Override where approval requests are routed for review on this turn and subsequent turns."},"clientUserMessageId":{"type":["string","null"]},"collaborationMode":{"anyOf":[{"$ref":"#/definitions/CollaborationMode"},{"type":"null"}],"description":"EXPERIMENTAL - Set a pre-set collaboration mode. Takes precedence over model, reasoning_effort, and developer instructions if set.\n\nFor `collaboration_mode.settings.developer_instructions`, `null` means \"use the built-in instructions for the selected mode\"."},"cwd":{"description":"Override the working directory for this turn and subsequent turns.","type":["string","null"]},"cyberAccessProgram":{"anyOf":[{"$ref":"#/definitions/CyberAccessProgram"},{"type":"null"}],"description":"EXPERIMENTAL - Request an authorized cyber program for this turn. Omission preserves automatic behavior. This does not grant access."},"disabledPluginIds":{"description":"Replace this thread's disabled plugin IDs. Omitted/null preserves the list; [] clears it.","items":{"type":"string"},"type":["array","null"]},"effort":{"anyOf":[{"$ref":"#/definitions/ReasoningEffort"},{"type":"null"}],"description":"Override the reasoning effort for this turn and subsequent turns."},"environments":{"description":"Optional environments for this turn and subsequent turns.\n\nOmitted uses the thread sticky environments. Empty disables environment access for this turn. Non-empty selects the first environment as the current turn environment for this turn.","items":{"$ref":"#/definitions/TurnEnvironmentParams"},"type":["array","null"]},"input":{"items":{"$ref":"#/definitions/UserInput"},"type":"array"},"model":{"description":"Override the model for this turn and subsequent turns.","type":["string","null"]},"multiAgentMode":{"anyOf":[{"$ref":"#/definitions/MultiAgentMode"},{"type":"null"}],"description":"@deprecated Ignored. Use `effort: \"ultra\"` for proactive multi-agent behavior."},"outputSchema":{"description":"Optional JSON Schema used to constrain the final assistant message for this turn."},"parentTurnId":{"description":"ID of the turn that caused this new turn to start.\n\nSet this when starting work on behalf of another turn, such as delegated work in a different thread. Leave unset for work started directly by the user. Ignored when this request adds input to an active turn.","type":["string","null"]},"permissions":{"description":"Select a named permissions profile id for this turn and subsequent turns. Cannot be combined with `sandboxPolicy`.","type":["string","null"]},"personality":{"anyOf":[{"$ref":"#/definitions/Personality"},{"type":"null"}],"description":"@deprecated `friendly` and `pragmatic` no longer select a style. Changing this does not rewrite the thread's existing instructions."},"responsesapiClientMetadata":{"additionalProperties":{"type":"string"},"description":"Optional metadata to enrich Codex's ResponsesAPI turn metadata. Replaces unprotected client-provided entries when supplied; an empty map clears them.\n\nEntries are flattened into the JSON string sent as `client_metadata[\"x-codex-turn-metadata\"]` on ResponsesAPI HTTP and websocket requests.\n\nThey are not sent as top-level ResponsesAPI `client_metadata` keys, and reserved keys such as `session_id`, `thread_id`, `turn_id`, and `window_id` cannot be overridden.","type":["object","null"]},"responsesapiClientMetadataPatch":{"additionalProperties":{"type":"string"},"description":"Merge entries into the ResponsesAPI turn metadata without removing existing entries. Applied after `responsesapiClientMetadata` if both are provided; reserved keys remain protected.","type":["object","null"]},"rootTurnId":{"description":"ID of the first turn in the chain of work that led to this new turn.\n\nWhen setting `parentTurnId`, set this to the parent turn's `rootTurnId` when known. This keeps descendant work attributed to the original turn. If omitted, the new turn becomes its own root. Ignored when this request adds input to an active turn.","type":["string","null"]},"runtimeWorkspaceRoots":{"description":"Replace the thread's runtime workspace roots for this turn and subsequent turns. Paths must be absolute.","items":{"$ref":"#/definitions/AbsolutePathBuf"},"type":["array","null"]},"sandboxPolicy":{"anyOf":[{"$ref":"#/definitions/SandboxPolicy"},{"type":"null"}],"description":"Override the sandbox policy for this turn and subsequent turns."},"serviceTier":{"description":"Override the service tier for this turn and subsequent turns.","type":["string","null"]},"serviceTierForTurn":{"description":"Override the service tier only when this request starts a new turn. Use \"default\" for standard speed. Omitted or null inherits the thread's tier. Does not change the thread's tier or a turn being steered.","type":["string","null"]},"summary":{"anyOf":[{"$ref":"#/definitions/ReasoningSummary"},{"type":"null"}],"description":"Override the reasoning summary for this turn and subsequent turns."},"threadId":{"type":"string"},"toolOutput":{"anyOf":[{"$ref":"#/definitions/TurnToolOutput"},{"type":"null"}]},"turnTrigger":{"description":"Optional source classification for the caller that starts this turn. Ignored when this request steers an already-active turn.","type":["string","null"]}},"required":["input","threadId"],"title":"TurnStartParams","type":"object"},
    "sha256": "e0a131346c64f865feff1102083d1db703857ac8826c5bc164ed526fb495a8dd"
   },
   "TurnStartResponse": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"turn":{"$ref":"#/definitions/Turn"}},"required":["turn"],"title":"TurnStartResponse","type":"object"},
    "sha256": "574c986edc97ac0c79accdaa4d9d308613fbcfac050f64f7d9b2bd2b256cc7c0"
   },
   "TurnStartedNotification": {
    "schema": {"$schema":"http://json-schema.org/draft-07/schema#","properties":{"threadId":{"type":"string"},"turn":{"$ref":"#/definitions/Turn"}},"required":["threadId","turn"],"title":"TurnStartedNotification","type":"object"},
    "sha256": "03bea4c45b7c61bce2e23f0af1ff657e4538f26daf21b8eff4b6410ecf8a21d7"
   },
   "TurnStatus": {
    "schema": {"enum":["completed","interrupted","failed","inProgress"],"type":"string"},
    "sha256": "63ae2e28aeb1cab3f982f0c4be39549beb0f10199a8fdb37f674cbbe82dae720"
   },
   "UserInput": {
    "schema": {"oneOf":[{"properties":{"text":{"type":"string"},"text_elements":{"default":[],"description":"UI-defined spans within `text` used to render or persist special elements.","items":{"$ref":"#/definitions/TextElement"},"type":"array"},"type":{"enum":["text"],"title":"TextUserInputType","type":"string"}},"required":["text","type"],"title":"TextUserInput","type":"object"},{"anyOf":[{"properties":{"url":{"type":"string"}},"required":["url"],"title":"UrlUserInput","type":"object"},{"properties":{"fileId":{"type":"string"}},"required":["fileId"],"title":"FileIdUserInput","type":"object"}],"properties":{"detail":{"anyOf":[{"$ref":"#/definitions/ImageDetail"},{"type":"null"}],"default":null},"type":{"enum":["image"],"title":"ImageUserInputType","type":"string"}},"required":["type"],"title":"ImageUserInput","type":"object"},{"properties":{"detail":{"anyOf":[{"$ref":"#/definitions/ImageDetail"},{"type":"null"}],"default":null},"path":{"type":"string"},"type":{"enum":["localImage"],"title":"LocalImageUserInputType","type":"string"}},"required":["path","type"],"title":"LocalImageUserInput","type":"object"},{"anyOf":[{"properties":{"url":{"type":"string"}},"required":["url"],"title":"UrlUserInput","type":"object"},{"properties":{"fileId":{"type":"string"}},"required":["fileId"],"title":"FileIdUserInput","type":"object"}],"properties":{"type":{"enum":["audio"],"title":"AudioUserInputType","type":"string"}},"required":["type"],"title":"AudioUserInput","type":"object"},{"properties":{"path":{"type":"string"},"type":{"enum":["localAudio"],"title":"LocalAudioUserInputType","type":"string"}},"required":["path","type"],"title":"LocalAudioUserInput","type":"object"},{"properties":{"name":{"type":"string"},"path":{"type":"string"},"type":{"enum":["skill"],"title":"SkillUserInputType","type":"string"}},"required":["name","path","type"],"title":"SkillUserInput","type":"object"},{"properties":{"name":{"type":"string"},"path":{"type":"string"},"type":{"enum":["mention"],"title":"MentionUserInputType","type":"string"}},"required":["name","path","type"],"title":"MentionUserInput","type":"object"}]},
    "sha256": "a46616442dd67df41539b52a99a0a7df43e0e1500d17283fc18a3f889a5773f0"
   }
  },
  "file_sha256": {
   "ApplyPatchApprovalParams.json": "179d91081c3c84d0f79fc544a3d6d423f280c0f9d93512cdd0344c80e09b99a3",
   "ApplyPatchApprovalResponse.json": "a5e145b4794ea91da6eb478626fac96bbbd4485c3399fabd1c9972d53d2d9010",
   "AttestationGenerateParams.json": "b85df8f169cfbca98724df3a5f7550fc4649fa69b23f5160aafdb52e027133a8",
   "AttestationGenerateResponse.json": "2eb86b2a37bca01a8cb5d0822f28cf13d46dd106c8b1d38e7ba097e436b5ab30",
   "ChatgptAuthTokensRefreshParams.json": "03b7a734b8b3180d9cb477b33564385d29b22a2528165a614891f13849060503",
   "ChatgptAuthTokensRefreshResponse.json": "06d6b30436fc962d80b5d7920f8f323de12a052214d9148c5f0dfbaedd5eec6c",
   "ClientNotification.json": "706cf248d75027c84a3c63348d0ed507182e8eba40069dd17541793de029145a",
   "ClientRequest.json": "2d629aaaceea335d7e58ab19ce5908c8dd75ca3f3a6161a5f015bf59aadd3295",
   "CommandExecutionRequestApprovalParams.json": "799abbf1875b3e774d6da16f277032025a03d6717cba0e67fdd89446666d0610",
   "CommandExecutionRequestApprovalResponse.json": "6d0767113e22f311381809b6b236b0dde2b99b01992879c26bf7b1ea0e003cb7",
   "CurrentTimeReadParams.json": "2e1a0e6b766f9a31fa937c957cf0b3c0505e8b01503d559b41022a4d523d4c95",
   "CurrentTimeReadResponse.json": "9a858fdc278ba457ff86f1408a7a99b008f3d8364b33bd95b45ea79906f57896",
   "DynamicToolCallParams.json": "401bba20cfbd95762bef0467d840430c46be53369093ad9f26425ba757e34efc",
   "DynamicToolCallResponse.json": "abb082cad67f11fcc98ba75f2eff75d7d1723af0c657655329b83ff160451a02",
   "ExecCommandApprovalParams.json": "653116614df1aa5011c3cc399cf79bae6b9eb28c1d527df27275abf61ceb1365",
   "ExecCommandApprovalResponse.json": "80dba6d9f28d19c57960db72340554c193624f014cd496714a0c7aabe1120046",
   "FileChangeRequestApprovalParams.json": "13848b26814c286ad6425a20d01c1691c86790e1f9e2529399677a8a22fe0d18",
   "FileChangeRequestApprovalResponse.json": "b95b03ee6be674e25cee2e863cc135a28620e1070addd2f34685aadee27cde08",
   "FuzzyFileSearchParams.json": "0291dbb87a7c3d8ef7f7cdf8d5d61f929deabab8c0ea79f064da95984d7d5f4f",
   "FuzzyFileSearchResponse.json": "4984c3dba591e240407c39531d41c6b499c4816017de70a3371c7d6fa2d0951f",
   "FuzzyFileSearchSessionCompletedNotification.json": "d3af2e301142ac0cb2462d95b052162ff4f25d83f9c1b21e319d5ce9c860d401",
   "FuzzyFileSearchSessionStartParams.json": "5478b30d07638eae3befbf8ced3a0413ca984785b665d7aefff92c5bcb0c6ebe",
   "FuzzyFileSearchSessionStartResponse.json": "396bc50ae21f418bdded994321b54ca184c718521c2de0698b939adf75961670",
   "FuzzyFileSearchSessionStopParams.json": "f9bb71dd45717a673bc6dd682ed04335a960433badaca1ed70aedbafdaf31b6c",
   "FuzzyFileSearchSessionStopResponse.json": "808dd79e9bb5e0463abc18d34c4a3c4ee2341199ba5ee924dd96e602988b7130",
   "FuzzyFileSearchSessionUpdateParams.json": "492893ca73a4979f92feea2b659af3d7577472514f70fa0204e71140e8efbae8",
   "FuzzyFileSearchSessionUpdateResponse.json": "c3032906065fd9d513926088a685da71a645d104c0157887297f1db2ff166d46",
   "FuzzyFileSearchSessionUpdatedNotification.json": "b8626521028e0c68611c57d458f27dbc9bf8be542e804865ae0d14acd78cf2e6",
   "JSONRPCError.json": "d7ea353d4875ae204625da5a00a1ecb5afc69101d5778b9acc253a49f8932992",
   "JSONRPCErrorError.json": "12cc5cd5d9df9246defa609c472375020fe5250f3aeabd7d529076cecd9f541e",
   "JSONRPCMessage.json": "6da4cc373a7ccd01f5608ad4496eeb4d44b6a9b0d3158e85ed66b59f3c0b5114",
   "JSONRPCNotification.json": "c2b43f26880db331393fe09f34bdd76dfeb4dc30d8418d1c26e18db166d6c8c8",
   "JSONRPCRequest.json": "31bd6f360b2dd8a7ceaf682708105d40d38cb0b9d0821357a04da67028438f73",
   "JSONRPCResponse.json": "4796738c04c74288213a08fb8d820c7b4df19e0977cdcd35b65ffcb43cfc93ab",
   "McpServerElicitationRequestParams.json": "225e9e9198019a71e1680172484b0863817d550f7089834b848f011904670f47",
   "McpServerElicitationRequestResponse.json": "792a012fdfe53ac211575a6c37ffbd492be848d15cb313d1bb4b534ade1f54ac",
   "PermissionsRequestApprovalParams.json": "c11fbe632472ab0923aba5c0a53da3d6d86929bcd5c78e7c13c51c6b2db508ff",
   "PermissionsRequestApprovalResponse.json": "23f3f24e9dbf35db3e0b85703f0d934da5a1cff3cbb611fba8bcd41f3b4a04b0",
   "RequestId.json": "9c72d59a306d827113020c6d31a14c326d55210d9bd6954f825196a52009f1c7",
   "ServerNotification.json": "df09d283cc8fa8d52eb2499091bb69d082a40a7d45dce9441533cb4036ec0b74",
   "ServerRequest.json": "84fe84cb202d1036f764d32dfc87a1edba50f85172e2a3224a33796f979008bb",
   "ToolRequestUserInputParams.json": "fda15b62e7446105b59c8ed85c908abed2a47db70653e57c92c47a2f204fa77a",
   "ToolRequestUserInputResponse.json": "5073b245f741fa8ce62ec52e4dd1809b7831f9c4284c279a78abc9b171f8e3f2",
   "codex_app_server_protocol.schemas.json": "486c7c8daa5dc7f3ab2a1fb56de5316804caf7a4210fda1dc28d3f0f4e90cfe1",
   "codex_app_server_protocol.v2.schemas.json": "b1e5d17224b9d9732b5976012438ba78e2cf7e418b67f8f8a5f5cffe301b875d",
   "v1/InitializeParams.json": "c608ff6bdd94e661423dca9b44cd1dcea7eac610f74e1310284c61eab64280bc",
   "v1/InitializeResponse.json": "62ad689c2cb6379913c1d72749cfd8de5089d35760214123518eb92eef11acc9",
   "v2/AccountLoginCompletedNotification.json": "d81e8821fd5a4a9ad118dfc3506ea156d32dcb18da388b336501bbc6a5ccb4a6",
   "v2/AccountRateLimitsUpdatedNotification.json": "fb62719b2edf989399a744e06e38b1828bf81bd10afaf6910d91c39b2e48d952",
   "v2/AccountSessionsListParams.json": "ed3981ddd82ffe93e96af5fd49394392e46657644a00e149b8373b66a1066448",
   "v2/AccountSessionsResponse.json": "1e41127e4152ab035300d1304982d085cf00579d65102f428ecc1eabec53c10e",
   "v2/AccountSessionsSwitchParams.json": "989dea5eb380bcf3b5424edf9adb90461411ba037e9dc26caf9c5b941ffb7b10",
   "v2/AccountSessionsSwitchResponse.json": "b0ffda3cfa105c8160a3ce99316a4a234eaf18a45ad3f416e6e38cec2dea4e34",
   "v2/AccountUpdatedNotification.json": "963599d45751f44b79b668d521fc8e2f1a4a7201fc1f7411a36b391bc941f941",
   "v2/AgentMessageDeltaNotification.json": "996e6c0ea65e57bed5a00f410b94381fe5ebf804333e5d00c2b6e6d47e5c55f6",
   "v2/AppListUpdatedNotification.json": "2c67a3bc676309afdd0d6952ad454c2a040a3d4c09d38c8f63ca7fb632034cce",
   "v2/AppsInstalledParams.json": "c2027510d5d041c2205349036f9c2bea10b20df309de5330beab9de8a9e50bdb",
   "v2/AppsInstalledResponse.json": "d8ef8dd14dcba8aaaaaf2b0b80db90d66edf8f4ff422589b844ae2b0edcb46d4",
   "v2/AppsListParams.json": "e880d0c24811118a2d3c2c7f0569a14aae5b12a31b0efe56809ccca8bbd85802",
   "v2/AppsListResponse.json": "5811fda68d6274decfc11744ad72bbe93e601d8514549e94f361ba3131d1adeb",
   "v2/AppsReadParams.json": "61e6a9d35515f3164a7f7e7a5b0c5ac92817c5a3b5d7fb27e9a704fe2935ddf7",
   "v2/AppsReadResponse.json": "f3b73c2c31f16a2cff013c9682dfea48f26571f94002195c93ce10722a288791",
   "v2/AuthRecoveryNotification.json": "c19238d43cf8bf610ea346afefc390b9ffa4f01e98ec6b42af0addf29d6cb7d5",
   "v2/BedrockCheckGovCloudRequirementsParams.json": "6a99f1cc00974196473f4a2efe0215a5c651ae4bfc9cb556fb0050359a149d1e",
   "v2/BedrockCheckGovCloudRequirementsResponse.json": "8810057b24c1dc0af40f9ca6e062af7988f8ded2748edcfc41943b777a6cdaab",
   "v2/BedrockDiscoverParams.json": "ef0eb4b2393219944e5df3a0cda9970b19487e734de7cd45df8ff26dee02c321",
   "v2/BedrockDiscoverResponse.json": "621a651585d1d1f89e18f9ba337f4c84e34f811a7189cfb7597fd191d1d29bcc",
   "v2/BedrockSetupParams.json": "079c1d038c57eb40a6ca5453a4042691bf65c42b4f2301c0f5ec109d6866e828",
   "v2/BedrockSetupResponse.json": "245ac1cc67ba7d7b89477c46bb19e7c95411113b50604f365c2ec3705a16d03b",
   "v2/CancelLoginAccountParams.json": "a4570a7542b82b918f69199f1e214ef747151c678473a5af58c58b088fdf58b6",
   "v2/CancelLoginAccountResponse.json": "06bc17624df01600fdc399d3c0f222f875c010d2d952c1d1191cb84de9b59014",
   "v2/CollaborationModeListParams.json": "20991b8d69722b301ef860307a4df89f20c475e4a4f1cd5212d6b71ab1507655",
   "v2/CollaborationModeListResponse.json": "d51cd5bd1b7cdf93a1a665adc333867ee12fa85ee811a873cb0131bf5d49d3e6",
   "v2/CommandExecOutputDeltaNotification.json": "28e74454b211ab677a256129e623fc5a2a29ce5394da1c69d3bc5136f7e37c57",
   "v2/CommandExecParams.json": "fd034b4c85d7b6f466e30a3cbb73db86be1263aca3f81b89b547f14817dfb62e",
   "v2/CommandExecResizeParams.json": "b748fee19979d2c32ac17a460ccfdc761e125cc2939bc551945e1e2c2af34197",
   "v2/CommandExecResizeResponse.json": "01da20d70957fa5b43cf41365c5fee4fb3a69927947a45f92866f9bcf0895d0f",
   "v2/CommandExecResponse.json": "dec52d187121e8dd48124b47a4a8d8428ef3717b98b9200345bb404f73b62c9d",
   "v2/CommandExecTerminateParams.json": "979ece7059c6713d0909ab1690daec27149510f4ea2ec10014600bfb1d631c97",
   "v2/CommandExecTerminateResponse.json": "d46aa76d952bb3ac95d0bd64de609fb8a82efd98d9ee38264fe3673fd184ce5d",
   "v2/CommandExecWriteParams.json": "3e8e849ce321c85987bbe96ce1f913df0047696a5207bc97dfa1409b0142eda8",
   "v2/CommandExecWriteResponse.json": "22887250f84443b2a6f5fc6f9c46cf9e2af072ff631574340018c48771411571",
   "v2/CommandExecutionOutputDeltaNotification.json": "841fa94098ddb63a71acf1bf5f9e3fac1b0491f4ed3fa8ef86f9a6ca1260b539",
   "v2/ConfigBatchWriteParams.json": "d092c4412237735cdc9516b396ab1445f079e956cc10271be7c53f0d0e1e650e",
   "v2/ConfigReadParams.json": "257c54a423b47c1d209ff1076765a1564d82322fd5161670fd489a2874de1bac",
   "v2/ConfigReadResponse.json": "4ec77e1a3eed746037149799c3b6bb8fe7b4b593e5930fc9f410e6282de9df50",
   "v2/ConfigRequirementsReadResponse.json": "3905743b40d2dfc8fd1b5516d8cd117b3158362290be99b086e3b51887227d48",
   "v2/ConfigValueWriteParams.json": "b9032e35bf64d4628bfc72e22b58b71bbcf754aeb720a86eacb091e0137547c9",
   "v2/ConfigWarningNotification.json": "533e713405b582cce4d772d0b4ebbc75e840f0fe71cedbb17c2c83da285a21d4",
   "v2/ConfigWriteResponse.json": "1d690287d9e8a0c552f664038d3810dfc3903ec8042eb2c0f772856414f59954",
   "v2/ConsumeAccountRateLimitResetCreditParams.json": "ce36a9f59ce3b8138fccdca042538f723e93d0e34d08441e6846d3153ee0b291",
   "v2/ConsumeAccountRateLimitResetCreditResponse.json": "6d4144c00dcb7f73be6ad24693ff7e539bad56064e4432f7f2bf8d20b3bab724",
   "v2/ContextCompactedNotification.json": "c9f9a58ef680e09d568cff5f24b45895841e1cf138b650bae64dcf6c85f177af",
   "v2/DeprecationNoticeNotification.json": "29fdb44fc0a09bfdc5c4924ff34e33679acc9201730fa4fe9be7ed1978af0b72",
   "v2/EnvironmentAddParams.json": "0ae0f9528196ee34205ac3003306924d57ec9cc77b05ce1ce7b4966b6187a106",
   "v2/EnvironmentAddResponse.json": "d3cc7b30fa2505d2e75322ce904574984c63bb0b809b691b6b075509b1c8c300",
   "v2/EnvironmentConnectionNotification.json": "007e9a6ccae0003a56476bb7cdc9a097141e964c168e7ae43d213a763c93fb56",
   "v2/EnvironmentInfoParams.json": "1d9c3b2fcfbdf3a4952e825a2fd084cf8bd87189126e1b339efaa33803fdf320",
   "v2/EnvironmentInfoResponse.json": "9b3fdf205daedad7ce230c8b8b2423b325a087b9b960ea3f82289667ecc2e7d4",
   "v2/EnvironmentStatusParams.json": "27fd22e3c478b3fe1a53e7adadbd9647f0f86d78abfde8c63be5b0cd1799e008",
   "v2/EnvironmentStatusResponse.json": "43798149b75ee5c6fb8e3113019f9b0db9860102ec87be4f17fb84d8f10068b6",
   "v2/ErrorNotification.json": "4b6e588b00241f0d1565b92991ec83b73bfdcf8dea0b96707278834ce719b444",
   "v2/ExperimentalFeatureEnablementSetParams.json": "00aaf2ef719cc336e4d20eb26dd6158be1eb26161fb7647372804b80a02e3131",
   "v2/ExperimentalFeatureEnablementSetResponse.json": "5ecd92ee95380d7cadc4c109091530aa71245e41b9f1b530a5e9d5c5c9eda95b",
   "v2/ExperimentalFeatureListParams.json": "4db92977e59fea4125710babb4cd2128dc2cebef8292e3619d0844089e7fc1f5",
   "v2/ExperimentalFeatureListResponse.json": "4084a25f32333b3f58eb5e9803a5983739b57f945c4e7e4002e85851622ce597",
   "v2/ExternalAgentConfigDetectParams.json": "db6c6ea654efb4095dc745a1e65bee76d0d063b03f2bc3202b9077a1569211f8",
   "v2/ExternalAgentConfigDetectResponse.json": "36c4173d5f30ebd04be3d40389c904bc4ecadfbb8e5d1dd46b9b589254f7e1d9",
   "v2/ExternalAgentConfigImportCompletedNotification.json": "c54702d40c3a40bcb3e3e835d99860473831725acbd3576fc26d2d4fa3a7617a",
   "v2/ExternalAgentConfigImportHistoriesReadResponse.json": "1c09641e957333a2f602a350532acd99cf538a73ea45f39a2294289907a0bd96",
   "v2/ExternalAgentConfigImportHistoryRecordParams.json": "6a3e8071854771b0f34c6623fb7dcfbeaa7518a90779cc4a40c97fe92ac6f3ed",
   "v2/ExternalAgentConfigImportHistoryRecordResponse.json": "a252a2c2a03b4460bf3635d517c0735fa487a2f8a97de1aa0637f930419ae656",
   "v2/ExternalAgentConfigImportParams.json": "6b8d0a8fbd5a7ddd455ec0dea6d1b578f56841480c8a5fffbfcd045db79458ee",
   "v2/ExternalAgentConfigImportProgressNotification.json": "dae7bfc12026811ba24cc6f32dc01ae9ffaee7d9340d7768f9afce94575c23d2",
   "v2/ExternalAgentConfigImportResponse.json": "0ad2fc7dff7b1bdc471cc365985f559490f253ea127263417f0a0a1edcb33cef",
   "v2/FeedbackSaveParams.json": "1c2cb8b988b832b50db4705af4d234da50a5d3f1377384dd638563da9275bfee",
   "v2/FeedbackSaveResponse.json": "4563a3b28f6ae444e0fe559f09bc4cc6393ad20df9627526dc96328b47c1e2fa",
   "v2/FeedbackUploadParams.json": "aa958cd74b37fb28cc49ce22345a1efcda9d4cf5fa47e7cce6949e5366ff8b2e",
   "v2/FeedbackUploadResponse.json": "d23cb7bfa94f59fbb423b1e042239ac1b6dc344be15c5efc69ef04badff01a91",
   "v2/FileChangeOutputDeltaNotification.json": "04c3df83d46725ffc048577e7a5aa25de9a6c8ea9eff713bbae2b408672481c5",
   "v2/FileChangePatchUpdatedNotification.json": "cfb69d18658610a0510f213e09c6847f70517410ed91cf99cc4713c15a795213",
   "v2/FsChangedNotification.json": "197693fcb852a85fedfbcf1cd00c9a3cc74dddfa09bdf6b11fdafebbcd12ea2d",
   "v2/FsCopyParams.json": "bc1135070827681e4d9a14f79b5b06a4f5652e538ae6a89642d27dbc8b2a2af1",
   "v2/FsCopyResponse.json": "c88392d6c3ff394441231cdf5614794ba0c2b4ba683811f6033a01fe65528a59",
   "v2/FsCreateDirectoryParams.json": "405fd718ebafe7f47ffd82c86540ab4af663659c737ea2b25acd3e04a1bc94ea",
   "v2/FsCreateDirectoryResponse.json": "a658fbd34d5e3d6300bcb7015f10fc1764aa8aca3088abc79af9caa2e848e527",
   "v2/FsGetMetadataParams.json": "382bbf3a8b5c7e8cb16a1a29f853ce49c2904e563325e33a9e41dcbf632dab5e",
   "v2/FsGetMetadataResponse.json": "b8355f112eda37d7ff25ad0eda7dae912dba695961855c5cb8444a7f867d66c2",
   "v2/FsReadDirectoryParams.json": "c4ca6cdc129d70375fe638c723c1b1bb07a9716101525970cf77bf7560fec657",
   "v2/FsReadDirectoryResponse.json": "2cfb28c3c1ab1487f6b778f4d76871e3a9f590597bdf0da502cc41b202269dbc",
   "v2/FsReadFileParams.json": "74b325108195fe955e6ffcb6032e9380d3bfdee8aed7d115f5f1e4b127c5d706",
   "v2/FsReadFileResponse.json": "fd67dd725b5bf5c7f27e78cc3d66fe24314f08913fc00ace9dbb663bf2f487e1",
   "v2/FsRemoveParams.json": "c453f8ae4b3311f5da88f67f743fdabbcdc323dc3d9eaa40d750ceae147bb630",
   "v2/FsRemoveResponse.json": "6371aba2cae2f92be487be05c1ce531ca4139da5004b740a0010ccfdba548100",
   "v2/FsUnwatchParams.json": "3134d42c231f40769a4d1ac4adcf051be5205e7a1b70bb32c4a8655fea730175",
   "v2/FsUnwatchResponse.json": "9c59c3473df1f1873ee0d87ed33cecec0766b24c8357ee7dc8b29a57ca21e104",
   "v2/FsWatchParams.json": "10bd9c01b3819db1ed8e2487a277f20b35e3a9f74ae77214654f1a529fc1444d",
   "v2/FsWatchResponse.json": "d32e77e7d6f619c5f4183c335ecddd3c4ffb95a51761198985c47838ae891a6c",
   "v2/FsWriteFileParams.json": "2167e05c7f3eb26d475f9c1ce71697ba3b635efd8761a00b22abfd6af175bd2f",
   "v2/FsWriteFileResponse.json": "0e4153ee7baa5c1203c2c573504baaa40e1dd8738d78e4c1e3a179fb49df6b16",
   "v2/GatewayOAuthCancelResponse.json": "4a9e0055de416774443ec00e3ecfe49a585fedc48da38dc14cb474f2019eb5fd",
   "v2/GatewayOAuthChangedNotification.json": "c36528330ab426fd137e50aa5e5e351f1af9f3f72be29edd2dc64f910ab12d74",
   "v2/GatewayOAuthLoginResponse.json": "03a413b9fe9359aeba086dad3a1780fdefaa018b3fc03372f99a37a73b969e1e",
   "v2/GatewayOAuthReadResponse.json": "db30683d7b042570533120f0effb2396ada3ac9cf5cf02d72e911a30e28534ae",
   "v2/GcpSetupParams.json": "f83c31864b9c40c321bdd1fcd0bd4ce3815bdf183a5ae6f608e95f1b939ca43b",
   "v2/GcpSetupResponse.json": "0a2ff2e2c8092e2fcad679c24b401fc96b98529e013951d53593d29c155aeb48",
   "v2/GetAccountParams.json": "30b545275f60975b55bd6fbaafd70f15505801d14168ee82d3931b6e93c78aab",
   "v2/GetAccountRateLimitsResponse.json": "9c0def7f8ab2396122af939dffbf01b34b8d66082fe4129dd20917bfd4313fdc",
   "v2/GetAccountResponse.json": "7abd8b4da37ad1ea748df40adb47d30529afb16eba71d190f8fff5322e9520ab",
   "v2/GetAccountTokenUsageResponse.json": "e725ed04b39667eec1494f1f269d4afc7b27034477c1f5429a3051b8721741de",
   "v2/GetWorkspaceMessagesResponse.json": "3ebd00f0acca088e5ee0309ec09b9a571e7f2eea5b63a32cda67be01c6886d67",
   "v2/GuardianWarningNotification.json": "5325551d2efb47d578665e3deb846f6369e05f98fbc5bfbffc5d9fe0cb0bd167",
   "v2/HookCompletedNotification.json": "7051ae75b558032ca6c13a4aae91ee0734ef8384890575af9821f87206989179",
   "v2/HookStartedNotification.json": "79f69e20fcad493d17118a2c1d700ce606ae97341fed46a3155d048d24eb4146",
   "v2/HooksListParams.json": "7f7f9f554df5ea7cd95fd9623bdfaf31e74e99ce1a13287becf40970b2547939",
   "v2/HooksListResponse.json": "44220325afe944298cabc29067cf29bdb5201167ebdc6cabf658c40fdb425c94",
   "v2/ItemCompletedNotification.json": "0bbb11679b32e39a58546d3b532ccae2c1f8f9051a20ce2b4947edb84fc35f08",
   "v2/ItemGuardianApprovalReviewCompletedNotification.json": "a9f56c22fa2bdac445e4099bb0b16d92a4166f119127c871c24716977fcacdae",
   "v2/ItemGuardianApprovalReviewStartedNotification.json": "eb6283bd8ab1f7d23439cb9f140ea6bf13d6ebb47f59aeb73f46f9948d5c9657",
   "v2/ItemStartedNotification.json": "34e217d7596d9dad92a58ed7791bc082655d17d249a30a4133c4ad39f2603ecd",
   "v2/ListMcpServerStatusParams.json": "30b978c6502b37c9f0002aeba241f41c91d4c6adf0f92d89242b62ffde415a2d",
   "v2/ListMcpServerStatusResponse.json": "c5a6c05092a9b1fa90c7cb3a319685a769a67c16e19048e8bbab5007b358be74",
   "v2/LoginAccountParams.json": "48fb9bea54d7e0890052653ac06737efb3200ba2261515b2c4014027f36bea3d",
   "v2/LoginAccountResponse.json": "72e6d77f49bc5809c3af50f183e2a0862dd8f7836816d4796ff69bb13eae0e89",
   "v2/LogoutAccountResponse.json": "ac14ddfca2ec6092b0039be8720262d5a9930484d23e62544d2ef0b7e1db7926",
   "v2/MarketplaceAddParams.json": "e6c92ca2a3889641ca2281cca7684569b1187653b25b57f9beabf85519d638a2",
   "v2/MarketplaceAddResponse.json": "a37633e9ecc2fdd87ea582861bcdcbf7963a8fab6db9fbc1bc8eac7d2f7f9a8b",
   "v2/MarketplaceRemoveParams.json": "220c2475a96f32ca095f80f3ecbad427477b4ba37dfad7fb48a0acabdeb1f4eb",
   "v2/MarketplaceRemoveResponse.json": "98deb2f721d57ed727f7cc7b4f478db5f604b6b6d40e6261928dfd5f586405e3",
   "v2/MarketplaceUpgradeParams.json": "93fc5d331d353b1b89262625c38eed54c6c16b2fb8aa0eac718245c7bdcbe4dc",
   "v2/MarketplaceUpgradeResponse.json": "2402379cb0ed1168a7dc327c412fd61bafdea2ad13ea7a3b3ebaee3b43c45963",
   "v2/McpResourceReadParams.json": "7ff0e4de6d70bd1c86b6d32ae781c9a841fee4d2e6d11eff8d8d0f224f7ad801",
   "v2/McpResourceReadResponse.json": "a48af749203ed3307414750d5070facb5ae6ef8b00253f1cfd9a8124bdfcfe41",
   "v2/McpServerEventStreamNotification.json": "44b04b6cc079ec0b99b4d29af1a69d99037505c19a2a07cff955aa298d7c181b",
   "v2/McpServerEventStreamStartParams.json": "cb138f1f98b619f887efd692067af6f3c9c03041887daa928c3362e1f8c22e54",
   "v2/McpServerEventStreamStartResponse.json": "6a5ed2ae51b16912331a249d4c71c88bcd259d135adc6fd2e04a5a17b74d1b90",
   "v2/McpServerEventStreamStopParams.json": "90fc3c3bdb33ae0dab0e9c17ccbb73ab2fe85fa6ebd6cdb8767cdb278487bc5f",
   "v2/McpServerEventStreamStopResponse.json": "71af082ca05d2d7af9671d28e9ee53df0d9f484f54ef1afebdd0455107bec2d2",
   "v2/McpServerOauthLoginCompletedNotification.json": "6bddb335e7a9a6bb1bde6a32532a903a8968aaf7854afc37857c641b723302cc",
   "v2/McpServerOauthLoginParams.json": "83446fb61e04a361691f84fe236a51fff2ee4fb12a8f58e2e828a32cf6f6cc75",
   "v2/McpServerOauthLoginResponse.json": "dd17c57725bfda17c1f4ab7319a3bfd78aa084ec0191fa0fcf0d17b4106bc597",
   "v2/McpServerRefreshResponse.json": "54a77812db02175dc69053870e582d3b314af6f161f0c76846f3563b0f9487c4",
   "v2/McpServerStatusUpdatedNotification.json": "d6f4cb120b2363d321247592f03b9afbbf2762ad6d8af31b88c1b1bf39c4c7aa",
   "v2/McpServerToolCallParams.json": "7039a7583a1cbf38e9e0f5fe6398ff3711acd4d654b81b0be562514087fce6ba",
   "v2/McpServerToolCallResponse.json": "04a59b2064922c37b0c49bdb2470b8fff08d943e56dba4f7280a6b34bfa52c68",
   "v2/McpToolCallProgressNotification.json": "64a32b8282226876e749bc107a81db89d20d5ce5cb86ee6a043b960763214b1d",
   "v2/MemoryResetResponse.json": "e73baacf6ef4858e859079d060e405c3ee5a58881db6e4e9cb46a7ea439404b3",
   "v2/MemoryStatusParams.json": "94c493eded51ba1f638bd4c982b6d0f6250da2ecad31f590643ea5660930d0c5",
   "v2/MemoryStatusResponse.json": "54244989afde196c023534087c9790fe3503a174fd48bb569ada356f97ed3473",
   "v2/MockExperimentalMethodParams.json": "e78079b0190db35f07b927bae64f8c4e5a17de7f02d17395df0b7e2ffaa197c3",
   "v2/MockExperimentalMethodResponse.json": "7d6b4770b687f0a2a6fb2ab78cba71429c24e8f693fd4688cf39e088e9388a43",
   "v2/ModelListParams.json": "de29a536c00a5b8f46f34dba417dabd93365305571a8ed200e33bea85db68b5a",
   "v2/ModelListResponse.json": "2fb387a2ed258fc74258828ea342d68f89ce4e8e22cd0329ca59d2b423f9108b",
   "v2/ModelProviderCapabilitiesReadParams.json": "9db732188a15476cabb42cf05e495ae0803a1ada993fca7348c21c30a998388d",
   "v2/ModelProviderCapabilitiesReadResponse.json": "96979d0111a38cb35a313e111c2f7c449441aee7fd51e1757f2d11c2213d4e77",
   "v2/ModelProviderError.json": "a038bc2605df850147bceeeb780430f853f276e1be1addd4ebc485a2a01b679a",
   "v2/ModelReroutedNotification.json": "37cd3c1b3a3560b85b01d4061a07d830fc9ed93b80e4663f975f9197cdb501ef",
   "v2/ModelSafetyBufferingUpdatedNotification.json": "4cf853e3a2f968fdfde75206fd497d3d530b26769026bee343c3ef09ce438cfd",
   "v2/ModelVerificationNotification.json": "4f27a99d0c8664c29abb4d65384ab16853bbc29b61de5e749111cefdc6994655",
   "v2/NullableGetAccountRateLimitsParams.json": "072f813ca1c696831a7f2fbd934feaa8cad228a6b3d44a4be8877547c796341b",
   "v2/NullableGetAccountTokenUsageParams.json": "a992c6ea0fe02b0e9f46b18afb51b8ee2635e7f0c7d546f71e7f95e2a98bebba",
   "v2/NullableRemoteControlDisableParams.json": "13ebf6bd89cb651240be24aa648613acc29115a0a037b69508474a9dc0312202",
   "v2/NullableRemoteControlEnableParams.json": "44c7965add2bc02d9d28b770b6178c386cd737fe63405bb2d4c48156b0fe3d1f",
   "v2/PermissionProfileListParams.json": "576d405f6c94cbde982a9f65c9301717043683b83ca35d564247907feb16b1b4",
   "v2/PermissionProfileListResponse.json": "4a290b5b9d47c2fc671033e22754671161bc563027ba387e861bd935398f0def",
   "v2/PlanDeltaNotification.json": "a5cf42ccfc6cf905ede0fa9041e9c951ea7870aba4e3a7c7f68d85f01416d3af",
   "v2/PluginInstallParams.json": "d6a8ff6356aed22c916cfd5a791ecce34ee2ac509750f690e7d0ef483fec7472",
   "v2/PluginInstallResponse.json": "ae283e1ecb9f454f7614c6a4348fda5a7aba5af99e9ab9177b9a0cd3e1cd7db7",
   "v2/PluginInstalledParams.json": "0b56f55a817b6e82ea104496281cd43714ee96800f9b984412a3a858f444f68c",
   "v2/PluginInstalledResponse.json": "8afc8a16fa5c21d67f66d1855bf29890bad10a6229bafc960b3503281fc878e2",
   "v2/PluginListParams.json": "bc6b499161306df7082c5a8cc51fd793cd6d28dda93555b12ae299445132270a",
   "v2/PluginListResponse.json": "a405d2514d6236df75130c87c749e0e070b946a889f143a0448bbcd27d1d8501",
   "v2/PluginReadParams.json": "f15952a2828c90501cc32f347c1e1691ea65cd2d97f503ab40e7be08757de74d",
   "v2/PluginReadResponse.json": "fecc4792b298b66cad24b418f9c34d80ffe3dcf1572d9d05fd5a4ac1f824acb7",
   "v2/PluginReconcileParams.json": "91dfe0967326b876e50ddf8d896c6c516440c43a36b08efd4746c0bd770882dc",
   "v2/PluginReconcileResponse.json": "ba2a8e317c9098beed39d4decc433d9dc29ba0c8164e8d4c229481b9243c5ec8",
   "v2/PluginSearchParams.json": "9a531ed727cf716302e611d98153f4ed09598b7b27a5629074648c0e57f24e09",
   "v2/PluginSearchResponse.json": "d98f7926f5bf62c228f8c39e83214e2140e80ea7a1db3c221eb1babe26ff8fed",
   "v2/PluginShareCheckoutParams.json": "25fd868fff9500ff244150a4ecd36322c0d31b339a4709649594b79aa1349185",
   "v2/PluginShareCheckoutResponse.json": "d6271afa9bba5531574ba255d22b03f70fe10b8ef159185355625d92b6f9fac6",
   "v2/PluginShareDeleteParams.json": "d422a3fdecf91612bdf839d4fea6f1cddccb794869dc03ad3b8998bcb8e27fff",
   "v2/PluginShareDeleteResponse.json": "ae881a7f898f5287354de5adf6f42094cef9029a9b9376bfd12aa1b0fe0b3106",
   "v2/PluginShareListParams.json": "0d71280d2a655ffc26375044ec1693203848614f99fdb4563e0cb5a4ee40122b",
   "v2/PluginShareListResponse.json": "d349a496947956fd5f4d125b8348faa2ef0c91daf7f3cd74ae0616f55c8e328b",
   "v2/PluginShareSaveParams.json": "ec937521a40437506ceb2dcfe79cedd03812dd1b8233c651b89c2ddd76e148fe",
   "v2/PluginShareSaveResponse.json": "3eb7c0ed6e6c72126c7bb3d845e73d5de98ad0d4ea8639d2f227fecd16c15411",
   "v2/PluginShareUpdateTargetsParams.json": "0ecf16212022bca115211cbf13a1302f8995d7be5664ca268b926b7d00add7b0",
   "v2/PluginShareUpdateTargetsResponse.json": "caf42dec67940f9e686ac7b4e77484921d62fee400b3af73fc85e6f46eaa03f4",
   "v2/PluginSkillReadParams.json": "8850a9a45b9cf6e8b016f014c7c65f7062937be896d4fa0eafdaccc816909a56",
   "v2/PluginSkillReadResponse.json": "dedaf95c4a8f70c022f5cac6fe3882603ed2b27d5efef710b52ae370869956cc",
   "v2/PluginUninstallParams.json": "4c9e1da7048fc99ef5269d4c3f4c6c3297dac01992c2756340fa210ae8f800cc",
   "v2/PluginUninstallResponse.json": "f6a0c9c8dfd9e3fc4a535ecfa606f12922c09e469a37d6b1c6e189f45cacb89e",
   "v2/ProcessExitedNotification.json": "d8c8050fc7715dda340157c787807f3bde40e233eac1149a95ef463b5042e800",
   "v2/ProcessKillParams.json": "b4b86a505dc6013c3379deab0f55eeb312f0b104c7b1c1fa011bcc66ebea62d9",
   "v2/ProcessKillResponse.json": "e61f339de76aec9c17ce83113bff71fbc30e3de6d535efc05da4bb75cd48e2aa",
   "v2/ProcessOutputDeltaNotification.json": "c31714aa83297b83fd69dee98db877be7d4a3f98551dbeb517750efba0ecd79d",
   "v2/ProcessResizePtyParams.json": "0abb0b6c6b37859e8eed9ed9ab7bb8cf6e932de6c43cc8ccda47934cf28c7234",
   "v2/ProcessResizePtyResponse.json": "4c8a640c34225bfd6f9a677f3498fda1d05a5fecd0a208c79e46a7b6b0e422b3",
   "v2/ProcessSpawnParams.json": "eee34185e44cde6355516d9347e6bde6801efd19f06887406c0b10823003fa28",
   "v2/ProcessSpawnResponse.json": "d74557d195c802651fdb55815a40851f7c146800c2773a32eaede3fe57f18c92",
   "v2/ProcessWriteStdinParams.json": "e9c640afc816330019daf79bff5bed4a71d166a5669394b5588319ffea5fb277",
   "v2/ProcessWriteStdinResponse.json": "80acb093e2877783ac59e1292f50a44c98d4c6a737bd616ffe196f2123aaa31e",
   "v2/ProjectChangedNotification.json": "b32151fcb7ef78fc5c969db44255756e5e6e1754398a5b6b09244dcff0c1eab9",
   "v2/ProjectCreateParams.json": "4fb1b90646d4af61d486b3616d09ff98909e446d14b5e6f3c5c6567341de9188",
   "v2/ProjectCreateResponse.json": "c78d0b2412d3a3778955a037ba2521460a54fb5f49752c958056b9a2934455d5",
   "v2/ProjectDeleteParams.json": "8c4c0f12d3605e9c2dc61d773d52a7e4ed3d72bcd86012e5541f4e79b245ba19",
   "v2/ProjectDeleteResponse.json": "aade653dd65fdacd246b1a312e20e0de9a3dc76e11f15f9c4362b13931ceac78",
   "v2/ProjectImportParams.json": "1f52ce36a40b6e09ff4a002cb322cbd6bea86946e79ac4624655a8ebc1706ee8",
   "v2/ProjectImportResponse.json": "338fe248907b392f296324b9a7a54ffc0350a7c0c58231e85ab32656c33e4b99",
   "v2/ProjectListParams.json": "852330150c7e62724842b5fe39cc880ccd98f89179d34ba51cb95699b60e8656",
   "v2/ProjectListResponse.json": "ce2b78869a985bb7bdbc910fae2509a1799bd0d30956a886b7d10858cda6e64e",
   "v2/ProjectMoveParams.json": "fa0975a08c1a5dc65faf346f98d611c121104163c9df5d5a6253bd1f27674f26",
   "v2/ProjectMoveResponse.json": "767cb254e71f4be818896fb4331091fafcf793b913afdb16219c53d8a1835ad8",
   "v2/ProjectReadParams.json": "e999c102295041ea24c1b0b9e80a9d9897e6661c8daa4cf38658d93841046e60",
   "v2/ProjectReadResponse.json": "69e7ffd4075ea8f01649aab9d2370c31fe68eda7febdf6ee9ec92faa769b9ac0",
   "v2/ProjectUpdateParams.json": "f1a0ad152dc8a3bee8ad6f4d0955154914fc24df3bf44f73199413bcac487acf",
   "v2/ProjectUpdateResponse.json": "9551485fecc461d28801665965b4ff9b357dc9a05852fa41d5f2179dea6771f0",
   "v2/RawResponseCompletedNotification.json": "aba140e87952c900f96e0308a8849d3e313d985de1f1aa2b77f193884a76357c",
   "v2/RawResponseItemCompletedNotification.json": "8c8d487c03a5d189ed57b31430246879287b26dbc04b9fbf134133183016b051",
   "v2/ReasoningSummaryPartAddedNotification.json": "c8dfcb82d773d0f5d297ae1a47749e2b719013e82030a3af5d4550f9feb8eed6",
   "v2/ReasoningSummaryTextDeltaNotification.json": "895bdca00b4674634c25a5c4d1f82e55e65767d81ddcac4bb7b00aa3d438e62f",
   "v2/ReasoningTextDeltaNotification.json": "16cdc13080a7523b44f00fb6fdb660c56a7c4c8cda96b2f9b87b7e72264170fb",
   "v2/RemoteControlClientsListParams.json": "1fd48133e06991ca7507a0a313ac91f2b58951809ce1c1454a6f38807134fa94",
   "v2/RemoteControlClientsListResponse.json": "f8b283a238c8b5ef6eb543af2f659cfa4ed42ec0ad696eabbcba8c8cae74c8ea",
   "v2/RemoteControlClientsRevokeParams.json": "9de7576f92d72ec179e1cd760988beca64a95eefd7a9e57e9218610906eeceac",
   "v2/RemoteControlClientsRevokeResponse.json": "66968cc1d1a9e2ec01168b459bac90ebe8e58f14755d3b14fb2dc5ab02e3ed65",
   "v2/RemoteControlDisableResponse.json": "a8a61df25583fa0a32f0ab90efa56ab256c712adc461174eaf8ad01781cefd7b",
   "v2/RemoteControlEnableResponse.json": "955555c2bd534d6e404eb86b52a23af91ec8af0af9f32ca79d0a3eb903703750",
   "v2/RemoteControlPairingStartParams.json": "d5c2ad19e70385d16e0238e75376d4c3bd216640505f5895b18ac20d223689ef",
   "v2/RemoteControlPairingStartResponse.json": "9a1adbbed53d369cfc95e285ba8f1db9f64a1308aef5c92b79d63b5d7a77a435",
   "v2/RemoteControlPairingStatusParams.json": "336a75c4cada29be925cb3d5dafa715bcb6d8051e57051c49bb1ed51be01ea36",
   "v2/RemoteControlPairingStatusResponse.json": "298061860624a52b245c824e9f7fda08fddecb0e7fdb1c2dd0736854d2950759",
   "v2/RemoteControlStatusChangedNotification.json": "56aa1d58294238557cd8b16199909c2c157a7542b9259ef2deddf40fe4c02c91",
   "v2/RemoteControlStatusReadResponse.json": "6504a09081b79fc0c222ff72be6a983bd553bf4712151e37a77daf106e04be90",
   "v2/ReviewStartParams.json": "cac942a9a9f53da711217f3cc4de72ff39cd2db7fe78f1b504ee602c53bde15c",
   "v2/ReviewStartResponse.json": "89e2ac9d56f88de7bb2ddb00cba28a5e4311cc96b9f778be06621465c3f8be12",
   "v2/RolloutCompressResponse.json": "4079ce97e285df4c7a0a93994df14872111c9e452cb84f7320a7d81d0150cb0c",
   "v2/SendAddCreditsNudgeEmailParams.json": "91b380293f5685573f8dcdf46c99eba6f8a2adb7a206df9ac987f7fe6cb282a1",
   "v2/SendAddCreditsNudgeEmailResponse.json": "389978f741476c7cbcaec716b11a5bfb7f17581a28013e18cbf7a73ec8a45ae6",
   "v2/ServerDiagnosticsParams.json": "5a4235de371d1a58a45300e14fbfbc9ab0a3ecef3078ae35d60f1470b6e4e4f1",
   "v2/ServerDiagnosticsResponse.json": "0b3b35e623761a05bcd4a20085be8395986d2b98037c8ebda4dcda2204689d1d",
   "v2/ServerRequestResolvedNotification.json": "4f03d586a5af04edd912cad08cc97eceb658e7e06744565e6d41a93e04a55966",
   "v2/SkillsChangedNotification.json": "84f7f1d327c5c774899992f32c98e9e95ee3e010a410d233ec0c33221e4ccbfb",
   "v2/SkillsConfigWriteParams.json": "6e7dea83b649bfd118828b60446eb2eab2f5ce3cafe287c933b830c9cae9b170",
   "v2/SkillsConfigWriteResponse.json": "628bc112ca64f5475eb02a0eda718e82d670c40299444494e02a8dc278a772c7",
   "v2/SkillsExtraRootsSetParams.json": "bb60389a0c7d4b73f625b9a40965e5e67b56b6503989f2d732cae12e9ca9698a",
   "v2/SkillsExtraRootsSetResponse.json": "b659ec17a196eaa3a23273a3e2d5596460ea329bc3ade249971576bc723d9e96",
   "v2/SkillsListParams.json": "1d245374e64c5acc9739dfc68a4fe5114c6c9147af04c480886f1846d2ca6239",
   "v2/SkillsListResponse.json": "d11084bd4bfa50f747e880ab9a08eb8e8073c67d67c79907f4cff090db7b48f4",
   "v2/StrictReviewRequiredNotification.json": "16b50621c0982d84bd83b6e85586c1038ff309337e4253219895be7c118df470",
   "v2/TerminalInteractionNotification.json": "5383b3d9681d3c071c9845fd4f043afd60fbe1bcc3650939356cb03848a7d627",
   "v2/ThreadApproveGuardianDeniedActionParams.json": "082e5278ed4fb1fc23eafbe658e95ec21d81c446bb6daf2b57e25e8cd3aebd5e",
   "v2/ThreadApproveGuardianDeniedActionResponse.json": "628336c7cdabd508d5202695502bb0f9ce42fdde380f5efdd4b033cf215d93e5",
   "v2/ThreadArchiveParams.json": "dc2c0b133b814a5d9d543cc37afdb3f4f22feca35b7cea4272834b20a1e47705",
   "v2/ThreadArchiveResponse.json": "2e021dabd0930ae3e2beb68cd0ddbafc40fc20cfbf8dbcb5e2f9c0493d06a08c",
   "v2/ThreadArchivedNotification.json": "54ca94956719ade8682c766f31419ee9953dee8f4587b5b30efd0927de6ca26e",
   "v2/ThreadAttachmentAddParams.json": "9fb9d132c284d92759f39605177eef49ede6605106a211f121ad8b0cde240b3f",
   "v2/ThreadAttachmentAddResponse.json": "06fd0a224722c962687bf808bd3f4d5233e35ae9fbcccd88711fa6f55334d626",
   "v2/ThreadAttachmentListParams.json": "1e999a37aa4ea451887d6cb9154c6c6aec0130ba8b56eef65827bf864b5810cc",
   "v2/ThreadAttachmentListResponse.json": "1ba64dc8c5d173c044753e1207ba906550be15b67c4ee105957bdaf4489cc1e8",
   "v2/ThreadAttachmentOwnerListParams.json": "a4bb0c34e975fc81ab551957b5a9fdba3f88c0a5241de4a31ba1f1e00057e4a0",
   "v2/ThreadAttachmentOwnerListResponse.json": "3ce366f00d2f4fcebf16abba56d20752661789cc38189ce688f854c247754e58",
   "v2/ThreadAttachmentRemoveParams.json": "9b262d87755c4ccbd1bf6d17dc71d45d173d80f26e4af9dc6df65bc2c206203d",
   "v2/ThreadAttachmentRemoveResponse.json": "905003d0d531365a3557f42dfdcc9a2d5ff13c4992f860d7e6145cbd74083dbe",
   "v2/ThreadAttachmentUpdatedNotification.json": "4470f2a0322b9a179e6970f02c5a862dc05ef4c052d948d4baa21934668c1408",
   "v2/ThreadBackgroundTerminalsCleanParams.json": "e07820971c6e4ef8ee1ca5565a6eb78b04a96e001a5828e136b8aca927096a51",
   "v2/ThreadBackgroundTerminalsCleanResponse.json": "a594a65b4eb1ddf4613e868e382d7cda24daaa09b86de919fbece99e75b55478",
   "v2/ThreadBackgroundTerminalsListParams.json": "7ac232410d59afd308dca04f8c0b08f20fa6e87f00bd0d3b5892b7ce8b31d2ee",
   "v2/ThreadBackgroundTerminalsListResponse.json": "b56b1cbcb1d60079ee9f9caaeef29cad869a25b4a6d356566f7c9f672faa7bf4",
   "v2/ThreadBackgroundTerminalsTerminateParams.json": "4af4973b4e965228e7c6ffdff341c22c227c26bc48d4b44a8696993869b64103",
   "v2/ThreadBackgroundTerminalsTerminateResponse.json": "1f5dfb3fdd3c1fef2ef9b9b2c26eb2f2c7346cdf695d4ca291ede076050d1bc7",
   "v2/ThreadClosedNotification.json": "d504cceb70e3397ad684924b08d3bff328a927be02ef4e3d482a18e27bab73de",
   "v2/ThreadCompactStartParams.json": "684b20adf20213a9fcbca31b59108feadcd5a8b693c16431c20d701049df3737",
   "v2/ThreadCompactStartResponse.json": "74674e47f33e37d7d97d144eac1789ef0580a1fc12d45a5675bb97caa08d803a",
   "v2/ThreadDecrementElicitationParams.json": "52e26befe05ab05767107f9f43724505b889016de3ea663be08d561d199a2e41",
   "v2/ThreadDecrementElicitationResponse.json": "202c2995634aef062ce9d1195808f4d2f59011af064646f4ae5fe2463fd41a4b",
   "v2/ThreadDeleteParams.json": "0d5425d94af95e3dd20971cee052b2cb8c7d0d23195db1d17fde4e59cfbdec4a",
   "v2/ThreadDeleteResponse.json": "333c0c5df96d78d1bcbdb19b57ddfa941de9a02bdae1c29d13c5311c2cdf6527",
   "v2/ThreadDeletedNotification.json": "6f8d6fa96700ec6fff4b8c2bddf6768539b7ec7ba5dc05483aba53f5183386f9",
   "v2/ThreadForkParams.json": "9c85b0347ef12c9a7eef7f08b3710d859569a16414bdf0f18254b0c42560a47e",
   "v2/ThreadForkResponse.json": "3d54a6a901bf02b5f4823a7efb7775951061003823590329fb157ac8b4a8c8de",
   "v2/ThreadGoalClearParams.json": "9f40b83771b3cc733e05579041600db6371968e1547ef9626a589525022cb8ae",
   "v2/ThreadGoalClearResponse.json": "2652c2d0072be8ccb71c8dcaaa054aa74f974e68156a73451baf72c8597669c2",
   "v2/ThreadGoalClearedNotification.json": "ad6c2cf53970e45cae55d36dbddd84ecc7b34837846616493efa7b132a35a051",
   "v2/ThreadGoalGetParams.json": "1a5de89b3c5c49528af404a65411a73ef05dc7c9c49c3f00c90d9926dfe34137",
   "v2/ThreadGoalGetResponse.json": "f610000963194731c96ce2b45e46722ca700f1b6ccc1fc55a2fd95e526018fd9",
   "v2/ThreadGoalSetParams.json": "36c1f1935e1a352865512433aae44c9fffde4a7fa3db127449da088a8a212287",
   "v2/ThreadGoalSetResponse.json": "b1c61b6068b3b73dd3d97b38f8a269593f8f7added4643bfdb2016315b71ad8e",
   "v2/ThreadGoalUpdatedNotification.json": "52010479c7efcc6dc749e2d9bf1e27c134453d92a1f0b367193d8125eec1fedc",
   "v2/ThreadGuardianReviewParams.json": "1b9acf4e5eeee08121fdd9022552b62d55072ab822fd6c2c78ecf0ba081fe0d8",
   "v2/ThreadGuardianReviewResponse.json": "0e08c506376d7b88f506243dc87707994f7b64e01292c087ea0069d4842ce674",
   "v2/ThreadIncrementElicitationParams.json": "1fa0353a274885581bc242eb7a00a4f4e26ce99a24a89184381f0cccbcca73a0",
   "v2/ThreadIncrementElicitationResponse.json": "b6f12f99d3a99fd48e66aa3a1c062941b5dd7db3160fa2cc6aec640c0b12013d",
   "v2/ThreadInjectItemsParams.json": "8d7e754402a2bb71bd817882076d2f8ac4cd75d4573306db082a83b841aa3532",
   "v2/ThreadInjectItemsResponse.json": "93d909e5b49b44da02072d340f8ad0ecd417d448ccf27fe50be7e369c7864159",
   "v2/ThreadItemsListParams.json": "d5cf9784413f1d1abba756e04e48b273a9d12ab2c5675442e91b6a4ee55e19f0",
   "v2/ThreadItemsListResponse.json": "054ebb1e51fad510f1ff9bd2fd06a96d9db06ca4f8963207dccfef91ea8e540b",
   "v2/ThreadItemsReadParams.json": "f5b004cce789514dcd20da0746139c59e41bcae97bef763e85384a1eae43d195",
   "v2/ThreadItemsReadResponse.json": "e96e2e21e6d65abc2b8146dc5f2d5b62af1c74d8e4d7ae2cf99a1841573e0a6b",
   "v2/ThreadListParams.json": "1781b1778cb08619f0bf12528b128e55648b86569114196b1b5ec565b9b7935d",
   "v2/ThreadListResponse.json": "b57fafd7a25fca12c4b3c3e3a6e9775c1473583ea95df66b4a7727b921cfd898",
   "v2/ThreadLoadedListParams.json": "42c2d124ab2b2998d84f0126daae2d32b0bf9c5a7ea7266e3a0814e5e37cf00d",
   "v2/ThreadLoadedListResponse.json": "1ea02c4710083e552b2a3a89b931b9049d5bf05b7db46278b8352cf9fd80cd52",
   "v2/ThreadMemoryModeSetParams.json": "12d62f765492ef7fdbdbd5ea9cbb3b3d3ff2ca5ef6a52fca9a82379eb4dadb79",
   "v2/ThreadMemoryModeSetResponse.json": "908b6eadcd2909936ff1a44152721baee9400f8bebd4ea99dc613551824236d9",
   "v2/ThreadMemoryReadParams.json": "3ef64145af8fa5d06b2e0bc8985cf05fcb9d48e8719c90407bc6dd0a57752b62",
   "v2/ThreadMemoryReadResponse.json": "3b81fbac2392e994623b8c1349e79749829317b934c8f77986e0ef06a903a32f",
   "v2/ThreadMetadataUpdateParams.json": "acde30f30f11984fce6d96f52858348db92ce9ee7ea18a8fca19689ec8aabbbe",
   "v2/ThreadMetadataUpdateResponse.json": "a155fd55ee1ff6891ef6bccef4c391a964a02a26b254ada8992f27a43148ac79",
   "v2/ThreadNameUpdatedNotification.json": "06d5e6b0e1eaf03eb88891af58eff14368a76e300a40a9bed71bacce2093b960",
   "v2/ThreadPredictionRequestParams.json": "f047d9a4a17c0ddd48b95ad97c4093c2817c96379e265ab0575e8e664e267c3e",
   "v2/ThreadPredictionRequestResponse.json": "273a681d7d72dcfaed6a4dc5fa823d9ea673ae1ef13ac573bd73cdd766278e1f",
   "v2/ThreadPredictionUpdatedNotification.json": "bf2f8f8f99eb47222a7b578246bea1a509b9814795669c48c22d7fffe40815c8",
   "v2/ThreadProjectUpdatedNotification.json": "ad31b029957a9259f26352ce879219cbe25f0314ae883d02ab811a0c6427a1e5",
   "v2/ThreadQueueAddParams.json": "f6466a8f06cd4e68ec1999d06a0d70a1ddc339c0cb1baf12ee966a999fead17c",
   "v2/ThreadQueueAddResponse.json": "896a82716b432a8aa4d190591bcfa86adacdacb91ec5ec2c9c75ff6562561256",
   "v2/ThreadQueueChangedNotification.json": "0a960da43fb14f69dae2550ac4f8517760464eedbf95a9977718548739fdcf21",
   "v2/ThreadQueueDeleteParams.json": "35d17cc17897a7f560250d0148ec9df0482ba3d33bdcca039dde8391d3b4edbe",
   "v2/ThreadQueueDeleteResponse.json": "5983c0a94e89f93340caecfe96e16d8f535edca39142920bc0ba60ec90a52919",
   "v2/ThreadQueueListParams.json": "b4c889089eee8a0f785ff85e0128a4d3f347353870fa848221096a472223773b",
   "v2/ThreadQueueListResponse.json": "7a320613604095eef93247b395dafeeb6d05b26256c4055b6a5bad05eff74ab5",
   "v2/ThreadQueueReorderParams.json": "524bc69a166160f234c7f7de9f6386ace09ce8165b1409504c5164fbaf9267a6",
   "v2/ThreadQueueReorderResponse.json": "161491f6310bcdeac60cd7cb0594cebc51857e9caccb592b7f96cefaa5f4a061",
   "v2/ThreadQueueStartParams.json": "d92f1e985c183fa3f261bbfa004416f0f572a225a53e5de1744682e154cce936",
   "v2/ThreadQueueStartResponse.json": "0d36557b2abe291a3d7c68e4359f0c7071daa454e4026f9150fe7fbb800ba8d9",
   "v2/ThreadQueueUpdateParams.json": "fa7fcb29e72763d216a736a1529abaf216aff91ee37ffa0639fbb9835cf81ccc",
   "v2/ThreadQueueUpdateResponse.json": "6ec2ff1153cbbd357c87e0ed47c98385dab3fe3d176c1559ad1bd26c4848aa83",
   "v2/ThreadReadParams.json": "dfe040c6ac71d30795b8be3f3ff232e66f362a37f883b491e5d1ea367f470db4",
   "v2/ThreadReadResponse.json": "4ee5071cf8c7245189e5bd0819e459b9d974d5949708372fee68b6fc5329f90d",
   "v2/ThreadReadStateChangedNotification.json": "e3387ae0890ac14ed45ba1046f706b51a57b97caef645b080d6946b257a17c4b",
   "v2/ThreadReadStateUpdateParams.json": "cd83d79885d7b9216074d89d61821274e84d9a72981f6c0d39e014f42b268a96",
   "v2/ThreadReadStateUpdateResponse.json": "1ba713b18c3c53c737d503bac5614f2bd35c2ab4d54a8090287555f77634bd0d",
   "v2/ThreadRealtimeAppendAudioParams.json": "10e3a38def5978afe7417d5754f28fda86863126ba7ae2746e77d56520c84130",
   "v2/ThreadRealtimeAppendAudioResponse.json": "e1e020945423a35d6feb7d529f6d75462bb220c4ec42fa54fbda07b62445b602",
   "v2/ThreadRealtimeAppendSpeechParams.json": "864db8a10d2a390e257db29eb0530e80f4e3e569b0d29011b1893083deeab926",
   "v2/ThreadRealtimeAppendSpeechResponse.json": "deceb9fdcc69931ed293c977976ceaa7734297bcb1f68dae3eb7e671bf518096",
   "v2/ThreadRealtimeAppendTextParams.json": "27f2531b0b441253ad3adfc03fa3c75e4063005aeabddbf0ca2eac1e56d19b46",
   "v2/ThreadRealtimeAppendTextResponse.json": "b160a533fc2dbe9ac987413b0b142d4c4b8041b66e3054bcda2c085f4e8c565b",
   "v2/ThreadRealtimeClosedNotification.json": "5290a73f8d4652b59d2f82d89c7bd289003fe2981fb0c628a61e801fa2123364",
   "v2/ThreadRealtimeErrorNotification.json": "aeba7e4b477b4825b41990a4da69b0f3cb3a00f44cf9e2e42e275b944b7cb040",
   "v2/ThreadRealtimeItemAddedNotification.json": "48aabfcbfd2361b5830a93257bc9eb31a6933f6e390694e188bfb287acbad9b4",
   "v2/ThreadRealtimeItemCompletedNotification.json": "b2a5e38840b8afc2111620c332801603e832b91ad4c95dd1f13c926923b760ef",
   "v2/ThreadRealtimeItemStartedNotification.json": "ef1a68a635ce680b321e276fd9144ef614b37bab16942368bdc16bb8ee217f46",
   "v2/ThreadRealtimeItemTranscriptDeltaNotification.json": "42f2456726367b90a2626a32f3f88495de87032243beecd9bfbad28734f4b62d",
   "v2/ThreadRealtimeListVoicesParams.json": "ef4d55618412bfb2c95179e0a8441996b48d7b1311d395996517be1abeb85d53",
   "v2/ThreadRealtimeListVoicesResponse.json": "ec9270de3b1b177ab5f6fecfa64434a69b69fade6b0cbc2452962b09b207abc2",
   "v2/ThreadRealtimeOutputAudioDeltaNotification.json": "4f73a5c606fda4984da4fc14e4cd98f62c8f9aa75b2db17cff76562c2d176ec0",
   "v2/ThreadRealtimeSdpNotification.json": "1e276f48d346e6cace65551f84ef9b0bc8daba2a3ce93499f3a902551de239fc",
   "v2/ThreadRealtimeStartParams.json": "46ad48bf0050f101363940c66a49a9ebc2ed24c383cfd7d096e67bb09c137eaf",
   "v2/ThreadRealtimeStartResponse.json": "2133c6226dbd546189da197a30f60df910b5b5e197f61b1bbfc5679a92377d65",
   "v2/ThreadRealtimeStartedNotification.json": "483d324381a8ced04c8ab158c825bca2b64c06a4e85b350a086730050fe8f188",
   "v2/ThreadRealtimeStopParams.json": "da0e765e71d37c3c0b331e7666ad5c32483e2b0775e8439b642ec63602c974cb",
   "v2/ThreadRealtimeStopResponse.json": "0a138fb932680fd38add3e74473ff998266fb7c79e1dcec1d8762b42a29b9562",
   "v2/ThreadRealtimeTranscriptDeltaNotification.json": "1a6add677534de891026eb56aac815b2585fbd4a6d6475f679a722c52b778703",
   "v2/ThreadRealtimeTranscriptDoneNotification.json": "0000453425e300fd19ac2bc5fba4ebf3fbce48ac9a9b62ceb8bc5db8b6c77fff",
   "v2/ThreadResumeParams.json": "9642460eb42e9a6e8fa8e12b4381e8ed939d10b1ad8690e694d84467ea76d41a",
   "v2/ThreadResumeResponse.json": "9ab25f81ec27b83042c469fd031127c8eaf1a3ac8e2cdc53e76cb24f8e03ce28",
   "v2/ThreadRevertParams.json": "3a5e85a67906c8ea3ad9f5065559d263d968a28a957739e7a1d9e4e1981e4eb8",
   "v2/ThreadRevertResponse.json": "f9414442fee237370bf03444e1273a89f25ce2df3eadcab9f034ae27a01ae009",
   "v2/ThreadRevertedNotification.json": "570995a91a4436d403bafbf9a4c34ead666b137ecd5406803e14826a6d84cf22",
   "v2/ThreadSampleCancelParams.json": "199d639a7aef0983f740e59d384c1e51949f03d768eb581c753feca58c619d1f",
   "v2/ThreadSampleCancelResponse.json": "3de53c3b5e7120bdeda31b49058ceb75b90065b7ca4e530f6dc13ef10105760f",
   "v2/ThreadSampleParams.json": "feefe832b4e970483428c2b761c66dee602619e78f03d506269dd57262afd363",
   "v2/ThreadSampleResponse.json": "573c194687d053ef70c599e73b86ff2255c3166d18728adf3b823b866dfe28a7",
   "v2/ThreadSearchOccurrencesParams.json": "c941938fd6e89675f6a6d2a475ac4433aad64614c3954515b13bf248e1c13525",
   "v2/ThreadSearchOccurrencesResponse.json": "193e1f78e427a93f5a6471b7b69ea3f6d980c924ca26e20845992bc5b33d9dd9",
   "v2/ThreadSearchParams.json": "5c3bbb9d37d7d83f3f7747423427ff9c8b0f1154ac8cd7c832995a763dfa8e61",
   "v2/ThreadSearchResponse.json": "e608e9fef596d16d650a628f202f68fcb8ec2b603d6f27f3698eae1132e5f04c",
   "v2/ThreadSectionChangedNotification.json": "a0afa08af1a5311ef5bf59170d3c3fd2f931010f615bc12109778843a7f43c6b",
   "v2/ThreadSectionCreateParams.json": "e3bf941ceab7a4dd39ce1b4063168621d60162aa97f7171cef59819c999c501e",
   "v2/ThreadSectionCreateResponse.json": "2b0b0e7a2651354aac35aa5d1a423b9f207ee8d46b2de077df747f4ed4f4c8de",
   "v2/ThreadSectionDeleteParams.json": "93cc3d12bd5580966b59bbab8f2ccddd31b3b4bce56f76d49cfe41f1916b5deb",
   "v2/ThreadSectionDeleteResponse.json": "9bbee5cca1fca02e4a65c2481dc3b24f090bca7afb786923ee481017b133b091",
   "v2/ThreadSectionListParams.json": "6aea71b3fba46351fcaf648eab0da564080ba424599a012648abd9fd44464cf8",
   "v2/ThreadSectionListResponse.json": "dc3b5e5501a56ea2a1a83cb97c5221b355629f8c9468793d94e22673424140bc",
   "v2/ThreadSectionMoveParams.json": "48bc921055838df25c5595c96be7bd25beef3accb8bd1d28026fcaa7d81487b1",
   "v2/ThreadSectionMoveResponse.json": "243299d7eebd4fb264d4e75efeb5058982681202371c2b83ff1a63b3369ddbb6",
   "v2/ThreadSectionUpdateParams.json": "6cc7b7e486026a59d6fcc0701407d9293c0fe8b96e41894630c3a39fee967980",
   "v2/ThreadSectionUpdateResponse.json": "4588cbf0374204c17f02f15eecb5390cd5346bc551675e07e541bbfd28d020bf",
   "v2/ThreadSetNameParams.json": "8e334c816bbaeb80f807aca61bf659246f3f60c245c21b5cb7e3ca4ee3ce4820",
   "v2/ThreadSetNameResponse.json": "f8763716433feea94f7c1ebd59b6cea4c261432e83240c13a8d49ba8185aa567",
   "v2/ThreadSettingsUpdateParams.json": "749419634bb7ed66216d72bf9d8734ecf0e6efaa8cd46fe51a117d1b42ed9657",
   "v2/ThreadSettingsUpdateResponse.json": "adb6c5232ff2474b61ac1811c9fe0faf8beae7f629c9bb2182190679d82bf0b1",
   "v2/ThreadSettingsUpdatedNotification.json": "5e0f512bcca5fbf3cfea9f13574928ad26e790d5bc765ea92cd024a7ac96f86e",
   "v2/ThreadShellCommandParams.json": "dc646457ca36be601c8c3d15c44d14907d9a165ccf2b9635a8e9a878f0ca0727",
   "v2/ThreadShellCommandResponse.json": "fd4911613f6a6da2ca13b75342501d4d61f64e00a1083c6d60038369b8caeefe",
   "v2/ThreadStartParams.json": "80a40a7fac15b4bf70efb7f893fb353acc0a0d30c68f54aee4f01923deca85de",
   "v2/ThreadStartResponse.json": "d98f3ee79c052e04fda92f60028249e6685389a017bf190b6c2c418d06533375",
   "v2/ThreadStartedNotification.json": "c8a3bf5237cbaf4522f62d683f958486836a29c2cad9e5c4d0db3eeb10b2372a",
   "v2/ThreadStatusChangedNotification.json": "26f3c60c1b73f7fa2d31c74429cdc36f8746c76c33e3d314b3fb61d3661f05f6",
   "v2/ThreadTimelineListParams.json": "c585f0e23ed65406dd80f0e0b2956f3f87e7a7aa03627e5e002c61bfc4e1f6c5",
   "v2/ThreadTimelineListResponse.json": "86cda50f37c6432ad17270827aa28d3f5bca024daa9632d0924f66f50659eeb1",
   "v2/ThreadTokenUsageUpdatedNotification.json": "aba4f6c7e4a19b2b842c08ee793b57000c07dafd57b922ad0d8e7c76609108c2",
   "v2/ThreadTurnsListParams.json": "2a8b93d7d4437cc25e16a1dde16d8db3c338d39e16c5eece2a56e943a21577d7",
   "v2/ThreadTurnsListResponse.json": "bccb5eb4fcde318825e4e92cadb85cda57315fceb9e46a3b6dc0582f91c2c72b",
   "v2/ThreadUnarchiveParams.json": "a1d5d847b61ea16ab09d5b9d1c1461134a7829292aae02a7e11b0a69b00c76ca",
   "v2/ThreadUnarchiveResponse.json": "b6c679c30c2014ef1ea8a06ff98977e15a2f4bef848db0d3e6c75a69e49a3c37",
   "v2/ThreadUnarchivedNotification.json": "fc00949cdc588b84800a26403647eda0e22d6f28663dc032a90db9c20dfa822d",
   "v2/ThreadUnsubscribeParams.json": "77c67e0dc0a729af2d4612f30ed63f1297160232e96cd32b7cb9cc3e7fff0233",
   "v2/ThreadUnsubscribeResponse.json": "9cad5e71a589c3c20e0980ce34a894a29e2898a075b10b1493bc87f32500081a",
   "v2/TurnCompletedNotification.json": "00b691508bb0187ecc5f080bb1608add7137672698daed6922967ad90bcb16e1",
   "v2/TurnDiffUpdatedNotification.json": "59a02535094b591b926cdc11a8e5f5babf73b442323a02cace1661c62f0c2918",
   "v2/TurnInterruptParams.json": "6dff382dae73d1dbc58406ed045605f647e7a49660e2540fbd2c6c24d60c5f2b",
   "v2/TurnInterruptResponse.json": "531de6be06fe979b5963f249bab82498a175e614bf65ac12fb2e849dfe60bcf1",
   "v2/TurnModerationMetadataNotification.json": "90fe9ade83c46fd42af9d023737a9990595dac71e059158744950f538e802876",
   "v2/TurnPlanUpdatedNotification.json": "2522f743be0a1e9666dec5ad4f18d8ecba3c4f16e66d510b1491d4117d1dd0ba",
   "v2/TurnSettingsUpdateParams.json": "3c0198540df66802752daa59680733221e0bc2deaf3cd0ab2c5b9daa6332ef7a",
   "v2/TurnSettingsUpdateResponse.json": "504e2ef2c3d06b13a107bf94a74791ff7f61c4a234f0beff78dca406ae2d1181",
   "v2/TurnStartParams.json": "d13cb408b906669e8d3e8694b42148a75180d4dcd0eeac6867271add8dfa1864",
   "v2/TurnStartResponse.json": "b75b88c2f507685b948d06166b5436678fd320c9878883d97f5a17f620a25116",
   "v2/TurnStartedNotification.json": "628bc9c1b9dc14f2e33ab374cc6203ca1e405ec1e7b5426d110cfa7f26904592",
   "v2/TurnSteerParams.json": "ba7034e96620c999cf0164f08bc753f58ff2b214f2025ab409f8ce42dc4cc708",
   "v2/TurnSteerResponse.json": "866ba9a77c12b5d570c837d58f73bf40b24e50fa93404bdf792dd984d313b1aa",
   "v2/UserVerificationCancelParams.json": "b8a3215fe56e153a6face459d957a069f5c69654751f84f27aeb2d67f0d1f20f",
   "v2/UserVerificationCancelResponse.json": "384ef333de19d96b526e7b9eb5a336a38764a8017c9543b09909d4eeb084483f",
   "v2/UserVerificationDeleteParams.json": "9fe936fcdab903d8184dc2326af63b2c532661229454e8c342f120eebeed5b6d",
   "v2/UserVerificationDeleteResponse.json": "00b50e3aa428add612a5dcbc4a5670de29445c67d205bf31c1ab0b164edbe354",
   "v2/UserVerificationEnrollParams.json": "4a4d39ca59260b03d0f0e8509d772de4868fe5067f7a52c289ce47a7de1ef3c3",
   "v2/UserVerificationEnrollResponse.json": "1be0c528d162966bb1a8356d38b70dccc1d9f89c9bf1feab3f7faee1789e07d3",
   "v2/UserVerificationRpcError.json": "e4ebddebb42f8e5233e12707bffee4affd34370c7e129b6a2bb6bc83655539bc",
   "v2/UserVerificationStatusParams.json": "994ab5cf01c087cbe84443eac3ea3e160a9bfda7a281f149c66f9b68198513f4",
   "v2/UserVerificationStatusResponse.json": "a25ba7ed500b325f5a5cadb76412b73160704999a90e4cb63d921f28eeb7f93e",
   "v2/UserVerificationVerifyParams.json": "e3a117b2c2882cb6e5f4e97cab924516a41f8da992ccd9ffe6fef070046815fb",
   "v2/UserVerificationVerifyResponse.json": "125383b59e1f0e34c588f1e9cc58b25dfd294d32c4dfd23e5dece26d3bef461e",
   "v2/WarningNotification.json": "f83c400591b923400ca0beaaaab1341c712d5ac0dee4ce6868a8e590f46490f9",
   "v2/WindowsSandboxReadinessResponse.json": "077f60a3d6d1fc226c45059472b29caf675fdc3fdebb29569eaab94bd05ceb00",
   "v2/WindowsSandboxSetupCompletedNotification.json": "dc5383ae8fc2a46badbc2dab3ccd0447fed97729c2d5a177e28c4a7e2a60c329",
   "v2/WindowsSandboxSetupStartParams.json": "8610d077fff4fc5811f2e33dea82617a15ffb82f08e55e1540aef877133f5b4f",
   "v2/WindowsSandboxSetupStartResponse.json": "830bf89deac3e73e36b7d9799ceed32ee25e782c30b1d25266374aa020d3bc7e",
   "v2/WindowsWorldWritableWarningNotification.json": "bfa34d4890c8121a04412b8d53314a13adf98289fdd948857fd97b808dcbe79e"
  }
 },
 "o1": {
  "budget_gate": {
   "command": "python3 common/scripts/amc_check.py --host claude budget --codex-laps 1",
   "at": "2026-11-14T19:43:34Z",
   "output": "ok",
   "exit": 0,
   "log_record": {
    "time": "2026-11-14T19:43:34+00:00",
    "kind": "codex",
    "role": "codex",
    "count": 1,
    "admitted": true,
    "readings": {
     "claude_five_hour": {"pct": 9, "resets_at": "2026-11-14T22:10:00+00:00"},
     "claude_weekly": {"pct": 5, "resets_at": "2026-11-21T07:00:00+00:00"},
     "codex_weekly": {"pct": 13.0, "resets_at": "2026-11-21T10:22:29+00:00"}
    }
   },
   "log_before": "no .git/amc-usage-log.jsonl existed; the gate created it with this one record"
  },
  "login_status": {"command": "codex login status", "exit": 0, "method": "ChatGPT"},
  "native_rate_limits_before_model_use": {
   "accountId_present": true,
   "observed_at": 1794685735.884209,
   "ordinaryUsageAllowed": true,
   "rateLimits": {
    "limitId": "codex",
    "limitName": null,
    "primary": {"resetsAt": 1795256549, "usedPercent": 14, "windowDurationMins": 10080},
    "rateLimitReachedType": null,
    "secondary": null,
    "spendControlReached": false
   },
   "rateLimitsByLimitId": {
    "codex": {
     "limitId": "codex",
     "limitName": null,
     "primary": {"resetsAt": 1795256549, "usedPercent": 14, "windowDurationMins": 10080},
     "rateLimitReachedType": null,
     "secondary": null,
     "spendControlReached": false
    }
   },
   "response_keys": [
    "accountId",
    "ordinaryUsageAllowed",
    "rateLimitResetCredits",
    "rateLimitUpsell",
    "rateLimits",
    "rateLimitsByLimitId"
   ]
  },
  "native_rate_limits_after_turns": {
   "accountId_present": true,
   "observed_at": 1794685754.9237213,
   "ordinaryUsageAllowed": true,
   "rateLimits": {
    "limitId": "codex",
    "limitName": null,
    "primary": {"resetsAt": 1795256549, "usedPercent": 14, "windowDurationMins": 10080},
    "rateLimitReachedType": null,
    "secondary": null,
    "spendControlReached": false
   },
   "rateLimitsByLimitId": {
    "codex": {
     "limitId": "codex",
     "limitName": null,
     "primary": {"resetsAt": 1795256549, "usedPercent": 14, "windowDurationMins": 10080},
     "rateLimitReachedType": null,
     "secondary": null,
     "spendControlReached": false
    }
   },
   "response_keys": [
    "accountId",
    "ordinaryUsageAllowed",
    "rateLimitResetCredits",
    "rateLimitUpsell",
    "rateLimits",
    "rateLimitsByLimitId"
   ]
  },
  "rate_limit_comparison": "native account/rateLimits/read: codex weekly (10080 min) 14% used; budget gate (rollout-derived, minutes earlier): codex_weekly 13.0%; same reset 2026-11-21T10:22:29Z; no quota change",
  "probe": {
   "root": "<probe-dir> (a new /tmp directory, retained, outside the AMC checkout)",
   "fixture": {
    "file": "evidence/sample.py",
    "file_sha256": "184dc2fe6e1d2f7108d62731e539aeeeac2b165f4ee5e87607076f6b92082513",
    "head": "aa7c4c5304ecc1db3df77e83a2f76567519bd32c",
    "packet_bytes": 581,
    "packet_sha256": "0f7a0200219b9e8297648c383fddffdca83b8cb0758a9a629c6697499f82e604",
    "repo": "<probe-dir>/fixture"
   },
   "reviewer_dir": {
    "empty": true,
    "git_in_self_or_ancestor": false,
    "git_rev_parse_inside_exit": 128,
    "mode": "0o700",
    "path": "<probe-dir>/reviewer-cwd"
   },
   "reviewer_dir_empty_after": true,
   "launch": {
    "argv": [
     "app-server",
     "--stdio",
     "--strict-config",
     "-c",
     "features.apps=false",
     "-c",
     "features.plugins=false",
     "-c",
     "features.memories=false",
     "-c",
     "features.shell_tool=false",
     "-c",
     "features.multi_agent=false",
     "-c",
     "features.hooks=false",
     "-c",
     "features.browser_use=false",
     "-c",
     "features.in_app_browser=false",
     "-c",
     "features.computer_use=false",
     "-c",
     "features.image_generation=false",
     "-c",
     "features.view_image=false",
     "-c",
     "features.goals=false",
     "-c",
     "features.sleep_tool=false",
     "-c",
     "features.code_mode=false",
     "-c",
     "features.code_mode_host=false",
     "-c",
     "web_search=\"disabled\"",
     "-c",
     "memories.use_memories=false",
     "-c",
     "memories.generate_memories=false",
     "-c",
     "project_doc_max_bytes=0"
    ],
    "cwd": "<probe-dir>/reviewer-cwd",
    "env_dropped": ["GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE"],
    "env_set": {"GIT_CEILING_DIRECTORIES": "<probe-dir>", "PWD": "<probe-dir>/reviewer-cwd", "TMPDIR": "<probe-dir>/runtime"},
    "new_process_group": true,
    "started": true
   },
   "forbidden_ids_checked": 1,
   "elapsed_seconds": 20.2,
   "messages_received": 78,
   "close": {"exit": 0, "signal": "SIGTERM"}
  },
  "initialize": {
   "codexHome": "<codex-home>",
   "platformFamily": "unix",
   "platformOs": "linux",
   "response_keys": ["codexHome", "platformFamily", "platformOs", "userAgent"],
   "userAgent_first_token": "amc_rc2_observer/0.167.2",
   "userAgent_sha256": "01ad76cb2ee57b11a039e941b757d256a75920c942bc82ee78a45bdd3733c4cf"
  },
  "config_read": {
   "all_controls_effective": true,
   "approval_policy": null,
   "config_keys": [
    "agents",
    "allow_login_shell",
    "allow_symlinked_codex_home",
    "analytics",
    "approval_policy",
    "approvals_reviewer",
    "apps",
    "apps_mcp_product_sku",
    "audio",
    "auto_review",
    "background_terminal_max_timeout",
    "browser_use",
    "chatgpt_base_url",
    "check_for_update_on_startup",
    "cli_auth_credentials_store",
    "cloud",
    "compact_prompt",
    "computer_use",
    "daybreak",
    "default_permissions",
    "desktop",
    "developer_instructions",
    "disable_paste_burst",
    "experimental_compact_prompt_file",
    "experimental_realtime_start_instructions",
    "experimental_realtime_webrtc_call_base_url",
    "experimental_realtime_ws_backend_prompt",
    "experimental_realtime_ws_base_url",
    "experimental_realtime_ws_model",
    "experimental_realtime_ws_startup_context",
    "experimental_thread_store",
    "experimental_thread_store_endpoint",
    "experimental_use_unified_exec_tool",
    "features",
    "feedback",
    "file_opener",
    "forced_chatgpt_workspace_id",
    "forced_login_method",
    "ghost_snapshot",
    "goals",
    "hide_agent_reasoning",
    "history",
    "hooks",
    "include_apps_instructions",
    "include_collaboration_mode_instructions",
    "include_environment_context",
    "include_environment_context_time",
    "include_permissions_instructions",
    "instructions",
    "js_repl_node_module_dirs",
    "js_repl_node_path",
    "log_dir",
    "marketplaces",
    "mcp_enterprise_managed_auth",
    "mcp_oauth_callback_port",
    "mcp_oauth_callback_url",
    "mcp_oauth_credentials_store",
    "mcp_optional_startup_grace_ms",
    "mcp_servers",
    "memories",
    "model",
    "model_auto_compact_token_limit",
    "model_auto_compact_token_limit_scope",
    "model_catalog_json",
    "model_context_window",
    "model_instructions_file",
    "model_post_turn_compact_threshold_percent",
    "model_provider",
    "model_providers",
    "model_reasoning_effort",
    "model_reasoning_summary",
    "model_verbosity",
    "notice",
    "notify",
    "openai_base_url",
    "orchestrator",
    "oss_provider",
    "otel",
    "permissions",
    "personality",
    "plan_mode_reasoning_effort",
    "plugins",
    "profile",
    "profiles",
    "project_doc_fallback_filenames",
    "project_doc_max_bytes",
    "project_root_markers",
    "projects",
    "realtime",
    "responses_api_metadata",
    "review_model",
    "sandbox_mode",
    "sandbox_workspace_write",
    "service_tier",
    "shell_environment_policy",
    "show_raw_agent_reasoning",
    "skills",
    "sqlite_home",
    "suppress_unstable_features_warning",
    "thread_unload_delay_secs",
    "tool_output_token_limit",
    "tool_suggest",
    "tools",
    "tui",
    "web_search",
    "windows"
   ],
   "controls": {
    "features.apps": {"effective": false, "wanted": false},
    "features.browser_use": {"effective": false, "wanted": false},
    "features.code_mode": {"effective": false, "wanted": false},
    "features.code_mode_host": {"effective": false, "wanted": false},
    "features.computer_use": {"effective": false, "wanted": false},
    "features.goals": {"effective": false, "wanted": false},
    "features.hooks": {"effective": false, "wanted": false},
    "features.image_generation": {"effective": false, "wanted": false},
    "features.in_app_browser": {"effective": false, "wanted": false},
    "features.memories": {"effective": false, "wanted": false},
    "features.multi_agent": {"effective": false, "wanted": false},
    "features.plugins": {"effective": false, "wanted": false},
    "features.shell_tool": {"effective": false, "wanted": false},
    "features.sleep_tool": {"effective": false, "wanted": false},
    "features.view_image": {"effective": false, "wanted": false},
    "memories.generate_memories": {"effective": false, "wanted": false},
    "memories.use_memories": {"effective": false, "wanted": false},
    "project_doc_max_bytes": {"effective": 0, "wanted": 0},
    "web_search": {"effective": "disabled", "wanted": "disabled"}
   },
   "features_count": 28,
   "features_key_present": true,
   "mcp_servers_count": 1,
   "mcp_servers_names_sha256": "26aa0545efb7a951cbf930c5458eccfaf5582d2088ef76b3ab44096094da9238",
   "model": "gpt-6-astra",
   "model_context_window": null,
   "model_provider": null,
   "model_reasoning_effort": "xhigh",
   "provider_source": "config/read model_provider is null; built-in id passed",
   "provider_used": "openai",
   "response_keys": ["config", "origins"],
   "sandbox_mode": null
  },
  "experimental_feature_list_shape": {
   "count": 203,
   "pages": 1,
   "item_keys": ["announcement", "defaultEnabled", "description", "displayName", "enabled", "name", "stage"]
  },
  "model_list": {
   "bound_effort_supported": true,
   "bound_model_hidden": false,
   "bound_model_listed": true,
   "count": 11,
   "default_effort": "medium",
   "item_keys": [
    "additionalSpeedTiers",
    "availabilityNux",
    "availableAccessPrograms",
    "defaultReasoningEffort",
    "defaultServiceTier",
    "description",
    "displayName",
    "hidden",
    "id",
    "inputModalities",
    "isDefault",
    "model",
    "modelSpecialty",
    "multiAgentVersion",
    "serviceTiers",
    "supportedReasoningEfforts",
    "supportsPersonality",
    "upgrade",
    "upgradeInfo"
   ],
   "pages": 1,
   "supported_efforts": ["low", "medium", "high", "xhigh", "max", "ultra"]
  },
  "thread_start": {
   "activePermissionProfile": null,
   "approvalPolicy": "never",
   "approvalsReviewer": "auto_review",
   "checks": {
    "approvalPolicy_never": true,
    "cwd_is_reviewer_dir": true,
    "id_not_forbidden": true,
    "model": true,
    "modelProvider": true,
    "no_forkedFromId": true,
    "no_turns": true,
    "reasoningEffort": true,
    "sandbox_readOnly_no_network": true
   },
   "cwd": "<probe-dir>/reviewer-cwd",
   "developer_instructions_sha256": "b50f98c02beb1c589a7ff366ae41b7366869795af08a51f259d4c757f1a8ec4b",
   "disabledPluginIds_count": 0,
   "forbidden_ids_checked": 1,
   "instructionSources": [],
   "model": "gpt-6-astra",
   "modelProvider": "openai",
   "multiAgentMode": "explicitRequestOnly",
   "reasoningEffort": "xhigh",
   "request_bytes": 721,
   "request_param_keys": [
    "allowProviderModelFallback",
    "approvalPolicy",
    "config",
    "cwd",
    "developerInstructions",
    "dynamicTools",
    "model",
    "modelProvider",
    "sandbox",
    "selectedCapabilityRoots"
   ],
   "request_sha256": "eff8bb8359cbcedef815e7f3549ce200f118947f7613274775d0fa43eceab6a5",
   "response_echoes_start_only_fields": [],
   "response_keys": [
    "activePermissionProfile",
    "approvalPolicy",
    "approvalsReviewer",
    "cwd",
    "disabledPluginIds",
    "instructionSources",
    "model",
    "modelProvider",
    "multiAgentMode",
    "reasoningEffort",
    "runtimeWorkspaceRoots",
    "sandbox",
    "serviceTier",
    "thread"
   ],
   "runtimeWorkspaceRoots": ["<probe-dir>/reviewer-cwd"],
   "sandbox": {"networkAccess": false, "type": "readOnly"},
   "serviceTier": null,
   "thread_cliVersion": "0.167.2",
   "thread_ephemeral": false,
   "thread_historyMode": "paginated",
   "thread_id": "01a1db9b-13d3-7630-b232-14ec188890f1",
   "thread_keys": [
    "agentNickname",
    "agentRole",
    "canAcceptDirectInput",
    "cliVersion",
    "createdAt",
    "cwd",
    "daybreakEnabled",
    "environments",
    "ephemeral",
    "extra",
    "forkedFromId",
    "gitInfo",
    "historyMode",
    "id",
    "model",
    "modelProvider",
    "name",
    "originator",
    "parentThreadId",
    "path",
    "preview",
    "projectId",
    "reasoningEffort",
    "recencyAt",
    "section",
    "sectionEnteredAt",
    "sessionId",
    "source",
    "status",
    "threadSource",
    "turns",
    "updatedAt"
   ],
   "thread_path": "<codex-sessions>/2026/11/14/rollout-2026-11-14T19-48-55-01a1db9b-13d3-7630-b232-14ec188890f1.jsonl",
   "thread_source": "vscode",
   "thread_status": {"type": "idle"}
  },
  "thread_started_notification": {
   "id_equals": true,
   "keys": [
    "agentNickname",
    "agentRole",
    "canAcceptDirectInput",
    "cliVersion",
    "createdAt",
    "cwd",
    "daybreakEnabled",
    "environments",
    "ephemeral",
    "extra",
    "forkedFromId",
    "gitInfo",
    "historyMode",
    "id",
    "model",
    "modelProvider",
    "name",
    "originator",
    "parentThreadId",
    "path",
    "preview",
    "projectId",
    "reasoningEffort",
    "recencyAt",
    "section",
    "sectionEnteredAt",
    "sessionId",
    "source",
    "status",
    "threadSource",
    "turns",
    "updatedAt"
   ],
   "seen": true
  },
  "mcp_server_status": {
   "item_keys": [
    "authStatus",
    "httpOrigin",
    "name",
    "pluginId",
    "resourceTemplates",
    "resources",
    "runtimeStatus",
    "serverCapabilities",
    "serverInfo",
    "toolListMeta",
    "tools",
    "toolsError"
   ],
   "response_keys": ["data", "nextCursor"],
   "servers": 1,
   "tools_total": 0
  },
  "turns": [
   {
    "label": "ack-1",
    "turn_id": "01a1db9b-13e5-7340-8c72-31498cb9c3df",
    "status": "completed",
    "turn_started_seen": true,
    "start_response_turn_status": "inProgress",
    "turn_completed_keys": ["completedAt", "durationMs", "error", "id", "items", "itemsView", "rootTurnId", "startedAt", "status"],
    "request_bytes_B": 728,
    "request_sha256": "177c1dc1b72c8f4b98e51589a699d618d3069bc112602e44e93b97288a61fc1f",
    "text_bytes": 413,
    "text_sha256": "bf903f2fd6a9c408cdd25e705dffcb71dadb89de97f58c337d297b2a844cad14",
    "echo": [
     {
      "bytes": 413,
      "sha256": "bf903f2fd6a9c408cdd25e705dffcb71dadb89de97f58c337d297b2a844cad14",
      "via": "item/started"
     },
     {
      "bytes": 413,
      "sha256": "bf903f2fd6a9c408cdd25e705dffcb71dadb89de97f58c337d297b2a844cad14",
      "via": "item/completed"
     }
    ],
    "echo_matches_sent_text": true,
    "item_types": ["agentMessage", "userMessage"],
    "agent_messages": 1,
    "reply_sha256": "cb6544fc48297b96656f398f4c23a1200134bf2635ad221e210c116c87ed55d4",
    "ack_ok": true,
    "final_reply_ok": null,
    "final_verdict": null,
    "final_findings": null,
    "usage_updates_bound_to_thread_and_turn": 1,
    "usage_update_arrived_after_turn_completed": false,
    "last": {
     "cacheWriteInputTokens": 0,
     "cachedInputTokens": 0,
     "inputTokens": 9355,
     "outputTokens": 15,
     "reasoningOutputTokens": 0,
     "totalTokens": 9370
    },
    "total": {
     "cacheWriteInputTokens": 0,
     "cachedInputTokens": 0,
     "inputTokens": 9355,
     "outputTokens": 15,
     "reasoningOutputTokens": 0,
     "totalTokens": 9370
    },
    "modelContextWindow": 258400,
    "last_total_equals_input_plus_output": true,
    "P_previous_last_totalTokens": 0,
    "native_input_le_P_plus_B": null,
    "plan_6_4_context_check_P_plus_B_plus_256000": 256728,
    "plan_6_4_context_check_passes_at_W": true
   },
   {
    "label": "ack-2",
    "turn_id": "01a1db9b-2c2b-7cf0-81ef-b4ca985b9bca",
    "status": "completed",
    "turn_started_seen": true,
    "start_response_turn_status": "inProgress",
    "turn_completed_keys": ["completedAt", "durationMs", "error", "id", "items", "itemsView", "rootTurnId", "startedAt", "status"],
    "request_bytes_B": 744,
    "request_sha256": "415f3d7a50d8b92354c71cb12e945c29f64b772ecbaa443e9525e228e7399265",
    "text_bytes": 414,
    "text_sha256": "c8a64a092f07c4d236346c0bc25b84e2203b6eed3cf2230afd90db51b498aea4",
    "echo": [
     {
      "bytes": 414,
      "sha256": "c8a64a092f07c4d236346c0bc25b84e2203b6eed3cf2230afd90db51b498aea4",
      "via": "item/started"
     },
     {
      "bytes": 414,
      "sha256": "c8a64a092f07c4d236346c0bc25b84e2203b6eed3cf2230afd90db51b498aea4",
      "via": "item/completed"
     }
    ],
    "echo_matches_sent_text": true,
    "item_types": ["agentMessage", "reasoning", "userMessage"],
    "agent_messages": 1,
    "reply_sha256": "c048c39038d90fced1063871a9fd470ad3f11c353fee677cf23e4768bdc3bf4a",
    "ack_ok": true,
    "final_reply_ok": null,
    "final_verdict": null,
    "final_findings": null,
    "usage_updates_bound_to_thread_and_turn": 1,
    "usage_update_arrived_after_turn_completed": false,
    "last": {
     "cacheWriteInputTokens": 0,
     "cachedInputTokens": 0,
     "inputTokens": 9530,
     "outputTokens": 42,
     "reasoningOutputTokens": 25,
     "totalTokens": 9572
    },
    "total": {
     "cacheWriteInputTokens": 0,
     "cachedInputTokens": 0,
     "inputTokens": 18885,
     "outputTokens": 57,
     "reasoningOutputTokens": 25,
     "totalTokens": 18942
    },
    "modelContextWindow": 258400,
    "last_total_equals_input_plus_output": true,
    "P_previous_last_totalTokens": 9370,
    "native_input_le_P_plus_B": true,
    "plan_6_4_context_check_P_plus_B_plus_256000": 266114,
    "plan_6_4_context_check_passes_at_W": false
   },
   {
    "label": "final",
    "turn_id": "01a1db9b-4257-73a0-a411-dba893ec8bb4",
    "status": "completed",
    "turn_started_seen": true,
    "start_response_turn_status": "inProgress",
    "turn_completed_keys": ["completedAt", "durationMs", "error", "id", "items", "itemsView", "rootTurnId", "startedAt", "status"],
    "request_bytes_B": 1545,
    "request_sha256": "dd9e606dd02ecb8235623a3c4627d85666e8d49dba95dde49fb446db5a440ee4",
    "text_bytes": 204,
    "text_sha256": "d793c69976316a710871ca711c566bd17cf51f3d2435a287f78d7c22549ef83a",
    "echo": [
     {
      "bytes": 204,
      "sha256": "d793c69976316a710871ca711c566bd17cf51f3d2435a287f78d7c22549ef83a",
      "via": "item/started"
     },
     {
      "bytes": 204,
      "sha256": "d793c69976316a710871ca711c566bd17cf51f3d2435a287f78d7c22549ef83a",
      "via": "item/completed"
     }
    ],
    "echo_matches_sent_text": true,
    "item_types": ["agentMessage", "reasoning", "userMessage"],
    "agent_messages": 1,
    "reply_sha256": "4abfa5865ea33aeadce7a40acac2cf779081cf847802caad19527a2fa8b5fe63",
    "ack_ok": null,
    "final_reply_ok": true,
    "final_verdict": "ready",
    "final_findings": 0,
    "usage_updates_bound_to_thread_and_turn": 1,
    "usage_update_arrived_after_turn_completed": false,
    "last": {
     "cacheWriteInputTokens": 0,
     "cachedInputTokens": 0,
     "inputTokens": 9817,
     "outputTokens": 53,
     "reasoningOutputTokens": 28,
     "totalTokens": 9870
    },
    "total": {
     "cacheWriteInputTokens": 0,
     "cachedInputTokens": 0,
     "inputTokens": 28702,
     "outputTokens": 110,
     "reasoningOutputTokens": 53,
     "totalTokens": 28812
    },
    "modelContextWindow": 258400,
    "last_total_equals_input_plus_output": true,
    "P_previous_last_totalTokens": 9572,
    "native_input_le_P_plus_B": true,
    "plan_6_4_context_check_P_plus_B_plus_256000": 267117,
    "plan_6_4_context_check_passes_at_W": false
   }
  ],
  "window_constant": true,
  "notifications": {
   "counts": {
    "account/rateLimits/updated": 3,
    "account/updated": 1,
    "item/agentMessage/delta": 23,
    "item/completed": 8,
    "item/started": 8,
    "remoteControl/status/changed": 1,
    "thread/readState/changed": 3,
    "thread/started": 1,
    "thread/status/changed": 6,
    "thread/tokenUsage/updated": 3,
    "turn/completed": 3,
    "turn/moderationMetadata": 3,
    "turn/started": 3,
    "warning": 1
   },
   "order_by_turn": [
    ["remoteControl/status/changed", null],
    ["account/updated", null],
    ["thread/started", null],
    ["warning", null],
    ["thread/status/changed", null],
    ["turn/started", "ack-1"],
    ["item/started", "ack-1"],
    ["item/completed", "ack-1"],
    ["item/started", "ack-1"],
    ["turn/moderationMetadata", "ack-1"],
    ["item/completed", "ack-1"],
    ["thread/tokenUsage/updated", "ack-1"],
    ["account/rateLimits/updated", null],
    ["thread/readState/changed", null],
    ["thread/status/changed", null],
    ["turn/completed", "ack-1"],
    ["thread/status/changed", null],
    ["turn/started", "ack-2"],
    ["item/started", "ack-2"],
    ["item/completed", "ack-2"],
    ["item/started", "ack-2"],
    ["item/completed", "ack-2"],
    ["item/started", "ack-2"],
    ["turn/moderationMetadata", "ack-2"],
    ["item/completed", "ack-2"],
    ["thread/tokenUsage/updated", "ack-2"],
    ["account/rateLimits/updated", null],
    ["thread/readState/changed", null],
    ["thread/status/changed", null],
    ["turn/completed", "ack-2"],
    ["thread/status/changed", null],
    ["turn/started", "final"],
    ["item/started", "final"],
    ["item/completed", "final"],
    ["item/started", "final"],
    ["item/completed", "final"],
    ["item/started", "final"],
    ["turn/moderationMetadata", "final"],
    ["item/completed", "final"],
    ["thread/tokenUsage/updated", "final"],
    ["account/rateLimits/updated", null],
    ["thread/readState/changed", null],
    ["thread/status/changed", null],
    ["turn/completed", "final"]
   ],
   "server_requests": [],
   "compaction": [],
   "error_notifications": [],
   "warning": "one warning after thread/started: code mode unavailable because code_mode_host is disabled; code mode fails closed"
  },
  "rollout": {
   "path": "<codex-sessions>/2026/11/14/rollout-2026-11-14T19-48-55-01a1db9b-13d3-7630-b232-14ec188890f1.jsonl",
   "found_by": "thread.path",
   "bytes": 120773,
   "sha256": "15f4d7782606deb5ab95ae9b9505e8a0eb9d2252a626fbb2dad6859c102af13c",
   "kept": "native storage only, never copied",
   "record_types": {
    "event_msg/item_completed": 8,
    "event_msg/task_complete": 3,
    "event_msg/task_started": 3,
    "event_msg/thread_settings_applied": 3,
    "event_msg/token_count": 3,
    "response_item/additional_tools": 1,
    "response_item/message": 11,
    "response_item/reasoning": 2,
    "session_meta/None": 1,
    "token_usage_record/None": 3,
    "turn_context/None": 3,
    "world_state/None": 1
   },
   "session_meta": {
    "cli_version": "0.167.2",
    "cwd": "<probe-dir>/reviewer-cwd",
    "cwd_equals_reviewer_dir": true,
    "id_equals_thread": true,
    "keys": [
     "base_instructions",
     "cli_version",
     "context_window",
     "creator_account_id",
     "creator_user_id",
     "cwd",
     "history_mode",
     "id",
     "memory_mode",
     "model_provider",
     "originator",
     "runtime_workspace_roots",
     "session_id",
     "source",
     "timestamp"
    ],
    "originator": "amc_rc2_observer",
    "source": "vscode"
   },
   "session_meta_extra": {
    "base_instructions_sha256": "8e1c880fafd741599ff467abcea3ce5aba1d81b62867e6a5ae7b6efb97cf6267",
    "context_window": {"window_id": "01a1db9b-13d7-73c2-bf23-001ebe9ee312"},
    "creator_ids_present": true,
    "history_mode": "paginated",
    "memory_mode": "disabled",
    "model_provider": "openai",
    "runtime_workspace_roots": ["<probe-dir>/reviewer-cwd"],
    "session_id_equals_id": true
   },
   "turn_context": [
    {
     "approval_policy": "never",
     "cwd_equals_reviewer_dir": true,
     "effort": "xhigh",
     "keys": [
      "approval_policy",
      "approvals_reviewer",
      "collaboration_mode",
      "comp_hash",
      "cwd",
      "disabled_plugin_ids",
      "effort",
      "model",
      "multi_agent_version",
      "permission_profile",
      "realtime_active",
      "root_turn_id",
      "sandbox_policy",
      "summary",
      "turn_id"
     ],
     "model": "gpt-6-astra",
     "sandbox_policy": {"type": "read-only"},
     "turn_id": "01a1db9b-13e5-7340-8c72-31498cb9c3df",
     "turn": "ack-1"
    },
    {
     "approval_policy": "never",
     "cwd_equals_reviewer_dir": true,
     "effort": "xhigh",
     "keys": [
      "approval_policy",
      "approvals_reviewer",
      "collaboration_mode",
      "comp_hash",
      "cwd",
      "disabled_plugin_ids",
      "effort",
      "model",
      "multi_agent_version",
      "permission_profile",
      "realtime_active",
      "root_turn_id",
      "sandbox_policy",
      "summary",
      "turn_id"
     ],
     "model": "gpt-6-astra",
     "sandbox_policy": {"type": "read-only"},
     "turn_id": "01a1db9b-2c2b-7cf0-81ef-b4ca985b9bca",
     "turn": "ack-2"
    },
    {
     "approval_policy": "never",
     "cwd_equals_reviewer_dir": true,
     "effort": "xhigh",
     "keys": [
      "approval_policy",
      "approvals_reviewer",
      "collaboration_mode",
      "comp_hash",
      "cwd",
      "disabled_plugin_ids",
      "effort",
      "model",
      "multi_agent_version",
      "permission_profile",
      "realtime_active",
      "root_turn_id",
      "sandbox_policy",
      "summary",
      "turn_id"
     ],
     "model": "gpt-6-astra",
     "sandbox_policy": {"type": "read-only"},
     "turn_id": "01a1db9b-4257-73a0-a411-dba893ec8bb4",
     "turn": "final"
    }
   ],
   "task_events": [
    {
     "keys": [
      "collaboration_mode_kind",
      "model_context_window",
      "root_turn_id",
      "started_at",
      "turn_attribution",
      "turn_id",
      "type"
     ],
     "turn_id": "01a1db9b-13e5-7340-8c72-31498cb9c3df",
     "type": "task_started",
     "turn": "ack-1"
    },
    {
     "keys": [
      "completed_at",
      "duration_ms",
      "last_agent_message",
      "root_turn_id",
      "started_at",
      "time_to_first_token_ms",
      "turn_id",
      "type"
     ],
     "turn_id": "01a1db9b-13e5-7340-8c72-31498cb9c3df",
     "type": "task_complete",
     "turn": "ack-1"
    },
    {
     "keys": [
      "collaboration_mode_kind",
      "model_context_window",
      "root_turn_id",
      "started_at",
      "turn_attribution",
      "turn_id",
      "type"
     ],
     "turn_id": "01a1db9b-2c2b-7cf0-81ef-b4ca985b9bca",
     "type": "task_started",
     "turn": "ack-2"
    },
    {
     "keys": [
      "completed_at",
      "duration_ms",
      "last_agent_message",
      "root_turn_id",
      "started_at",
      "time_to_first_token_ms",
      "turn_id",
      "type"
     ],
     "turn_id": "01a1db9b-2c2b-7cf0-81ef-b4ca985b9bca",
     "type": "task_complete",
     "turn": "ack-2"
    },
    {
     "keys": [
      "collaboration_mode_kind",
      "model_context_window",
      "root_turn_id",
      "started_at",
      "turn_attribution",
      "turn_id",
      "type"
     ],
     "turn_id": "01a1db9b-4257-73a0-a411-dba893ec8bb4",
     "type": "task_started",
     "turn": "final"
    },
    {
     "keys": [
      "completed_at",
      "duration_ms",
      "last_agent_message",
      "root_turn_id",
      "started_at",
      "time_to_first_token_ms",
      "turn_id",
      "type"
     ],
     "turn_id": "01a1db9b-4257-73a0-a411-dba893ec8bb4",
     "type": "task_complete",
     "turn": "final"
    }
   ],
   "token_usage_records": [
    {
     "keys": [
      "response_id",
      "root_turn_id",
      "session_id",
      "thread_id",
      "thread_token_usage",
      "turn_id",
      "turn_token_usage",
      "usage"
     ],
     "response_id_present": true,
     "thread_id_bound": true,
     "turn_id": "01a1db9b-13e5-7340-8c72-31498cb9c3df",
     "turn_token_usage_keys": [
      "cache_write_input_tokens",
      "cached_input_tokens",
      "input_tokens",
      "output_tokens",
      "reasoning_output_tokens",
      "total_tokens"
     ],
     "usage": {
      "cache_write_input_tokens": 0,
      "cached_input_tokens": 0,
      "input_tokens": 9355,
      "output_tokens": 15,
      "reasoning_output_tokens": 0,
      "total_tokens": 9370
     },
     "usage_keys": [
      "cache_write_input_tokens",
      "cached_input_tokens",
      "input_tokens",
      "output_tokens",
      "reasoning_output_tokens",
      "total_tokens"
     ],
     "turn": "ack-1"
    },
    {
     "keys": [
      "response_id",
      "root_turn_id",
      "session_id",
      "thread_id",
      "thread_token_usage",
      "turn_id",
      "turn_token_usage",
      "usage"
     ],
     "response_id_present": true,
     "thread_id_bound": true,
     "turn_id": "01a1db9b-2c2b-7cf0-81ef-b4ca985b9bca",
     "turn_token_usage_keys": [
      "cache_write_input_tokens",
      "cached_input_tokens",
      "input_tokens",
      "output_tokens",
      "reasoning_output_tokens",
      "total_tokens"
     ],
     "usage": {
      "cache_write_input_tokens": 0,
      "cached_input_tokens": 0,
      "input_tokens": 9530,
      "output_tokens": 42,
      "reasoning_output_tokens": 25,
      "total_tokens": 9572
     },
     "usage_keys": [
      "cache_write_input_tokens",
      "cached_input_tokens",
      "input_tokens",
      "output_tokens",
      "reasoning_output_tokens",
      "total_tokens"
     ],
     "turn": "ack-2"
    },
    {
     "keys": [
      "response_id",
      "root_turn_id",
      "session_id",
      "thread_id",
      "thread_token_usage",
      "turn_id",
      "turn_token_usage",
      "usage"
     ],
     "response_id_present": true,
     "thread_id_bound": true,
     "turn_id": "01a1db9b-4257-73a0-a411-dba893ec8bb4",
     "turn_token_usage_keys": [
      "cache_write_input_tokens",
      "cached_input_tokens",
      "input_tokens",
      "output_tokens",
      "reasoning_output_tokens",
      "total_tokens"
     ],
     "usage": {
      "cache_write_input_tokens": 0,
      "cached_input_tokens": 0,
      "input_tokens": 9817,
      "output_tokens": 53,
      "reasoning_output_tokens": 28,
      "total_tokens": 9870
     },
     "usage_keys": [
      "cache_write_input_tokens",
      "cached_input_tokens",
      "input_tokens",
      "output_tokens",
      "reasoning_output_tokens",
      "total_tokens"
     ],
     "turn": "final"
    }
   ],
   "token_count": [
    {
     "info_keys": ["last_token_usage", "last_usage_includes_reasoning", "model_context_window", "total_token_usage"],
     "last": {
      "cache_write_input_tokens": 0,
      "cached_input_tokens": 0,
      "input_tokens": 9355,
      "output_tokens": 15,
      "reasoning_output_tokens": 0,
      "total_tokens": 9370
     },
     "model_context_window": 258400,
     "rate_limit_windows": {
      "primary": {"resets_at": 1795256549, "used_percent": 14.0, "window_minutes": 10080},
      "secondary": {"resets_at": null, "used_percent": null, "window_minutes": null}
     },
     "total": {
      "cache_write_input_tokens": 0,
      "cached_input_tokens": 0,
      "input_tokens": 9355,
      "output_tokens": 15,
      "reasoning_output_tokens": 0,
      "total_tokens": 9370
     },
     "turn_id": null
    },
    {
     "info_keys": ["last_token_usage", "last_usage_includes_reasoning", "model_context_window", "total_token_usage"],
     "last": {
      "cache_write_input_tokens": 0,
      "cached_input_tokens": 0,
      "input_tokens": 9530,
      "output_tokens": 42,
      "reasoning_output_tokens": 25,
      "total_tokens": 9572
     },
     "model_context_window": 258400,
     "rate_limit_windows": {
      "primary": {"resets_at": 1795256549, "used_percent": 14.0, "window_minutes": 10080},
      "secondary": {"resets_at": null, "used_percent": null, "window_minutes": null}
     },
     "total": {
      "cache_write_input_tokens": 0,
      "cached_input_tokens": 0,
      "input_tokens": 18885,
      "output_tokens": 57,
      "reasoning_output_tokens": 25,
      "total_tokens": 18942
     },
     "turn_id": null
    },
    {
     "info_keys": ["last_token_usage", "last_usage_includes_reasoning", "model_context_window", "total_token_usage"],
     "last": {
      "cache_write_input_tokens": 0,
      "cached_input_tokens": 0,
      "input_tokens": 9817,
      "output_tokens": 53,
      "reasoning_output_tokens": 28,
      "total_tokens": 9870
     },
     "model_context_window": 258400,
     "rate_limit_windows": {
      "primary": {"resets_at": 1795256549, "used_percent": 14.0, "window_minutes": 10080},
      "secondary": {"resets_at": null, "used_percent": null, "window_minutes": null}
     },
     "total": {
      "cache_write_input_tokens": 0,
      "cached_input_tokens": 0,
      "input_tokens": 28702,
      "output_tokens": 110,
      "reasoning_output_tokens": 53,
      "total_tokens": 28812
     },
     "turn_id": null
    }
   ],
   "thread_settings_applied": [
    {
     "keys": [
      "approval_policy",
      "approvals_reviewer",
      "collaboration_mode",
      "cwd",
      "disabled_plugin_ids",
      "model",
      "model_provider_id",
      "permission_profile",
      "reasoning_effort",
      "runtime_workspace_roots"
     ]
    },
    {
     "keys": [
      "approval_policy",
      "approvals_reviewer",
      "collaboration_mode",
      "cwd",
      "disabled_plugin_ids",
      "model",
      "model_provider_id",
      "permission_profile",
      "reasoning_effort",
      "runtime_workspace_roots"
     ]
    },
    {
     "keys": [
      "approval_policy",
      "approvals_reviewer",
      "collaboration_mode",
      "cwd",
      "disabled_plugin_ids",
      "model",
      "model_provider_id",
      "permission_profile",
      "reasoning_effort",
      "runtime_workspace_roots"
     ]
    }
   ],
   "user_text_echo": {"ack-1": ["response_item/message"], "ack-2": ["response_item/message"], "final": ["response_item/message"]},
   "message_roles": {"assistant": 3, "developer": 4, "user": 4},
   "world_state": {
    "agents_md": {},
    "apps_instructions": false,
    "environments": {"local": {"cwd": "<probe-dir>/reviewer-cwd", "shell": "bash", "status": "available"}},
    "environments_instructions": false,
    "filesystem": "<filesystem><workspace_roots><root><probe-dir>/reviewer-cwd</root></workspace_roots><permission_profile type=\"managed\"><file_system type=\"restricted\"><entry access=\"read\"><special>:root</special></entry></file_system></permission_profile></filesystem>",
    "full": true,
    "git_attribution": false,
    "state_keys": [
     "agents_md",
     "apps_instructions",
     "collaboration_mode",
     "context_window_guidance",
     "environments",
     "environments_instructions",
     "git_attribution",
     "host_skills",
     "managed_developer_instructions",
     "model",
     "model_catalog",
     "multi_agent_mode",
     "multi_agent_usage_hint",
     "permissions",
     "persistent_mode",
     "plugins_instructions",
     "realtime",
     "skills",
     "top_level_tools"
    ]
   },
   "additional_tools": {
    "groups": {
     "collaboration": [
      {"name": "followup_task", "type": "function"},
      {"name": "interrupt_agent", "type": "function"},
      {"name": "list_agents", "type": "function"},
      {"name": "send_message", "type": "function"},
      {"name": "spawn_agent", "type": "function"},
      {"name": "wait_agent", "type": "function"}
     ],
     "functions": [
      {"name": "exec", "type": "custom"},
      {"name": "wait", "type": "function"},
      {"name": "request_user_input", "type": "function"},
      {"name": "request_user_input_async", "type": "function"}
     ]
    },
    "record_sha256": "fc13112095a07928237af7aca0c2e245a8ffcdbd4ea4d10aa8b073968db21a78",
    "role": "developer"
   }
  }
 },
 "plan_checks": [
  {
   "check": "every section 6.5 -c control set and shown effective by config/read",
   "result": "observed",
   "ref": "section 6.5 steps 5, 7"
  },
  {
   "check": "initialize userAgent carries the CLI version",
   "result": "observed",
   "detail": "first token is <clientInfo.name>/<version>: amc_rc2_observer/0.167.2",
   "ref": "section 6.5 step 6"
  },
  {
   "check": "model/list lists the configured model with its effort",
   "result": "observed",
   "ref": "section 6.5 step 7"
  },
  {
   "check": "thread/start accepts the three start-only fields and the response shows model, effort, provider, approval never, sandbox readOnly without network, no turns, no fork, a fresh id and the reviewer cwd",
   "result": "observed",
   "ref": "section 6.5 step 8"
  },
  {"check": "mcpServerStatus/list reports no tools", "result": "observed", "ref": "section 6.5 step 9"},
  {
   "check": "per-turn ids from turn/start and turn/started/turn/completed",
   "result": "observed",
   "ref": "sections 6.5 step 10, 6.6"
  },
  {
   "check": "user-message echo with matching sha256",
   "result": "observed",
   "detail": "item/started and item/completed userMessage content text; rollout response_item message (role user)",
   "ref": "section 6.5 last paragraph"
  },
  {
   "check": "thread/tokenUsage/updated bound to thread and turn, last counters, modelContextWindow",
   "result": "observed",
   "detail": "one per turn, before turn/completed; totalTokens = inputTokens + outputTokens every turn",
   "ref": "section 6.4"
  },
  {
   "check": "only userMessage, agentMessage and reasoning items; no server request; no compaction",
   "result": "observed",
   "ref": "section 6.5 step 10"
  },
  {
   "check": "acknowledgements exactly {\"received\": n}; final reply in the common review schema",
   "result": "observed",
   "ref": "sections 6.5 steps 10-11, 6.7"
  },
  {
   "check": "reviewer directory empty, outside every Git checkout, empty after the final turn",
   "result": "observed",
   "ref": "section 6.5 steps 4, 11"
  },
  {
   "check": "rollout file records the thread cwd and per-turn records",
   "result": "observed",
   "ref": "sections 6.8, 6.11"
  },
  {"check": "reviewer is tool-free", "result": "FAILED", "detail": "B1", "ref": "sections 3.3, 6.3, 7"},
  {"check": "reserves fit the bound window", "result": "FAILED", "detail": "B2", "ref": "sections 6.4, 6.9"},
  {
   "check": "feature set observed in the generated config schema",
   "result": "source absent; set observed natively",
   "detail": "C1",
   "ref": "section 6.5 step 5"
  },
  {"check": "resume stays unavailable", "result": "unchanged", "ref": "sections 3.1, 14"}
 ],
 "blockers": [
  {
   "id": "B1",
   "title": "The reviewer thread is offered native tools; the planned controls do not make it tool-free",
   "observed": "A developer-role additional_tools item in the thread's rollout (record sha256 fc13112095a07928237af7aca0c2e245a8ffcdbd4ea4d10aa8b073968db21a78) lists 10 tools: functions.exec (custom; JavaScript code mode), functions.wait, functions.request_user_input, functions.request_user_input_async, collaboration.followup_task, collaboration.interrupt_agent, collaboration.list_agents, collaboration.send_message, collaboration.spawn_agent and collaboration.wait_agent. This with all 19 section 6.5 controls effective in config/read and natively disabled in experimentalFeature/list, dynamicTools [] and selectedCapabilityRoots [] sent, every MCP server disabled (mcpServerStatus/list: 1 server, 0 tools) and multiAgentMode explicitRequestOnly. world_state gives the thread a local environment with shell bash and a read-only permission profile over ':root'. A warning notification said code mode is unavailable and fails closed because code_mode_host is disabled.",
   "plan_requirement": "Section 3.3 tool-free evidence; section 6.3 preface says the reviewer has no tools; section 7: \"It has no tools, no MCP tools ... The transport proves this before sending evidence (section 6.5)\".",
   "why_blocking": "The planned controls are set and effective but do not remove these tools, and none of the planned section 6.5 checks (config/read, model/list, thread/start response, mcpServerStatus/list) can see them; only the rollout shows them. The model used no tool in O1 (items were userMessage, agentMessage and reasoning only), and section 6.5 step 10 fails an attempt on any tool item, but the tool-free claim the plan makes is false at this binding. No further control is invented here.",
   "needs": "a reviewed plan correction: either native controls proved by a new observation to remove these tools, or a restated isolation claim with a tool-exposure check"
  },
  {
   "id": "B2",
   "title": "The effective reviewer window leaves no room under the planned fixed reserves",
   "observed": "config/read (user config layer) binds model gpt-6-astra at xhigh; every thread/tokenUsage/updated reports modelContextWindow 258400. The RC1-qualified Codex profile the reserves were chosen for was gpt-6.1-sol with 475,000.",
   "plan_requirement": "Section 6.4: P + B + 256,000 <= W before every turn/start; chunk bound min(160,000, W - 256,000 - P, ...); the receipt must show the reserves fit the bound window.",
   "why_blocking": "W - 256,000 = 2400. First-turn native input was 9355 for a 728-byte request, so before turn 2 the check is 9370 + 744 + 256,000 = 266114 > 258400, and the chunk bound is negative after turn 1. The planned route would refuse even this 581-byte synthetic packet; no multi-turn review is admissible at this binding.",
   "needs": "an owner or reviewed decision: reserves sized to the bound window, a different bound model, or the user changing their Codex configuration (this session changes no configuration)"
  }
 ],
 "corrections_needed": [
  {
   "id": "C1",
   "title": "Section 6.5 step 5 names a source that does not exist",
   "observed": "The generated bundle has no config schema: Config is open (additionalProperties true) and no generated file names features, memories, mcp_servers, project_doc_max_bytes or any feature key. The 15 expected exclusions were observed natively instead: codex features list (203 features) and experimentalFeature/list (203) both list all 15; with the controls all 15 are disabled; --strict-config --print-startup-config accepts all 19 controls and rejects an unknown feature key and an unknown key.",
   "needs": "a small reviewed wording correction naming the native source of the feature set; the set itself is supported"
  }
 ],
 "non_blocking_observations": [
  "The initialize userAgent first token is the client name plus the CLI version (amc_rc2_observer/0.167.2); a binding check must compare the version part or fix the client name.",
  "config/read model_provider is null; the built-in id openai was passed, echoed by thread/start and written as session_meta.model_provider.",
  "The thread/start response also carries approvalsReviewer auto_review, multiAgentMode explicitRequestOnly, instructionSources [], runtimeWorkspaceRoots [<probe-dir>/reviewer-cwd], thread.source vscode, ephemeral false, historyMode paginated.",
  "world_state agents_md is empty: no AGENTS.md reached the thread (project_doc_max_bytes=0 and the cwd is outside every checkout).",
  "Notifications beyond those the adapter acts on arrived: remoteControl/status/changed, account/updated, warning, thread/status/changed, thread/readState/changed, turn/moderationMetadata, account/rateLimits/updated, item/agentMessage/delta. The transport must tolerate them.",
  "Rollout token_count records carry no turn_id; token_usage_record carries thread_id, turn_id and the same per-turn usage as the notifications; turn_context carries turn_id, model, effort, cwd, approval_policy never and sandbox_policy read-only.",
  "The user-message text appears in the rollout only as response_item message (role user); no event_msg user_message record at 0.167.2.",
  "cachedInputTokens was 0 on every turn. Native input stayed at or below P + B on turns 2 and 3, and first-turn input 9,355 is under the 64,000 host bound, at this tiny size only.",
  "The thread ran in <probe-dir>, outside any project, so it belongs to no project attempt and is not counted by usage (as section 10 N7 expects for observation threads).",
  "Section 6.4 says one usage check per turn uses budget's readings; the native account/rateLimits/read is also available and agreed within 1 point.",
  "A separate managed Codex app-server daemon at 0.169.0 (under the Codex home packages folder) was running on this machine. O1 did not use it: the stdio server came from the codex 0.167.2 on PATH, as the initialize userAgent, thread cliVersion and rollout cli_version show. A later binding check must keep pinning the CLI that actually serves the thread (RULE-30 drift risk).",
  "Cross-edition note, not observed here: the Codex edition's fresh Codex adapter (read only as reference) uses the same control set, so the B1 exposure may also apply to its RC1-qualified route at its own binding. That is Codex-owned."
 ],
 "private_evidence": {
  "directory": "docs/supporting/codex-usage-feedback/dump/rc2-implementation/step-01-attempt-1/work (ignored by docs/supporting/codex-usage-feedback/.gitignore); <private> below",
  "sha256": {
   "<private>/work/o1/run-1/o1-facts.json": "ce86faaeac6fd405bac7a6d87d63832ffc5ea22b4cb7221c55ef8737b03b9cd0",
   "<private>/work/o1/run-1/protocol.jsonl": "4f0760435d9b8d3f56d83f9bbf88cba9b04746509670ded29b675f7afb379f71",
   "<private>/work/o1/run-1/sent/ack-1.txt": "bf903f2fd6a9c408cdd25e705dffcb71dadb89de97f58c337d297b2a844cad14",
   "<private>/work/o1/run-1/sent/ack-2.txt": "c8a64a092f07c4d236346c0bc25b84e2203b6eed3cf2230afd90db51b498aea4",
   "<private>/work/o1/run-1/sent/final.txt": "d793c69976316a710871ca711c566bd17cf51f3d2435a287f78d7c22549ef83a",
   "<private>/work/o1/run-1/stderr.log": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
   "<private>/work/o0/o0-facts.json": "4a7594a9fe3db66a1c17ff9c9d4580468f871d058e6ddce4659022e4a153f074",
   "<private>/work/o1/rollout-extra.json": "65570c08e42956b9492280f36339ceea266ec89df39414b22192bd7ff1da831d",
   "<private>/work/o1/budget.out": "dc51b8c96c2d745df3bd5590d990230a482fd247123599548e0632fdbf97fc22",
   "<private>/work/o1/budget-log-record.json": "ceb4217feda08aaefb7ab5bb7a148f379562708e3bbe582b728a301834ae2957",
   "<private>/work/o1/run-1.stdout": "42524b9268a6c43f9d454e42249a9da38858c252f0ea772afbe8ee589f2726e3",
   "<private>/work/o1/login-status.out": "16118df3eb3595e44a4721878cef0f79910e6564e10ff0e78e451e7c4e478947",
   "<private>/work/o0/codex-exec-help.txt": "df0d864ca2076f7654288c6a1e3394e3eaa2ea8f15021df2524efdd90c70986c",
   "<private>/work/o0/app-server-help.txt": "d2854a3ad9c9733f8be8034feb198ba017ddce07d539d8e777167fc96dffbd10",
   "<private>/work/o0/gen-schema-help.txt": "c119fb866c02811bd66e23b7792f76fc16df91452caf8b47b34788c6ac97da1b",
   "<private>/work/o0/features/list-default.txt": "a100d8a48f242e0b57c2268b5be683139343e36771a8c898e1fc00e153f44f79",
   "<private>/work/o0/features/list-controls.txt": "c7bbf16413adae65b28fb9edc272a9e09b40509890135cfcfbd200b8dbc64cfb",
   "<private>/work/o0/features/controls.txt": "49d13070621a57873bcc8ebf53cd45c0b4c16f590b6455f5f572096e373ae07b",
   "<private>/work/o0/features/startup-config.json": "4412711221eb60e1a357d6e4474e15a1a6434e798b6a0268be87554eb64b0915",
   "<private>/work/o0/features/strict-unknown.out": "ba170887b7f875bd1e2af542d06a5a3fdd641ec17c7bab4b0c80a1912429a2b7",
   "<private>/work/o0/features/strict-unknown-key.out": "bf5fb6671be63b182ded081e9c88da7aeafd7a4de04daaebd8b889306fbf7a36"
  }
 },
 "limits": "Engineering observation of one synthetic thread under the normal measured usage policy, behind the recorded gate. Not an independent review, not qualification, not owner acceptance. No product code, plan, charter or configuration was changed; no quota changed; no continuation was attempted."
}


FILE docs/supporting/codex-usage-feedback/reviewer-continuity/plan.md
---
type: plan
summary: One independent reviewer session per subject, incremental correction turns, bounded retained context and focused evidence; new owner-requested feature under RULE-25.
status: draft
---

# Retained reviewers and focused evidence

Source: `interview.md`, especially the owner's **Let's do that**. This replaces the
unapproved ceiling-increase proposal, not the original four AMC outcomes. The new
feature's design is authorized; this detailed plan awaits independent review and
maintainer approval. Exact protected-file changes are proposed separately. No product
implementation, charter change, R0 extension or 672,000-byte work ceiling is inferred.

## Outcome and invariants

Start one fresh independent reviewer for a subject, then resume that exact reviewer
for correction laps. First review supplies the complete relevant baseline. Later turns
supply the exact changes since the last validated review, responses to open findings,
changed checks and necessary new context. The retained baseline remains part of the
evidence; incremental delivery does not reduce the required review scope. Independence
means never authoring, checking or orchestrating that subject, with verified native
isolation and no inherited author conversation. Reviewers do not repair code themselves.

Stop at ready with no unresolved/unaccepted findings or follow-up due, or at the existing
lap/context/usage boundary. Do not repeatedly prompt for ready, switch vendors because
of a negative verdict, or keep reviewing merely to use remaining capacity. Each lap
keeps its own actual reply, verdict, findings and native turn identity. Failed attempts
never consume a completed lap. Existing subject/partition/owner-decision semantics remain.

Freshness applies to the start of a subject's reviewer session. A split child starts its
own session and receives its owned findings; siblings never share reviewer state. A
provider change, lost/unverifiable history, changed model/effort or incompatible runtime
binding starts a new session segment for the SAME subject and next lap, with a complete
scoped baseline. No budget reset or silent transfer of native history between vendors.

## Evidence sent versus evidence retained

Keep the full audit archive in committed supporting records and private native streams.
Do not recursively attach every earlier plan amendment, measurement, packet, driver,
qualification receipt and resolved review exchange to each later review.

Every initial or replacement baseline includes:

- The actual current owner authority, applicable plan/contract requirements and glossary
  terms. Supply the relevant text, not a pointer to something the tool-free reviewer
  cannot open. Attribute exact excerpts by source revision and range.
- Complete changed file bodies and the complete change diff, plus full interface bodies
  or attributed unchanged boundary context necessary to judge the subject.
- All open findings with stable IDs, original wording and owners; current dependency-gate
  dispositions and the exact evidence needed to establish those gates. Historical resolved
  exchanges remain archived unless a current claim actually depends on their contents.
- Current check results, actual provider/qualification facts and limits. Native raw logs
  stay archived; concise mechanically verified receipts expose relevant identity, controls,
  counters and hashes. A hash authenticates available evidence; it does not substitute for
  source or decision text the reviewer needs to judge.

An incremental lap includes a deterministic manifest of baseline head, previous reviewed
head, new head, file before/after hashes, added/deleted/renamed paths and any changed
requirements. Include the full commit-to-commit diff for the reviewed subject, every
open finding/response, new check results and new supporting context. The builder cannot
choose only favorable hunks. The evidence manifest covers EVERY previously delivered file
or attributed excerpt, including unchanged interfaces, contracts and supporting context
outside the implementation inventory. Record delivered revision/range/hash and current
revision/range/hash; rehash against the new candidate. Resend a complete body or complete
diff for every changed item, including boundary changes caused by another branch. Deleted
or renamed context must be explicit. A missing before-image or inability to rehash stops
continuation. Scope paths alone cannot prove that the retained evidence remains current. Unchanged source stays in the verified session history.
Changed requirements or scope must have their existing owner authority; a delta cannot
smuggle scope expansion into a correction lap. Missing necessary context stops review.

The first two laps still review the complete subject, using the verified baseline plus
all intervening deltas. From lap 3, RULE-12's findings/fix-only scope still applies. The
protocol changes delivery, not that scope. Keep an explicit reviewer-facing scope field.

## Session and lap contract

Introduce a versioned `review_session` metadata block and a durable project-local session
record, indexed by repository identity and canonical subject (including split declaration
identity and deliverable identity when C1 exists). Store the native session ID, provider,
model/effort, CLI/runtime/profile binding, independent-role exclusions, isolation proof,
baseline packet/hash/head, last validated lap/head/turn, retained-context observation and
state. Also bind a persistent native working directory outside every Git checkout, its
empty-directory/isolation proof, private runtime location and native history location.
A new Execution object or process must reattach to that exact directory and history;
creating a fresh temporary cwd is not a resume. Qualify this restart through two distinct
production Execution instances, not just two calls sharing a probe helper.

Commit only safe checkpoint metadata (opaque IDs, hashes, source heads, states and
counters). Product private prompt/reply bodies and runtime streams live under ignored
`docs/supporting/temp/amc/`. The absolute reviewer cwd, runtime and native-history paths
live in a private session record there, excluded from committed checkpoint metadata just
like existing attempt_dir/execution_record fields. The public checkpoint binds that private
record by opaque ID and content hash, without exposing machine-local paths. Native history
itself stays in native storage outside Git. This work's synthetic fixtures may use ignored
dump/; product projects do not depend on that work-only directory. Canonical completed review evidence
still follows existing committed audit rules. A clone, takeover or cleanup lacking native
history starts a fresh segment with complete evidence; metadata alone cannot resume it.
The candidate product/source identity is distinct from later checkpoint commits: allow
only verified owned audit-record changes between them; any source/context change must
enter the evidence manifest. Use existing project-level dispatch locks; no simultaneous
turns or record races.

States: new, ready-for-turn, turn-prepared, turn-running, reply-validated, lap-recorded,
closed or recovery-needed. Persist the intended prompt/hash, expected prior native turn,
lap and source identity before dispatch. Native results must identify the same session
and a new native turn/result ID. Bind the resulting lap to that ID plus packet/reply and
prior-lap hashes. Reusing a session ID is valid; reusing a native result as another lap is
not. A Codex lap binds the ordered acknowledgement/control turn IDs followed by its final
review turn ID; only the exact expected acknowledgements may intervene. No foreign turn
is ignored because it lacks a review verdict. An incomplete chunk sequence alters history
and requires a fresh segment unless a separately qualified chunk-resume procedure proves
the exact acknowledged prefix and next input. This plan does not implement chunk resume.
Old standalone metadata stays readable and is never rewritten into a synthetic chain.

Before resume, prove native history ends exactly at the last registered turn and contains
the expected baseline and ordered deltas. A saved ID alone is insufficient. Reject foreign
turns, manual conversation changes, unregistered replies, wrong roots/subjects, stale heads,
missing before-images, compaction, unexpected tools, and author/orchestrator session IDs.
Reapply and verify model, effort, tool isolation and permission controls on every resume.
Do not use a provider's ambiguous “continue most recent” option.

Claude qualification must inspect ONLY the known session's native transcript under its
version-qualified `~/.claude/projects/<native-cwd-key>/<session-id>.jsonl` location.
Bind each lap to the submitted user record and terminal assistant record's persisted IDs,
parent/message chain, prompt/reply hashes, and the stream result UUID. Qualify their actual
mapping; a stream UUID is not assumed to be a persisted history ID. Verify actual model
and effort from that resumed invocation's supported native records/control response.
A separate fresh `/effort status` process is not evidence for the resumed invocation.
If the CLI version cannot prove history, model or effort, continuation is unavailable.

Codex must start with the full production isolation controls: read-only sandbox,
network disabled, approval never, no MCP, dynamicTools=[], selectedCapabilityRoots=[],
allowProviderModelFallback=false and configured feature exclusions. Qualify supported
session/thread reads proving those controls persist through resume and process restart;
never infer persistence from the tiny probe, which omitted three start fields. Where the
resume API cannot set a field, a supported read must prove the preserved value. Otherwise
reject continuation and use a separately qualified fresh session.

An interrupted turn is not blindly resent. Inspect the exact saved native session:
if the expected turn completed with matching request and valid structured reply, register
it once; if still running, attach/wait; if history proves it never started, dispatch once;
otherwise enter recovery-needed. A validated-but-unrecorded reply is imported without
another model call. A failed/partial turn that altered history starts a fresh segment
with the next unfinished lap and carried findings after a new fitting baseline. Preserve
every failed attempt and explain the replacement. No automatic compaction: it can remove
required source. Stop before the context threshold and prepare a complete replacement
baseline; if that cannot fit, use the existing explicit partition/owner-decision path.

## Two budgets, qualified separately

Keep each provider's existing per-packet byte/resource cap. This cap applies to the
complete LAP, aggregating all acknowledgement chunks and framing plus its transport
reserve. It is not a lifetime session-byte cap; lifetime bytes are diagnostic only.
The independent context guard accounts for all retained history. A packet may comprise several
acknowledgement chunks; its aggregate still counts. A small resumed message is not an
independent fresh context and cannot be admitted using its byte count alone.

Before each model turn, require an actual supported observation giving a conservative
upper bound on retained native context, then add the exact serialized new input's
qualified estimate plus the unchanged output/host/safety reserves. Do not use lifetime
cumulative billed input as context, omit cached tokens or double-count reasoning already
included in output. Account for repeated tool/schema/system framing through the qualified
method. Unknown, inconsistent or stale counters stop continuation. Stale means not bound to
the verified final native turn and history head, not simply old in wall-clock time.
Counter observations must also match the exact transport/model/profile binding. The prior native
input plus all outputs generated after that observation may be used only after a finite
probe establishes it as an upper bound for the exact transport/model/counter version.

Qualify initial and resumed paths, including process restart, cache reads and multiple
native requests within one turn. A changed binding invalidates the receipt. Record
message bytes, retained-context estimate, native observed context and output separately.
No fixed savings promise: native billing/account behavior is measured, not inferred from
small messages or cache hits. Usage bookkeeping becomes per-native-turn idempotent:
For the observed Claude version, `result.usage` is per invocation (including its
`iterations`, when present); accumulate it exactly once keyed by session/result ID.
`result.modelUsage` is cumulative across the session: use monotonic differences only
when qualified, or ignore it for accumulation. Deduplicate assistant streaming snapshots
by native message ID and never use intermediate `output_tokens` as final output. The
probe's 4-token snapshot versus 229-token final result illustrates this distinction.
Codex cumulative totals use monotonic deduplication. Qualify multi-iteration accounting
without adding both iteration subtotals and their containing aggregate. Failed and probe turns retain attribution.

Context loss or an unqualified continuation may fall back to a fresh complete segment
under the same provider if that fresh path remains qualified. A provider switch still
requires the existing usage-only fallback reason. Return to the preferred provider only
at a completed-lap boundary and with a full replacement baseline; do not transplant
the other provider's session or change the subject's remaining allowance.

## Work order and ownership

RC0 — Design and capability evidence (this work record only). Run finite tiny synthetic
resume probes through existing authenticated CLIs, preserve failures and counters, and
review this complete plan with the current qualified fresh-session route. These probes
are observations, not implementation review or production qualification. No session
continuation is used for formal reviews until its policy and adapter are approved and
qualified. Maintainer approval covers exact proposed common/Codex protected wording;
Claude-owned wording/adapter is handed to Claude, never edited by Codex.

P2 prerequisite — The maintainer may approve the exact I inventory map and amendment by
digest as a separate recorded decision, independently of RC-plan readiness or adoption of
reviewer continuity. No continuation feature or new lap is implied by that approval.
Once that inventory amendment is approved, finish existing R2-I using the CURRENT qualified fresh-session route
and its original two remaining laps. Measure the complete next packet before any I fix.
No RC product implementation precedes P2 settlement; no RC runtime bytes enter the I
candidate. If continuity is adopted, the serial order is P2 settlement, RC1–RC3 settlement,
then P3–P7: P3 starts only after both its original aggregate gate and RC settlement.
P3 pins the settled RC source as its baseline. Its later subjects review all new bytes,
rebased bytes and interactions with RC under their original scopes; earlier RC verdicts
never certify later P3–P7 changes. No parallel or interleaved implementation lineage is
allowed. `review-schedule.diff` is the exact proposed schedule change; approval of RC
adoption binds its digest and applies it to `review-subjects.md`, so fresh contexts enforce
the same RC-before-P3 gate. An inventory-only approval does not activate that patch.
The existing I work driver's schedule check must preserve the original bound schedule
and verify the exact approved patch result plus actual RC adoption decision; it must not
simply disable its checksum check. This audit-only authority adaptation stays in the
retained I work driver and is supplied in full to I lap 2 under the unchanged allowance.
If continuity is deferred, only the independent inventory amendment may proceed;
P3–P7 then follow the original gates. Restarting RC after that deferral requires an
updated reviewed plan explicitly ordering it after the settled intervening work. If focused evidence cannot fit,
save work and request one concrete revised proposal; do not start RC1 to evade this gate.

RC1 — Shared contract and Codex edition, after P2 is settled, reviewed-plan approval and
required maintainer rule adoption. Pin the settled P2 source as RC1's baseline and review
all RC changes as RC-code; earlier A/B/I verdicts never cover new RC bytes. Add `codex/scripts/amc_review_session.py` for deterministic
session state/chain and context admission. Adapt both native transports and recording,
preflight/recovery/status, usage accounting, host procedure and review templates. Common
validation recognizes the new metadata chain but preserves old standalone records.
New native-turn/chain requirements apply to continued laps only. Existing fresh Claude
host records remain compliant while RC2 is pending; common adoption does not retroactively
require identity fields the current host cannot emit. Continuation is disabled per host
until its adapter qualifies. No new user setting: reuse is the default only for a matching
qualified safe session; otherwise retain current qualified fresh-review behavior. Existing
defaults/settings schema stay unchanged.
Missing host support must diagnose unavailable continuation and retain safe fresh-review
behavior, not declare a legacy record verified. Run all three suites separately.

RC2 — Claude-owned adoption. Supply an exact common API/metadata/transport handoff.
Claude plans its adapter, obtains independent plan review and maintainer approval, then
implements and independently reviews its changes. Preserve existing Claude offerings
and host permission semantics. No common landing before both editions adapt and pass.

RC3 — Cross-host qualification and current-work adoption. Exercise both transports and
both host validation paths, replacement segments, provider switches, collisions and
recovery. Test built Codex package without source checkout. Current work does not need a continuation bridge to finish P2. Any subsequent work-record
continuation driver and ledger helper is itself part of RC-code and must be independently
ready before formal use. Until then use the existing qualified fresh route; unavailable
continuation must not block otherwise qualified fresh reviews or consume a completed lap.

## Bounded implementation inventory

Codex/shared RC1: new `codex/scripts/amc_review_session.py` and
`codex/tests/test_review_sessions.py`; existing `codex/scripts/amc_review.py`,
`amc_review_codex.py`, `amc_review_budget.py`, `amc_preflight.py`, `amc_usage.py`,
`amc_state.py`, `amc_package.py`, `amc_host.py`, `amc_rpc.py`; `codex/reference/host-codex.md`, `codex/README.md`,
`codex/tests/test_review_budget.py`, `test_evidence.py`, `test_review_policy.py`,
`test_iteration.py`, `test_shared_runtime.py`, `test_host_layer.py`; `common/scripts/amc_check.py`,
`common/reference/stage-common.md`, `common/templates/review-document.md`,
`review-change.md`, `review-briefs.md`, `common/GLOSSARY.md`, and
`common/tests/test_amc_check.py`, `test_common_layer.py`. Shared reply JSON schema stays
unchanged; native/session lineage belongs to metadata, not model-supplied verdicts.
Changes outside this inventory require a reviewed plan correction before implementation.

Protected wording only after exact maintainer authority: `common/CHARTER.md` RULE-3/12
and `codex/CHARTER.md` RULE-3/12. Proposed Claude-owned handoff inventory:
`claude/CHARTER.md`, `claude/reference/host-claude.md`, `claude/scripts/amc_host.py`,
`claude/tests/test_host_layer.py`, `test_usage.py`; Claude may propose its own transport
module in its separately reviewed adapter plan. This is not permission for Codex edits.
This work's records and drivers live under `reviewer-continuity/`; private probes under
the existing ignored dump/fixture. No product import of work-record helpers. If used, the new work-only
`reviewer-continuity/continuing_review.py` and `continuing_ledger.py` are explicitly in
RC-code, including distinct (session, native turn) keys, restart and failed-attempt tests.
They must not rewrite legacy ledger entries or reset any original subject allowance.

## Review subjects and entry gates

RC-plan: new requested feature's plan, five default completed laps, reviewed by RULE-3.
This is not a fresh allocation for R0 or R2. RC-code: scoped RC1 implementation, five
completed laps. RC-integration: RC2/RC3 shared boundary and integration changes with separate author-vendor
verdicts: `RC-integration/codex` reviews Codex-authored bytes, preferred reviewer Claude,
five completed laps; `RC-integration/claude` reviews Claude-authored bytes, preferred
reviewer Codex, five completed laps. These canonical subjects and their ledgers are
unrelated to the original P3–P5 RI subject or its provider budgets. Each route may use only RULE-3's existing usage fallback and independent reviewer;
counts remain separate and both required verdicts must pass. These are predeclared subject
budgets, not additional RC-code laps or a reset of exhausted findings. Each packet contains
the complete relevant shared interfaces and the other side's evidence needed for its verdict; Claude's adapter plan/code have their own predeclared subjects in its
approved plan, never reset by splitting. All scopes include necessary full interfaces,
tests and actual qualification. All three suites pass before implementation review.

Before coding any subject, produce its complete first-review estimate and a full-cycle
risk forecast. The entry gate is the next complete required packet: before each repair,
remeasure with all current required findings and planned growth; before dispatch, measure
the exact complete serialization. Existing 600,000-byte work ceiling including 12,000
transport reserve applies. Later growth is an explicit risk, not authorization to enlarge
a cap, discard required context, add laps or silently partition. If it does not fit,
prepare a concrete approved split or stop. RC-code and RC-integration are not assumed
to fit merely because named here. No full-cycle guarantee is claimed.

The current plan review uses a focused packet: this plan/authority/proposed wording,
actual capability observations, relevant current implementation interfaces, rules and
existing review scope. Archive historical R0/amendment exchanges; they are not requirements
of this new feature. Native identity/controls and prior RC-plan findings remain required.

## Explicit amendment for the unfinished R2-I review

The concrete `r2-i-focused-inventory.json` accounts for every original entry input and
adds the records needed for the six current findings. A recorded maintainer decision must explicitly
approve that exact inventory map and amendment by digest, either alongside this plan or
as a separate decision independent of RC-plan readiness and feature adoption. It changes evidence selection, not I's
behavioral scope, owned findings, lap allowance or entry/dispatch gates. Include the map,
actual approval record and required current evidence in I lap 2. No I repair or dispatch
occurs before this approval and a fitting complete pre-repair estimate.

Retain every original product/interface source body, complete imported fixture helper,
all six I findings verbatim, current C3/partition/owner authority, A/B gate evidence and
B's checked-only minor-fix disclosure, current checks/native qualification and complete I
diff. Retain the work driver `p2/review_r2_i_claude.py` and its
`p2/r2-i-native-qualification.json` proof because finding 6 owns their correction. The
historically inaccurate proof remains visibly uncorrected until that I repair; do not use
it as current route-qualification evidence. Use the actual B post-cap qualification for
that purpose, refreshed against the exact current package binding before dispatch.

I laps 2 and 3 use fresh qualified sessions; no retained-reviewer capability is assumed.
Lap 2 reviews the complete I subject; lap 3 follows the existing findings/fix-only rule.
R2-I remains 1/3 beforehand, parent 7/9. All six findings remain I-owned, A/B verdicts
and R0 11/11 unchanged. RC-plan review judges this inventory/delivery amendment only; it
cannot resolve I findings or grant another R0/R2 lap. RC-code starts on settled P2 source
afterwards, and its complete diff includes every resulting RC change to earlier reviewed
A/B/I files. No separate branch or premature local bridge is needed.

## Required checks and delivery limits

Tests must cover: same-session distinct native turns; wrong subject/provider/root/head;
author contamination; unknown native history and unexpected tools; stale package/model;
complete delta coverage including rename/delete and changes to previously delivered external interfaces; missing requirements; duplicate/late
results; interruption before send, after provider completion and before canonical record;
resume after process restart; failed-turn replacement; missing archive; compaction and
context exhaustion with a tiny new message; cached/uncached input counters; no duplicate
usage charge; provider switch without new laps; split ownership/shared quotas; and old
metadata unchanged. Native finite probes must verify the actual controls/counters rather
than rely on mocks. At least one staged baseline followed by a fix must be measured
through each production continuation adapter before claiming that route qualified.

Engineering checks, independent review, shared landing and owner acceptance remain
separate. No installation, publication, push, merge, live-project migration, API-key
fallback or account reset is included. The November 13 run-scoped 100% quota allowance
expired at 2026-11-14T00:00:00Z and is historical only. `resume-2026-11-14.json` records
resumption after account reset under NORMAL measured provider policy, with no scoped
override. This applies to I lap-2 admission/routing and all current RC work. Actual
exhaustion selects an independently qualified permitted fallback or saves unfinished work.


FILE claude/defaults.json
{
  "models": ["sonnet", "opus", "haiku", "fable"],
  "efforts": ["low", "medium", "high", "xhigh", "max"],
  "design": "ask",
  "usage": {"claude_five_hour_max": 90, "claude_weekly_max": 95, "codex_weekly_max": 95,
            "default_spawn_pct": 0.75, "default_lap_pct": 1, "save_reserve_pct": 3},
  "roles": {
    "design_writer": {"model": "opus", "effort": "high"},
    "writer": {"model": "sonnet", "effort": "medium"},
    "checker": {"model": "sonnet", "effort": "medium"},
    "scout": {"model": "sonnet", "effort": "medium"}
  }
}


FILE claude/reference/host-claude.md
# AMC host: Claude Code

The host file for Claude Code: how each host action that the shared procedures name
(`<host>` → "<action>") is done in Claude Code (RULE-1). Every entry point in `skills/` names
this file on its `Host file:` line. The shared procedures (`session.md`, `stage-common.md`,
`settings.md`, `stages/*.md`) say what to do; this file says how, with this host's tools.

## Plugin root (RULE-2)

The entry point's `Plugin root:` line gives it, and its `Common root:` line gives the shared
files' root, `${CLAUDE_PLUGIN_ROOT}/../common`: `--plugin-dir` loads the plugin in place, so
the folder next to it is there. Claude Code substitutes `${CLAUDE_PLUGIN_ROOT}` on both lines,
and `$ARGUMENTS` with the command's argument. Both are
substituted in `SKILL.md` and agent text only: not in files read later, and they are not Bash
environment variables. So the shared procedures use `<plugin-root>`, `<common-root>` and "the
command's argument, as its entry point gives it", and substitute the paths themselves before
running a command. Commands the shared procedures name `amc:<name>` are typed `/amc:<name>`
here (the skills in `skills/`); `<check> status` gives `next` in that form.

## Ask (RULE-1, RULE-13)

AskUserQuestion, one question per call, two to four options, each a label and a
description. A free-text answer comes back as the answer's text or notes. `multiSelect: true`
where a question lets the user tick several (`settings.md`).

## Subagent (RULE-1, RULE-2, RULE-31, RULE-32)

- An Agent call with `subagent_type` `amc:amc-<role>`: `amc:amc-writer`, `amc:amc-builder`,
  `amc:amc-checker`, `amc:amc-scout`, `amc:amc-designer` (the plugin's `agents/`).
- It passes `description` exactly as the procedure gives it (`amc <stage>[ phase <N>]`, or
  `amc intake`): token use is attributed by it (RULE-32). It passes `model` and `effort` as
  the procedure gives them (RULE-31).
- Parallel subagents are spawned in one message, one Agent call each.
- Don't use the Agent tool's worktree isolation: it starts from the default branch, not the
  phase branch. The build stage creates each worktree itself.

## Continue a subagent (RULE-2)

SendMessage, with the agent id from the Agent result as `to`. SendMessage is deferred: load
it with ToolSearch, `select:SendMessage`. A finished subagent resumes from its transcript and
returns a new final message.

## Review lap (RULE-3, RULE-12, RULE-17)

- Preflight: `codex --version` and `codex login status`; both must succeed.
- A lap, with the filled prompt in `$P`, from `<dir>` (the project root, or the brief's
  worktree for a change):
  `codex exec --json -s read-only -C <dir> --output-schema <common-root>/schemas/review.schema.json -o "$P.json" - < "$P" > "$P.events"`
  The reply is `$P.json`. The Codex session id is the output of
  `head -1 "$P.events" | python3 -c 'import json,sys; print(json.load(sys.stdin)["thread_id"])'`.
  Then the lap's metadata: `<check> codex-meta --session <id> --out "$P.meta.json"`, which
  reads the model and effort the lap ran with from Codex's session file (RULE-31); on `FAIL`,
  ask the user (a blocker) with that line. This host keeps no other lap records.
- A preflight result is never reused: it runs at the start of every run.

## Versions (RULE-29, RULE-30)

`claude --version` and `codex --version`: `checked_with` is
`Claude Code <x>, Codex <y>` from their output.

## Progress page (RULE-28)

The page is a claude.ai artifact. Artifacts need a Pro, Max, Team or Enterprise plan, a
claude.ai login and the Anthropic API provider; `claude -p` offers neither Artifact nor
ArtifactData.
- **Available**: the session has the Artifact tool. The page's address is `progress_url` in
  `amc.json`; when it is missing or null, or the page is not available, Open and Update are
  skipped silently.
- **Publish** (for Create): read the scratch copy whole, then publish it with the Artifact tool exactly as
  it is: it is a finished page shipped with the plugin, so no quickstart and no redesign. Pass
  `icon: "chart"`, a one-line description, and
  `capabilities: {"db": {"rules": [{"path": "state", "read": "view", "write": "owner"}]}}`.
  The result gives the URL.
- **Create**, at project setup, only when `amc.json` has no `progress_url` key (a re-run
  reuses the page): if the page is not available, tell the user once that the progress page
  needs a claude.ai plan with artifacts, and set `"progress_url": null` in `amc.json`.
  Otherwise copy `<plugin-root>/templates/progress.html` to a scratch file
  (`"$(<check> temp --label progress)/progress.html"`), replacing `{{project}}` with the
  repository's name, publish it ("Publish"), write the URL to `amc.json` as `progress_url`,
  commit it with setup's commit, and give the user the link once.
- **Open**: at the start of every loop command's run, Artifact `action: "open"` with `url` =
  `progress_url`, and put the link in the first line of your first message to the user.
- **Update**: `ArtifactData` is deferred: load it with ToolSearch (`select:ArtifactData`).
  If it cannot be loaded, the update is skipped. `ArtifactData` `set` with `url` =
  `progress_url`, `collection: "state"`, `doc_id: "current"`, `file_path` = the status file,
  and `if_version` = the version your last write returned. In a fresh context, `get` that
  document first to learn its version. If it does not exist yet, create it without
  `if_version`. If a write is refused because the version moved, `get` it and retry once.

## Usage (RULE-32)

- Claude's 5-hour and weekly windows come from the status line: run
  `python3 <plugin-root>/scripts/amc_statusline.py --install`.
  - `installed`: tell the user once that `statusLine` was added to `~/.claude/settings.json`,
    outside the repo, and that deleting that key undoes it.
  - `present`: nothing.
  - `updated`: the AMC status line named a moved script; tell the user once that it now runs
    this one (`~/.claude/settings.json`).
  - `other`: tell the user once that the usage gate will report Claude's windows as unknown
    unless their status line also writes `~/.claude/amc-usage.json`.
  - `FAIL`: say what failed and carry on.
- The usage gate (`stage-common.md` → "Usage gate"): for a batch,
  `<check> budget --role <role> --count <n>`; before a review lap, `<check> budget --codex-laps 1`.
  It prints `ok`, `unknown …` (the windows it could not read) or
  `stop: <window> <pct>% resets <time>` (exit 1).
- `<check> budget` and `<check> usage` read the session transcripts under
  `~/.claude/projects/` and Codex's session files under `~/.codex/sessions/`.

## Approval (RULE-1, RULE-13, RULE-27)

At the stops whose approval ends their stage, the spec, plan, briefs and merge stops, the
approval is plan mode's clear-context dialog (the addendum, RULE-13 and RULE-27): one answer
approves, clears context and carries the run on. Release the lock (`session.md` → "Run
lock") and ask with "Clear", approve form, its heading holding the stop's question with
everything `stage-common.md` → "Approval" lists, the approval brief included. The run here
ends with the dialog; "An approval with the clear" acts on the answer, in the fresh context
or in this session. Where that dialog is not available ("Clear"), "Clear" says how the
question is asked instead, and the answer is acted on in this session. A wave stop and every
other question use "Ask". This host offers no walkthrough option: the dialog's choices are
fixed, and the progress page shows the whole document.

## Clear (RULE-27)

Only the user can clear context: no tool, hook or skill field does it. Plan mode's approval
can clear it and carry on in one answer, when the project's settings have the clear option
("Project files"). So each stage ends this way (RULE-13, RULE-33), once its work is committed
and the run lock released (`session.md` → "Finishing a stage"). There are two forms:
**clear**, after a stage with nothing to ask, and **approve**, at a stop whose approval ends
its stage (`stage-common.md` → "Approval"): there the dialog is the stop's question.
1. Tell the user in one line: in the terminal, pick `Yes, clear context …` to go on to
   `<next command>` in a fresh context (approve form: "to approve and go on"); through Remote
   Control, which lacks that option, approve, then type `/clear` and `<next command>`.
2. Load EnterPlanMode and ExitPlanMode with ToolSearch (`select:EnterPlanMode,ExitPlanMode`)
   and call EnterPlanMode.
3. Write the plan file plan mode names. Clear form:
   ```
   # Next: <next command>
   <one line: the stage just finished, and the stage that comes next>
   Plugin root: <absolute plugin root>
   Common root: <absolute common root>
   Host file: <absolute plugin root>/reference/host-claude.md
   On approval: read <common root>/reference/session.md and follow "The loop" for
   <next command> from step 1. If the amc:amc-* agents are not available, tell the user to
   restart with `claude --plugin-dir <plugin root>` and type <next command>.
   ```
   Approve form, `<Next>` being the next command once the approval is committed
   (`/amc:pbbm`, or none after the last phase's merge) and `<Resume>` the stop's own command
   (`/amc:spec` for the spec, otherwise the command that ran the stage):
   ```
   # Approve: <the stop's question, with everything stage-common.md → "Approval" lists>
   Approval: <stage>[ phase <N>]; documents: <the paths, or amc/phase-<N> for a merge>; message: <the approve or merge commit subject>
   Next: <Next>
   Resume: <Resume>
   Plugin root: <absolute plugin root>
   Common root: <absolute common root>
   Host file: <absolute plugin root>/reference/host-claude.md
   On approval: read <common root>/reference/session.md and follow "The loop" for <Next>
   (<Resume> when Next is none) from step 1; after step 4, the host file's "An approval with the clear"
   records this approval. If it fails before the approval is committed, or the amc:amc-*
   agents are not available, tell the user to restart with
   `claude --plugin-dir <plugin root>` and type <Resume>.
   ```
4. Call ExitPlanMode. `Yes, clear context …`: the fresh context follows the plan file.

Any other answer:
- A `Yes` that keeps context. Clear form: say exactly: type `/clear`, then `<next command>`.
  Approve form: take the run lock (`session.md` → "Run lock") and follow "An approval with
  the clear" here; it says how the run goes on.
- `No, keep planning`. Plan mode stays on, so nothing can be written or committed. Clear
  form: say exactly: type `/clear`, then `<next command>`. Approve form, at the spec, plan or
  briefs stop, with the user's text: the text is their change request. Write the plan file
  again, headed `# Change request: <the user's words, word for word>`, then
  `For: <the approve form's heading text>`, the approve form's `Approval:`, `Resume:`,
  `Plugin root:`, `Common root:` and `Host file:` lines, `Next: <Resume>`, and
  `On approval:` as the approve form's, applying this change request; call ExitPlanMode and
  read its answer as this list says. Without text, or at the merge stop: say that nothing
  changed and everything is committed, and to type `/clear`, then `<Resume>` to be asked
  again.
- Plan mode declined or not loaded, or no clear option in the settings. Clear form: say
  exactly: type `/clear`, then `<next command>`. Approve form: take the run lock and ask the
  stop's question with "Ask", the approve option first (the merge: merge, or stop). On
  approve, write `B` as `stage-common.md` → "Commits" says and act as "An approval with the
  clear" step 3 says; edits go as `stage-common.md` → "Approval" says,
  then ask again; stop: `stage-common.md` → "Stopping". Then release the lock and give the
  clear form's message.

The next stage never starts in this context. A wave stop's continue (`stages/build.md`): go to
`stage-common.md` → "Finishing", and the run ends, so the next wave starts in a fresh context
after the user's clear (clear form, with `/amc:pbbm`); without a wave stop, the next wave
goes on in this context.

What the session receives, for the record ("An approval with the clear"):
`Options: plan mode's approval dialog (its labels do not reach the session)`; `Answer:` the
opening of the fresh context's first message, `Implement the following plan:`, or, in the
session that asked, the tool result `User has approved your plan`. A change request's
declining answer: `No, keep planning: <the user's words>`.

## An approval with the clear (RULE-1, RULE-13, RULE-27)

A stop's approval, or a change request, given in the dialog that also clears context
("Clear", approve form). It runs with the run lock held: in a fresh context after
`session.md` → "The loop" step 4, or in the session that asked, after an approval that kept
context.
1. The handoff's `Approval:` line gives the stage, N, the documents (`amc/phase-<N>` for a
   merge) and the commit subject; `Next:` and `Resume:` give the commands.
2. Write `B="$(<check> temp --label approval)/body.txt"` with what this session received, word for word (RULE-1): `Question:`
   the handoff's heading text, then `Options:` and `Answer:` as "Clear" says this host passes
   them on. For a change request, the approval it answers comes first: `Question:` its
   `For:` line, then the declining answer as "Clear" gives it.
   Save it as a decision record and commit it alone, as `<stage>[ phase <N>]: decision
   record`, before acting (`stage-common.md` → "Commits"): a merge needs a clean checkout,
   and a spec-change proposal's stray check allows only its documents. `B` stays the body of
   the approval or merge commit.
3. Act on it:
   - `# Approve:`, a document stop: at a plan stop, apply the spec-change proposal first
     (`stage-common.md` → "Changes to approved documents"); then run `<check> approve` as
     `stage-common.md` → "Approval" → "On the approve answer" says, with `--body-file "$B"`.
     On `FAIL`, show the user that line and ask how to proceed.
   - `# Approve:`, the merge: `stages/merge.md` → "Inputs" (the branch, the briefs, and
     `checks` and `merge` from the spec), then its "Merge" with `B`, the phase's name from
     its plan; then commit everything it produced: `git status --porcelain` shows nothing.
   - `# Change request:`: the user's words go to a fresh writer as `stage-common.md` →
     "Approval" says for edits the user asks for, with `B` in that gate round's commit body.
4. Go on:
   - An approval, in a fresh context: `session.md` → "The loop" step 5, in this context; after
     a merge, that is the next phase's plan stage (RULE-27).
   - An approval, in the session that asked: update the progress page with `<Next>` as the
     activity, release the lock, and have the user clear context and go on to `<Next>`
     ("Clear", the clear form's message); with no `<Next>`, say that every phase
     in the spec is done. End the run.
   - A change request: ask the stop's approval again (`stage-common.md` → "Approval"), with
     no new lap unless the user's words ask for one.

## Design (RULE-34)

The design is a Claude Design artifact, made and revised by the designer
(`amc:amc-designer`), which needs the Artifact tool; its last line is `url: <url>` or
`unavailable: <why>`. The offer names it as "a Claude Design artifact".

The design step `stages/intake.md` → "Design" runs. Every exchange below is an intake
question: one question ("Ask"), appended to the record as `## Q<n>` right after its answer,
word for word, as the interview's are. "Usage gate" and "Stopping" are as
`stage-common.md` says. Each designer is a fresh designer, spawned as "Subagent" says after
the usage gate (`design_writer`, 1), with the description `amc intake`, and
`model` and `effort` from `roles.design_writer` (RULE-31, RULE-32). Its last line is
`url: <url>` or `unavailable: <why>`. Any `unavailable`: append `**Unavailable:** <why>` to
the record, say so once to the user, and go back to `stages/intake.md` → "Finish".

1. The offer. The question: the answers describe a user interface; make a Claude Design
   artifact of it now, so the spec, the plans and the builders work from it? Options: make a
   design; go on without one. "without": go back to `stages/intake.md` → "Finish".
2. "make": a designer, task `create`: the intake record's absolute path, as its hand-in
   (RULE-2, RULE-23), and the repository's name (the project root's folder name). With a
   URL, append to the record `## Design`, a blank line, then `**Artifact:** <url>`.
3. Gaps: of the gaps the designer names, ask each one the spec needs as an intake question,
   with options. If any were asked, a designer, task `revise`: the URL and those questions
   with their answers, word for word, as the user's words.
4. Ask: the design is at <url>; change it there, or tell me what to change; Done saves it to
   `docs/design/` for the spec, the plans and the builders; Skip goes on without it. Options:
   Done; Skip. A change request is the user's own words, the free-text answer.
5. A change request: a designer, task `revise`: the URL and the user's words, word for word.
   Then step 4 again.
6. Done: take a snapshot (`S0="$(<check> temp --label design-save)/before.json"` and
   `<check> snapshot --out "$S0"`), then a designer, task `save`: the URL and the absolute
   output folder `<project root>/docs/design/`. Stray check:
   `<check> stray --since "$S0" --allow docs/design/` passes and `docs/design/` holds at
   least one file: the intake record and decision records already on disk are not the
   designer's (plan lap 1, finding 5). Otherwise ask the user (a blocker) with what it shows.
   Commit only `docs/design/`, as `intake: design saved` (RULE-15). Go back to
   `stages/intake.md` → "Finish".
7. Skip: the answer is recorded; go back to `stages/intake.md` → "Finish".

A resumed intake whose record has `**Artifact:** <url>`, with no `**Unavailable:**` after it
and no `docs/design/`, goes on at step 4 with that URL (RULE-33). A usage gate `stop:`:
"Stopping", with `resume: /amc:intake` (RULE-32).

## Project files (RULE-27, RULE-35)

- The host's pointer file is `CLAUDE.md`, from `<plugin-root>/templates/project-claude.md`:
  it points to `AGENTS.md` and adds what only Claude Code needs.
- The project settings: `.claude/settings.json` at the project root has
  `"showClearContextOnPlanAccept": true`, which adds the `Yes, clear context …` option to plan
  mode's approval that each stage ends with ("Clear"). Add the key, keeping every other key;
  create the file if it is missing. Added to a project set up before it existed, it is
  committed alone as `settings: clear option`. The user's `~/.gitignore_global` ignores only
  `settings.local.json`, so the file commits.
- Denied paths: the paths in the project's `.claude/settings.json` `permissions.deny` rules
  (the demo's `archive/**`). Claude Code refuses any Bash command that names one, even to
  exclude it, without saying which rule did it. The session reads, lists and searches none
  of them, and every subagent's task names them (`stage-common.md` → "Hand-in").

## Settings (RULE-4, RULE-28)

This host has no settings of its own to ask about and no overlay on `<check> settings`: the
progress page's `progress_url` is written by project setup ("Progress page"), never asked.

## Models (RULE-8, RULE-31)

Models are named by alias. A brief's `model` is `sonnet` or `opus`. The role models in the
settings (`roles`) are aliases from `defaults.json` `models`.

## Host-specific files (RULE-20)

Everything under `<plugin-root>` (`claude/`) belongs to this host; the Codex edition brings
its own, and `<common-root>` (`common/`) is shared: `skills/` (the entry points), `agents/`
(the roles' instructions), this file, `templates/project-claude.md`,
`templates/project-agents.md`, `templates/progress.html`, `scripts/amc_statusline.py`,
`scripts/amc_host.py` (the transcript and status-line readers behind `usage` and `budget`, and
the `/amc:` command prefix) and `defaults.json` (the role models, the design default and the
usage limits, merged over the common defaults by `<check>`'s `--host`).

